# Barry Cooked — Pack Customizations

Master registry for **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`). Only the **74 paths** in [`tracked-configs.txt`](../tracked-configs.txt) are synced into `pack/` and tracked in Git.

---

## 1. Tracked Configs (`pack/config/`)

| Tracked Path | Purpose | Summary |
| :--- | :--- | :--- |
| `naturalist-server.toml` | Animal dedup | Disabled 20 overlapping mobs + `bird_removed = true` (kept `black_bear`, `bass`, `alligator`, etc.). |
| `amc.json` | Animal dedup, starter book & QoL | Zeroed `grizzlyBear` & `crocodile` weights (restored `tiger: 30`, `rhinoceros: 24`), trimmed critter/plains weights (`gazelle: 18`, `kangaroo: 12`, `emu: 10`, songbirds/critters `6–8`); `giveBookOnStartup = false` *(pre-loaded in starter Tome)*; `seagullStealing = false`. |
| `primal-common.toml` | Animal dedup & spawns | Disabled Primal sharks (`enableSingle/GroupSharkSpawn = false`) and lowered `crocodileNormalSpawnWeight = 10` *(from `20`)*. |
| `wildernature-common.toml` | Animal dedup | Zeroed 12 overlapping weights, disabled vanilla farm-animal removals (`remove*Animals = false`), trimmed `squirrelSpawnWeight = 6` (kept Beaver, Dog, Minisheep, Squirrel, Swift Fox, Termite). |
| `clutter/clutterbestiary_config.json` | Animal dedup | Disabled 10 overlapping spawns incl. Seahorse and trimmed `butterfly`/`stoat`/`coati` (`10`) & `kiwi` (`12`). |
| `crittersandcompanions-common.json5` | Animal dedup | Emptied `snail` spawn list (`[]`). |
| `fowlplay.json5` | Bird dedup & caps | Disabled `customChickenModel`, zeroed 5 overlaps, set `BIRDS: 14` / `AMBIENT_BIRDS: 12`, tuned Sparrow (`10`). |
| `servercore/config.yml` | TPS & mobcaps | `CREATURE: 22` (`spawn-interval: 300`), `WATER_AMBIENT: 28`, `WATER_CREATURE: 8`, `xp`/`item-merge-radius: 1.5`, `lobotomize-villagers: true`, `activation-range: true` (Create contraptions + Robo-Bees excluded). |
| `fishofthieves.json` | Aquatic balance | Debug structure overlay off; all `10` *Sea of Thieves* fish & Shoals retired via `animal_deduplication/` + `tide/tide_server.json`. |
| `moreculling.toml` | Rendering FPS | `leavesCullingMode = "DEPTH"` (depth `2`), `includeMangroveRoots = true`. |
| `modernfix-mixins.properties` | RAM & load perf | Enabled `dynamic_resources`, `deduplicate_location`, and `faster_item_rendering`. |
| `adorablehamsterpets/worldgen.toml` | Spawn polish | Reduced `spawnWeight` (`30 → 6`) and removed `minecraft:deep_dark`. |
| `adorablehamsterpets/ui.toml` | UI & starter book cleanup | Disabled announcement bell across HUD/menus/server and disabled loose `enableAutoGuidebookDelivery*` spawns *(pre-loaded in starter Tome)*. |
| `everycomp-entries.toml` | Compat cleanup | Disabled broken `candlelight`/`mcwfences`/`meadow`/`another_furniture` clutter and `stone_type.waystones`. |
| `almostunified/unification/materials.json` | Material unif. | `mod_priorities` incl. `createdeco` > `createcasing` + `ignored_tags` protecting `c:rods/wooden` and crop crates/bags (`loot_unification: true`). |
| `almostunified/unification/animal_materials.json` | Animal resource unif. | Rewrites vanilla & modded recipes using `minecraft:leather` / `minecraft:feather` to `#c:leathers` & `#c:feathers` (`loot_unification: false`, `recipe_viewer_hiding: false`), keeping Alex's Mobs specialty recipes & `kangaroo_hide_to_leather` / `leather_from_hide` ignored. |
| `create_connected-common.toml` | Copycat unif. | Disabled `[feature_categories] copycats = false` so Create: Copycats+ owns all copycats. |
| `waystones-common.toml` | Transport balance | Wild distance `40` chunks, `0.025` XP scaling, cap `30`, `0.5x` global discount, `transportPets = "ENABLED"`. |
| `sparsestructures.json5` | Worldgen pacing | `spreadFactor: 1.4`, `villages: 1.25`, `nether_complexes: 1.15`, `woodland_mansions: 1.5`, `strongholds`/`end_cities: 1.0`. |
| `aether-common.toml` | Integration & QoL | Unified Accessories menu, auto Ruined Portals enabled, Patreon popup hidden. |
| `aether-server.toml` | Health & parity | Berry Bush/Crystal Fruit parity enabled; max Life Shards capped at `5`. |
| `solcc-common.toml` | Health balance | `saturationThreshold = 2.5`, `maxBonusHearts = 6` (`21` max hearts total with Aether). |
| `lootr-common.toml` | Loot protection | `blast_resistant = true` against Creeper/TNT blasts. |
| `rsinfinitybooster-server.toml` | Progression balance | Raised `infinityCard` (`512 FE/t`) and `dimensionCard` (`2048 FE/t`). |
| `universalgrid-common.toml` | RS2 parity | Raised Universal Grid `energyCapacity` (`1000 → 3200` FE) to match RS2 Wireless Grids. |
| `create_mobile_packages-server.toml` | Logistics balance | Capped `beeMaxDistance = 256` to keep trains/hypertubes relevant. |
| `artifacts/general.toml` | Loot pacing | `artifactRarity = 1.35`, underground `campsiteCount = 24`. |
| `Veinminer/settings.json` | QoL | `mergeItemDrops: true`; update checker suppressed. |
| `eccentrictome-common.toml` | Guidebook unif. | Whitelisted 10 extra pack manuals (incl. `ftbquests:book` & `silentgear:material_book`) + Ars Nouveau addon aliases. |
| `ars_nouveau-common.toml` | Starter book & worldgen | Disabled loose login `spawnBook = false` *(pre-loaded in starter Tome)* and lowered `archwoodForest = 1` *(from `2`)*. |
| `ars_elemental-common.toml` | Worldgen pacing | Sets `extra_biomes = 0` to disable the 5 extra single-color Archwood forests (preserving `archwood_forest` + scattered Overworld Archwood trees). |
| `silentgear-common.toml` | Starter book cleanup | Disabled loose `spawn_with_material_book = false` *(pre-loaded in starter Tome; `spawn_with_starter_blueprints = true` kept)*. |
| `tide/tide_server.json` | Starter book, stacking & dedup | Disabled loose `journal.giveJournal = false` *(pre-loaded in starter Tome)*, set `items.fishItemSizes = "IN_JOURNAL"` so caught fish stack normally while still logging lengths in the Fishing Journal, and blacklisted all `10` `Fish of Thieves` fish in `autoFishDataBlacklist`. |
| `treechop-common.toml` | Tree felling | `choppingRequiresFastBreakingTool = true`; debug spam off. |
| `fallingtrees/common.json` | Tree physics | `requireTool = true`; whitelisted `silentgear:saw` and `paxel` alongside `#minecraft:axes`. |
| `particular-common.toml` | Particle dedup | Disabled 9 overlapping effects owned by Subtle Effects; tuned `cascadeSettings` (`maxIntensity = 1.1`, `foamDensity = 0.6`, `mistDensity = 0.5`) to lighten waterfall physics ticks. |
| `subtle_effects/` | Particles & sparkles | Disabled 6 water/spore overlaps + `small/largeWaterfallsEnabled = false` (owned by Particular); disabled villager snoring (`villagerSnoreChance = 0.0`, `villagerSnoreSoundVolume = 0.0`); `enableParticleCulling = false` (Sodium handles frustum culling without `fzzy_config` per-particle overhead); `[itemRarity]` set to `NOT_COMMON` (`density: 0.35`, `height: 0.6`, `speed: 0.7`); `onlyAllowInHabitatBiomes = true` (fireflies); `particleRenderDistance = 4`. |
| `entity_model_features.json` | Entity animation LOD | Sets `animationLODDistance = 12` and `retainDetailOnLowFps = false` so distant Fresh Animations models scale down cleanly under load. |
| `emi_loot_config.toml` | EMI tab cleanup | Sets `parseBlockLoot = false` to disable the noisy Block Drops tab while keeping Chest, Mob, Gameplay, and Archaeology loot tables. |
| `jei_biome/features.toml` | EMI overlap cleanup | Disables Biome Blocks/Ores/Terrain/Feature pages (`show_*_blocks = false`) so `EMI Ores` owns ore gen while keeping `show_mob_spawns = true` for mob-to-biome lookups. |
| `resourcepacks/barry_cooked_resources/` | EMI filters & audio polish | Tracked resource pack hiding `minecraft:tag_recipes/{block,item,fluid}`, `emi:grinding`, `emi:anvil_repairing`, `emi:fuel`, `emi:composting`, `ars_nouveau:apparatus_enchanting`, `emi_enchanting` Reactive entries, and `jei_biome:biome_blocks` (keeping `emi:tag` enabled), plus a quieter, shorter-range Nether portal ambient sound (`sounds.json`: `volume: 0.15`, `attenuation_distance: 5`). |
| `legendarytooltips.toml` | Tooltip fix | `render_item_model = "NONE"` (avoids blank 3D previews on Silent Gear & Accessories; keeps borders/shine). |
| `inventoryprofilesnext/integrationHints/accessories.json` | UI overlap fix | Hides IPN sort/crafting buttons on `AccessoriesExperimentalScreen`. |
| `inventoryprofilesnext/integrationHints/sophisticated.json` | UI overlap & swipe fix | Uses `"hide": true` plus off-screen offsets (`horizontalOffset: 10000, top: -10000, bottom: 10000`, since IPN `2.2.5` only checks `hide` on `PROFILE_SELECTOR`) on Sophisticated Backpacks/Storage/Mounted Storage screens so Sophisticated's native buttons stay clear while keeping bidirectional IPN Shift+click-and-drag working. |
| `xaero/lib/common.cfg` | Map tracking | `everyone_tracks_everyone = true` for global player visibility without requiring parties. |
| `geo_mod/geo_mod.json` | Emissive ore balance | Lowers `defaultEmissiveLightLevel` to `7` (preserving ore hues without shaders), disables coal ore glow across vanilla/Meadow/Deeper & Darker, and boosts gems/magic (`10–11`) and `create_new_age:thorium_ore` (`12`) for clear gold vs. thorium contrast. |
| `immersive_aircraft.json` | Aircraft fuel & safety | Sets `fuelConsumption = 1.25`, keeps crashes/weapons non-destructive, and registers Create Diesel Generators & C&A liquid fuels (`plant_oil`/`seed_oil`, `ethanol`/`bioethanol`, `biodiesel`, `diesel`, `gasoline`) in `fluidFuelList`. |
| `apotheosis/apothic_attributes.cfg` | UI overlap fix | Moves the Apothic Attributes inventory button to `top_left` (`x = 3, y = 3`) inside the player preview box so it doesn't overlap the Accessories button (`top_right`). |
| `moblassos-server.toml` | Mob Lassos balance | Sets Golden, Aqua, Hostile, and Emerald lasso hold timers to `300s` (5 min) while keeping Diamond Lasso unlimited (`-1`). |
| `streamsreflowing.properties` | River current balance | Lowers `playerPush` (`1.2 → 0.55`) and `itemDriftSpeed` (`1.5 → 0.7`) so rivers still flow while staying comfortable for wading and bridge building (`boatPush=2.0` kept). |
| `streamsreflowing-client.properties` | Particle dedup & perf | Sets `waterfallFoam=1` (Particular owns waterfall foam), `particlesOnVanillaWater=false`, `streamParticleScanRadius=64`, and `maxStreamParticlesPerTick=150`. |
| `dynamic_fps.json` | Background GPU/FPS | Sets `invisible` to `0` FPS (prevents minimized 100% GPU spike), `unfocused` to `15` FPS, `hovered` to `60` FPS, `run_garbage_collector: false`, and disables `battery_tracker` / `download_natives`. |
| `travelerstitles-neoforge-1_21.toml` | HUD layout | Raises Biome & Waystone transition `Text Y Offset` from `-33` to `-48` (cleanly above crosshair, clear of Jade). |
| `friendsandfoes.json` | Spawn balance | Lowers Mauler weights in Savanna (`32 → 8`) and Badlands (`16 → 8`) so savannas stay diverse under ServerCore caps. |
| `mowziesmobs-common.toml` | Spawn balance | Trims Foliaath (`70 → 30`) and Naga (`20 → 12`) spawn rates. |
| `meadow-common.toml` | Nether spawn balance | Lowers `warpedCowSpawnWeight` (`60 → 15`) in Warped Forests. |
| `seasonhud-client.toml` | Season HUD | Integrates under Xaero's Minimap (`enable_minimap_integration = true`, `enable_show_sub_season = true`, `enable_show_day = "SHOW_DAY"`; server `need_calendar` defaults to `false`). |
| `ftblibrary-client.snbt` | Sidebar cleanup | Trims inventory sidebar to Quests + My Team icons; hides OP/clutter buttons. |
| `ftbquests/quests/` | Questbook data | `minecraft/config/ftbquests/quests/` → `pack/config/ftbquests/quests/` (`data.snbt`, `chapter_groups.snbt`, `chapters/*.snbt`, `lang/en_us.snbt`; edited in-game via `/ftbquests editing_mode`, flexible progression, non-consuming tasks, `drop_book_on_death: false`; `2` groups / `8` chapters / `780` quests + `40` pixel-art `ChapterImage` section banners hosted in `barry_cooked_resources`: **Wildlife & Menagerie** [`3` chapters, `460` quests, `67` silent `quest_triggers:tame/*` advancements] and **Industry & Engineering** [`5` directed-progression chapters, `320` auto-tracked `item` quests + `6` Master Engineer capstones]). |
| `patchouli_books/barry_cooked_guide/` | Controls & pack guide | Custom Patchouli **Barry Cooked Field Guide** (`4` categories, `7` entries) with live `$(k:...)` keybind macros covering pack hotkeys and rules, pre-loaded in the starter Eccentric Tome. |

