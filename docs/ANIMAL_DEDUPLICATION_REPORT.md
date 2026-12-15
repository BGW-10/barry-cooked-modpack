# Barry Cooked — Animal Deduplication & Wildlife Tuning

**Baseline:** Each overlapping species has one **Canonical** owner (active in worldgen/spawns/loot/EMI) and one or more **Retired** variants (spawns disabled, spawn eggs hidden in EMI/JEI, systems repointed, and drops bridged to Canonical). **Naturalist** serves as the pack's vanilla+ land wildlife baseline, **Hybrid Aquatic** owns reef/deep-sea fish and coastal/trench wildlife (`Hybrid Delights` integration), **Alex's Mobs** owns utility/biome specialists (including Tiger, Rhino, and Orca), and **Primal**, **Critters & Companions**, **Friends&Foes**, **Clutter: Bestiary**, **WilderNature**, **Ben's Sharks**, **Fowl Play**, and **Upgrade Aquatic** cover their standout species. All edits live in native configs + `minecraft/moonlight-global-datapacks/animal_deduplication/` (`157` files).

---

## 1. Active Animal & Aquatic Mods (17)

- **Overlapping (14):** `Naturalist` (20 overlaps + 4 bird tags disabled; kept Black Bear, Bass, Alligator, Elephant-free savanna/swamp wildlife), `Alex's Mobs` (Grizzly & Crocodile disabled; restored Tiger `30` & Rhino `24`; owns Orca, Blobfish, Flying Fish, Frilled/Hammerhead Sharks, Giant Squid, Lobster), `Primal` (sharks + Frozen Peaks eagle disabled; kept 8 high-craft wildlife mobs), `WilderNature` (12 overlaps disabled; kept Beaver, Dog, Minisheep, Squirrel, Swift Fox, Termite + Bounty Board), `Clutter: Bestiary` (10 overlaps incl. Seahorse disabled; kept Butterfly, Kiwi, Coati, Stoat, River Turtle), `Critters & Companions` (Snail disabled; kept Red Panda, Koi, Otter, Dragonfly), `Friends&Foes` (kept Crab & Penguin), `Ben's Sharks` (kept 15+ sharks & Barracuda), `Tide` (17 ambient spawns disabled; 100% rod-catchable), `Fowl Play` (5 overlaps + chicken model disabled), `Hybrid Birds` (4 overlaps disabled, 5 weight-throttled), `Hybrid Aquatic` (39 modifiers disabled across 13 overlapping species; owns Anglerfish, Giant Isopod, Jellyfish, Manta Ray/Stingray, Piranha, Seahorse, Starfish, 90+ reef/tropical/deep fish, Dugong, Manatee, Octopus, Cuttlefish, Anemones, Plushies), `Upgrade Aquatic` (Lionfish disabled; Nautilus & Pike weights tuned; kept Perch & Thrasher), `Fish of Thieves` (all `10` stylized *Sea of Thieves* fish + Shoals retired from spawns, Tide rod catches/journal, and EMI while preserving `Tropical Island` biomes/fruits/structures/plaques for existing-world safety).
- **Non-Overlapping (3):** `Adorable Hamster Pets` (`spawnWeight: 6`, Deep Dark removed), `[Let's Do] Meadow` (Wooly Cows & Water Buffalo), `Ribbits` (swamp villagers).

---

## 2. Species Deduplication Matrix

