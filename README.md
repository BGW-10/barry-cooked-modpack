# Barry Cooked Modpack

A curated **Minecraft 1.21.1 (NeoForge 21.1.268)** vanilla+ & adventure modpack managed directly inside **PrismLauncher** and published via Packwiz (`pack/`) so friends receive automatic updates from GitHub without storing `.jar` or `.zip` binaries in Git.

- **234 Mods** · **11 Resource Packs** · **3 Shader Packs** (`ComplementaryReimagined_r5.10.zip` default)
- **Balanced Wildlife & Recipes:** Cross-mod animal deduplication, resource pack priority defaults (YOSBR), and global datapack bridges documented in [`docs/`](docs/).

---

## For Friends / Playing (1-Time Install & Automatic Updates)

1. Download **`Barry-Cooked-Prism-Import.zip`** (from Barry or Releases).
2. Open **PrismLauncher** → **Add Instance** → **Import** → select `Barry-Cooked-Prism-Import.zip` → **OK**.
3. Open **Edit Instance → Settings → Java**, check **Memory**, and allocate **~8 GB (`8192 MB`)** RAM recommended.
4. Click **Play**.
   - **First launch:** PrismLauncher automatically downloads all mods, resource packs, shaders, configs, and datapacks, and **YOSBR** applies the pack's default resource pack order, shaders, and Distant Horizons defaults.
   - **Every future launch:** Updates mods, configs, and datapacks **in-place** before Minecraft starts while keeping your `xaero/` map data, `options.txt`, shader settings, and `saves/` intact.

### Good to Know
- **GitHub CDN cache:** Wait ~1–5 minutes after an update is pushed before launching so GitHub's `raw.githubusercontent.com` cache refreshes.
- **CurseForge prompt:** If a CurseForge mod author disables third-party downloads, PrismLauncher's pre-launch updater pops up a window with a direct click-to-download link for that file.
- **NeoForge upgrades:** If NeoForge or Minecraft itself is upgraded later, update it in **Edit Instance → Version** (or re-import the updated `Barry-Cooked-Prism-Import.zip`).

---

## For Barry (Managing & Publishing from PrismLauncher)

Everything lives in this single PrismLauncher instance folder:

1. Manage mods, resource packs, shaders, and settings directly inside **PrismLauncher's GUI**, or edit configs/datapacks inside `minecraft/`.
2. *(Only if you customize a new config file)* Add its relative path under `minecraft/` to [`tracked-configs.txt`](tracked-configs.txt).
3. Double-click **`Publish-Pack.bat`**.
   - Runs [`scripts/sync_from_prism.py`](scripts/sync_from_prism.py) (Python 3 + Packwiz), updates `pack/`, refreshes `pack/index.toml`, rebuilds `dist/Barry-Cooked-Prism-Import.zip`, and prompts to commit and push to GitHub.

---

## Rebuilding from Scratch on a New PC

- **To play:** Import `Barry-Cooked-Prism-Import.zip` in PrismLauncher and click **Play** — or create a **Minecraft 1.21.1 / NeoForge 21.1.268** instance, place `packwiz-installer-bootstrap.jar` in `minecraft/`, enable **Custom Commands**, and set the Pre-launch command to:
  ```text
  "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/BGW-10/barry-cooked-modpack/main/pack/pack.toml
  ```
- **To continue maintaining:** `git clone` this repository, place `packwiz.exe` & `packwiz-installer-bootstrap.jar` in `.tools/`, launch once (or copy `minecraft/`), and run `Publish-Pack.bat`.

---

## Repository Structure & Docs

- [`pack/`](pack/) — Packwiz pack manifest (`pack.toml`, `index.toml`), `.pw.toml` mod/resourcepack/shader manifests, tracked configs, YOSBR defaults, and global datapack.
- [`docs/CUSTOMIZATIONS.md`](docs/CUSTOMIZATIONS.md) — Consolidated overview of all tracked config tweaks, YOSBR defaults, and datapack overrides.
- [`docs/ANIMAL_DEDUPLICATION_REPORT.md`](docs/ANIMAL_DEDUPLICATION_REPORT.md) — Species-by-species animal deduplication audit and compatibility bridges.
- [`scripts/sync_from_prism.py`](scripts/sync_from_prism.py) & [`Publish-Pack.bat`](Publish-Pack.bat) — 1-click sync, packaging, and Git publish helper.
- **Local-only (gitignored):** `minecraft/`, `.tools/`, `dist/`, and `instance.cfg`.
