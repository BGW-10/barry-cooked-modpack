#!/usr/bin/env python3
"""Sync PrismLauncher metadata and tracked configs into the Packwiz pack/ directory."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime
from pathlib import Path

from generate_modlist import generate_modlist

PACKWIZ_URL = (
    "https://raw.githubusercontent.com/BGW-10/barry-cooked-modpack/main/pack/pack.toml"
)
INSTANCE_CFG_TEMPLATE = (
    "[General]\n"
    "ConfigVersion=1.3\n"
    "InstanceType=OneSix\n"
    "name=Barry Cooked\n"
    "iconKey=barry_cooked\n"
    "OverrideCommands=true\n"
    f'PreLaunchCommand="\\"$INST_JAVA\\" -jar packwiz-installer-bootstrap.jar {PACKWIZ_URL}"\n'
    "OverrideJavaArgs=true\n"
    "JvmArgs=-XX:+UseZGC -XX:+ZGenerational\n"
    "OverrideMemory=true\n"
    "MinMemAlloc=2048\n"
    "MaxMemAlloc=8192\n"
)

FILENAME_RE = re.compile(r"""^filename\s*=\s*(?:'([^']+)'|"([^"]+)")""", re.MULTILINE)
SIDE_RE = re.compile(r"""^side\s*=\s*['"](?:server|)['"]""", re.MULTILINE)
EMPTY_URL_RE = re.compile(r"""^url\s*=\s*(?:''|"")\r?\n""", re.MULTILINE)


def reset_dir(path: Path) -> Path:
    """Delete and recreate a directory cleanly."""
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)
    return path


def extract_filename(toml_text: str) -> str | None:
    """Return the filename field from a .pw.toml manifest."""
    match = FILENAME_RE.search(toml_text)
    if not match:
        return None
    return match.group(1) or match.group(2)


def sync_pw_category(
    pack_root: Path,
    category: str,
    target_side: str,
    payload_dir: Path,
    index_dirs: list[Path],
    warn_ext: str,
) -> tuple[int, int]:
    """Copy active .pw.toml files into pack/<category>/ with normalized side."""
    dest_dir = reset_dir(pack_root / category)
    indexed_names: set[str] = set()
    synced = 0
    skipped = 0

    pw_files: list[Path] = []
    for idx_dir in index_dirs:
        if idx_dir.is_dir():
            pw_files.extend(sorted(idx_dir.glob("*.pw.toml")))

    for pw_path in pw_files:
        raw = pw_path.read_text(encoding="utf-8")
        filename = extract_filename(raw)
        if not filename:
            print(f"WARNING: [{category}] Could not parse filename in {pw_path.name}; skipping.")
            continue

        indexed_names.add(filename.lower())
        if not (payload_dir / filename).is_file():
            print(f"[{category}] Skipping {pw_path.name} (not present/enabled: {filename})")
            skipped += 1
            continue

        normalized = SIDE_RE.sub(f"side = '{target_side}'", raw).replace("\r\n", "\n")
        normalized = EMPTY_URL_RE.sub("", normalized)
        (dest_dir / pw_path.name).write_text(normalized, encoding="utf-8", newline="\n")
        synced += 1

    if payload_dir.is_dir():
        for payload in sorted(payload_dir.glob(f"*{warn_ext}")):
            if payload.is_file() and payload.name.lower() not in indexed_names:
                print(
                    f"WARNING: [{category}] Unindexed {warn_ext} in Prism (not tracked): {payload.name}"
                )

    return synced, skipped


def update_pack_versions(instance_root: Path, pack_root: Path) -> None:
    """Sync Minecraft and NeoForge versions from mmc-pack.json into pack/pack.toml."""
    mmc_path = instance_root / "mmc-pack.json"
    pack_toml_path = pack_root / "pack.toml"
    if not (mmc_path.is_file() and pack_toml_path.is_file()):
        return

    mmc = json.loads(mmc_path.read_text(encoding="utf-8"))
    components = {c.get("uid"): c.get("version") for c in mmc.get("components", [])}
    mc_ver = components.get("net.minecraft")
    nf_ver = components.get("net.neoforged")

    pack_toml = pack_toml_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if mc_ver:
        pack_toml = re.sub(
            r'^minecraft\s*=\s*"[^"]*"',
            f'minecraft = "{mc_ver}"',
            pack_toml,
            flags=re.MULTILINE,
        )
    if nf_ver:
        pack_toml = re.sub(
            r'^neoforge\s*=\s*"[^"]*"',
            f'neoforge = "{nf_ver}"',
            pack_toml,
            flags=re.MULTILINE,
        )
    pack_toml_path.write_text(pack_toml, encoding="utf-8", newline="\n")


def sync_tracked_configs(instance_root: Path, prism_mc: Path, pack_root: Path) -> int:
    """Copy whitelisted configs and datapacks from minecraft/ into pack/."""
    reset_dir(pack_root / "config")
    reset_dir(pack_root / "moonlight-global-datapacks")

    tracked_file = instance_root / "tracked-configs.txt"
    if not tracked_file.is_file():
        raise FileNotFoundError(f"tracked-configs.txt not found: {tracked_file}")

    count = 0
    for raw_line in tracked_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        rel = Path(*line.split("/"))
        src = prism_mc / rel
        dst = pack_root / rel
        if not src.exists():
            print(f"WARNING: [config] Tracked path missing in minecraft/: {line}")
            continue

        if src.is_dir():
            if dst.exists():
                shutil.rmtree(dst)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src, dst)
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        count += 1

    return count


