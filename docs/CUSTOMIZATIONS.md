# Barry Cooked — Pack Customizations

Master registry for **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`). Only the **55 paths** in [`tracked-configs.txt`](../tracked-configs.txt) are synced into `pack/` and tracked in Git.

---

## 1. Tracked Configs (`pack/config/`)

| Tracked Path | Purpose | Summary |
| :--- | :--- | :--- |
| `naturalist-server.toml` | Animal dedup | Disabled 20 overlapping mobs + `bird_removed = true` (kept `black_bear`, `bass`, `alligator`, etc.). |
| `amc.json` | Animal dedup & starter book | Zeroed `grizzlyBear` & `crocodile` weights (restored `tiger: 30`, `rhinoceros: 24`), trimmed critter/plains weights (`gazelle: 18`, `kangaroo: 12`, `emu: 10`, songbirds/critters `6–8`); `giveBookOnStartup = false` *(pre-loaded in starter Tome)*. |
| `primal-common.toml` | Animal dedup | Disabled Primal sharks (`enableSingle/GroupSharkSpawn = false`). |
| `wildernature-common.toml` | Animal dedup | Zeroed 12 overlapping weights, disabled vanilla farm-animal removals (`remove*Animals = false`), trimmed `squirrelSpawnWeight = 6` (kept Beaver, Dog, Minisheep, Squirrel, Swift Fox, Termite). |
| `clutter/clutterbestiary_config.json` | Animal dedup | Disabled 10 overlapping spawns incl. Seahorse and trimmed `butterfly`/`stoat`/`coati` (`10`) & `kiwi` (`12`). |
| `crittersandcompanions-common.json5` | Animal dedup | Emptied `snail` spawn list (`[]`). |
| `fowlplay.json5` | Bird dedup & caps | Disabled `customChickenModel`, zeroed 5 overlaps, set `BIRDS: 14` / `AMBIENT_BIRDS: 12`, tuned Sparrow (`10`). |
| `servercore/config.yml` | TPS & mobcaps | `CREATURE: 22` (`spawn-interval: 300`), `WATER_AMBIENT: 28`, `WATER_CREATURE: 8`, `xp`/`item-merge-radius: 1.5`, `lobotomize-villagers: true`, `activation-range: true` (Create contraptions + Robo-Bees excluded). |
| `fishofthieves.json` | Aquatic balance | Debug structure overlay off; rebalanced `splashtail`/`pondie` (`10`) and `wrecker` (`20`) fish weights. |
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
| `eccentrictome-common.toml` | Guidebook unif. | Whitelisted 9 extra pack manuals (incl. `silentgear:material_book`) + Ars Nouveau addon aliases. |
| `ars_nouveau-common.toml` | Starter book cleanup | Disabled loose login `spawnBook = false` *(pre-loaded in starter Tome)*. |
| `silentgear-common.toml` | Starter book cleanup | Disabled loose `spawn_with_material_book = false` *(pre-loaded in starter Tome; `spawn_with_starter_blueprints = true` kept)*. |
| `tide/tide_server.json` | Starter book cleanup | Disabled loose `journal.giveJournal = false` *(pre-loaded in starter Tome)*. |
| `treechop-common.toml` | Tree felling | `choppingRequiresFastBreakingTool = true`; debug spam off. |
| `fallingtrees/common.json` | Tree physics | `requireTool = true`; whitelisted `silentgear:saw` and `paxel` alongside `#minecraft:axes`. |
| `particular-common.toml` | Particle dedup | Disabled 9 overlapping effects owned by Subtle Effects; tuned `cascadeSettings` (`maxIntensity = 1.1`, `foamDensity = 0.6`, `mistDensity = 0.5`) to lighten waterfall physics ticks. |
| `subtle_effects/` | Particles & sparkles | Disabled 6 water/spore overlaps + `small/largeWaterfallsEnabled = false` (owned by Particular); `enableParticleCulling = false` (Sodium handles frustum culling without `fzzy_config` per-particle overhead); `[itemRarity]` set to `NOT_COMMON` (`density: 0.35`, `height: 0.6`, `speed: 0.7`); `onlyAllowInHabitatBiomes = true` (fireflies); `particleRenderDistance = 4`. |
| `entity_model_features.json` | Entity animation LOD | Sets `animationLODDistance = 12` and `retainDetailOnLowFps = false` so distant Fresh Animations models scale down cleanly under load. |
| `emi_loot_config.toml` | EMI tab cleanup | Sets `parseBlockLoot = false` to disable the noisy Block Drops tab while keeping Chest, Mob, Gameplay, and Archaeology loot tables. |
| `jei_biome/features.toml` | EMI overlap cleanup | Disables Biome Blocks/Ores/Terrain/Feature pages (`show_*_blocks = false`) so `EMI Ores` owns ore gen while keeping `show_mob_spawns = true` for mob-to-biome lookups. |
| `resourcepacks/barry_cooked_emi_filters/` | EMI tab cleanup | Native EMI `recipe/filters` resource pack hiding `emi:tag`, `minecraft:tag_recipes/{block,item,fluid}`, `emi:grinding`, `emi:anvil_repairing`, `emi:fuel`, `emi:composting`, `ars_nouveau:apparatus_enchanting`, `emi_enchanting` Reactive entries, and `jei_biome:biome_blocks`. |
| `legendarytooltips.toml` | Tooltip fix | `render_item_model = "NONE"` (avoids blank 3D previews on Silent Gear & Accessories; keeps borders/shine). |
| `inventoryprofilesnext/integrationHints/accessories.json` | UI overlap fix | Hides IPN sort/crafting buttons on `AccessoriesExperimentalScreen`. |
| `inventoryprofilesnext/integrationHints/sophisticated.json` | UI overlap & swipe fix | Uses per-button `"hide": true` hints (instead of `"ignore": true`) on Sophisticated Backpacks/Storage/Mounted Storage screens so Sophisticated's native buttons stay clear while keeping bidirectional IPN Shift+click-and-drag working. |
| `xaero/lib/common.cfg` | Map tracking | `everyone_tracks_everyone = true` for global player visibility without requiring parties. |
| `geo_mod/geo_mod.json` | Emissive ore balance | Lowers `defaultEmissiveLightLevel` to `7` (preserving ore hues without shaders), disables coal ore glow across vanilla/Meadow/Deeper & Darker, and boosts gems/magic (`10–11`) and `create_new_age:thorium_ore` (`12`) for clear gold vs. thorium contrast. |
| `immersive_aircraft.json` | Aircraft fuel & safety | Sets `fuelConsumption = 1.25`, keeps crashes/weapons non-destructive, and registers Create Diesel Generators & C&A liquid fuels (`plant_oil`/`seed_oil`, `ethanol`/`bioethanol`, `biodiesel`, `diesel`, `gasoline`) in `fluidFuelList`. |
| `apotheosis/apothic_attributes.cfg` | UI overlap fix | Moves the Apothic Attributes inventory button to `top_left` (`x = 3, y = 3`) inside the player preview box so it doesn't overlap the Accessories button (`top_right`). |
| `moblassos-server.toml` | Mob Lassos balance | Sets Golden, Aqua, Hostile, and Emerald lasso hold timers to `300s` (5 min) while keeping Diamond Lasso unlimited (`-1`). |
| `streamsreflowing-client.properties` | Particle dedup & perf | Sets `waterfallFoam=1` (Particular owns waterfall foam), `particlesOnVanillaWater=false`, `streamParticleScanRadius=64`, and `maxStreamParticlesPerTick=150`. |
| `dynamic_fps.json` | Background GPU/FPS | Sets `invisible` to `0` FPS (prevents minimized 100% GPU spike), `unfocused` to `15` FPS, `hovered` to `60` FPS, `run_garbage_collector: false`, and disables `battery_tracker` / `download_natives`. |