| Animal | Canonical (Kept) | Retired (Disabled) | Rationale |
| :--- | :--- | :--- | :--- |
| **Bear** | Primal | Naturalist, Alex's Mobs (Grizzly) | Hibernation, cubs, barrel backpacks (Naturalist Black Bear kept). |
| **Beaver** | WilderNature | Clutter: Bestiary | Builds dams from logs (`enableBeaverDams = true`). |
| **Bison** | Alex's Mobs | WilderNature | Stampede AI + Bison Fur/Boots; commission repointed. |
| **Blobfish** | Alex's Mobs | Naturalist | Fish Oil crafting + deep-sea mechanics. |
| **Blue Jay** | Alex's Mobs | Naturalist, Fowl Play | Tameable with glow berries; highlights mobs. |
| **Boar** | Naturalist | WilderNature | Clean fat/hide/porkchop drops; commission repointed. |
| **Butterfly** | Clutter: Bestiary | Naturalist | Required for Butterfly Elytra Shards (18 variants). |
| **Capybara** | Naturalist | Clutter: Bestiary | Baseline Vanilla+ capybara with citrus interactions. |
| **Cardinal** | Fowl Play | Naturalist | Dedicated `AMBIENT_BIRDS` cap + flocking/perching AI. |
| **Cassowary** | Primal | WilderNature | Nests, hatchable eggs, custom chicks. |
| **Catfish** | Alex's Mobs | Naturalist, Tide (ambient) | Size growth + item/mob gobbling; Tide rod catch intact. |
| **Crab** | Friends&Foes | Naturalist | Crab Claw (Potion of Reaching). |
| **Crocodile** | Primal | Alex's Mobs, Clutter: Bestiary | 4 variants, chomp traps, ambush AI (`crocodile_scute` bridged). |
| **Crow** | Alex's Mobs | Fowl Play | Tameable + item gathering (Fowl Play keeps Raven). |
| **Deer** | Primal | Naturalist, WilderNature | 4 species (incl. Reindeer) + antlers (`venison` cuttable). |
| **Dragonfly** | Critters & Companions | Naturalist, Clutter: Bestiary | Tameable + Dragonfly Armor. |
| **Duck** | Naturalist | Fowl Play, Hybrid Birds | Farmer's Delight integration (Turducken bridged). |
| **Eagle (Bald)** | Alex's Mobs | Primal (`frozen_peaks` nest) | Full Falconry; Primal keeps Golden/Harpy/Philippine Eagles. |
| **Elephant** | Alex's Mobs | Naturalist, WilderNature | Tameable/chested + combat; commission repointed. |
| **Giraffe** | Naturalist | WilderNature | Rideable + savanna ecosystem AI. |
| **Goose** | Fowl Play | Hybrid Birds | Separate `BIRDS` cap; drops `hybrid_birds:goose` meat. |
| **Hedgehog** | Naturalist | WilderNature | 19 variants + clean Vanilla+ AI. |
| **Hippo** | Naturalist | WilderNature | Melon interactions + water/savanna AI. |
| **Jellyfish** | Hybrid Aquatic | Naturalist, Clutter: Bestiary, Tide (ambient) | 13 ocean/deep species, Glowslime & glowing biome atmosphere; Tide rod catch intact. |
| **Koi Fish** | Critters & Companions | Clutter: Bestiary | Grants Luck near ponds. |
| **Komodo Dragon** | Alex's Mobs | Naturalist | Tameable, rideable, Komodo Spit. |
| **Lion** | Primal | Naturalist, WilderNature | Pride + Cave Lion variants. |
| **Lionfish** | Hybrid Aquatic | Upgrade Aquatic | Keeps Hybrid Aquatic's reef ecosystem cohesive. |
| **Lobster** | Alex's Mobs | Hybrid Aquatic | Avoids duplicate crustaceans (`raw_lobster`/tail bridged). |
| **Manta Ray / Stingray** | Hybrid Aquatic | Naturalist, Clutter: Bestiary, Tide (ambient) | Stingray cuts natively into `hybrid_delights:ray_wing`; Tide rod catch intact. |
| **Orca** | Alex's Mobs | Hybrid Aquatic | Ocean predator AI + `amcdelight:orca_platter` progression. |
| **Otter** | Critters & Companions | Hybrid Aquatic | Richer pet/swimming behavior. |
| **Penguin** | Friends&Foes | Clutter: Bestiary, Fowl Play | Boat speed boost + Potion of Gliding. |
| **Piranha** | Hybrid Aquatic | Naturalist | Native Hybrid Aquatic / Hybrid Delights river ecosystem & drops. |
| **Raccoon** | Alex's Mobs | WilderNature | Food washing + Raccoon Tail (Frontier Cap). |
| **Red Panda** | Critters & Companions | Clutter: Bestiary | Tameable; scares Creepers. |
| **Rhino** | Alex's Mobs | Naturalist | Stampede/charging AI (`rhinocerosSpawnWeight = 24`). |
| **Robin** | Fowl Play | Naturalist | Dedicated `AMBIENT_BIRDS` cap + perching AI. |
| **Scorpion** | Naturalist | WilderNature | Both Desert & Jungle scorpions + Venom Glands. |
| **Seahorse / Starfish** | Hybrid Aquatic | Naturalist (Starfish), Clutter: Bestiary (Seahorse) | Unified Hybrid Aquatic reef ecosystem (`5` variants/corals). |
| **Seagull / Gull** | Alex's Mobs | Fowl Play, Hybrid Birds | Food stealing + treasure map locating. |
| **Sharks (Great White, Bull, Basking, Whale, Hammerhead, Frilled)** | Ben's Sharks + Alex's Mobs (Hammerhead/Frilled) | Naturalist, Primal, Tide (ambient), Hybrid Aquatic (6 overlapping sharks) | Hybrid Aquatic keeps 7 unique sharks (`goblin`, `hound`, `lantern`, `sand_tiger`, `sixgill`, `sleeper`, `thresher`); `shark_tooth` bridged. |
| **Snail** | Naturalist | Critters & Companions | Shellstone building blocks + dyes. |
| **Snake** | Primal + Alex's Mobs (Rattlesnake/Anaconda) | Naturalist | 12+ hollow-log snakes + desert/swamp cousins. |
| **Sparrow** | Fowl Play | Naturalist | Dedicated `AMBIENT_BIRDS` cap (`weight: 10`, max group `4`). |
| **Tiger** | Alex's Mobs | Naturalist | Predator stealth/blessing AI + `amcdelight:tiger_curry` (`tigerSpawnWeight = 30`). |
| **Turkey** | Naturalist | WilderNature, Hybrid Birds | Clean `drumstick` drop (Turducken bridged). |
| **Anglerfish / Blobfish / Flying Fish / Giant Squid / Giant Isopod** | Hybrid Aquatic (Anglerfish, Giant Isopod) / Alex's Mobs (others) | Naturalist (`anglerfish`, `blobfish`, `giant_isopod`), Tide (Anglerfish ambient), Hybrid Aquatic (`blobfish`, `flying_fish`, `giant_squid`) | Keeps Alex's Mobs Fish Oil & deep-sea utility while giving trenches to Hybrid Aquatic (`hybrid_aquatic:blobfish` bridged). |
| **Tide Fish** | Naturalist / Alex's Mobs / Hybrid & Upgrade Aquatic | Tide ambient world spawns (17) | Eliminates duplicate swimming mobs (`carp`, `mackerel`, `mahi_mahi`, `pike`, `trout`, `sand_tiger_shark`, `tuna`, `yellow_perch`, etc.); 100% rod-catchable. |
| **Fish of Thieves (`10` Stylized Fish & Shoals)** | Tide / Hybrid Aquatic / Vanilla | Fish of Thieves (`10` fish spawns, Shoals, Tide rod catches & journal) | Retires *Sea of Thieves* novelty fish while keeping `Tropical Island` biomes, fruits, `Seaposts`, and `Fish Plaques` intact for existing saves. |

