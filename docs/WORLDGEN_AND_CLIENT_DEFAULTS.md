# Barry Cooked — Worldgen, Performance & Client Defaults

World generation pacing, client/YOSBR defaults, JVM flags, and visual/UI polish for **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`).

---

## 1. World Generation & Dimensions

- **Surface & Caves:** `Terralith` + `Tectonic` + `Geophilic` + `Terraphilic` + `Streams Reflowing` (`TerraBlender`), plus `YUNG's Cave Biomes` underground.
- **Terralith Toast Silenced (`pack_cohesion/`):** Overrode `data/terralith/function/toast.mcfunction` with a no-op comment to remove the first-join uninstall chat warning.
- **Seasons (`sereneseasons/`):** Overworld-only 8-day sub-seasons starting in Early Spring (`starting_sub_season = 1`, `out_of_season_crop_behavior = 0`), with cross-mod crop tags in `pack_cohesion/`.
- **Structure Spacing (`sparsestructures.json5` & `aether-common.toml`):** Global `spreadFactor = 1.4` (`idBasedSalt = true`), `villages = 1.25`, `nether_complexes = 1.15`, `woodland_mansions = 1.5`, `strongholds`/`end_cities = 1.0`. Enabled Aether Ruined Portals (`"Add Ruined Portals automatically" = true`).
- **Archwood Forest Frequency (`ars_nouveau-common.toml` & `ars_elemental-common.toml`):** Sets `archwoodForest = 1` *(default `2`)* and `extra_biomes = 0` *(disables the 5 extra single-color Archwood forests)* so Archwood forests stay rare while keeping Arcane Libraries and Overworld Archwood trees intact.

---

## 2. Client, Shader, Map & JVM Defaults

