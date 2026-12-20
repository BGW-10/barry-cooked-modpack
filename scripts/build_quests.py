"""Build all FTB Quests chapters, banners, lang entries, and quest_triggers from ``quests/**/*.yaml``.

Usage:
    uv run scripts/build_quests.py
    uv run scripts/build_quests.py --skip-banners
    uv run scripts/build_quests.py --group industry
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

import yaml

# Allow running directly via `python scripts/build_quests.py` or `uv run scripts/build_quests.py`
sys.path.insert(0, str(Path(__file__).resolve().parent))

from packlib import advancements, banners, lang, paths, snbt, validate  # noqa: E402


def _stable_hex_id(seed: str) -> str:
    """Derive a deterministic 16-char uppercase hex ID strictly < 0x7FFFFFFFFFFFFFFF."""
    digest = hashlib.sha256(seed.encode("utf-8")).digest()
    val = int.from_bytes(digest[:8], "big") & 0x7FFFFFFFFFFFFFFE
    if val == 0:
        val = 1
    return f"{val:016X}"


def _str_id(val) -> str:
    return str(val).upper()


def _normalize_task(qdoc: dict, qid: str) -> tuple[str | None, dict | None, list[dict] | None]:
    """Convert YAML task shorthands into packlib.snbt quest task fields."""
    if "tasks" in qdoc:
        out_tasks = []
        for idx, t in enumerate(qdoc["tasks"]):
            tid = _str_id(t.get("id") or _stable_hex_id(f"task:{qid}:{idx}"))
            ttype = t["type"]
            if ttype == "item":
                td = {
                    "id": tid,
                    "type": "item",
                    "item": t["item"],
                    "count": t.get("count", 1),
                }
                if t.get("components"):
                    td["components"] = t["components"]
                if t.get("match_components"):
                    td["match_components"] = t["match_components"]
                out_tasks.append(td)
            elif ttype == "observation":
                out_tasks.append({"id": tid, "type": "observation", "entity": t["entity"]})
            elif ttype == "advancement":
                out_tasks.append({"id": tid, "type": "advancement", "advancement": t["advancement"]})
            elif ttype == "checkmark":
                out_tasks.append({"id": tid, "type": "checkmark"})
            else:
                raise ValueError(f"Unsupported task type {ttype!r} on quest {qid}")
        return None, None, out_tasks

    tid = _str_id(qdoc.get("task_id") or _stable_hex_id(f"task:{qid}:0"))
    if "item" in qdoc:
        it = qdoc["item"]
        if isinstance(it, str):
            task = {"type": "item", "item": it, "count": 1}
        else:
            task = {"type": "item", "item": it["id"], "count": it.get("count", 1)}
            if it.get("components"):
                task["components"] = it["components"]
            if it.get("match_components"):
                task["match_components"] = it["match_components"]
        return tid, task, None
    if "observe" in qdoc:
        return tid, {"type": "observation", "entity": qdoc["observe"]}, None
    if "advancement" in qdoc:
        return tid, {"type": "advancement", "advancement": qdoc["advancement"]}, None
    if qdoc.get("checkmark"):
        return tid, {"type": "checkmark"}, None
    raise ValueError(f"Quest {qid} ({qdoc.get('title')}) has no task defined")


def _load_groups(only_group: str | None = None) -> list[tuple[Path, dict]]:
    groups: list[tuple[Path, dict]] = []
    for gfile in sorted(paths.QUESTS_YAML_DIR.glob("*/group.yaml")):
        gdoc = yaml.safe_load(gfile.read_text(encoding="utf-8"))
        gdoc["slug"] = gfile.parent.name
        gdoc["id"] = _str_id(gdoc["id"])
        groups.append((gfile.parent, gdoc))
    groups.sort(key=lambda item: item[1].get("order", 0))
    if only_group:
        groups = [g for g in groups if g[1]["slug"] == only_group]
        if not groups:
            raise SystemExit(f"No quest group found matching --group {only_group!r}")
    return groups


def build(only_group: str | None = None, skip_banners: bool = False, skip_validate: bool = False) -> None:
    all_groups = _load_groups(only_group=None)
    target_groups = _load_groups(only_group=only_group)

    # 1. Collect all banner specs across target groups and render them first so PNG dimensions exist
    all_banner_specs: list[dict] = []
    loaded_chapters: list[tuple[dict, int, dict]] = []  # (group_doc, global_order_index, ch_doc)

    # Compute global order_index across all groups so chapter order is consistent even with --group
    global_order: dict[str, int] = {}
    idx_counter = 0
    for _, gdoc in all_groups:
        for ch_slug in gdoc["chapters"]:
            global_order[ch_slug] = idx_counter
            idx_counter += 1

    for gdir, gdoc in target_groups:
        for ch_slug in gdoc["chapters"]:
            cpath = gdir / f"{ch_slug}.yaml"
            ch_doc = yaml.safe_load(cpath.read_text(encoding="utf-8"))
            ch_doc["id"] = _str_id(ch_doc["id"])
            loaded_chapters.append((gdoc, global_order[ch_slug], ch_doc))
            for sec in ch_doc.get("sections", []):
                b = sec.get("banner")
                if b:
                    all_banner_specs.append(b)

    if not skip_banners and all_banner_specs:
        banners.render_banners(all_banner_specs, verbose=False)

    # 2. Build chapters, lang entries, and quest_triggers
    paths.CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    lang_entries: list[tuple[str, str | list[str]]] = []
    owned_prefixes: list[str] = []
    owned_chapter_filenames: set[str] = set()
    triggers: list[dict] = []

    for gdoc in (g for _, g in target_groups):
        gid = gdoc["id"]
        owned_prefixes.append(f"chapter_group.{gid}.")
        lang_entries.append((f"chapter_group.{gid}.title", gdoc["title"]))

    total_quests = 0
    total_hidden_lines = 0
    for gdoc, order_idx, ch_doc in loaded_chapters:
        cid = ch_doc["id"]
        fname = ch_doc["filename"]
        owned_chapter_filenames.add(fname)
        owned_prefixes.append(f"chapter.{cid}.")
        lang_entries.append((f"chapter.{cid}.title", ch_doc["title"]))
        if ch_doc.get("subtitle"):
            sub = ch_doc["subtitle"]
            lang_entries.append((f"chapter.{cid}.chapter_subtitle", sub if isinstance(sub, list) else [sub]))

        images: list[dict] = []
        quests: list[dict] = []
        key_to_id: dict[str, str] = {}

        # First pass: resolve IDs & positions (supports optional grid auto-layout for new chapters)
        for sec in ch_doc.get("sections", []):
            sec_id = sec["id"]
            b = sec.get("banner")
            if b:
                hover = b.get("hover", [])
                images.append(snbt.banner_image(b["id"], float(b["y"]), hover))

            layout = sec.get("layout")
            cols = int(sec.get("cols", 10))
            dx = float(sec.get("dx", 1.15))
            dy = float(sec.get("dy", 1.25))
            start_y = float(sec.get("start_y", (b["y"] + 1.25) if b else 0.0))

            for idx, qdoc in enumerate(sec.get("quests", [])):
                qid = _str_id(qdoc.get("id") or _stable_hex_id(f"quest:{fname}:{sec_id}:{qdoc['title']}"))
                if qdoc.get("key"):
                    key_to_id[qdoc["key"]] = qid
                qdoc["_resolved_id"] = qid
                if "pos" in qdoc:
                    qx, qy = float(qdoc["pos"][0]), float(qdoc["pos"][1])
                elif layout == "grid":
                    r, c = divmod(idx, cols)
                    qx, qy = round(c * dx, 2), round(start_y + r * dy, 2)
                else:
                    raise ValueError(f"Quest {qid} in {fname} missing pos (and section layout != 'grid')")
                qdoc["_pos"] = (qx, qy)

        # Second pass: build normalized quest dicts
        for sec in ch_doc.get("sections", []):
            sec_id = sec["id"]
            for qdoc in sec.get("quests", []):
                qid = qdoc["_resolved_id"]
                qx, qy = qdoc["_pos"]
                raw_deps = qdoc.get("deps") or []
                deps = [_str_id(key_to_id.get(str(d), d)) for d in raw_deps]

                task_id, task, tasks = _normalize_task(qdoc, qid)
                q_norm: dict = {
                    "id": qid,
                    "x": qx,
                    "y": qy,
                    "section": sec_id,
                    "icon": qdoc["icon"],
                    "deps": deps,
                    "shape": qdoc.get("shape"),
                    "size": qdoc.get("size"),
                    "invisible": bool(qdoc.get("invisible", False)),
                    "hide_dependency_lines": bool(qdoc.get("hide_dependency_lines", False)),
                    "allow_fan": bool(qdoc.get("allow_fan", False)),
                }
                if tasks is not None:
                    q_norm["tasks"] = tasks
                else:
                    q_norm["task_id"] = task_id
                    q_norm["task"] = task

                quests.append(q_norm)
                owned_prefixes.append(f"quest.{qid}.")
                lang_entries.append((f"quest.{qid}.title", qdoc["title"]))
                if qdoc.get("desc"):
                    d = qdoc["desc"]
                    lang_entries.append((f"quest.{qid}.quest_desc", d if isinstance(d, list) else [d]))
                if qdoc.get("trigger"):
                    triggers.append(qdoc["trigger"])

        chapter_norm = {
            "filename": fname,
            "group": gdoc["id"],
            "id": cid,
            "order_index": order_idx,
            "icon_id": ch_doc["icon"],
            "images": images,
            "quests": quests,
        }

        if ch_doc.get("orthogonal_layout"):
            # Preserve explicit hide_dependency_lines from YAML if already set, and verify zero banner crossings
            total_hidden_lines += snbt.check_orthogonal_and_banners(chapter_norm)

        snbt_text = snbt.render_chapter_snbt(chapter_norm)
        (paths.CHAPTERS_DIR / f"{fname}.snbt").write_text(snbt_text, encoding="utf-8")
        total_quests += len(quests)

    # 3. Write chapter_groups.snbt (always includes all groups in order)
    paths.GROUPS_FILE.write_text(
        snbt.render_chapter_groups_snbt([g for _, g in all_groups]),
        encoding="utf-8",
    )

    # 4. Merge lang/en_us.snbt
    new_lang, preserved_lang = lang.merge_lang_snbt(
        owned_prefixes=tuple(owned_prefixes),
        new_entries=lang_entries,
        owned_chapter_filenames=owned_chapter_filenames,
    )

    # 5. Write quest_triggers advancements
    qt_count = advancements.write_quest_triggers(triggers) if triggers else 0

    print(
        f"Built {len(loaded_chapters)} chapters, {total_quests} quests, "
        f"{len(all_banner_specs)} banners, {qt_count} quest_triggers | "
        f"HiddenCrossLines={total_hidden_lines} | Lang={new_lang} (preserved={preserved_lang})"
    )

    if not skip_validate:
        print(validate.validate_all())


def main() -> None:
    parser = argparse.ArgumentParser(description="Build FTB Quests from quests/**/*.yaml.")
    parser.add_argument("--group", default=None, help="Only build a single quest group slug (e.g. wildlife, industry).")
    parser.add_argument("--skip-banners", action="store_true", help="Skip re-rendering banner PNGs.")
    parser.add_argument("--skip-validate", action="store_true", help="Skip running post-build validation.")
    args = parser.parse_args()
    build(only_group=args.group, skip_banners=args.skip_banners, skip_validate=args.skip_validate)


if __name__ == "__main__":
    main()
