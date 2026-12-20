"""FTB Quests validator shared across CLI and build pipeline."""

from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path

from . import paths


def _extract_balanced_check(txt: str, path_name: str) -> None:
    depth_brace = 0
    depth_brack = 0
    in_str = False
    esc_next = False
    for ch in txt:
        if esc_next:
            esc_next = False
            continue
        if ch == "\\":
            esc_next = True
            continue
        if ch == '"':
            in_str = not in_str
            continue
        if in_str:
            continue
        if ch == "{":
            depth_brace += 1
        elif ch == "}":
            depth_brace -= 1
        elif ch == "[":
            depth_brack += 1
        elif ch == "]":
            depth_brack -= 1
        assert depth_brace >= 0 and depth_brack >= 0, f"Unbalanced delimiter in {path_name}"
    assert depth_brace == 0 and depth_brack == 0 and not in_str, f"Unclosed structure in {path_name}"


def validate_all() -> str:
    """Validate all FTB Quests chapters, lang, banners, and quest_triggers.

    Returns a one-line summary string on success; raises AssertionError on any issue.
    """
    assert paths.FTB_QUESTS_DIR.exists(), f"Missing {paths.FTB_QUESTS_DIR}"
    chapter_files = sorted(paths.CHAPTERS_DIR.glob("*.snbt"))
    assert chapter_files, "No chapter SNBT files found!"

    # Load retired items (#c:hidden_from_recipe_viewers)
    retired_items: set[str] = set()
    if paths.HIDDEN_TAG_PATH.exists():
        raw = json.loads(paths.HIDDEN_TAG_PATH.read_text(encoding="utf-8"))
        for v in raw.get("values", []):
            retired_items.add(v["id"] if isinstance(v, dict) else v)

    # Check lang file
    lang_txt = paths.LANG_FILE.read_text(encoding="utf-8")
    _extract_balanced_check(lang_txt, str(paths.LANG_FILE))
    # Ensure no unescaped '&' followed by space/letter in lang strings
    unescaped_amp = re.findall(r'(?<!\\)&(?=[ \t])', lang_txt)
    assert not unescaped_amp, f"Found {len(unescaped_amp)} unescaped '& ' in {paths.LANG_FILE}"

    lang_titles = set(re.findall(r"quest\.([0-9A-Fa-f]{16})\.title:", lang_txt))

    all_ids: set[str] = set()
    quest_count = 0
    task_counts = {"advancement": 0, "item": 0, "observation": 0, "checkmark": 0}
    img_count = 0
    axolotl_variants: set[str] = set()
    referenced_items: set[str] = set()
    referenced_advs: set[str] = set()
    missing_banners: list[str] = []

    for cf in chapter_files:
        txt = cf.read_text(encoding="utf-8")
        _extract_balanced_check(txt, cf.name)
        assert not re.findall(r'(?<!\\)&(?=[ \t])', txt), f"Unescaped '& ' in {cf.name}"

        # Check banner image paths
        for img_id in re.findall(r'image:\s*"([a-z0-9_]+):([^"]+)"', txt):
            ns, rel = img_id
            img_count += 1
            if ns == "barry_cooked":
                p = paths.RESOURCES_ASSETS_DIR / ns / rel
                if not p.exists():
                    missing_banners.append(f"{ns}:{rel}")

        # Collect axolotl variants
        for av in re.findall(r'(?:"mavapi:axolotl/variant"|variant):\s*"([a-z0-9_]+:[a-z0-9_]+)"', txt):
            axolotl_variants.add(av)

        # Scan quests strictly inside `quests: [`
        q_idx = txt.find("\tquests: [")
        assert q_idx != -1, f"Missing quests array in {cf.name}"
        q_body = txt[q_idx:]

        # Quest IDs (top-level inside quests array — 3 tabs indent)
        q_ids = re.findall(r'^\t\t\tid:\s*"([0-9A-Fa-f]{16})"', q_body, re.M)
        quest_count += len(q_ids)
        for qid in q_ids:
            assert int(qid, 16) < 0x7FFFFFFFFFFFFFFF, f"Quest ID >= 0x7FFFFFFFFFFFFFFF: {qid}"
            assert qid not in all_ids, f"Duplicate ID: {qid}"
            all_ids.add(qid)
            assert qid in lang_titles, f"Missing lang title for quest {qid} in {cf.name}"

        # Task IDs (5 tabs indent)
        for tid in re.findall(r'^\t\t\t\t\tid:\s*"([0-9A-Fa-f]{16})"', q_body, re.M):
            assert int(tid, 16) < 0x7FFFFFFFFFFFFFFF, f"Task ID >= 0x7FFFFFFFFFFFFFFF: {tid}"
            assert tid not in all_ids, f"Duplicate task ID: {tid}"
            all_ids.add(tid)

        for ttype in re.findall(r'type:\s*"(advancement|item|observation|checkmark)"', q_body):
            task_counts[ttype] += 1

        for iid in re.findall(r'id:\s*"([a-z0-9_]+:[a-z0-9_/]+)"', q_body):
            referenced_items.add(iid)

        for adv in re.findall(r'advancement:\s*"(quest_triggers:[^"]+)"', q_body):
            referenced_advs.add(adv)

    assert not missing_banners, f"Missing banner PNGs: {missing_banners}"

    retired_hits = sorted(referenced_items & retired_items)
    assert not retired_hits, f"Retired items found in quests: {retired_hits}"

    # Verify quest_triggers JSONs
    qt_jsons = list(paths.QUEST_TRIGGERS_DIR.rglob("*.json")) if paths.QUEST_TRIGGERS_DIR.exists() else []
    qt_ids = set()
    for qp in qt_jsons:
        json.loads(qp.read_text(encoding="utf-8"))
        rel = qp.relative_to(paths.QUEST_TRIGGERS_DIR).with_suffix("").as_posix()
        qt_ids.add(f"quest_triggers:{rel}")
    missing_advs = sorted(referenced_advs - qt_ids)
    assert not missing_advs, f"Missing quest_triggers advancements: {missing_advs}"

    # Verify axolotl variants exist in jars
    jar_variants: set[str] = set()
    for j in paths.MODS_DIR.glob("*.jar"):
        try:
            with zipfile.ZipFile(j) as z:
                for n in z.namelist():
                    if "/mavapi/axolotl_variant/" in n and n.endswith(".json"):
                        parts = n.split("/")
                        ns = parts[1]
                        vname = Path(n).stem
                        jar_variants.add(f"{ns}:{vname}")
        except Exception:
            pass
    missing_vars = sorted(axolotl_variants - jar_variants)
    assert not missing_vars, f"Missing axolotl variants: {missing_vars}"

    # Also validate chapter_groups.snbt
    if paths.GROUPS_FILE.exists():
        _extract_balanced_check(paths.GROUPS_FILE.read_text(encoding="utf-8"), str(paths.GROUPS_FILE))

    return (
        f"VALIDATED: {len(chapter_files)} chapters, {quest_count} quests "
        f"({task_counts['advancement']} advancement, {task_counts['item']} item, "
        f"{task_counts['observation']} observation, {task_counts['checkmark']} checkmark), "
        f"{img_count} banner images, {len(qt_jsons)} quest_triggers JSONs, "
        f"{len(axolotl_variants)} axolotl variants, 0 retired items, 0 unescaped &, all SNBT balanced."
    )
