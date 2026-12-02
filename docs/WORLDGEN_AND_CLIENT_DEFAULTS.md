# Barry Cooked — Worldgen, Performance & Client Defaults

This document covers world generation pacing, dimension setup, shader/video/JVM defaults, and visual particle deduplication in **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`).

---

## 1. World Generation & Dimensions

### Terrain, Caves & Climate
- **Surface Overworld:** `Terralith` + `Tectonic` + `Geophilic` + `Terraphilic` + `Streams Reflowing` (`TerraBlender` active for modded biome regions).
- **Underground:** `YUNG's Cave Biomes` (Lost Caves with sandstorms + Frosted Caves) layered alongside Terralith caves.
- **Seasons (`sereneseasons/seasons.toml` & `fertility.toml`):** Overworld-only 8-day sub-seasons starting in Early Spring (`starting_sub_season = 1`), with gentle out-of-season slow growth (`out_of_season_crop_behavior = 0`) and full cross-mod crop tags in [`pack_cohesion/`](../pack/moonlight-global-datapacks/pack_cohesion/).

### Structure Spacing (`sparsestructures.json5` & `aether-common.toml`)
With vanilla structures plus **YUNG's Better** overhauls, **CTOV**, **Towns & Towers**, **Structory (+ Towers)**, **Hopo Better Ruined Portals & Underwater Ruins**, and **Cataclysm / Mowzie's / Ars Nouveau / Aether** sites, stock spacing feels overcrowded at Distant Horizons view distances.
- **Sparse Structures (`sparsestructures.json5`):**
  - Global `spreadFactor = 1.4`, `idBasedSalt = true`
  - `minecraft:villages`: `1.25`
  - `minecraft:nether_complexes`: `1.15`
  - `minecraft:woodland_mansions`: `1.5`
  - `minecraft:strongholds` & `minecraft:end_cities`: `1.0` *(kept at vanilla spacing)*
- **The Aether (`aether-common.toml`):** Enabled `"Add Ruined Portals automatically" = true` so players naturally discover broken Aether portals while exploring the Overworld alongside vanilla Nether Ruined Portals (`HopoBetterRuinedPortals`).

---

## 2. Client, Shader & JVM Performance Defaults

### First-Launch YOSBR Defaults (`pack/config/yosbr/`)
YOSBR applies these once on a friend's first launch and never overwrites personal edits on future pack updates:

- **Shaders (`yosbr/config/iris.properties` + `yosbr/shaderpacks/ComplementaryReimagined_r5.10.zip.txt`):**
  - Default pack: `ComplementaryReimagined_r5.10.zip` (`enableShaders=true`, `colorSpace=SRGB`, `maxShadowRenderDistance=16`).
  - Default shader preset: **`LOW`** (`SHADOW_QUALITY=0`, `shadowDistance=96.0`, `WATER_REFLECT_QUALITY=2`, `BLOCK_REFLECT_QUALITY=1`, `LIGHTSHAFT_QUALI_DEFINE=0`, `SSAO_QUALI_DEFINE=2`, `FXAA_DEFINE=-1`, `DETAIL_QUALITY=2`, `CLOUD_QUALITY=2`, `ANISOTROPIC_FILTER=0`, `COLORED_LIGHTING=0`, `WORLD_SPACE_REFLECTIONS=-1`, `ENTITY_SHADOW=-1`, `RAIN_PUDDLES=0`).
  - Also copied to `minecraft/shaderpacks/ComplementaryReimagined_r5.10.zip.txt` for the local instance.
- **Video Settings (`yosbr/options.txt`):**
  - `enableVsync:false` (VSync **OFF**)
  - `maxFps:260` (Max Framerate **Unlimited**)
  - Locks exact resource pack load order (bottom-to-top) and suppresses incompatible-pack prompts for 4 packs verified safe on `1.21.1`.
- **Distant Horizons (`yosbr/config/DistantHorizons.toml`):**
  - `lodChunkRenderDistanceRadius = 160` *(default `256`)*
  - `maxHorizontalResolution = "TWO_BLOCKS"` *(default `"BLOCK"`)*
  - `horizontalQuality = "MEDIUM"`

### PrismLauncher Java 21 Generational ZGC (`instance.cfg` & `scripts/sync_from_prism.py`)
- Sets `OverrideJavaArgs=true` and `JvmArgs=-XX:+UseZGC -XX:+ZGenerational` in both the local `instance.cfg` and `dist/Barry-Cooked-Prism-Import.zip`.
- Eliminates G1GC stop-the-world micro-stutters caused by Distant Horizons LOD generation + shaders on Java 21 (and silences the Distant Horizons G1GC chat warning).

---

## 3. Particle & Model Deduplication

### Particular Reforged vs. Subtle Effects (`particular-common.toml` & `subtle_effects/`)
Both ambient particle mods were kept, with each owning its strongest effects and no duplicate spawning:
- **Owned by Subtle Effects** *(disabled in `particular-common.toml`)*: Fireflies, chest/barrel/popping bubbles, cake eating crumbs, emissive lava drips, cold breath, footstep dust, and campfire embers.
- **Owned by Particular Reforged** *(disabled/zeroed in `subtle_effects/`)*: Waterfall mist/cascades (`waterfallsEnabled = false`), rain ripples (`rainWaterRipples = false`), water splashes/droplet ripples (`splashEffects = false`, `dropLandInFluidRipples = false`), and cave/forest spore & pollen motes (`mushroomSporeDensity = 0.0`, `pollenDensity = 0.0`), plus Particular's falling leaves, rainbows, and tumbleweeds.

### Every Compat / Stone Zone Cleanup (`everycomp-entries.toml`)
- Disabled `another_furniture` compat spam except `flower_box = true`.
- Disabled broken compat blocks with missing source textures/models in mod updates: `stone_type.candlelight` (`kitchen_sink`, `stove`, `counter`), `stone_type.mcwfences` (`railing_wall`, `modern_wall`), and `wood_type.meadow` (`bench`).
- Disabled `stone_type.waystones` (`waystone = false`) to preserve discovery-only Waystone progression.
