# Barry Cooked — Pack Customizations

This document summarizes everything intentionally customized on top of the stock mods, resource packs, and shaders in **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`).

Only the files listed in [`tracked-configs.txt`](../tracked-configs.txt) are synced into `pack/` and tracked by Git; all other mod configs generate defaults automatically on launch.

---

## 1. Tracked Gameplay Configs (7 files in `pack/config/`)

| File | Purpose | Summary of Changes |
| :--- | :--- | :--- |
| `naturalist-server.toml` | Animal deduplication | Disabled 12 overlapping entities (`bear`, `blobfish`, `butterfly`, `catfish`, `crab`, `deer`, `dragonfly`, `elephant`, `great_white_shark`, `komodo_dragon`, `lion`, `snake`; kept `black_bear`). |
| `amc.json` | Animal deduplication | Set Alex's Mobs `grizzlyBearSpawnWeight`, `crocodileSpawnWeight`, `rhinocerosSpawnWeight`, and `tigerSpawnWeight` to `0`. |
| `primal-common.toml` | Animal deduplication | Disabled shark spawning (`enableSingleSharkSpawn = false`, `enableSharkGroupSpawn = false`) in favor of Ben's Sharks. |
| `wildernature-common.toml` | Animal deduplication | Zeroed 12 overlapping animal spawn weights (kept Beaver, Dog, Minisheep, Squirrel, Swift Fox, Termite). |
| `clutter/clutterbestiary_config.json` | Animal deduplication | Set 9 overlapping `*_spawn_enabled` flags to `false` (kept Butterfly for Butterfly Elytras and Kiwi Bird). |
| `crittersandcompanions-common.json5` | Animal deduplication | Emptied `snail` biome spawn list (`snail: []`) in favor of Naturalist Snail. |
| `everycomp-entries.toml` | Furniture clutter cleanup | Disabled `another_furniture` `bench`, `shutter`, `drawer`, `shelf`, `table`, and `chair` wood variants while keeping `flower_box = true`. |

For the full species-by-species rationale, see [`ANIMAL_DEDUPLICATION_REPORT.md`](ANIMAL_DEDUPLICATION_REPORT.md).

---

## 2. YOSBR First-Launch Client Defaults (`pack/config/yosbr/`)

Applied once on first launch via **YOSBR** so personal player edits (keybinds, graphics tweaks, resource pack toggles) are never overwritten when future updates install:

- **`options.txt`:**
  - Sets the exact bottom-to-top resource pack priority order (built-in `vanilla` / mod packs → `Stay True 1.21.5.zip` → `GEO - ST - v1.4.0.zip` → `Stay True x §7Better§bOres§93D§0.zip` → `crops-3d(2).zip` → `Low Fire.zip` → `Low Shield.zip` → `MandalasGUI+Dakmode_1.21.6_v2.1.zip` → `mandala_utopia_1.21-1.21.1-0.12.zip` → `FreshAnimations_v1.11.2_1.20+.zip` → `FA+All_Extensions-v1.10.1.zip` → `FA+Player-v1.1.zip`).
  - Suppresses false format-version prompts via `incompatibleResourcePacks` for `Stay True 1.21.5.zip`, `crops-3d(2).zip`, `Low Shield.zip`, and `MandalasGUI+Dakmode_1.21.6_v2.1.zip`.
- **`config/iris.properties`:** Enables shaders by default (`enableShaders=true`, `shaderPack=ComplementaryReimagined_r5.10.zip`, `colorSpace=SRGB`, `maxShadowRenderDistance=32`).
- **`config/DistantHorizons.toml`:** Ships default Distant Horizons client settings.

---

## 3. Moonlight Global Datapack (`pack/moonlight-global-datapacks/animal_deduplication/`)

A 22-file global datapack (`pack_format: 48`) loaded across all worlds without modifying mod `.jar` files:

- **8 Tide Biome Modifiers (`neoforge:none`):** Disables ambient world spawns for Anglerfish, Bull Shark, Catfish, Great White Shark, Largemouth Bass, Luminescent Jellyfish, Manta Ray, and Smallmouth Bass (all remain catchable with Tide fishing rods).
- **2 Biome Tag Overrides:** Disables Naturalist's Bluejay variant (`data/naturalist/tags/worldgen/biome/has_bluejay.json`) and Primal's Bald Eagle variant (`data/primal/tags/worldgen/biome/has_mob/eagle.json`).
- **3 WilderNature Guild Commissions:** Repoints `big_game_hunter.json`, `boar_beneath_the_oaks.json`, and `horn_of_the_plains.json` to surviving entities.
- **8 Recipe Bridges:** Connects crafting/cutting drops between overlapping mods (`alexsmobs_bear_fur_from_naturalist`, `alexsmobs_crocodile_scute_from_primal`, `primal_shark_tooth_from_benssharks`, `primal_shark_tooth_from_alexsmobs`, 3 Naturalist Froglass bridges, and `primal_venison_to_strips`).

---

## 4. Launcher Icon & Adding New Tracked Configs

- **Pack Icon:** [`barry_cooked.png`](../barry_cooked.png) (launcher icon) and `pack/icon.png` (in-game icon).
- **Tracking another config:** Add its path relative to `minecraft/` on a new line in [`tracked-configs.txt`](../tracked-configs.txt), then run [`Publish-Pack.bat`](../Publish-Pack.bat).
