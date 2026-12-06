# Barry Cooked — Balance & Unification

Balance tuning and cross-mod unification rules keeping **Barry Cooked** (`Minecraft 1.21.1` / `NeoForge 21.1.268`) cohesive across all 299 mods.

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
  - **Veinminer, Tree Felling & Guidebooks:** Veinminer `mergeItemDrops = true` (update nag off); `TreeChop` (`choppingRequiresFastBreakingTool = true`) + `Falling Trees` (`requireTool = true`, `silentgear:saw` + `paxel` whitelisted); **Eccentric Tome** bundles 9 extra pack manuals + Ars addon aliases, and new players spawn once with a **pre-loaded Eccentric Tome** (`Hamster Tips`, `Animal Dictionary`, `Worn Notebook`, `Book of Materials`, `Fishing Journal`) instead of 5 loose books.
  - **Multiplayer Sleep (`pack_cohesion/`):** Initializes vanilla `playersSleepingPercentage` to `50` once per world (respected automatically by **Seamless Sleep**) without overriding future manual `/gamerule` changes.
  - **Universal Creature Net (`pack_cohesion/`):** Expands `#hapi:net_catchable` (`hapi:creature_net`) across Tide, Fish of Thieves, Upgrade Aquatic, Naturalist, Critters & Companions, Ben's Sharks, Friends&Foes, Clutter: Bestiary, Fowl Play, and Alex's Mobs.
  - **Aircraft & Fuel Integration (`immersive_aircraft.json` + `pack_cohesion/`):** `fuelConsumption = 1.25` with non-destructive crashes/weapons (`enableCrashBlockDestruction = false`, `weaponsAreDestructive = false`), Create fluid fuel support (`plant_oil`/`seed_oil`, `ethanol`/`bioethanol`, `biodiesel`, `diesel`, `gasoline`), and `22` Create 6 aircraft recipes in `pack_cohesion/` (`20` adapted from `nicky__21`'s *Create Immersive Aircrafts* datapack with `bamboo_hopper` balanced to Hulls, plus `2` Mechanical Crafting recipes for `man_of_many_planes`).
  - **Mob Lassos Progression (`moblassos-server.toml`, `pack_cohesion/`):** Sets Golden, Aqua, Hostile, and Emerald lasso hold timers to `300s` (5 min) while keeping Diamond Lasso unlimited (`-1`), and gates all 5 lassos behind Create-tiered 3×3 crafting overrides (`golden_sheet` + `#c:ropes` for Golden, `copper_sheet` + `prismarine_shard` + `#c:foods/raw_fish` for Aqua, `brass_sheet` + `electron_tube` + `blaze_rod` for Hostile, `brass_sheet` + `emerald` for Emerald, `sturdy_sheet` + `precision_mechanism` + `diamond` + `ender_eye` for Diamond).
- **Vanilla Anti-Grind Loot (`pack_cohesion/`):**
  - `shulker`: guaranteed `1–2x shulker_shell` (+ Looting) · `phantom`: guaranteed `1–2x phantom_membrane` (+ Looting) · `husk`: `1–2x sand` (+ Looting) · `wither_skeleton`: `5%` base skull chance (+ Looting) · `goat`: `1–2x mutton` (smelts on fire + Looting) · `polar_bear`: `1–2x naturalist:fur` (+ Looting) · `drowned`: `25%` base copper ingot chance (+ Looting).

---

## 2. Cross-Mod Unification

- **Materials & Copycats (`almostunified/unification/materials.json`, `create_connected-common.toml`):**
  - `mod_priorities`: `["minecraft", "create", "create_new_age", "createdieselgenerators", "createaddition", "createdeco", "createcasing", "silentgear"]` with `loot_unification: true` and `ignored_tags` preserving `c:rods/wooden` and Farm & Charm crop bags (`c:storage_blocks/beetroot`, `carrot`, `onion`, `potato`, `tomato`).
  - Disabled `create_connected` copycats (`copycats = false`) so **Create: Copycats+** owns all copycats cleanly.
- **Food, Dairy, Salt & Seafood Tags (`food_unification/`):**
  - Additive (`replace: false`) bridges across Farmer's Delight, Cultural Delights, Ocean's Delight, Alex's Mobs Delight, Hybrid Delights, Create, The Aether, Hybrid Birds, Primal, Clutter: Bestiary, and `[Let's Do]` (`Farm & Charm`, `Bakery`, `Candlelight`, `Meadow`):
  - **Crops/Baking:** `tomato`, `onion`, `cabbage`, `leafy_green`, `lettuce`, `corn`, `dough`, `flour`.
  - **Dairy & Salt:** `candlelight:mozzarella` ↔ `culturaldelights:cheese_wedge` · `culturaldelights:butter` ↔ `farm_and_charm:butter` · `culturaldelights:salt` ↔ `meadow:alpine_salt` ↔ `hybrid_delights:salt` (+ 11 Hybrid Delights roe/salted fish recipes switched to `#c:salts`) · `meadow:wooden_milk_bucket`, `farmersdelight:milk_bottle`, and `aether:skyroot_milk_bucket` (`+` unified `#c:eggs` `skyroot_milk_bucket_cake` recipe, disabling duplicate `skyroot_milk_bucket_moa_egg_cake`).
  - **Seafood, Eggs & Meat:** Calamari/tentacles/fish fillets bridged across Ocean's Delight, Cultural Delights, Hybrid Aquatic/Delights, and Alex's Mobs Delight (`c:foods/raw_squid`, `cooked_squid`, `raw_calamari`, `cooked_calamari`, `raw_fish`, `cooked_fish`); Hybrid Birds eggs (`c:eggs`), Goose/Puffin/Turducken poultry, and Primal/Clutter Venison across `c:foods/*_meat`, `c:foods/*_chicken`, `c:foods/*_venison`, and `minecraft:meat`.
