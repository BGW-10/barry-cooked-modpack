#!/usr/bin/env python3
"""Generate docs/MODLIST.md from Packwiz .pw.toml manifests and tracked pack content."""

from __future__ import annotations

import argparse
import json
import sys
import tomllib
from pathlib import Path
from typing import NamedTuple


class ManifestEntry(NamedTuple):
    """Normalized metadata for a single pack item row."""

    name: str
    version: str
    side: str
    source: str
    url: str | None
    filename: str


def escape_cell(value: str) -> str:
    """Escape Markdown table separators and collapse whitespace."""
    cleaned = " ".join(str(value).splitlines()).strip()
    return cleaned.replace("|", "\\|")


def escape_code_cell(value: str) -> str:
    """Format a filename/path safely inside inline backticks in a Markdown table."""
    cleaned = escape_cell(value).replace("`", "\\`")
    return f"`{cleaned}`"


def resolve_source(data: dict, mr_type: str) -> tuple[str, str | None]:
    """Return (source_label, project_url) from a .pw.toml manifest."""
    update = data.get("update", {})
    if "modrinth" in update:
        mod_id = update["modrinth"].get("mod-id")
        url = f"https://modrinth.com/{mr_type}/{mod_id}" if mod_id else None
        return "Modrinth", url
    if "curseforge" in update:
        project_id = update["curseforge"].get("project-id")
        url = f"https://www.curseforge.com/projects/{project_id}" if project_id else None
        return "CurseForge", url
    direct_url = data.get("download", {}).get("url") or None
    return "Local / Direct", direct_url


def load_pw_entries(folder: Path, mr_type: str) -> list[ManifestEntry]:
    """Load and sort all *.pw.toml manifests inside a category directory."""
    if not folder.is_dir():
        return []

    entries: list[ManifestEntry] = []
    for pw_path in sorted(folder.glob("*.pw.toml")):
        with pw_path.open("rb") as fh:
            data = tomllib.load(fh)
        name = str(data.get("name") or pw_path.stem)
        version = str(data.get("x-prismlauncher-version-number") or "—")
        side = str(data.get("side") or "—")
        filename = str(data.get("filename") or pw_path.name)
        source, url = resolve_source(data, mr_type)
        entries.append(ManifestEntry(name, version, side, source, url, filename))

    return entries


def read_pack_description(pack_mcmeta: Path) -> str:
    """Extract a plain description string from a pack.mcmeta file."""
    data = json.loads(pack_mcmeta.read_text(encoding="utf-8-sig"))
    desc = data.get("pack", {}).get("description", "—")
    if isinstance(desc, dict):
        return str(desc.get("text") or desc)
    return str(desc)


def load_local_resourcepacks(folder: Path) -> list[ManifestEntry]:
    """Load tracked local folder resource packs (e.g., barry_cooked_resources)."""
    if not folder.is_dir():
        return []

    entries: list[ManifestEntry] = []
    for sub in sorted(folder.iterdir()):
        mcmeta = sub / "pack.mcmeta"
        if sub.is_dir() and mcmeta.is_file():
            data = json.loads(mcmeta.read_text(encoding="utf-8-sig"))
            pf = data.get("pack", {}).get("pack_format", "?")
            entries.append(
                ManifestEntry(
                    name=sub.name,
                    version=f"pack_format {pf}",
                    side="client",
                    source="Local (Tracked)",
                    url=None,
                    filename=f"{sub.name}/",
                )
            )
    return entries


def format_pw_table(entries: list[ManifestEntry]) -> list[str]:
    """Render a Markdown table for sorted manifest entries."""
    lines = [
        "| # | Name | Version | Side | Source | File |",
        "| ---: | :--- | :--- | :--- | :--- | :--- |",
    ]
    for idx, entry in enumerate(entries, start=1):
        safe_name = escape_cell(entry.name)
        name_cell = f"[{safe_name}]({entry.url})" if entry.url else safe_name
        lines.append(
            f"| {idx} | {name_cell} | {escape_cell(entry.version)} | "
            f"{escape_cell(entry.side)} | {escape_cell(entry.source)} | "
            f"{escape_code_cell(entry.filename)} |"
        )
    return lines


