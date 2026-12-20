"""Validate all FTB Quests chapters, lang, banners, and quest_triggers."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from packlib.validate import validate_all  # noqa: E402


def main() -> None:
    print(validate_all())


if __name__ == "__main__":
    main()