---

## 2. First-Launch Defaults (`pack/config/yosbr/` & JVM)

Applied once on first launch via **YOSBR** so personal player tweaks persist across updates — see [`WORLDGEN_AND_CLIENT_DEFAULTS.md`](WORLDGEN_AND_CLIENT_DEFAULTS.md) for full flag values and keybinds:
- **`options.txt`:** Locks bottom-to-top load order for all **16 resource packs + `barry_cooked_resources`**, `enableVsync:false`, `maxFps:260`, format-warning suppressions, and curated conflict-free keybinds.
- **`config/emi.css`:** Binds `view-stack-tree = "key.keyboard.t"` (`T` opens EMI Recipe Tree on hover).
- **`config/iris.properties` + `shaderpacks/ComplementaryReimagined_r5.10.zip.txt`:** Enables `ComplementaryReimagined_r5.10.zip` at a performance-tuned **`LOW` preset** (shadows `OFF`).
- **`config/DistantHorizons.toml`:** `128`-chunk LOD radius, `TWO_BLOCKS` / `LOW` quality, `SINGLE_PASS` fade, `4` threads, `enableAutoUpdater = false`.
- **`config/inventoryprofilesnext/inventoryprofiles.json`:** Disables Profiles/corner buttons/hover highlights/tool-swap alerts, hides Auto-Refill arrows, and sets slot locking to `LEFT_CONTROL`.
- **`config/jade/jade.json`:** Sets `"fluidMode": "FALLBACK"` so Jade looks through water to identify underwater blocks/mobs.
- **`config/xaero/`:** Sets player head radar icons (`"icons": 2.0`), purple World Map player arrow (`arrow_color = 4`), cave maps, and Vanilla map colors.
- **PrismLauncher JVM (`scripts/sync_from_prism.py` & `instance.cfg`):** `OverrideJavaArgs=true` (`-XX:+UseZGC -XX:+ZGenerational`), `MinMemAlloc=2048`, `MaxMemAlloc=8192` in import zip (`10240` on 32 GB local host).

