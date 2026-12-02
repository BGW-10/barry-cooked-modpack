# Barry Cooked — Pack Customizations

This document is the master registry of everything customized on top of the stock mods, resource packs, and shaders in **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`).

Only the **31 paths** listed in [`tracked-configs.txt`](../tracked-configs.txt) are synced into `pack/` and tracked by Git; all other mod configs generate defaults automatically on launch. For deeper rationale, see [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md), [`WORLDGEN_AND_CLIENT_DEFAULTS.md`](WORLDGEN_AND_CLIENT_DEFAULTS.md), and [`ANIMAL_DEDUPLICATION_REPORT.md`](ANIMAL_DEDUPLICATION_REPORT.md).

---

## 1. Tracked Gameplay Configs (`pack/config/`)

| Tracked Path | Category | Summary of Changes |
| :--- | :--- | :--- |
| `naturalist-server.toml` | Animal deduplication | Disabled 12 overlapping entities (`bear`, `blobfish`, `butterfly`, `catfish`, `crab`, `deer`, `dragonfly`, `elephant`, `great_white_shark`, `komodo_dragon`, `lion`, `snake`; kept `black_bear`). |
| `amc.json` | Animal deduplication | Zeroed Alex's Mobs `grizzlyBearSpawnWeight`, `crocodileSpawnWeight`, `rhinocerosSpawnWeight`, and `tigerSpawnWeight`. |
| `primal-common.toml` | Animal deduplication | Disabled Primal shark spawning (`enableSingleSharkSpawn = false`, `enableSharkGroupSpawn = false`) in favor of Ben's Sharks. |
| `wildernature-common.toml` | Animal deduplication | Zeroed 12 overlapping animal spawn weights (kept Beaver, Dog, Minisheep, Squirrel, Swift Fox, Termite). |
| `clutter/clutterbestiary_config.json` | Animal deduplication | Disabled 9 overlapping `*_spawn_enabled` flags (kept Butterfly for Butterfly Elytras and Kiwi Bird). |
| `crittersandcompanions-common.json5` | Animal deduplication | Emptied `snail` biome spawn list (`snail: []`) in favor of Naturalist Snail. |
| `fowlplay.json5` | Bird deduplication & caps | Disabled `customChickenModel` (keeps Fresh Animations), zeroed 5 overlapping birds (`blueJay`, `crow`, `duck`, `gull`, `penguin`), tuned caps (`ambientBirdsSpawnCap: 12`, `birdsSpawnCap: 14`), and reduced Sparrow weight (`20 → 10`). |
| `servercore/config.yml` | Wildlife respawn mobcap | Bumped `CREATURE` category `mobcap` from `10` to `15` and lowered `spawn-interval` from `400` to `300` so farm animals and Respawning Animals have headroom alongside modded wildlife. |
| `adorablehamsterpets/worldgen.toml` | Spawn polish | Reduced wild hamster `spawnWeight` from `30` to `10` and removed `"minecraft:deep_dark"` from `includeBiomes`. |
| `everycomp-entries.toml` | Cleanup & Waystones loophole fix | Disabled `another_furniture` wood variants except `flower_box`, disabled broken `stone_type.candlelight`, `stone_type.mcwfences` (`railing_wall`, `modern_wall`), and `wood_type.meadow` (`bench`), and disabled `stone_type.waystones` (`waystone = false`). |
| `almostunified/unification/materials.json` | Material & loot unification | Set `mod_priorities` to `["minecraft", "create", "create_new_age", "createdieselgenerators", "createaddition", "silentgear"]` and enabled `"loot_unification": true`. |
| `waystones-common.toml` | Transport balance | Increased `chunksBetweenWildWaystones` to `40`, tuned `warpRequirements` (`0.025` distance scaling, `30` max/interdimensional XP cost, `0.5x` global multiplier), and enabled `transportPets = "ENABLED"`. |
| `sparsestructures.json5` | Worldgen pacing | Set global `spreadFactor = 1.4` (`idBasedSalt = true`) with custom factors for `villages` (`1.25`), `nether_complexes` (`1.15`), `woodland_mansions` (`1.5`), and `strongholds` / `end_cities` (`1.0`). |
| `aether-common.toml` | Integration & QoL | Unified Aether into the global Accessories menu (`"Use default Accessories' menu" = true`), enabled Aether Ruined Portals (`"Add Ruined Portals automatically" = true`), and hid the Patreon popup (`"Show Patreon message" = false`). |
| `aether-server.toml` | Health & consistency | Enabled `"Berry Bush consistency"` and `"Crystal Fruit Leaves consistency"`, and capped `"Maximum consumable Life Shards"` at `5` (`10` default). |
| `solcc-common.toml` | Health scaling balance | Raised `saturationThreshold` to `2.5` (from `2.0`) and tuned `maxBonusHearts` to `6` (from `10`), yielding up to `+11` total bonus hearts alongside Aether's `5` Life Shards. |
| `lootr-common.toml` | Loot protection | Enabled `blast_resistant = true` so creeper/TNT blasts don't destroy unlooted Lootr chests for other players. |
| `rsinfinitybooster-server.toml` | Progression balance | Raised `infinityCard.energyUsage` (`50 → 512` FE/t) and `dimensionCard.energyUsage` (`100 → 2048` FE/t) so cross-dimensional wireless storage justifies late-game power generation. |
| `create_mobile_packages-server.toml` | Logistics balance | Set `beeMaxDistance = 256` (from `-1` unlimited) so Robo-Bee delivery drones complement rather than replace trains/hypertubes. |
| `artifacts/general.toml` | Loot pacing | Adjusted `artifactRarity` to `1.35` (from `1.0`) and underground `campsiteCount` to `24` (from `40`). |
| `Veinminer/settings.json` | QoL | Enabled `"mergeItemDrops": true` and suppressed the update-checker nag (`"dontDisplayUpdatesAndIWillNotAskForSupportBeforeUpdatingISwear": true`). |
| `eccentrictome-common.toml` | Guidebook unification | Whitelisted 8 additional pack manuals (`adorablehamsterpets`, `aether`, `create_enchantment_industry`, `modularrouters`, `refineddelight`, `silentgear`, `tide`, `wildernature`) and mapped Ars Nouveau addon aliases. |
| `treechop-common.toml` | Tree felling balance | Disabled `printDebugInfo` spam and enabled `choppingRequiresFastBreakingTool = true` so bare hands don't chop whole trees (axes & Silent Gear Saw chop normally). |
| `fallingtrees/common.json` | Tree physics compatibility | Enabled `requireTool = true` on `genericTree` and whitelisted `silentgear:saw` + `silentgear:paxel` alongside `#minecraft:axes` so Silent Gear saws trigger Falling Trees topple physics. |
| `particular-common.toml` | Particle deduplication | Disabled 9 overlapping effects (`fireflies`, `chestBubbles`, `barrelBubbles`, `poppingBubbles`, `cakeEatingParticles`, `emissiveLavaDrips`, `coldBreath`, `footstepDust`, `embers`) in favor of Subtle Effects. |
| `subtle_effects/` | Particle deduplication | Disabled overlapping `waterfallsEnabled`, `rainWaterRipples`, `splashEffects`, `dropLandInFluidRipples`, and zeroed `mushroomSporeDensity` / `pollenDensity` in favor of Particular. |

