"""Safe merger for FTB Quests ``lang/en_us.snbt``."""

from __future__ import annotations

import re
from pathlib import Path

from . import paths
from .snbt import esc


def _scan_image_ids(chapter_paths: list[Path]) -> set[str]:
    """Collect all ``ChapterImage`` hex IDs present in the given chapter files."""
    ids: set[str] = set()
    for cp in chapter_paths:
        if not cp.exists():
            continue
        txt = cp.read_text(encoding="utf-8")
        idx = txt.find("\timages:")
        qidx = txt.find("\tquests:")
        if idx != -1:
            img_block = txt[idx : qidx if qidx != -1 else len(txt)]
            for m in re.finditer(r'\bid:\s*"([0-9A-Fa-f]{16})"', img_block):
                ids.add(m.group(1).upper())
    return ids


def merge_lang_snbt(
    owned_prefixes: tuple[str, ...],
    new_entries: list[tuple[str, str | list[str]]],
    owned_chapter_filenames: set[str],
    lang_path: Path | None = None,
    chapters_dir: Path | None = None,
) -> tuple[int, int]:
    """Merge ``new_entries`` into ``lang/en_us.snbt`` while preserving non-owned entries.

    Drops any entry whose key belongs to ``owned_prefixes`` (re-emitted fresh from
    ``new_entries``) and prunes orphaned ``image.<id>.*`` keys whose ID does not
    appear in any non-owned chapter file.

    Returns ``(new_count, preserved_lines)``.
    """
    lp = lang_path or paths.LANG_FILE
    cdir = chapters_dir or paths.CHAPTERS_DIR
    lp.parent.mkdir(parents=True, exist_ok=True)

    other_chapters = [p for p in sorted(cdir.glob("*.snbt")) if p.stem not in owned_chapter_filenames]
    valid_other_img_ids = _scan_image_ids(other_chapters)

    preserved: list[str] = []
    if lp.exists():
        raw_lines = lp.read_text(encoding="utf-8").splitlines()
        i = 0
        while i < len(raw_lines):
            line = raw_lines[i]
            s = line.strip()
            if s in ("{", "}", ""):
                i += 1
                continue
            m = re.match(r'^([a-zA-Z0-9_.-]+):', s)
            if not m:
                preserved.append(line)
                i += 1
                continue
            key = m.group(1)

            # Determine if this entry spans multiple lines (list value `[ ... ]`)
            block = [line]
            if s.endswith("[") and not s.endswith("]"):
                i += 1
                while i < len(raw_lines):
                    block.append(raw_lines[i])
                    if raw_lines[i].strip() == "]":
                        break
                    i += 1

            is_owned = any(key.startswith(pref) for pref in owned_prefixes)
            is_orphan_img = False
            if key.startswith("image."):
                parts = key.split(".")
                if len(parts) >= 2 and parts[1].upper() not in valid_other_img_ids:
                    is_orphan_img = True

            if not is_owned and not is_orphan_img:
                preserved.extend(block)
            i += 1

    out: list[str] = ["{"]
    out.extend(preserved)
    for k, v in new_entries:
        if isinstance(v, list):
            if len(v) == 1:
                out.append(f'\t{k}: ["{esc(v[0])}"]')
            else:
                out.append(f"\t{k}: [")
                for item in v:
                    out.append(f'\t\t"{esc(item)}"')
                out.append("\t]")
        else:
            out.append(f'\t{k}: "{esc(v)}"')
    out.append("}")
    lp.write_text("\n".join(out) + "\n", encoding="utf-8")
    return len(new_entries), len(preserved)
