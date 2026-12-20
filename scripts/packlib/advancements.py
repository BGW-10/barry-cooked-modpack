"""Silent hidden advancement generator for ``quest_triggers/``."""

from __future__ import annotations

import json
from pathlib import Path

from . import paths

PACK_MCMETA = {
    "pack": {
        "pack_format": 48,
        "description": "Silent hidden advancement triggers for Barry Cooked FTB Quests (auto-tracking)",
    }
}


def make_tame_criteria(entity_id: str, style: str = "standard") -> dict:
    """Build silent taming + retroactive-credit criteria for an entity."""
    if style == "alexs_mobs":
        # Alex's Mobs entities use custom taming code + player_interacted_with_entity / tamed_animal
        return {
            "tamed": {
                "trigger": "minecraft:tame_animal",
                "conditions": {"entity": {"type": entity_id}},
            },
            "interact_tamed": {
                "trigger": "minecraft:player_interacted_with_entity",
                "conditions": {
                    "entity": {
                        "type": entity_id,
                        "nbt": "{Owner:[I;]}",
                    }
                },
            },
        }
    return {
        "tamed": {
            "trigger": "minecraft:tame_animal",
            "conditions": {"entity": {"type": entity_id}},
        },
        "interact_tamed": {
            "trigger": "minecraft:player_interacted_with_entity",
            "conditions": {
                "entity": {
                    "type": entity_id,
                    "nbt": "{Owner:[I;]}",
                }
            },
        },
    }


def write_quest_triggers(
    triggers: list[dict],
    pack_dir: Path | None = None,
    clean_subdir: str | None = None,
) -> int:
    """Write silent hidden advancement JSONs into ``quest_triggers/``.

    Each entry in ``triggers`` has:
      - ``path``: relative path under ``data/quest_triggers/advancement/`` without ``.json`` (e.g. ``"tame/wolf"``)
      - ``criteria``: advancement criteria dict
      - ``requirements``: optional list-of-lists (defaults to ``[list(criteria.keys())]`` = OR across criteria)
    """
    pdir = pack_dir or paths.QUEST_TRIGGERS_PACK_DIR
    adv_root = pdir / "data" / "quest_triggers" / "advancement"
    adv_root.mkdir(parents=True, exist_ok=True)

    mcmeta_path = pdir / "pack.mcmeta"
    if not mcmeta_path.exists():
        mcmeta_path.write_text(json.dumps(PACK_MCMETA, indent=2) + "\n", encoding="utf-8")

    written: set[Path] = set()
    for trig in triggers:
        rel = trig["path"].removesuffix(".json")
        out_path = adv_root / f"{rel}.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        criteria = trig["criteria"]
        reqs = trig.get("requirements") or [list(criteria.keys())]
        payload = {
            "criteria": criteria,
            "requirements": reqs,
            "sends_telemetry_event": trig.get("sends_telemetry_event", False),
        }
        out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        written.add(out_path.resolve())

    if clean_subdir:
        sub = adv_root / clean_subdir
        if sub.exists():
            for existing in sub.glob("*.json"):
                if existing.resolve() not in written:
                    existing.unlink()

    return len(written)
