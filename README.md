# Barry Cooked Modpack

A curated **Minecraft 1.21.1 (NeoForge 21.1.268)** vanilla+, adventure, and Create 6 modpack managed directly inside **PrismLauncher** and published via Packwiz (`pack/`) so players receive automatic updates from GitHub without storing `.jar` or `.zip` binaries in Git.

- **305 Mods** · **16 Resource Packs** (+ local pack resources) · **3 Shader Packs** (`ComplementaryReimagined_r5.10.zip` defaulting to a performance-tuned **LOW** preset with shadows `OFF`)
- **Out-of-the-Box Performance Defaults:** Generational ZGC (`-XX:+UseZGC -XX:+ZGenerational`), `2–8 GB` Prism memory allocation (`10 GB` recommended on 32 GB hosts), VSync OFF, Unlimited FPS (`260`), Distant Horizons (`128` chunks / `LOW` quality), EMF animation LODs, Xaero Vanilla map colors, and ordered resource packs applied via **YOSBR** on first launch.
- **Cohesive World & Progression:** Cross-mod animal, particle, metal, food, biofuel, and seasonal crop unification, discovery-only Waystones, a built-in **FTB Quests** quest book (bundled in the starter Eccentric Tome), and full documentation in [`docs/`](docs/README.md).

---

## 1-Time Install & Automatic Updates

1. Download **`Barry-Cooked-Prism-Import.zip`**.
2. Open **PrismLauncher** → **Add Instance** → **Import** → select `Barry-Cooked-Prism-Import.zip` → **OK**.
   - The import template pre-configures Java **Generational ZGC** (`-XX:+UseZGC -XX:+ZGenerational`) and `2–8 GB` (`2048–8192 MB`) memory allocation.
3. *(Optional on 32 GB+ PCs)* Open **Edit Instance → Settings → Java → Memory** and raise Maximum memory to **`10240 MB` (`10 GB`)** (`8192 MB` is the safe default for `16 GB` PCs running Distant Horizons + ZGC).
4. Click **Play**.
   - **First launch:** PrismLauncher automatically downloads all mods, resource packs, shaders, configs, and datapacks, and **YOSBR** applies the pack's resource pack load order, `Complementary Reimagined` (`LOW` preset), `VSync: OFF`, `Max Framerate: Unlimited`, and Distant Horizons defaults.
   - **Every future launch:** Updates mods, configs, and datapacks **in-place** before Minecraft starts while keeping your `xaero/` map data, personal `options.txt`, shader tweaks, and `saves/` intact.

### Good to Know
- **GitHub CDN cache:** Wait ~1–5 minutes after an update is pushed before launching so GitHub's `raw.githubusercontent.com` cache refreshes.
- **CurseForge prompt:** If a CurseForge mod author disables third-party downloads, PrismLauncher's pre-launch updater pops up a window with a direct click-to-download link for that file.
- **NeoForge upgrades:** If NeoForge or Minecraft itself is upgraded later, update it in **Edit Instance → Version** (or re-import the updated `Barry-Cooked-Prism-Import.zip`).

---

## Managing & Publishing from PrismLauncher

Everything lives in this single PrismLauncher instance folder:

1. Manage mods, resource packs, shaders, and settings directly inside **PrismLauncher's GUI**, or edit configs/datapacks inside `minecraft/` (FTB Quests definitions live in `minecraft/config/ftbquests/quests/`, editable in-game via `/ftbquests editing_mode` and synced automatically to `pack/config/ftbquests/quests/`).
2. *(Only if you customize a new config file)* Add its relative path under `minecraft/` to [`tracked-configs.txt`](tracked-configs.txt).
3. Double-click **`Publish-Pack.bat`**.
   - Runs [`scripts/sync_from_prism.py`](scripts/sync_from_prism.py) (Python 3 + Packwiz), updates `pack/`, refreshes `pack/index.toml`, regenerates [`docs/MODLIST.md`](docs/MODLIST.md), rebuilds `dist/Barry-Cooked-Prism-Import.zip`, and prompts to commit and push to GitHub.

---

## Rebuilding from Scratch on a New PC

- **To play:** Import `Barry-Cooked-Prism-Import.zip` in PrismLauncher and click **Play** — or create a **Minecraft 1.21.1 / NeoForge 21.1.268** instance (with `-XX:+UseZGC -XX:+ZGenerational` in Java arguments), place `packwiz-installer-bootstrap.jar` in `minecraft/`, enable **Custom Commands**, and set the Pre-launch command to:
  ```text
  "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/BGW-10/barry-cooked-modpack/main/pack/pack.toml
  ```
- **To continue maintaining:** `git clone` this repository, place `packwiz.exe` & `packwiz-installer-bootstrap.jar` in `.tools/`, launch once (or copy `minecraft/`), and run `Publish-Pack.bat`.

---

## Repository Structure & Documentation

- [`AGENTS.md`](AGENTS.md) — **Agent & Maintenance Rules** (conventions, sync workflow, starter Tome, deduplication & unification checklists).
- [`docs/README.md`](docs/README.md) — **Documentation Hub** & overview of gameplay pillars.
- [`docs/MODLIST.md`](docs/MODLIST.md) — Auto-generated full list of all mods, resource packs, shaders, global datapacks, and guidebooks.
- [`docs/CUSTOMIZATIONS.md`](docs/CUSTOMIZATIONS.md) — Complete registry of all tracked configs, YOSBR defaults, JVM args, and Moonlight global datapacks.
- [`docs/BALANCE_AND_UNIFICATION.md`](docs/BALANCE_AND_UNIFICATION.md) — Progression tuning (Waystones, health scaling, RS2, Create 6, Artifacts, tree felling) and item/fluid/crop unification.
- [`docs/WORLDGEN_AND_CLIENT_DEFAULTS.md`](docs/WORLDGEN_AND_CLIENT_DEFAULTS.md) — Worldgen/dimensions pacing, client/shader/ZGC defaults, and particle deduplication.
- [`docs/ANIMAL_DEDUPLICATION_REPORT.md`](docs/ANIMAL_DEDUPLICATION_REPORT.md) — Species-by-species wildlife deduplication matrix and compatibility bridges.
- [`docs/FUTURE_IDEAS.md`](docs/FUTURE_IDEAS.md) — Parked progression ideas, upstream fixes to watch, and fresh-world cleanups.
- [`pack/`](pack/) — Packwiz manifest (`pack.toml`, `index.toml`), `.pw.toml` manifests, tracked configs, YOSBR defaults, and global datapacks.
- [`scripts/sync_from_prism.py`](scripts/sync_from_prism.py) & [`Publish-Pack.bat`](Publish-Pack.bat) — 1-click sync, packaging, and Git publish helper.
- **Editor setup (optional):** [`.vscode/settings.json`](.vscode/settings.json) points VS Code at a local `.venv` so `uv run` script imports (Pillow) resolve — create it with `uv venv .venv` then `uv pip install --python .venv -r scripts/build_quest_banners.py`.
- **Local-only (gitignored):** `minecraft/`, `.tools/`, `.venv/`, `dist/`, and `instance.cfg`.

---

*Built with assistance from **Google Antigravity** for configuration auditing, cross-mod unification datapacks, Packwiz automation scripts, and documentation.*