### First-Launch YOSBR Defaults (`pack/config/yosbr/`)
Applied once on first launch without overwriting personal player tweaks on later updates:
- **Shaders (`iris.properties` + `ComplementaryReimagined_r5.10.zip.txt`):** `ComplementaryReimagined_r5.10.zip` (`SRGB`, `maxShadowRenderDistance=16`) pre-set to a performance-tuned **`LOW` preset** (`SHADOW_QUALITY=-1` [shadows OFF], `shadowDistance=64.0`, `WATER_REFLECT_QUALITY=1`, `BLOCK_REFLECT_QUALITY=0`, `DETAIL_QUALITY=1`, `COLORED_LIGHTING=0`, `RAIN_PUDDLES=0`, `ENTITY_SHADOW=-1`, `PLAYER_SHADOW=-1`, `LIGHTSHAFT_QUALI_DEFINE=0`).
- **Video & Resource Packs (`options.txt`):** `enableVsync:false`, `maxFps:260` (Unlimited), bottom-to-top priority order for all **16 resource packs + `barry_cooked_resources`** (`FreshAnimations` strictly below `FA+All_Extensions` and `FA+Player`), `4` format-warning suppressions, and conflict-free keybinds (`Alt+L` Quests, `R` Combat Roll, `Alt+R`/`;` Better Combat Feint / Mine with Weapons, `F7–F9` Iris, `` ` `` Veinminer, `B`/`Alt+C`/`Alt+F` Backpacks & Tool Swapper, `Alt+B`/`Alt+V` Wireless Universal Grid, `I` Accessories, `Alt+M`/`Alt+N` Artifacts Magnet & Night Vision, `Y` + `Alt/Shift/Ctrl+Y` Cataclysm abilities, `Shift+Space`/`Alt+T` Deeper & Darker Soul Elytra Boost & Sculk Transmitter, `,`/`.` + `Alt+O` Ars Nouveau spell slots & Warp Index, `M/N/U/Z` Xaero Map/Waypoints, `G`/`Alt+G`/`H` Jetpack/Elytra/Hover, `Left Ctrl` Aircraft Boost, `O` Stock Ticker, `P` Lantern, `K` Death History, `Alt+Q` Quiver; Creative Saved Toolbars unbound).
- **EMI (`config/emi.css`):** Sets `view-stack-tree` to `T` so hovering any item in EMI opens its full Recipe Tree breakdown.
- **Distant Horizons (`DistantHorizons.toml`):** `lodChunkRenderDistanceRadius = 128`, `maxHorizontalResolution = "TWO_BLOCKS"`, `horizontalQuality = "LOW"`, `verticalQuality = "LOW"`, `vanillaFadeMode = "SINGLE_PASS"`, `lodBiomeBlending = 1`, `transparency = "FAKE"`, `enableCloudRendering = false`, `enableMultiLayerClouds = false`, `numberOfThreads = 4`, `threadRunTimeRatio = "0.5"`, `enableAutoUpdater = false`.
- **Inventory Profiles Next (`inventoryprofiles.json`):** Disables Equipment Profiles & bottom Profile Selector (`enable_profiles: false`, `enable_profiles_ui: false`), hides top-left Settings & Overlay Editor corner buttons (`enable_inventory_settings_button: false`, `enable_inventory_editor_button: false`), disables green hover/click highlights (`highlight_foused_items: false`, `highlight_clicking_slot: false`), disables tool/armor replacement & durability alerts (`refill_before_tool_break: false`, `refill_armor: false`), hides purple Auto-Refill arrows (`auto_refill_enable_indicator_icons: false`, `auto_refill_enable_horbar_indicator_icons: false`) while keeping stack auto-refill active, and binds slot locking to `Left Ctrl + Left-Click` (`LEFT_CONTROL`, avoiding Windows `Alt + Left-Click` window-drag conflicts).
- **Xaero's Maps (`xaero/lib/common.cfg` + `yosbr/config/xaero/`):** Tracked `everyone_tracks_everyone = true` enables global player tracking without requiring parties; YOSBR enables player head icons (`"icons": 2.0` on minimap radar for player heads, `display_player_as_arrow = true` + `arrow_color = 4` purple on World Map for your own position/facing arrow), World Map/Minimap QoL (`legible_cave_maps = true` / `minimap_legible_cave_maps = true`, `opening_animation = false`, `unlimited_zoom_in = true`, `footsteps = false`, `minimum_zoom_for_local_waypoints = 0.25`), and lighter map rendering (`Vanilla` block colors, `biome_blending = false`, `display_flowers = false`, `minimap_anti_aliasing = false`, `force_fast_map_writing = false`).

### PrismLauncher JVM & Memory Flags (`scripts/sync_from_prism.py` & `instance.cfg`)
- `OverrideJavaArgs=true`, `JvmArgs=-XX:+UseZGC -XX:+ZGenerational`, `OverrideMemory=true`, `MinMemAlloc=2048`, `MaxMemAlloc=8192` in the Prism import zip (`10240` on 32 GB local host) — prevents Windows swap saturation while keeping ZGC pauses sub-millisecond.

### Optimization Defaults
- **ServerCore (`servercore/config.yml`):** `xp`/`item-merge-radius: 1.5`, `lobotomize-villagers: true`, `activation-range: true` (excluding Create contraptions & Robo-Bees), and `CREATURE: 22` (`spawn-interval: 300`), `WATER_AMBIENT: 28`, `WATER_CREATURE: 8`.
- **MoreCulling (`moreculling.toml`):** `leavesCullingMode = "DEPTH"` (depth `2`), `includeMangroveRoots = true`.
- **ModernFix (`modernfix-mixins.properties`):** `mixin.perf.dynamic_resources`, `deduplicate_location`, and `faster_item_rendering` enabled.
- **Dynamic FPS (`dynamic_fps.json`):** Caps `invisible` (minimized) to `0` FPS, `unfocused` to `15` FPS, and `hovered` to `60` FPS with `run_garbage_collector: false` (ZGC-friendly) and battery native downloads/notifications off.
- **Entity Model Features (`entity_model_features.json`):** Sets `animationLODDistance = 12` and `retainDetailOnLowFps = false` so distant Fresh Animations models scale down cleanly under load.

---

## 3. Visual, Tooltip & Compat Cleanup

- **Particles (`particular-common.toml` ↔ `subtle_effects/` + `streamsreflowing-client.properties`):** Kept particle mods deduplicated — **Subtle Effects** owns fireflies, bubbles, cake crumbs, lava drips, cold breath, footstep dust, and embers (`enableParticleCulling = false` so Sodium handles culling cleanly, `small/largeWaterfallsEnabled = false`); **Particular** owns waterfalls (`cascadeSettings`: `maxIntensity = 1.1`, `foamDensity = 0.6`, `mistDensity = 0.5`), rain ripples, splashes, cave/forest spores & pollen, falling leaves, rainbows, and tumbleweeds; **Streams Reflowing** uses `waterfallFoam=1` (defers to Particular), `particlesOnVanillaWater=false`, `streamParticleScanRadius=64`, and `maxStreamParticlesPerTick=150`.
- **Rare-Only Item Sparkles (`subtle_effects/items.toml`):** `[itemRarity]` set to `NOT_COMMON` (`particleDensity = 0.35`, `particleMaxHeight = 0.6`, `particleMaxSpeed = 0.7`) so only uncommon/rare+ drops shimmer subtly.
- **Tooltips (`legendarytooltips.toml`):** `render_item_model = "NONE"` prevents blank 3D previews on Silent Gear tools and Accessories while keeping rarity borders, shine effects, and centered titles.
- **Every Compat Cleanup (`everycomp-entries.toml`):** Disabled `another_furniture` compat clutter (kept `flower_box`), broken `candlelight`/`mcwfences`/`meadow` texture blocks, and `stone_type.waystones` (`waystone = false`).
- **Quieter Nether Portals (`barry_cooked_resources/`):** Overrides `block.portal.ambient` in `sounds.json` (`replace: true`, `volume: 0.15`, `attenuation_distance: 5`) so nearby Nether portals emit a soft, short-range hum instead of droning across bases.
- **Traveler's Titles (`travelerstitles-neoforge-1_21.toml`):** Raises Biome & Waystone `Text Y Offset` from `-33` to `-48` so biome transition banners sit higher above the center crosshair while staying clear of Jade.