---

## 3. Moonlight Global Datapacks (`pack/moonlight-global-datapacks/`, `pack_format: 48`)

| Datapack | Files | Summary | Deep Dive |
| :--- | :---: | :--- | :--- |
| **`animal_deduplication/`** | `157` | Canonical vs. Retired wildlife across 17 mods (Tide, Naturalist, Primal, Hybrid/Upgrade Aquatic, Hybrid Birds, Fish of Thieves), farm-animal boost, `#c:leathers`/`#c:feathers`/`#c:strings`, 18 drop bridges, 3 guild commissions, 22 wildlife + 3 bounty loot upgrades. | [`ANIMAL_DEDUPLICATION_REPORT.md`](ANIMAL_DEDUPLICATION_REPORT.md) |
| **`food_unification/`** | `195` | Canonical vs. Retired crops (8 pairs) & DTN culinary foods (5 dishes + 3 rice intermediates), `#c:` food/dairy/salt/seafood/meat tags, `#doggytalents:whitelist_food`, Overworld `tall_grass` seed pool, 14 block loot tables, 17 conversions + starter Koji. | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`waystones_balance/`** | `26` | Disables from-scratch crafting (`neoforge:false`) for all 10 Waystones and 15 Sharestones (Scrolls, Warp Stones, Warp Plates, and Portstones stay craftable). | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`pack_cohesion/`** | `29` | Biofuel/fermentable & Serene Seasons crop tags, 7 vanilla anti-grind loot tables, 7-book starter Eccentric Tome + Field Guide recipe, `playersSleepingPercentage 50`, `#hapi:net_catchable`, `167` hidden EMI items (`#c:hidden_from_recipe_viewers`), and `terralith:toast` fix. | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`quest_triggers/`** | `68` | Silent hidden FTB Quests advancement triggers (`67` `quest_triggers:tame/*` taming & retroactive-credit advancements for Chapter 1). | [`CUSTOMIZATIONS.md`](CUSTOMIZATIONS.md#2-keybinds-progression--visual-polish) |
| **`create_balance/`** | `22` | Disabled `createdieselgenerators:hammer` (+ 6 hammering), `wire_cutters` (+ 10 wire cutting), & `silentgear:iron_rod`, and shaped `create:{,red_}sand_paper` (`["SS", "PP"] → 2×`) collision fixes. | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_refined_storage/`** | `60` | Create 6 progression for **Refined Storage 2** (`28`), **ExtraStorage** (`1`), **RSRequestify** (`2`), **Cable Tiers** (`21`), **Refined Types** (`2` base parts), **Universal Grid** (`1`), **RSInfinityBooster** (`2` Mechanical Crafting), **Quartz Arsenal** (`1`), & **Refined Delight** (`1`): Milling, Heated Mixing, Compacting, Sequenced Assembly, Deploying, Mechanical Crafting (`controller`, `infinity_card`, `dimension_card`), `redstone_link`/`electron_tube` wireless addons, and Create-tiered Elite/Ultra/Mega Cable Tiers. | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_immersive_aircraft/`** | `30` | All `29` Create-integrated aircraft/upgrade recipes (`27` `immersive_aircraft` covering airframes, engines, gyroscopes, and weapons/utilities + `2` Mechanical Crafting recipes for `man_of_many_planes`). | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_mob_lassos/`** | `6` | `5` Create-tiered 3×3 `moblassos` crafting overrides (`golden_sheet`, `copper_sheet`, `brass_sheet` + `electron_tube`, `sturdy_sheet` + `precision_mechanism`). | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_modular_routers/`** | `7` | Gates `modularrouters` behind Create 6 Brass Age (`modular_router` & `blank_{module,upgrade}` Sequenced Assembly, `augment_core` Deploying, `redstone_link`/`electron_tube` high-tier modules). | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_compasses/`** | `3` | Gates `naturescompass` (Brass + Polished Rose Quartz) and `explorerscompass` (Mechanical Crafting + Precision Mechanism) behind Create progression. | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_sophisticated/`** | `12` | Integrates `sophisticatedstorage` (`8` recipes: `controller`, `storage_link`, `storage_{io,input,output}`, `upgrade_base`, `advanced_{pickup,magnet}_upgrade`) and `sophisticatedbackpacks` (`3` recipes: `upgrade_base`, `advanced_{pickup,magnet}_upgrade`) into Create plates, `brass_casing`, `stock_link`, `redstone_link`, `brass_funnel`, and `electron_tube`. | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_small_ships/`** | `6` | Integrates `smallships` fittings (`cotton_sails` with `create:white_sail`, `cannon`, Compacting `cannon_ball`, Sequenced Assembly `copper_plating` & `iron_scantlings`) into Create 6. | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_silent_gear/`** | `12` | Additive Create 6 Crushing Wheel (`5` ores + `2` raw ores) and Heated/Superheated Mechanical Mixer (`4` alloys) compatibility for `silentgear`. | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |
| **`create_ore_compat/`** | `10` | Additive Create 6 Crushing Wheel compatibility for `[Let's Do] Meadow`'s `9` Alpine Ores (`coal`, `copper`, `iron`, `gold`, `diamond`, `emerald`, `lapis`, `redstone`, `salt`). | [`BALANCE_AND_UNIFICATION.md`](BALANCE_AND_UNIFICATION.md) |

---

## 4. Maintenance
- **Pack Icon:** [`barry_cooked.png`](../barry_cooked.png) and `pack/icon.png`.
- **Adding a config:** Append its relative `minecraft/` path to [`tracked-configs.txt`](../tracked-configs.txt) and run [`Publish-Pack.bat`](../Publish-Pack.bat).
