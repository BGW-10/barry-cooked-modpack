# Barry Cooked — Balance & Unification Report

This report details every balance tweak and cross-mod unification rule tuned to make **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`) feel like one cohesive modpack rather than 280 unrelated mods.

---

## 1. Exploration & Progression Balance

### Discovery-Only Waystones + Pet Teleportation (`waystones-common.toml`, `everycomp-entries.toml`, `waystones_balance/`)
To keep **Create Trains (`Steam 'n' Rails`)**, **Create Hypertubes**, **Small Ships**, **Horseman** horses, **Ornithopter Gliders**, and **Create Jetpacks** rewarding:
- **No Waystone/Sharestone crafting:** All 10 Waystone and 15 Sharestone from-scratch crafting recipes are disabled in `moonlight-global-datapacks/waystones_balance/`, and `stone_type.waystones` (`waystone = false`) is disabled in `everycomp-entries.toml` to prevent Stone Zone / Every Compat modded-stone craftable loopholes.
- **Craftable travel tools retained:** Warp Scrolls, Return Scrolls, Bound Scrolls, Warp Stones, Warp Plates, and one-way Portstones remain craftable, plus cosmetic mossy stone conversions.
- **Wild generation & XP cost:** `chunksBetweenWildWaystones = 40` (up from `25`), distance XP scaling `0.025`, cap `30` levels (`30` interdimensional), `0.5x` discount on global Waystones, and `0` XP for Scrolls, Warp Plates, and Fleeting Memorials.
- **Pet support:** `transportPets = "ENABLED"` lets your tamed Doggy Talents dogs, Hamsters, and other pets teleport cleanly alongside you.

### Combined Max-Health Scaling (`solcc-common.toml` + `aether-server.toml`)
With both **Spice of Life: Carrot Cake** and **The Aether** installed, uncapped defaults (`+10` SoL hearts + `10` Aether Life Shards) would inflate players to 30+ hearts and trivialize Cataclysm/Mowzie's/Aether combat.
- **Spice of Life: Carrot Cake (`solcc-common.toml`):** `saturationThreshold = 2.5` (filters out bare snacks/fruits so varied cooked meals matter) and `maxBonusHearts = 6` *(default `10`)*.
- **The Aether (`aether-server.toml`):** `"Maximum consumable Life Shards" = 5` *(default `10`)*.
- **Result:** Players can reach up to **21 total hearts** (`10` vanilla + `6` culinary variety + `5` Aether dungeon progression), preserving value in both systems without breaking boss balance.

### Wireless Storage & Drone Logistics (`rsinfinitybooster-server.toml`, `create_mobile_packages-server.toml`)
- **Refined Storage Infinity Booster:** Increased `infinityCard.energyUsage` (`50 → 512` FE/t) and `dimensionCard.energyUsage` (`100 → 2048` FE/t). Late-game wireless storage across the base or across dimensions now meaningfully rewards building **Create: New Age** generators/reactors or **Create: Diesel Generators** alternators.
- **Create: Mobile Packages:** Set `beeMaxDistance = 256` (instead of `-1` unlimited) so Robo-Bee drones excel around your base & factory district while trains, hypertubes, and ships handle inter-region logistics.

### Loot Pacing & Quality of Life (`artifacts/general.toml`, `lootr-common.toml`, `Veinminer/settings.json`, `aether-server.toml`)
- **Artifacts:** Adjusted `artifactRarity = 1.35` (slightly rarer, default `1.0`) and underground `campsiteCount = 24` (default `40`) so finding an Artifact feels special in dungeons and doesn't spam every short cave trip.
- **Lootr (`lootr-common.toml`):** Enabled `blast_resistant = true` so accidental Creeper or TNT explosions don't destroy unlooted Lootr chests in multiplayer.
- **Aether (`aether-server.toml` & `aether-common.toml`):** Enabled `"Berry Bush consistency"` and `"Crystal Fruit Leaves consistency"` (right-click harvest / sweet-berry parity), enabled `"Use default Accessories' menu"` so players use one unified Accessories button across all mods, and disabled the Patreon popup.
- **Mining, Guidebooks & Tree Felling Synergy (`Veinminer/settings.json`, `treechop-common.toml`, `fallingtrees/common.json`, `eccentrictome-common.toml`):**
  - Enabled `"mergeItemDrops": true` in Veinminer so veinmined ores drop cleanly in one stack, and silenced the update nag.
  - Enabled `choppingRequiresFastBreakingTool = true` in `HT's TreeChop` and `requireTool = true` (with `silentgear:saw` + `silentgear:paxel` whitelisted alongside `#minecraft:axes`) in `Panda's Falling Trees` so bare hands cannot timber trees while axes and Silent Gear's Saw (`sawChops = 5`) cleanly carve and topple them.
  - Extended `Eccentric Tome`'s `items` whitelist with 8 pack-specific manuals (`adorablehamsterpets:hamster_guide_book`, `aether:book_of_lore`, `create_enchantment_industry:blazes_enchanting_handbook`, `modularrouters:manual`, `refineddelight:guidebook`, `silentgear:guide_book`, `tide:fishing_journal`, `wildernature:field_guide`) plus Ars Nouveau addon aliases.

---

## 2. Cross-Mod Unification

### Material & Loot Unification (`almostunified/unification/materials.json`)
- Updated `mod_priorities` for the current mod set (after replacing Immersive Engineering/Petroleum with Create New Age & Diesel Generators):
  `["minecraft", "create", "create_new_age", "createdieselgenerators", "createaddition", "silentgear"]`
- `"loot_unification": true` ensures chests and recipes prefer vanilla/Create ingots, plates, nuggets, rods, and wires where overlapping tags exist.

### Food & Dairy Tag Bridges (`moonlight-global-datapacks/food_unification/`)
Uses `"replace": false` additive item tags so Farmer's Delight, Cultural Delights, Create, and `[Let's Do]` (**Farm & Charm**, **Bakery**, **Candlelight**, **Meadow**) share common ingredients seamlessly:
- **Crops:** `c:foods/tomato`, `c:foods/onion`, `c:foods/cabbage`, `c:foods/leafy_green`, `c:crops/lettuce`, `c:vegetables/corn`, `c:grains/corn`, `c:seeds/corn`.
- **Dough & Flour:** `c:foods/dough`, `c:foods/dough/wheat`, `c:dough`, `c:doughs`, `c:flour`, `c:flours/wheat`, `bakery:flour`.
- **Dairy, Salt, Eggs & Poultry:** Cross-tags `candlelight:mozzarella` and `culturaldelights:cheese_wedge` under `c:cheese`, `c:cheeses`, and `culturaldelights:cheese_wedges`; bridges `meadow:wooden_milk_bucket` (`c:drinks/milk`) and `farmersdelight:milk_bottle` (`c:milk`, `c:milks`); unifies `culturaldelights:salt` + `meadow:alpine_salt` across `c:salt`, `c:salts`, and `c:dusts/salt`; and registers **Hybrid Birds** eggs (`c:eggs`) plus Goose, Puffin, and Turducken meats across `c:foods/raw_meat`, `c:foods/cooked_meat`, `c:foods/raw_chicken`, `c:foods/cooked_chicken`, and `minecraft:meat`.

### Biofuel & Fermentable Bridges (`moonlight-global-datapacks/pack_cohesion/`)
- Bridges **`Create: Diesel Generators`** and **`Create Crafts & Additions`** fluids (`c:ethanol`, `c:biofuel`, `c:fuel`) so Bioethanol and Ethanol/Biodiesel work interchangeably across compatible machines.
- Expands `#createdieselgenerators:fermentable` with `#c:vegetables/corn`, `#c:grains/corn`, `#c:crops/barley`, `#c:crops/oat`, `#c:crops/rice`, `#c:foods/tomato`, `#c:foods/onion`, and `#c:foods/cabbage` so `[Let's Do]` and Cultural/Farmer's Delight surpluses can fuel Diesel Generators.

### Serene Seasons Cross-Mod Crop Compatibility (`moonlight-global-datapacks/pack_cohesion/`)
- Fixed `[Let's Do] Farm & Charm` shipping its seasonal tags under the invalid path `data/sereneseasons/block/` (missing `/tags/`) by mirroring them under the real `data/sereneseasons/tags/{block,item}/` namespaces.
- Added cohesive seasonal block + seed tags (`spring_crops`, `summer_crops`, `autumn_crops`, `winter_crops`) for **Cultural Delights** (corn, cucumbers, eggplants, beans), **Vinery** (standard, savanna, jungle, and winter-hardy taiga grapes), **HerbalBrews** (tea, coffee, rooibos, yerba mate), and **Brewery** (hops), while keeping `out_of_season_crop_behavior = 0` (slow growth instead of breaking players' bases).