---

## 2. First-Launch Client & Launcher Defaults

### YOSBR (`pack/config/yosbr/`)
Applied once on first launch via **YOSBR** so personal player edits are never overwritten on updates:

- **`options.txt`:**
  - Locks the bottom-to-top resource pack priority order (`vanilla`, mod packs → `Stay True 1.21.5.zip` → `GEO - ST - v1.4.0.zip` → `Stay True x §7Better§bOres§93D§0.zip` → `crops-3d(2).zip` → `Better+Lanterns+v1.2(mc-1.21).zip` → `§l3D§f+Ladders+v1.2(mc-1.21).zip` → `Refined Storage - ReCreated v0.7.zip` → `RS Addons - ReCreated Style 1.21.1 v1.0.zip` → `CreateSophBackpacks.zip` → `Low Fire.zip` → `Low Shield.zip` → `MandalasGUI+Dakmode_1.21.6_v2.1.zip` → `MandalasGUI_AddOn+DarkModded_V5.0.zip` → `mandala_utopia_1.21-1.21.1-0.12.zip` → `FreshAnimations_v1.11.2_1.20+.zip` → `FA+All_Extensions-v1.10.1.zip` → `FA+Player-v1.1.zip`) and `incompatibleResourcePacks` suppressions (`5` packs).
  - Defaults **`enableVsync:false`** and **`maxFps:260`** *(Minecraft's Unlimited FPS value in `options.txt`)*.
- **`config/iris.properties`:** Enables shaders by default (`enableShaders=true`, `shaderPack=ComplementaryReimagined_r5.10.zip`, `colorSpace=SRGB`, `maxShadowRenderDistance=16`).
- **`shaderpacks/ComplementaryReimagined_r5.10.zip.txt`:** Pre-applies Complementary Reimagined's **`LOW` preset** (`SHADOW_QUALITY=0`, `shadowDistance=96.0`, `COLORED_LIGHTING=0`, `RAIN_PUDDLES=0`, `ENTITY_SHADOW=-1`, `LIGHTSHAFT_QUALI_DEFINE=0`) on first launch. *(Also written locally to `minecraft/shaderpacks/ComplementaryReimagined_r5.10.zip.txt`.)*
- **`config/DistantHorizons.toml`:** Ships friend-friendly Distant Horizons defaults (`lodChunkRenderDistanceRadius = 160`, `maxHorizontalResolution = "TWO_BLOCKS"`, `horizontalQuality = "MEDIUM"`).

### PrismLauncher Import JVM Flags (`scripts/sync_from_prism.py` & `instance.cfg`)
- `OverrideJavaArgs=true`
- `JvmArgs=-XX:+UseZGC -XX:+ZGenerational`
- Uses **Generational ZGC** (requires Java 21, configured in Prism) to eliminate Distant Horizons + shader GC stutter spikes.

---

## 3. Moonlight Global Datapacks (`pack/moonlight-global-datapacks/`)

All 4 datapacks use `pack_format: 48` and load automatically in every world without altering mod `.jar` files:

1. **`animal_deduplication/` (47 files):** Disables 8 Tide ambient world spawns (while keeping rod catches intact), removes 4 duplicate Naturalist bird tags (`has_bluejay`, `has_cardinal`, `has_robin`, `has_sparrow`) & Primal Bald Eagle `frozen_peaks` spawns, disables 4 overlapping Hybrid Birds + lowers weights/group sizes on 5 surviving Hybrid Birds to protect the `CREATURE` cap, repoints 3 WilderNature Guild Commissions, adds 9 crafting/cutting drop bridges (including Hybrid Birds Turducken), and upgrades 12 wildlife loot tables (`fowlplay:goose`, Hybrid Birds `swan`/`peacock`/`puffin`/`guinea_fowl`, Clutter Bestiary `coati`/`stoat`/`river_turtle`/`seahorse`, WilderNature `beaver`/`swift_fox`, Naturalist `hippo`).
2. **`food_unification/` (31 files):** Cross-tags tomato, onion, cabbage/lettuce, corn, dough, flour, cheese/mozzarella/cheese wedges, milk, salt (`culturaldelights:salt` / `meadow:alpine_salt`), and Hybrid Birds eggs + poultry meats (`c:eggs`, `c:foods/{raw,cooked}_meat`, `c:foods/{raw,cooked}_chicken`, `minecraft:meat`) across Farmer's Delight, Cultural Delights, Create, Hybrid Birds, and `[Let's Do]` Farm & Charm / Bakery / Candlelight / Meadow.
3. **`waystones_balance/` (26 files):** Disables from-scratch crafting (`neoforge:false`) for all 10 Waystone variants and all 15 Sharestones while keeping Scrolls, Warp Stones, Warp Plates, Portstones, and cosmetic mossy conversions craftable.
4. **`pack_cohesion/` (14 files):**
   - Bridges **`Create: Diesel Generators`** ↔ **`Create Crafts & Additions`** fluid tags (`c:ethanol`, `c:biofuel`, `c:fuel`) and expands `#createdieselgenerators:fermentable` with tagged modded crops.
   - Fixes `[Let's Do] Farm & Charm`'s misplaced `data/sereneseasons/block/` folder path and registers seasonal fertility tags (`spring_crops`, `summer_crops`, `autumn_crops`, `winter_crops`) across **Farm & Charm**, **Cultural Delights**, **Vinery**, **HerbalBrews**, and **Brewery**.

---

## 4. Launcher Icon & Maintenance

- **Pack Icon:** [`barry_cooked.png`](../barry_cooked.png) (launcher) and `pack/icon.png` (in-game).
- **Orphan Config Cleanup:** Removed 14 stale config/backup files left over from removed mods (`MouseTweaks.cfg`, `beachparty-common.toml`, `camping-common.toml`, `immersiveengineering-*.toml`, `immersivepetroleum-*.toml`, `silentgems-common.toml`, `uwrad.properties`, `everycomp-entries-*.toml.bak`).
- **Tracking another config:** Add its path relative to `minecraft/` on a new line in [`tracked-configs.txt`](../tracked-configs.txt), then run [`Publish-Pack.bat`](../Publish-Pack.bat).