**Distinct Cousins Kept:** Primal Bear + Naturalist Black Bear · Primal Crocodile + Naturalist Alligator + AM Caiman · Primal Golden/Harpy/Philippine Eagle + AM Bald Eagle · Primal Snakes + AM Rattlesnake/Anaconda · Naturalist Whale + AM Cachalot Whale/Orca · Naturalist Ant + AM Leafcutter Ant.

---

## 3. Spawning Protection, Compatibility Bridges & Loot Upgrades

### `CREATURE` & Water Mob Cap Protection
- **ServerCore (`config/servercore/config.yml`):** Bumped `CREATURE` (`10 → 22`, `spawn-interval: 300`), `WATER_AMBIENT` (`20 → 28`), and `WATER_CREATURE` (`5 → 8`) so livestock and rich reef oceans thrive cleanly with `activation-range` throttling distant water ticks.
- **Farm-Animal & Critter Rebalance:** Disabled Naturalist's (`naturalist/neoforge/biome_modifier/remove_*`) and WilderNature's (`remove*Animals = false`) vanilla farm-animal removals, gently trimmed high-weight tiny critters & plains grazers (`wildernature` squirrel `6`, `amc.json` songbirds/critters `6–8` & grazers `10–18`, `clutter` `10–12`, `adorablehamsterpets` `6`, `naturalist` `bird_removed = true`), and added a light `#animal_deduplication:farm_animal_boost_biomes` (`plains`, `forest`, `taiga`, `savanna`) boost (`sheep: 8`, `cow: 6`, `pig: 5`, `chicken: 5`).
- **Fowl Play (`config/fowlplay.json5`):** Uses dedicated `AMBIENT_BIRDS` (`12`) and `BIRDS` (`14`) spawn caps so songbirds/geese never consume vanilla `CREATURE` slots.
- **Hybrid Birds / Upgrade Aquatic / Fish of Thieves / Spawn & QoL Tuning:** Disabled overlaps and tuned weights (Hybrid Birds `weight: 2`; Upgrade Aquatic Nautilus `50 → 12` & Pike `28 → 10`; Primal `crocodileNormalSpawnWeight = 10`; Meadow `warpedCowSpawnWeight = 15`; `amc.json` `seagullStealing = false`); disabled all `10` `Fish of Thieves` world-spawn modifiers (`neoforge:none`), emptied `#fishofthieves:spawns_shoal`, and zeroed all `10` `Fish of Thieves` Tide fishing entries (`selection_weight: 0.0`, `selection_quality: 0.0`, `show_in_journal: false`, plus `tide/tide_server.json` `autoFishDataBlacklist`).

