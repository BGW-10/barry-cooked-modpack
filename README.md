# Barry Cooked Modpack

A curated **Minecraft 1.21.1 (NeoForge 21.1.268)** vanilla+ & adventure modpack managed directly inside **PrismLauncher** and synced via [`pack/`](pack/) so clients auto-update from GitHub without committing `.jar` or `.zip` binaries.

- **Mods:** 234 (Modrinth + CurseForge manifests)
- **Resource Packs:** 11 (ordered & configured via YOSBR defaults)
- **Shader Packs:** 3 (`ComplementaryReimagined_r5.10.zip` enabled by default)
- **Animal Deduplication:** Balanced spawn & recipe/bounty bridges documented in [`ANIMAL_DEDUPLICATION_REPORT.md`](ANIMAL_DEDUPLICATION_REPORT.md)

---

## For Friends / Playing (1-Time Install & Automatic Updates)

1. Download **`Barry-Cooked-Prism-Import.zip`**.
2. Open **PrismLauncher** → **Add Instance** → **Import** → select `Barry-Cooked-Prism-Import.zip` → **OK**.
3. Open **Edit Instance → Settings → Java**, check **Memory**, and allocate **~8 GB (`8192 MB`)** RAM recommended.
4. Click **Play**.
   - On first launch, PrismLauncher automatically downloads all mods, resource packs, shaders, configs, and datapacks.
   - **YOSBR** applies the pack's default resource pack priority order, shader selection (`ComplementaryReimagined_r5.10.zip`), and Distant Horizons defaults on first boot without overwriting your future personal keybinds or graphics tweaks.
   - Every future **Play** automatically updates mods/configs/datapacks **in-place** while preserving your `xaero/` map data, `options.txt`, shader settings, and `saves/`.

### Good to Know
- **GitHub CDN cache:** Wait ~1–5 minutes after an update is pushed before launching so GitHub's `raw.githubusercontent.com` cache refreshes.
- **CurseForge prompt:** If a CurseForge mod author disables third-party downloads, PrismLauncher's pre-launch updater will pop up a small window with a direct link to click-download just that file into the right folder.
- **NeoForge updates:** If NeoForge or the Minecraft version itself is ever upgraded, update it in **Edit Instance → Version** (or re-import the updated `Barry-Cooked-Prism-Import.zip`).

---

## For Barry (Managing the Pack in PrismLauncher)

Everything lives in this single Prism instance folder—manage mods, resource packs, shaders, and configs directly inside PrismLauncher's GUI:

1. Add, remove, disable, or update mods, resource packs, or shaders in PrismLauncher's GUI, or edit configs/datapacks in `minecraft/`.
2. *(Only if you customized a brand-new config file)* Add its relative path under `minecraft/` to [`tracked-configs.txt`](tracked-configs.txt).
3. Double-click **`Publish-Pack.bat`** in this folder.
   - Syncs `.pw.toml` manifests, tracked configs, and datapacks from `minecraft/` into `pack/` (normalizing `side` and preserving UTF-8), updates `pack/pack.toml` versions, refreshes `pack/index.toml`, rebuilds `dist/Barry-Cooked-Prism-Import.zip`, commits, and pushes to GitHub.

---

## Rebuilding from Scratch on a New PC

- **To play:** Import `Barry-Cooked-Prism-Import.zip` into PrismLauncher and click **Play**.
- **Or manually in PrismLauncher:** Create a **Minecraft 1.21.1 / NeoForge 21.1.268** instance, place `packwiz-installer-bootstrap.jar` in `minecraft/`, enable **Custom Commands** in **Settings**, and set the Pre-launch command to:
  ```text
  "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/BGW-10/barry-cooked-modpack/main/pack/pack.toml
  ```
- **To continue maintaining the pack:** `git clone` this repository, grab `packwiz.exe` & `packwiz-installer-bootstrap.jar` into `.tools/`, import/launch once or copy `minecraft/`, and run `Publish-Pack.bat`.

---

## What's Customized

- **7 Tracked Gameplay Configs:** `naturalist-server.toml`, `amc.json`, `primal-common.toml`, `wildernature-common.toml`, `everycomp-entries.toml` (trimmed `another_furniture` wood variants), `crittersandcompanions-common.json5`, and `clutter/clutterbestiary_config.json`.
- **YOSBR Client Overlay (`pack/config/yosbr/`):** Default resource pack order & `incompatibleResourcePacks` in `options.txt`, `config/iris.properties`, and `config/DistantHorizons.toml`.
- **Moonlight Global Datapack (`pack/moonlight-global-datapacks/animal_deduplication/`):** 22-file datapack handling biome spawns, Tide ambient modifiers, WilderNature guild commissions, and cross-mod crafting/cutting recipes.
