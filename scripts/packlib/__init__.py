"""Shared library for the Barry Cooked FTB Quests build & validation scripts.

Modules
-------
paths
    Absolute filesystem anchors (ROOT, MINECRAFT, FTB_QUESTS_DIR, ...).
snbt
    SNBT escaping, chapter/banner emission, orthogonality & banner-crossing checks.
lang
    Merge/prune of the shared FTB Quests lang file (en_us.snbt).
advancements
    Silent quest_triggers advancement JSON writer for the Moonlight datapack.
banners
    Minecraft pixel-art section banner renderer (requires Pillow).
validate
    Full FTB Quests pack validation — ``validate_all()``.

Submodules are intentionally not re-exported here so importing ``packlib``
stays cheap; import the module you need (``import packlib.snbt``).
"""

__version__ = "1.0.0"