### Crafting & Guild Commission Bridges (`animal_deduplication/`)
- **18 Crafting/Cutting Bridges + Global Resource Tags (`#c:leathers`, `#c:feathers`, `#c:strings`):** `naturalist:hide`, `alexsmobs:kangaroo_hide`, and `wildernature:thick_leather` join `#c:leathers`; `alexsmobs:{emu,roadrunner}_feather` and `friendsandfoes:penguin_feather` join `#c:feathers`; and `crittersandcompanions:silk` joins `#c:strings`. `config/almostunified/unification/animal_materials.json` globally rewrites vanilla & modded recipes using `minecraft:leather` or `minecraft:feather` to accept `#c:leathers` / `#c:feathers` (`loot_unification: false`, `recipe_viewer_hiding: false`, protecting Alex's Mobs specialty recipes & `kangaroo_hide_to_leather` / `leather_from_hide`), replacing Naturalist's hide smelting, fixing `alexsmobs:kangaroo_hide_to_leather` to 1:1, and keeping a 1:1 `naturalist:hide` → `minecraft:leather` fallback; plus `2x` `alexsmobs:bison_fur` / `naturalist:fur` / `alexsmobs:bear_fur` → `white_wool` · `naturalist:fat` + `#c:strings` → `2x candle` · `naturalist:fur` + `honeycomb` → `2x alexsmobs:bear_fur` · `primal:crocodile_scute` → `alexsmobs:crocodile_scute` · `benssharks` / `alexsmobs:shark_tooth` → `primal:shark_tooth` · `benssharks:shark_tooth` → `hybrid_aquatic:shark_tooth` · `alexsmobs:lobster_tail` (`1x` / `2x`) → `hybrid_aquatic:raw_lobster_tail` / `raw_lobster` · `alexsmobs:blobfish` → `hybrid_aquatic:blobfish` · 3 Froglight + Glass → Naturalist Froglass · `primal:venison` cutting → `2x venison_strips` · `naturalist:drumstick` + `naturalist:duck` + `chicken` → `hybrid_birds:turducken`.
- **3 WilderNature Guild Commissions & Bounty Board Pools Repointed:** `big_game_hunter` (`alexsmobs:elephant`), `boar_beneath_the_oaks` (`naturalist:boar`), `horn_of_the_plains` (`alexsmobs:bison`), plus `bounty_huntable/{defensive,neutral}` and `swift_fox_targets` (`11` Retired WilderNature targets swapped to Canonical `Primal` / `Naturalist` / `Alex's Mobs` equivalents so every daily Hunt & Observe bounty rolls live mobs).
- **Retired `wildernature:thick_leather`, Retired Spawn Eggs & Retired `Fish of Thieves` Fish Hidden in EMI/JEI:** Replaced Retired `wildernature:thick_leather` with Canonical `minecraft:leather` across all `3` Bounty Board reward tables (`field_notes`, `provision_request`, `tracking_order`) and the `3` Retired entity tables (`elephant`, `giraffe`, `hippo`), and hid `wildernature:thick_leather`, `71` spawn eggs for Retired animal variants (`22` Naturalist, `13` Hybrid Aquatic, `12` WilderNature, `10` Clutter: Bestiary, `5` Fowl Play, `4` Hybrid Birds, `2` Alex's Mobs, `1` Primal Shark, `1` Critters & Companions Snail, `1` Upgrade Aquatic Lionfish), and all `40` `Fish of Thieves` fish/cooked/bucket/spawn-egg items via `pack_cohesion/data/c/tags/item/hidden_from_recipe_viewers.json` (`"required": false`), keeping Tide's `17` rod-catchable fish eggs and Primal's kept Eagle egg visible.

### Wildlife Loot Table Upgrades (22 Entities, Fire-Smelt + Looting)
Tiny songbirds stay feather-only ambience and `clutterbestiary:butterfly` stays non-lethal for cocoon breeding; 22 larger/resource wildlife mobs were upgraded:

| Entity | Upgraded Drops |
| :--- | :--- |
| **`fowlplay:goose`** | `1–2x hybrid_birds:goose` *(restores Hybrid Birds goose meat)* + `1–2x feather` |
| **`hybrid_birds:swan`** | `1–2x hybrid_birds:goose` + `2–4x feather` |
| **`hybrid_birds:peacock`** | `1x chicken` + `1–5x feather` |
| **`hybrid_birds:puffin` / `guinea_fowl`** | Stock `puffin` / `chicken` + `0–2x feather` *(added Fire Aspect smelt + Looting)* |
| **`clutterbestiary:coati` / `stoat`** | `0–1` / `1x naturalist:bushmeat` + `0–1x naturalist:fur` |
| **`clutterbestiary:river_turtle`** | `1–2x seagrass` + `30%` `turtle_scute` |
| **`wildernature:beaver` / `swift_fox`** | Stock `1–3` `stick` / `bone` + `0–1x naturalist:fur` |
| **`naturalist:hippo`** | Stock `1–5x melon_slice` + `1–2x naturalist:hide` |
| **`primal:bear` / `lion`** | `1–2x naturalist:bushmeat` + `1–2x naturalist:fur` |
| **`primal:walrus`** | `1–2x cod` + `1–2x naturalist:fat` |
| **`primal:crocodile` / `snake`** | `1x naturalist:bushmeat` + `35%` `primal:crocodile_scute` / `0–1x naturalist:hide` |
| **`upgrade_aquatic:nautilus`** | `75%` base `nautilus_shell` drop (`+ Looting` scaling, paired with lower Nautilus weight `50 → 12`) |
| **`primal:deer`** | Stock `venison` + rare antlers + `1–2x naturalist:hide` (`+ Looting`) |
| **`alexsmobs:gazelle`** | Stock `mutton` + `gazelle_horn` + `0–2x naturalist:hide` (`+ Looting`) |
| **`alexsmobs:bison` / `moose`** | Stock `beef` + `bison_fur` / `moose_ribs` + `2–3x` / `1–3x minecraft:leather` (`+ Looting`) |
| **`wildernature:minisheep`** | Stock `mutton` + `1x minecraft:white_wool` on kill |

---

## 4. Files Modified
- **12 Native Configs:** `naturalist-server.toml`, `amc.json`, `primal-common.toml`, `wildernature-common.toml`, `clutterbestiary_config.json`, `crittersandcompanions-common.json5`, `adorablehamsterpets/worldgen.toml`, `fowlplay.json5`, `fishofthieves.json`, `tide/tide_server.json`, `servercore/config.yml`, `almostunified/unification/animal_materials.json`.
- **1 Global Datapack (`157` files):** `minecraft/moonlight-global-datapacks/animal_deduplication/` (`17` Tide modifiers, `4` Naturalist tags, `3` Naturalist removal overrides + `1` farm-animal boost modifier + `1` biome tag, `1` Primal eagle tag, `9` Hybrid Birds modifiers, `39` Hybrid Aquatic modifiers, `3` Upgrade Aquatic modifiers, `10` Fish of Thieves spawn modifiers + `1` `spawns_shoal` tag + `10` Tide Fish of Thieves fishing overrides, `3` WilderNature commissions + `3` entity tags, `3` `#c:` item tags, `18` recipe bridges, `1` Alex's Mobs 1:1 kangaroo hide override + `1` Naturalist smelting disable, `22` wildlife + `3` disabled WilderNature + `3` bounty loot tables, `pack.mcmeta`).
