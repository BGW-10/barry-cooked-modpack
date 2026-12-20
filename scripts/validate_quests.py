"""Validate all FTB Quests SNBT files, lang entries, and quest_triggers advancements."""

import glob
import json
import os
import re
import zipfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO_ROOT)

QUESTS_DIR = "minecraft/config/ftbquests/quests"
QUEST_TRIGGERS_DIR = "minecraft/moonlight-global-datapacks/quest_triggers"
HIDDEN_TAG_PATH = "minecraft/moonlight-global-datapacks/pack_cohesion/data/c/tags/item/hidden_from_recipe_viewers.json"


def check_balanced(text, path):
    """Verify balanced braces, brackets, and quoted strings in an SNBT file."""
    in_str = False
    esc = False
    stack = []
    for i, ch in enumerate(text):
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch in "{[":
                stack.append(ch)
            elif ch in "}]":
                assert stack, f"{path}: unexpected {ch} at {i}"
                top = stack.pop()
                assert (top == "{" and ch == "}") or (top == "[" and ch == "]"), (
                    f"{path}: mismatch {top} vs {ch} at {i}"
                )
    assert not in_str, f"{path}: unclosed string"
    assert not stack, f"{path}: unclosed {stack}"


def main():
    chapter_files = sorted(glob.glob(f"{QUESTS_DIR}/chapters/*.snbt"))
    assert chapter_files, f"No chapter SNBT files found in {QUESTS_DIR}/chapters/"

    snbt_files = [
        f"{QUESTS_DIR}/data.snbt",
        f"{QUESTS_DIR}/chapter_groups.snbt",
        *chapter_files,
        f"{QUESTS_DIR}/lang/en_us.snbt",
    ]
    for p in snbt_files:
        assert os.path.isfile(p), f"Missing SNBT file: {p}"
        with open(p, encoding="utf-8") as f:
            check_balanced(f.read(), p)

    lang_path = f"{QUESTS_DIR}/lang/en_us.snbt"
    with open(lang_path, encoding="utf-8") as f:
        lang_text = f.read()

    bad_amps = [m.start() for m in re.finditer(r"(?<!\\)&", lang_text)]
    assert not bad_amps, f"Unescaped & found in {lang_path} at positions: {bad_amps[:10]}"
    lang_keys = set(re.findall(r"^\t([a-zA-Z0-9_.]+):", lang_text, re.M))

    all_ids = set()
    quest_ids = set()
    deps_found = []
    item_ids = set()
    entity_ids = set()
    axolotl_variants = set()
    adv_ids = []
    item_task_count = 0
    obs_task_count = 0
    chk_task_count = 0
    adv_task_count = 0

    for p in chapter_files:
        with open(p, encoding="utf-8") as f:
            txt = f.read()
        for mid in re.findall(r'\bid:\s*"([0-9A-F]{16})"', txt):
            assert int(mid, 16) < 0x7FFFFFFFFFFFFFFF, f"{p}: ID >= 2^63-1: {mid}"
            assert mid not in all_ids, f"{p}: duplicate ID {mid}"
            all_ids.add(mid)
        # Collect quest IDs strictly inside quests: [...] (ignoring images: [...] IDs added by in-game saves)
        q_start = txt.find("\tquests: [")
        q_section = txt[q_start:] if q_start != -1 else txt
        for m in re.finditer(r'^\t\t\tid:\s*"([0-9A-F]{16})"', q_section, re.M):
            qid = m.group(1)
            quest_ids.add(qid)
            assert f"quest.{qid}.title" in lang_keys, f"{p}: missing lang title for {qid}"
        for did in re.findall(r'dependencies:\s*\[\s*((?:"[0-9A-F]{16}"\s*)+)\]', txt):
            for d in re.findall(r'"([0-9A-F]{16})"', did):
                deps_found.append((p, d))
        for iid in re.findall(r'\bid:\s*"([a-z0-9_]+:[a-z0-9_/]+)"', txt):
            item_ids.add(iid)
        for eid in re.findall(r'to_observe:\s*"([a-z0-9_]+:[a-z0-9_/]+)"', txt):
            entity_ids.add(eid)
        for av in re.findall(
            r'(?:"mavapi:axolotl/variant"|variant):\s*"([a-z0-9_]+:[a-z0-9_]+)"', txt
        ):
            axolotl_variants.add(av)
        item_task_count += len(re.findall(r'type:\s*"item"', txt))
        obs_task_count += len(re.findall(r'type:\s*"observation"', txt))
        chk_task_count += len(re.findall(r'type:\s*"checkmark"', txt))
        adv_task_count += len(re.findall(r'type:\s*"advancement"', txt))
        adv_ids.extend(re.findall(r'advancement:\s*"([a-z0-9_]+:[a-z0-9_/]+)"', txt))

    for p, d in deps_found:
        assert d in quest_ids, f"{p}: missing dependency quest {d}"

    with open(HIDDEN_TAG_PATH, encoding="utf-8") as f:
        hidden = {v["id"] if isinstance(v, dict) else v for v in json.load(f).get("values", [])}
    retired_used = item_ids & hidden
    assert not retired_used, f"Retired/hidden items used: {retired_used}"

    jar_models = set()
    jar_entities = set()
    jar_variants = set()
    for jp in glob.glob("minecraft/mods/*.jar"):
        with zipfile.ZipFile(jp) as z:
            for n in z.namelist():
                if n.startswith("assets/") and "/models/item/" in n and n.endswith(".json"):
                    parts = n.split("/")
                    if len(parts) >= 5:
                        jar_models.add(f"{parts[1]}:{parts[-1][:-5]}")
                if n.endswith("lang/en_us.json") and n.startswith("assets/"):
                    try:
                        d = json.loads(z.read(n).decode("utf-8-sig"))
                        for k in d:
                            ps = k.split(".")
                            if len(ps) == 3 and ps[0] == "entity":
                                jar_entities.add(f"{ps[1]}:{ps[2]}")
                            elif len(ps) == 3 and ps[0] in ("item", "block"):
                                jar_models.add(f"{ps[1]}:{ps[2]}")
                    except Exception:
                        pass
                if "/mavapi/axolotl_variant/" in n and n.endswith(".json"):
                    ps = n.split("/")
                    if len(ps) >= 5 and ps[0] == "data":
                        jar_variants.add(f"{ps[1]}:{ps[-1][:-5]}")

    missing_items = [x for x in sorted(item_ids) if not x.startswith("minecraft:") and x not in jar_models]
    missing_ents = [x for x in sorted(entity_ids) if not x.startswith("minecraft:") and x not in jar_entities]
    missing_vars = [x for x in sorted(axolotl_variants) if x not in jar_variants]

    # Validate all quest_triggers:* advancements referenced in chapters and all JSONs in quest_triggers/
    adv_ents = set()
    qt_adv_root = f"{QUEST_TRIGGERS_DIR}/data/quest_triggers/advancement"
    for aid in adv_ids:
        if not aid.startswith("quest_triggers:"):
            continue
        rel = aid.split(":", 1)[1]
        ap = f"{qt_adv_root}/{rel}.json"
        assert os.path.isfile(ap), f"Missing advancement file: {ap}"
        with open(ap, encoding="utf-8") as f:
            doc = json.load(f)
        assert "display" not in doc, f"{ap}: must not have display"
        crits = doc.get("criteria", {})
        assert crits, f"{ap}: empty criteria"
        reqs = doc.get("requirements", [])
        assert reqs and all(all(k in crits for k in grp) for grp in reqs), f"{ap}: invalid requirements {reqs}"
        for cdata in crits.values():
            cond = cdata.get("conditions", {})
            for e in cond.get("entity", []):
                t = e.get("predicate", {}).get("type")
                if t:
                    adv_ents.add(t)
            for p in cond.get("player", []):
                vt = p.get("predicate", {}).get("vehicle", {}).get("type")
                if vt:
                    adv_ents.add(vt)

    qt_json_count = 0
    for r, _, fns in os.walk(QUEST_TRIGGERS_DIR):
        for fn in fns:
            if fn.endswith(".json") or fn == "pack.mcmeta":
                qt_json_count += 1
                with open(os.path.join(r, fn), encoding="utf-8") as f:
                    json.load(f)

    missing_adv_ents = [x for x in sorted(adv_ents) if not x.startswith("minecraft:") and x not in jar_entities]

    # Validate ChapterImage textures in barry_cooked_resources and zero unescaped & in chapter hover text
    img_count = 0
    res_root = "minecraft/resourcepacks/barry_cooked_resources/assets"
    for p in chapter_files:
        with open(p, encoding="utf-8") as f:
            txt = f.read()
        bad_ch_amps = [m.start() for m in re.finditer(r"(?<!\\)&", txt)]
        assert not bad_ch_amps, f"Unescaped & found in {p} at positions: {bad_ch_amps[:10]}"
        for img_id in re.findall(r'image:\s*"([a-z0-9_]+:[a-z0-9_./]+)"', txt):
            ns, rel = img_id.split(":", 1)
            if ns == "barry_cooked":
                tex_path = f"{res_root}/{ns}/{rel}"
                assert os.path.isfile(tex_path), f"{p}: missing ChapterImage texture {tex_path}"
            img_count += 1

    assert not missing_items, f"Missing non-vanilla items: {missing_items}"
    assert not missing_ents, f"Missing non-vanilla entities: {missing_ents}"
    assert not missing_vars, f"Missing axolotl variants: {missing_vars}"
    assert not missing_adv_ents, f"Missing non-vanilla advancement entities: {missing_adv_ents}"

    print(
        f"VALIDATED: {len(chapter_files)} chapters, {len(quest_ids)} quests "
        f"({adv_task_count} advancement, {item_task_count} item, {obs_task_count} observation, {chk_task_count} checkmark), "
        f"{img_count} banner images, {qt_json_count} quest_triggers JSONs, {len(axolotl_variants)} axolotl variants, "
        f"0 retired items, 0 unescaped &, all SNBT balanced."
    )


if __name__ == "__main__":
    main()
