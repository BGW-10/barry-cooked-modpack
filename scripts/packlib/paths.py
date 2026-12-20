"""Shared filesystem paths for the Barry Cooked pack scripts.

All paths are absolute ``pathlib.Path`` values anchored at the repository root
(the PrismLauncher instance directory), so modules never need to ``os.chdir``
before using them.
"""

from pathlib import Path

#: Repository root — the PrismLauncher instance directory ("Barry Cooked").
ROOT = Path(__file__).resolve().parents[2]

#: The ``minecraft/`` game directory.
MINECRAFT = ROOT / "minecraft"

#: Optional human-authored quest YAML staging area (may not exist yet).
QUESTS_YAML_DIR = ROOT / "quests"

#: FTB Quests config directory (source of truth, synced to pack/ by sync_from_prism.py).
FTB_QUESTS_DIR = MINECRAFT / "config" / "ftbquests" / "quests"

#: Directory containing chapter SNBT files.
CHAPTERS_DIR = FTB_QUESTS_DIR / "chapters"

#: Shared lang file merged by the chapter build scripts.
LANG_FILE = FTB_QUESTS_DIR / "lang" / "en_us.snbt"

#: chapter_groups.snbt listing every chapter group id.
GROUPS_FILE = FTB_QUESTS_DIR / "chapter_groups.snbt"

#: Root of the silent-hidden-advancement Moonlight datapack (pack.mcmeta lives here).
QUEST_TRIGGERS_PACK_DIR = MINECRAFT / "moonlight-global-datapacks" / "quest_triggers"

#: Advancement JSON root inside the quest_triggers datapack.
QUEST_TRIGGERS_DIR = QUEST_TRIGGERS_PACK_DIR / "data" / "quest_triggers" / "advancement"

#: Rendered pixel-art chapter banner PNGs in barry_cooked_resources.
BANNERS_DIR = (
    MINECRAFT
    / "resourcepacks"
    / "barry_cooked_resources"
    / "assets"
    / "barry_cooked"
    / "textures"
    / "quests"
    / "banners"
)

#: Mod jars scanned for item/entity/axolotl-variant validation and banner icons.
MODS_DIR = MINECRAFT / "mods"

#: Resource packs (style packs supply banner icons, barry_cooked_resources supplies textures).
RESOURCEPACKS_DIR = MINECRAFT / "resourcepacks"

#: Assets root of barry_cooked_resources (ChapterImage textures live here).
RESOURCES_ASSETS_DIR = RESOURCEPACKS_DIR / "barry_cooked_resources" / "assets"

#: ``#c:hidden_from_recipe_viewers`` tag — Retired items must never appear in quests.
HIDDEN_TAG_PATH = (
    MINECRAFT
    / "moonlight-global-datapacks"
    / "pack_cohesion"
    / "data"
    / "c"
    / "tags"
    / "item"
    / "hidden_from_recipe_viewers.json"
)