---

## 2. First-Launch Defaults (`pack/config/yosbr/` & JVM)

Applied once on first launch via **YOSBR** so personal player tweaks persist across pack updates:
- **`options.txt`:** Locks bottom-to-top priority order for all **16 resource packs** plus the tracked `barry_cooked_emi_filters` folder pack at the top of the stack (Stay True + 3D Crops/Lanterns/Ladders → Create-styled RS2/Backpacks/Aircrafts → Low Fire/Shield → Mandala's Darkmode/Add-Ons/Utopia → Fresh Animations/Extensions/Player → `barry_cooked_emi_filters`), suppresses `5` format prompts, defaults `enableVsync:false` and `maxFps:260` (Unlimited), and ships curated conflict-free keybinds (`R` Combat Roll, `F7–F9` Iris Shaders, `` ` `` Veinminer, `B`/`Alt+C` Backpacks, `I` Accessories, `M/N/U/Z` Xaero Map/Waypoints, `G/H` Jetpack, `O` Stock Ticker, `P` Lantern, `K` Death History, `Alt+Q` Quiver).
- **`config/iris.properties` + `shaderpacks/ComplementaryReimagined_r5.10.zip.txt`:** Enables `ComplementaryReimagined_r5.10.zip` at a performance-tuned **`LOW` preset** (`SHADOW_QUALITY=-1` [shadows OFF], `shadowDistance=64.0`, `WATER_REFLECT_QUALITY=1`, `BLOCK_REFLECT_QUALITY=0`, `DETAIL_QUALITY=1`, `COLORED_LIGHTING=0`, `RAIN_PUDDLES=0`, `ENTITY_SHADOW=-1`, `PLAYER_SHADOW=-1`, `LIGHTSHAFT_QUALI_DEFINE=0`).
- **`config/DistantHorizons.toml`:** `lodChunkRenderDistanceRadius = 128`, `maxHorizontalResolution = "TWO_BLOCKS"`, `horizontalQuality = "LOW"`, `verticalQuality = "LOW"`, `vanillaFadeMode = "SINGLE_PASS"`, `lodBiomeBlending = 1`, `transparency = "FAKE"`, `enableCloudRendering = false`, `enableMultiLayerClouds = false`, `numberOfThreads = 4`, `threadRunTimeRatio = "0.5"`.
- **`config/inventoryprofilesnext/inventoryprofiles.json`:** Disables IPN's Equipment Profiles & bottom Profile Selector (`enable_profiles: false`, `enable_profiles_ui: false`, avoiding TrashSlot overlap), hides top-left Settings & Overlay Editor corner buttons (`enable_inventory_settings_button: false`, `enable_inventory_editor_button: false`, avoiding EMI Bookmark overlap), disables the green hovered-item highlight (`highlight_foused_items: false`, `highlight_clicking_slot: false`), disables tool/armor replacement and durability/replace notifications (`refill_before_tool_break: false`, `refill_armor: false`, visual/audio alerts off), and hides the purple Auto-Refill slot arrows (`auto_refill_enable_indicator_icons: false`, `auto_refill_enable_horbar_indicator_icons: false`) while keeping stack auto-refill active.
- **`config/jade/jade.json`:** Sets `"fluidMode": "FALLBACK"` so Jade looks through water to identify underwater blocks/mobs and only falls back to showing fluids when nothing else is targeted.
- **`config/xaero/`:** Sets player radar `"icons": 2.0` (`minimap/default_radar_categories_client.json`), World Map QoL (`display_player_as_arrow = true`, `arrow_color = 2` [cyan-blue], `legible_cave_maps = true` + `minimap_legible_cave_maps = true`, `opening_animation = false`, `unlimited_zoom_in = true`, `footsteps = false`, `minimum_zoom_for_local_waypoints = 0.25`), and performance map defaults (`block_colors = 1` / `minimap_block_colors = 1` Vanilla colors, `biome_blending = false`, `display_flowers = false`, `minimap_anti_aliasing = false`, keeping `force_fast_map_writing = false`).
- **PrismLauncher JVM (`scripts/sync_from_prism.py` & `instance.cfg`):** Sets `OverrideJavaArgs=true`, `JvmArgs=-XX:+UseZGC -XX:+ZGenerational` (Java 21 Generational ZGC), and `OverrideMemory=true` (`MinMemAlloc=2048`, `MaxMemAlloc=8192` default in import zip / `MaxMemAlloc=10240` on 32 GB local host).

---

## 3. Moonlight Global Datapacks (`pack/moonlight-global-datapacks/`, `pack_format: 48`)

1. **`animal_deduplication/` (136 files):** Enforces **Canonical** vs. **Retired** animal ownership across 17 mods — disables 17 Tide ambient spawns, 4 Naturalist bird tags, Naturalist's 3 vanilla farm-animal removals, Primal Frozen Peaks eagle, 4 Hybrid Birds overlaps (throttling 5), 39 Hybrid Aquatic modifiers (13 overlaps incl. Orca), and Upgrade Aquatic Lionfish (throttling Nautilus/Pike); adds a gentle temperate farm-animal spawn boost (`#animal_deduplication:farm_animal_boost_biomes`); repoints 3 WilderNature commissions, `bounty_huntable/{defensive,neutral}`, and `swift_fox_targets` from Retired to Canonical species; replaces Retired `wildernature:thick_leather` with `minecraft:leather` across all 3 Bounty Board loot tables + 3 Retired entity loot tables; cross-tags `#c:leathers`, `#c:feathers`, and `#c:strings` (`crittersandcompanions:silk`); disables `naturalist:leather_from_smelting_hide`, fixes `alexsmobs:kangaroo_hide_to_leather` to 1:1, and pairs with AlmostUnified (`animal_materials.json`) so vanilla & modded leather/feather recipes accept `#c:leathers`/`#c:feathers` without per-recipe overrides; adds 1:1 `leather_from_hide`, 3 fur-to-wool bridges, and `fat` + string candle crafting (18 bridges + 2 recipe overrides); and upgrades 25 wildlife + 3 bounty loot tables. See [`ANIMAL_DEDUPLICATION_REPORT.md`](ANIMAL_DEDUPLICATION_REPORT.md).
2. **`food_unification/` (163 files):** Enforces **Canonical** vs. **Retired** crop ownership across 8 overlapping crop pairs (`Silent Gear`, `Supplementaries`, `Farm & Charm`, `Farmer's Delight`, `Cultural Delights`, `Adorable Hamster Pets`, `Doggy Talents Next`) — disables Retired worldgen/loot modifiers & abandoned-field entries, overrides all 14 Retired crop/wild-plant block loot tables to drop Canonical seeds/crops/wild blocks, provides 9 1:1 Retired-to-Canonical seed/crop conversions, unpacks Retired bags to Canonical crops, and overrides 30+ hardcoded Canonical recipes via `#c:crops/*` & `#c:seeds/*` for full functional parity; cross-tags tomato, onion, cabbage/lettuce, corn, cucumber, flax, rice, sunflower seeds, banana, dough, flour, butter, cheese, milk (`farmersdelight:milk_bottle`, `meadow:wooden_milk_bucket`, `aether:skyroot_milk_bucket`), salt (`culturaldelights:salt`, `meadow:alpine_salt`, `hybrid_delights:salt` + 11 Hybrid Delights `#c:salts` recipe overrides), seafood/calamari/fish slices, Hybrid Birds eggs/poultry, and Primal/Clutter Venison; unifies `aether:skyroot_milk_bucket_cake` to `#c:eggs`; and lets `#c:crops/flax` (`silentgear:flax_fiber`) craft into `minecraft:string` and `supplementaries:flax_block` alongside `supplementaries:flax`.
3. **`waystones_balance/` (26 files):** Disables from-scratch crafting (`neoforge:false`) for all 10 Waystones and 15 Sharestones while keeping Scrolls, Warp Stones, Warp Plates, and Portstones craftable.
4. **`pack_cohesion/` (55 files):** Bridges `Create: Diesel Generators` ↔ `C&A` biofuels (`c:ethanol`, `c:biofuel`, `c:fuel`) and expands `#createdieselgenerators:fermentable` (incl. Fish of Thieves fruits); fixes Farm & Charm's `sereneseasons` path and adds seasonal crop tags for Cultural Delights, Vinery, HerbalBrews, Brewery, and Fish of Thieves; adds 7 vanilla anti-grind mob loot tables (`shulker`, `phantom`, `husk`, `wither_skeleton`, `goat`, `polar_bear`, `drowned`); grants each new player a one-time pre-loaded starter Eccentric Tome (`5` starting books); initializes `playersSleepingPercentage 50` once per world via `init_gamerules.mcfunction` (`#minecraft:load`); expands `#hapi:net_catchable` so Hybrid API's Creature Net works universally across all pack aquatic/critter/bird mods; adds `22` Create-integrated aircraft recipes (`20` `immersive_aircraft` recipes adapted from `nicky__21`'s *Create Immersive Aircrafts* datapack with `bamboo_hopper` balanced to use Hulls instead of 2 Biplanes, plus `2` matching Mechanical Crafting recipes for `man_of_many_planes`) and `5` Create-tiered Mob Lassos crafting overrides; hides 21 untextured modded-wood Small Ships items, 24 Retired duplicate crop/seed/wild items, 71 Retired animal spawn eggs, and Retired `wildernature:thick_leather` (`#c:hidden_from_recipe_viewers`, `117` total); and silences `terralith:toast`.

---

## 4. Maintenance
- **Pack Icon:** [`barry_cooked.png`](../barry_cooked.png) and `pack/icon.png`.
- **Adding a config:** Append its relative `minecraft/` path to [`tracked-configs.txt`](../tracked-configs.txt) and run [`Publish-Pack.bat`](../Publish-Pack.bat).