def load_datapacks_and_guides(pack_root: Path) -> list[tuple[str, str, str, str]]:
    """Collect tracked Moonlight global datapacks and Patchouli books."""
    rows: list[tuple[str, str, str, str]] = []

    dp_dir = pack_root / "moonlight-global-datapacks"
    if dp_dir.is_dir():
        for sub in sorted(dp_dir.iterdir()):
            mcmeta = sub / "pack.mcmeta"
            if sub.is_dir() and mcmeta.is_file():
                file_count = sum(1 for p in sub.rglob("*") if p.is_file())
                desc = read_pack_description(mcmeta)
                rows.append(
                    (
                        "Global Datapack",
                        sub.name,
                        f"pack/moonlight-global-datapacks/{sub.name}/",
                        f"{file_count} files — {desc}",
                    )
                )

    books_dir = pack_root / "patchouli_books"
    if books_dir.is_dir():
        for sub in sorted(books_dir.iterdir()):
            book_json = sub / "book.json"
            if sub.is_dir() and book_json.is_file():
                book = json.loads(book_json.read_text(encoding="utf-8-sig"))
                entry_count = (
                    len(list((sub / "en_us" / "entries").rglob("*.json")))
                    if (sub / "en_us" / "entries").is_dir()
                    else 0
                )
                title = str(book.get("name") or sub.name)
                subtitle = str(book.get("subtitle") or "")
                detail = f"{entry_count} entries" + (f" — {subtitle}" if subtitle else "")
                rows.append(
                    (
                        "Patchouli Book",
                        title,
                        f"pack/patchouli_books/{sub.name}/",
                        detail,
                    )
                )

    return rows


def generate_modlist(instance_root: Path, pack_root: Path) -> Path:
    """Scan Packwiz manifests and write docs/MODLIST.md deterministically."""
    pack_toml = pack_root / "pack.toml"
    mc_ver = "?"
    nf_ver = "?"
    if pack_toml.is_file():
        with pack_toml.open("rb") as fh:
            meta = tomllib.load(fh)
        versions = meta.get("versions", {})
        mc_ver = str(versions.get("minecraft") or "?")
        nf_ver = str(versions.get("neoforge") or "?")

    mods = sorted(load_pw_entries(pack_root / "mods", "mod"), key=lambda e: (e.name.lower(), e.filename.lower()))
    pw_rps = load_pw_entries(pack_root / "resourcepacks", "resourcepack")
    local_rps = load_local_resourcepacks(pack_root / "resourcepacks")
    resourcepacks = sorted(pw_rps + local_rps, key=lambda e: (e.name.lower(), e.filename.lower()))
    shaderpacks = sorted(
        load_pw_entries(pack_root / "shaderpacks", "shader"), key=lambda e: (e.name.lower(), e.filename.lower())
    )
    extras = load_datapacks_and_guides(pack_root)

    datapack_count = sum(1 for r in extras if r[0] == "Global Datapack")
    book_count = sum(1 for r in extras if r[0] == "Patchouli Book")
    rp_label = f"{len(pw_rps)} Resource Packs" + (f" (+ {len(local_rps)} tracked local)" if local_rps else "")

    lines: list[str] = [
        "<!-- Auto-generated by scripts/generate_modlist.py during sync_from_prism.py. Do not hand-edit. -->",
        "",
        "# Barry Cooked — Pack Content List",
        "",
        (
            f"**Baseline:** Minecraft `{mc_ver}` · NeoForge `{nf_ver}` · "
            f"**{len(mods)} Mods** · **{rp_label}** · **{len(shaderpacks)} Shader Packs** · "
            f"**{datapack_count} Global Datapacks** · **{book_count} Field Guide**"
        ),
        "",
        "Jump to: [Mods](#mods) · [Resource Packs](#resource-packs) · [Shader Packs](#shader-packs) · [Global Datapacks & Guidebooks](#global-datapacks--guidebooks)",
        "",
        "---",
        "",
        f"## Mods ({len(mods)})",
        "",
        *format_pw_table(mods),
        "",
        "---",
        "",
        f"## Resource Packs ({len(resourcepacks)})",
        "",
        *format_pw_table(resourcepacks),
        "",
        "---",
        "",
        f"## Shader Packs ({len(shaderpacks)})",
        "",
        *format_pw_table(shaderpacks),
        "",
        "---",
        "",
        "## Global Datapacks & Guidebooks",
        "",
        "| Type | Name | Path | Details |",
        "| :--- | :--- | :--- | :--- |",
    ]

    for kind, name, rel_path, details in extras:
        lines.append(
            f"| {escape_cell(kind)} | {escape_cell(name)} | {escape_code_cell(rel_path)} | {escape_cell(details)} |"
        )

    lines.append("")

    out_path = instance_root / "docs" / "MODLIST.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate docs/MODLIST.md from pack/ manifests.")
    parser.parse_args()

    instance_root = Path(__file__).resolve().parent.parent
    pack_root = instance_root / "pack"
    if not pack_root.is_dir():
        raise FileNotFoundError(f"pack directory not found: {pack_root}")

    out_path = generate_modlist(instance_root, pack_root)
    print(f"Generated {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