- **Biofuels & Seasons (`pack_cohesion/`):**
  - Bridges `Create: Diesel Generators` ↔ `Create Crafts & Additions` (`c:ethanol`, `c:biofuel`, `c:fuel`) and adds modded crops + **Fish of Thieves** tropical fruits (`banana`, `coconut`, `mango`, `pineapple`, `pomegranate`) to `#createdieselgenerators:fermentable`.
  - Fixes `[Let's Do] Farm & Charm`'s misplaced `data/sereneseasons/block/` tag path and registers seasonal crop tags (`spring/summer/autumn/winter_crops`) for **Cultural Delights**, **Vinery**, **HerbalBrews**, **Brewery**, and **Fish of Thieves** (`out_of_season_crop_behavior = 0`).
- **Crop Deduplication (`food_unification/`, `pack_cohesion/`):** Enforces a **Canonical** (active owner in worldgen/loot/EMI) vs. **Retired** (disabled generation/loot, hidden in EMI/JEI, bridged 1:1 & functionally identical to its Canonical owner) contract across 8 crop pairs:
  - **Flax:** **Supplementaries** is Canonical (`silentgear:wild_flax` removed from `silentgear:overworld_ores`; `silentgear:flax_string`, `supplementaries:strings`, and `supplementaries:flax_block` all accept `#c:crops/flax` so Retired `silentgear:flax_fiber` crafts identically into string/blocks cleanly).
  - **Corn, Tomato, Onion & Wild Vanilla Crops:** **Cultural Delights** is Canonical for corn; **Farmer's Delight** is Canonical for tomato, onion, and wild beetroot/carrot/potato (Retired `farm_and_charm` duplicate wild spawns & abandoned-field corn/tomato/onion entries disabled; hardcoded `[Let's Do]`/`Hybrid Delights` recipes converted to `#c:crops/*` tags and existing Retired bags unpack to Canonical crops).
  - **Cucumber & Sunflower Seeds:** **Cultural Delights** is Canonical for cucumber (`adorablehamsterpets:add_wild_cucumber_bush` disabled; `#adorablehamsterpets:cucumbers` + sliced cucumber recipes accept `#c:crops/cucumber`); **Adorable Hamster Pets** is Canonical for sunflower seeds (Retired `culturaldelights:sunflower_seeds` hidden).
  - **Rice, Bananas, Canonical Parity & Retired Seed/Crop Bridges:** **Farmer's Delight** is Canonical for rice (`doggytalents:rice_from_grass_modifier` zeroed; FD rice/panicle bridge into `doggytalents:uncooked_rice`/`rice_wheat` and `rice_mill` accepts `#c:crops/rice`); `alexsmobs:banana` and `fishofthieves:banana` cross-tagged under `#c:fruits/banana` / `#c:foods/banana`; 14 Retired crop & wild-plant block loot tables across Silent Gear, Farm & Charm, Adorable Hamster Pets, and Doggy Talents Next overridden to drop Canonical seeds, crops, and wild blocks; 30 hardcoded Canonical-crop recipes across Farmer's Delight, Cultural Delights, AMC Delight, Ars Delight, Ocean's Delight, Supplementaries, Create, Adorable Hamster Pets, and `farmerd_naturalist_compat` overridden to `#c:crops/*` / `#c:seeds/*` so Retired crop products (`flax_fiber`, `corn`, `tomato`, `onion`, `cucumber`, `sunflower_seeds`, `rice_grains`, `rice_wheat`) work identically everywhere; 9 1:1 shapeless conversion recipes bridge Retired seeds/bulbs & non-colliding crops (`silentgear:flax_seeds`, `farm_and_charm:{kernels,tomato_seeds,onion,corn,tomato}`, `adorablehamsterpets:cucumber_seeds`, `culturaldelights:sunflower_seeds`, `doggytalents:rice_grains`) to Canonical items; and all 24 Retired crop/seed/wild items are hidden from EMI (`#c:hidden_from_recipe_viewers`).
- **Overworld Tall Grass Seed Pool (`food_unification/`):** Overrides `minecraft:blocks/tall_grass` in the Overworld (`15%` total seed chance: `60%` `minecraft:wheat_seeds`, `10%` each of `farm_and_charm:barley_seeds`, `farm_and_charm:oat_seeds`, Canonical `supplementaries:flax_seeds`, and `minecraft:beetroot_seeds`) while leaving `short_grass`, Shears, Farmer's Delight straw drops, and non-Overworld grass behavior unchanged.