def build_import_zip(instance_root: Path, bootstrap_jar: Path) -> Path:
    """Create dist/Barry-Cooked-Prism-Import.zip for friends to import into PrismLauncher."""
    dist_dir = instance_root / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    zip_path = dist_dir / "Barry-Cooked-Prism-Import.zip"

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("instance.cfg", INSTANCE_CFG_TEMPLATE.encode("utf-8"))
        zf.write(instance_root / "mmc-pack.json", "mmc-pack.json")
        zf.write(instance_root / "barry_cooked.png", "barry_cooked.png")
        zf.write(bootstrap_jar, "minecraft/packwiz-installer-bootstrap.jar")

    return zip_path


def run_git_publish(instance_root: Path) -> int:
    """Stage, commit, and push changes in the instance root to GitHub."""
    if not (instance_root / ".git").exists():
        print(f"WARNING: Git repository not initialized in {instance_root}.")
        return 0

    status = subprocess.run(
        ["git", "status", "--short"],
        cwd=instance_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    ).stdout.strip()

    if not status:
        print("\nNo changes to commit — Git repository is already up to date.")
        return 0

    print("\nPending Git changes:")
    for line in status.splitlines():
        print(f"  {line}")

    default_msg = f"Update modpack ({datetime.now():%Y-%m-%d %H:%M})"
    msg = input(
        f"\nEnter commit message (press Enter for '{default_msg}', or 'q' to cancel): "
    ).strip()
    if msg.lower() == "q":
        print("Publish cancelled before committing.")
        return 0
    if not msg:
        msg = default_msg

    subprocess.run(["git", "add", "-A"], cwd=instance_root, check=True)

    commit = subprocess.run(["git", "commit", "-m", msg], cwd=instance_root)
    if commit.returncode != 0:
        print("\ngit commit failed. Check your Git identity (user.name / user.email) and retry.")
        return commit.returncode

    push = subprocess.run(["git", "push", "origin", "main"], cwd=instance_root)
    if push.returncode != 0:
        print("\ngit push failed. Check your GitHub remote access and run 'git push' manually.")
        return push.returncode

    print("\nPublished to GitHub successfully!")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync PrismLauncher instance into pack/.")
    parser.add_argument("--no-git", action="store_true", help="Skip git commit and push.")
    args = parser.parse_args()

    instance_root = Path(__file__).resolve().parent.parent
    prism_mc = instance_root / "minecraft"
    pack_root = instance_root / "pack"
    packwiz_exe = instance_root / ".tools" / "packwiz.exe"
    bootstrap_jar = instance_root / ".tools" / "packwiz-installer-bootstrap.jar"

    for required, label in (
        (prism_mc, "Prism minecraft folder"),
        (packwiz_exe, "packwiz.exe"),
        (bootstrap_jar, "packwiz-installer-bootstrap.jar"),
    ):
        if not required.exists():
            raise FileNotFoundError(f"{label} not found: {required}")

    pack_root.mkdir(parents=True, exist_ok=True)
    print(f"Syncing Prism instance into pack/: {instance_root}")

    mc_icon = prism_mc / "icon.png"
    if mc_icon.is_file():
        shutil.copy2(mc_icon, pack_root / "icon.png")
    else:
        print(f"WARNING: In-game icon.png not found at {mc_icon}")

    update_pack_versions(instance_root, pack_root)

    mods_synced, mods_skipped = sync_pw_category(
        pack_root, "mods", "both", prism_mc / "mods", [prism_mc / "mods" / ".index"], ".jar"
    )
    rp_synced, rp_skipped = sync_pw_category(
        pack_root,
        "resourcepacks",
        "client",
        prism_mc / "resourcepacks",
        [prism_mc / "resourcepacks" / ".index"],
        ".zip",
    )
    sp_synced, sp_skipped = sync_pw_category(
        pack_root,
        "shaderpacks",
        "client",
        prism_mc / "shaderpacks",
        [prism_mc / "shaderpacks", prism_mc / "shaderpacks" / ".index"],
        ".zip",
    )

    tracked_count = sync_tracked_configs(instance_root, prism_mc, pack_root)

    index_toml = pack_root / "index.toml"
    if not index_toml.is_file():
        index_toml.write_text('hash-format = "sha256"\n', encoding="utf-8", newline="\n")

    refresh = subprocess.run([str(packwiz_exe), "refresh"], cwd=pack_root)
    if refresh.returncode != 0:
        raise RuntimeError(f"packwiz refresh failed with exit code {refresh.returncode}")

    zip_path = build_import_zip(instance_root, bootstrap_jar)
    modlist_path = generate_modlist(instance_root, pack_root)

    print("\n=== Sync Complete ===")
    print(
        f"Mods: {mods_synced} synced ({mods_skipped} skipped) | "
        f"Resourcepacks: {rp_synced} ({rp_skipped} skipped) | "
        f"Shaderpacks: {sp_synced} ({sp_skipped} skipped)"
    )
    print(f"Tracked config entries synced: {tracked_count}")
    print(f"Prism import zip rebuilt: {zip_path}")
    print(f"Modlist generated: {modlist_path}")

    if args.no_git:
        return 0
    return run_git_publish(instance_root)


if __name__ == "__main__":
    sys.exit(main())
