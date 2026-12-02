# Barry Cooked — Balance & Unification

Balance tuning and cross-mod unification rules keeping **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`) cohesive across all 286 mods.

---

## 1. Progression & QoL Balance

- **Discovery-Only Waystones (`waystones-common.toml`, `everycomp-entries.toml`, `waystones_balance/`):**
  - Disabled from-scratch crafting for all 10 Waystones, 15 Sharestones, and Every Compat modded-stone Waystones (`waystone = false`) so **Create Trains**, **Hypertubes**, **Small Ships**, **Horses**, **Gliders**, and **Jetpacks** remain central.
  - Scrolls, Warp Stones, Warp Plates, one-way Portstones, and mossy stone conversions stay craftable; `chunksBetweenWildWaystones = 40`, `0.025` distance XP scaling (`30` cap, `0.5x` global discount, `0` XP for Scrolls/Plates), and `transportPets = "ENABLED"`.
- **Max Health Cap (`solcc-common.toml` + `aether-server.toml`):**
  - **Spice of Life: Carrot Cake:** `saturationThreshold = 2.5`, `maxBonusHearts = 6` *(default `10`)*.
  - **The Aether:** `"Maximum consumable Life Shards" = 5` *(default `10`)*.
  - **Total cap:** **21 hearts** (`10` base + `6` culinary + `5` Aether), preserving boss pacing.
- **Wireless Storage & Drones (`rsinfinitybooster-server.toml`, `create_mobile_packages-server.toml`):**
  - **RSInfinityBooster:** `infinityCard.energyUsage = 512` FE/t (`50`), `dimensionCard.energyUsage = 2048` FE/t (`100`) to reward **Create: New Age** / **Diesel Generators** power grids.
  - **Mobile Packages:** `beeMaxDistance = 256` (instead of unlimited) so Robo-Bees serve local factories rather than replacing long-distance transport.
- **Loot, Tools & QoL:**
  - **Artifacts (`artifacts/general.toml`):** `artifactRarity = 1.35`, `campsiteCount = 24`.
  - **Lootr (`lootr-common.toml`):** `blast_resistant = true` protects unlooted chests from explosions.
  - **Aether (`aether-common/server.toml`):** Berry Bush & Crystal Fruit harvest parity enabled, unified Accessories menu enabled, Patreon popup hidden.
  - **Veinminer, Tree Felling & Guidebooks:** Veinminer `mergeItemDrops = true` (update nag off); `TreeChop` (`choppingRequiresFastBreakingTool = true`) + `Falling Trees` (`requireTool = true`, `silentgear:saw` + `paxel` whitelisted); **Eccentric Tome** bundles 8 extra pack manuals + Ars addon aliases.
- **Vanilla Anti-Grind Loot (`pack_cohesion/`):**
  - `shulker`: guaranteed `1–2x shulker_shell` (+ Looting) · `husk`: `1–2x sand` (+ Looting) · `wither_skeleton`: `5%` base skull chance (+ Looting) · `goat`: `1–2x mutton` (smelts on fire + Looting) · `drowned`: `25%` base copper ingot chance (+ Looting).

---

## 2. Cross-Mod Unification

- **Materials & Copycats (`almostunified/unification/materials.json`, `create_connected-common.toml`):**
  - `mod_priorities`: `["minecraft", "create", "create_new_age", "createdieselgenerators", "createaddition", "silentgear"]` with `loot_unification: true`.
  - Disabled `create_connected` copycats (`copycats = false`) so **Create: Copycats+** owns all copycats cleanly.
- **Food, Dairy & Animal Meat Tags (`food_unification/`):**
  - Additive (`replace: false`) bridges across Farmer's Delight, Cultural Delights, Create, The Aether, Hybrid Birds, Primal, Clutter: Bestiary, and `[Let's Do]` (`Farm & Charm`, `Bakery`, `Candlelight`, `Meadow`):
  - **Crops/Baking:** `tomato`, `onion`, `cabbage`, `leafy_green`, `lettuce`, `corn`, `dough`, `flour`.
  - **Dairy & Salt:** `candlelight:mozzarella` ↔ `culturaldelights:cheese_wedge` · `culturaldelights:butter` ↔ `farm_and_charm:butter` · `culturaldelights:salt` ↔ `meadow:alpine_salt` · `meadow:wooden_milk_bucket`, `farmersdelight:milk_bottle`, and `aether:skyroot_milk_bucket` (`+` unified `#c:eggs` `skyroot_milk_bucket_cake` recipe, disabling duplicate `skyroot_milk_bucket_moa_egg_cake`).
  - **Eggs & Meat:** Hybrid Birds eggs (`c:eggs`), Goose/Puffin/Turducken poultry, and Primal/Clutter Venison across `c:foods/*_meat`, `c:foods/*_chicken`, `c:foods/*_venison`, and `minecraft:meat`.
- **Biofuels & Seasons (`pack_cohesion/`):**
  - Bridges `Create: Diesel Generators` ↔ `Create Crafts & Additions` (`c:ethanol`, `c:biofuel`, `c:fuel`) and adds modded crops to `#createdieselgenerators:fermentable`.
  - Fixes `[Let's Do] Farm & Charm`'s misplaced `data/sereneseasons/block/` tag path and registers seasonal crop tags (`spring/summer/autumn/winter_crops`) for **Cultural Delights**, **Vinery**, **HerbalBrews**, and **Brewery** (`out_of_season_crop_behavior = 0`).
