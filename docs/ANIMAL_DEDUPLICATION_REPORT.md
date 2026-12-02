# Barry Cooked — Animal Deduplication & Wildlife Tuning

**Baseline:** **Naturalist** serves as the pack's vanilla+ wildlife baseline, with targeted overrides kept for **Primal** (Bears, Deer, Lions, Snakes, Crocodiles, Eagles), **Alex's Mobs** (utility/tameable mobs like Elephants, Bald Eagles, Blue Jays, Crows, Seagulls), **Critters & Companions** (Red Panda, Koi, Dragonfly), **Friends&Foes** (Crab, Penguin), **Clutter: Bestiary** (Butterflies for Butterfly Elytras, Kiwi Bird), **WilderNature** (Beavers), **Ben's Sharks** (sharks), and **Fowl Play** (songbirds/geese off the `CREATURE` cap). All edits live in native configs + `minecraft/moonlight-global-datapacks/animal_deduplication/` (`52` files).

---

## 1. Active Animal Mods (14)

- **Overlapping (11):** `Naturalist` (baseline, 13 overlaps + 4 bird tags disabled; kept Black Bear), `Alex's Mobs` (4 overlaps disabled; kept 80+ utility mobs), `Primal` (sharks + Frozen Peaks eagle disabled; kept 8 high-craft wildlife mobs), `WilderNature` (12 overlaps disabled; kept Beaver, Dog, Minisheep, Squirrel, Swift Fox, Termite + Bounty Board), `Clutter: Bestiary` (9 overlaps disabled; kept Butterfly, Kiwi, Woodpecker, Coati, Stoat, River Turtle, Seahorse, etc.), `Critters & Companions` (Snail disabled; kept Red Panda, Koi, Dragonfly, pets), `Friends&Foes` (kept Crab & Penguin), `Ben's Sharks` (kept all sharks), `Tide` (8 ambient spawns disabled; rod fishing intact), `Fowl Play` (5 overlaps + chicken model disabled; kept Cardinal, Chickadee, Goose, Hawk, Pigeon, Raven, Robin, Sparrow), `Hybrid Birds` (4 overlaps disabled, 5 weight-throttled; kept Albatross, Guinea Fowl, Peacock, Pelican, Puffin, Rooster, Swan).
- **Non-Overlapping (3):** `Adorable Hamster Pets` (`spawnWeight: 10`, Deep Dark removed), `[Let's Do] Meadow` (Wooly Cows & Water Buffalo), `Ribbits` (swamp villagers).

---

## 2. Species Deduplication Matrix

| Animal | Kept | Disabled | Rationale |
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
| **Jellyfish** | Naturalist | Clutter: Bestiary, Tide (ambient) | Color variants + bucketable; Tide rod catch intact. |
| **Koi Fish** | Critters & Companions | Clutter: Bestiary | Grants Luck near ponds. |
| **Komodo Dragon** | Alex's Mobs | Naturalist | Tameable, rideable, Komodo Spit. |
| **Lion** | Primal | Naturalist, WilderNature | Pride + Cave Lion variants. |
| **Manta Ray / Ray** | Naturalist | Clutter: Bestiary, Tide (ambient) | Stingray/Eagle/Mobula variants; Tide rod catch intact. |
| **Penguin** | Friends&Foes | Clutter: Bestiary, Fowl Play | Boat speed boost + Potion of Gliding. |
| **Raccoon** | Alex's Mobs | WilderNature | Food washing + Raccoon Tail (Frontier Cap). |
| **Red Panda** | Critters & Companions | Clutter: Bestiary | Tameable; scares Creepers. |
| **Rhino** | Naturalist | Alex's Mobs | Cleaner Vanilla+ savanna fit. |
| **Robin** | Fowl Play | Naturalist | Dedicated `AMBIENT_BIRDS` cap + perching AI. |
| **Scorpion** | Naturalist | WilderNature | Both Desert & Jungle scorpions + Venom Glands. |
| **Seagull / Gull** | Alex's Mobs | Fowl Play, Hybrid Birds | Food stealing + treasure map locating. |
| **Sharks** | Ben's Sharks + Alex's Mobs (Hammerhead/Frilled) | Naturalist, Primal, Tide (ambient) | 15+ species + shark gear (`shark_tooth` bridged). |
| **Snail** | Naturalist | Critters & Companions | Shellstone building blocks + dyes. |
| **Snake** | Primal + Alex's Mobs (Rattlesnake/Anaconda) | Naturalist | 12+ hollow-log snakes + desert/swamp cousins. |
| **Sparrow** | Fowl Play | Naturalist | Dedicated `AMBIENT_BIRDS` cap (`weight: 10`, max group `4`). |
| **Tiger** | Naturalist | Alex's Mobs | White Tiger/Leopard/Panther variants. |
| **Turkey** | Naturalist | WilderNature, Hybrid Birds | Clean `drumstick` drop (Turducken bridged). |
| **Tide Fish** | Naturalist / Alex's Mobs | Tide ambient world spawns (8) | Eliminates duplicate swimming mobs; 100% rod-catchable. |

**Distinct Cousins Kept:** Primal Bear + Naturalist Black Bear · Primal Crocodile + Naturalist Alligator + AM Caiman · Primal Golden/Harpy/Philippine Eagle + AM Bald Eagle · Primal Snakes + AM Rattlesnake/Anaconda · Naturalist Whale + AM Cachalot Whale/Orca · Naturalist Ant + AM Leafcutter Ant.

---

## 3. Spawning Protection, Compatibility Bridges & Loot Upgrades

### `CREATURE` Mob Cap Protection
- **ServerCore (`config/servercore/config.yml`):** Bumped `CREATURE` `mobcap` (`10 → 15`) and lowered `spawn-interval` (`400 → 300`) so livestock and **Respawning Animals** have room alongside modded wildlife.
- **Fowl Play (`config/fowlplay.json5`):** Uses dedicated `AMBIENT_BIRDS` (`12`) and `BIRDS` (`14`) spawn caps so songbirds/geese never consume vanilla `CREATURE` slots.
- **Hybrid Birds (`neoforge/biome_modifier/`):** Disabled 4 overlaps (`neoforge:none`) and throttled `albatross`, `guinea_fowl`, `pelican`, `puffin`, and `rooster` to `weight: 2` (`maxCount: 1–3`) alongside Swan (`1`) and Peacock (`2`).

### Crafting & Guild Commission Bridges (`animal_deduplication/`)
- **9 Crafting/Cutting Bridges:** `naturalist:fur` + `honeycomb` → `2x alexsmobs:bear_fur` · `primal:crocodile_scute` → `alexsmobs:crocodile_scute` · `benssharks` / `alexsmobs:shark_tooth` → `primal:shark_tooth` · 3 Froglight + Glass → Naturalist Froglass recipes · `primal:venison` cutting → `2x venison_strips` · `naturalist:drumstick` + `naturalist:duck` + `chicken` → `hybrid_birds:turducken`.
- **3 WilderNature Guild Commissions Repointed:** `big_game_hunter` (`alexsmobs:elephant`), `boar_beneath_the_oaks` (`naturalist:boar`), `horn_of_the_plains` (`alexsmobs:bison`).

### Wildlife Loot Table Upgrades (17 Entities, Fire-Smelt + Looting)
Tiny songbirds stay feather-only ambience and `clutterbestiary:butterfly` stays non-lethal for cocoon breeding; 17 larger/empty-drop mobs were upgraded:

| Entity | Upgraded Drops |
| :--- | :--- |
| **`fowlplay:goose`** | `1–2x hybrid_birds:goose` *(restores Hybrid Birds goose meat)* + `1–2x feather` |
| **`hybrid_birds:swan`** | `1–2x hybrid_birds:goose` + `2–4x feather` |
| **`hybrid_birds:peacock`** | `1x chicken` + `1–5x feather` |
| **`hybrid_birds:puffin` / `guinea_fowl`** | Stock `puffin` / `chicken` + `0–2x feather` *(added Fire Aspect smelt + Looting)* |
| **`clutterbestiary:coati` / `stoat`** | `0–1` / `1x naturalist:bushmeat` + `0–1x naturalist:fur` |
| **`clutterbestiary:river_turtle` / `seahorse`** | `1–2x seagrass` + `30%` `turtle_scute` / `1x kelp` + `25%` `prismarine_crystals` |
| **`wildernature:beaver` / `swift_fox`** | Stock `1–3` `stick` / `bone` + `0–1x naturalist:fur` |
| **`naturalist:hippo`** | Stock `1–5x melon_slice` + `1–2x naturalist:hide` |
| **`primal:bear` / `lion`** | `1–2x naturalist:bushmeat` + `1–2x naturalist:fur` |
| **`primal:walrus`** | `1–2x cod` + `1–2x naturalist:fat` |
| **`primal:crocodile` / `snake`** | `1x naturalist:bushmeat` + `35%` `primal:crocodile_scute` / `0–1x naturalist:hide` |

---

## 4. Files Modified
- **9 Native Configs:** `naturalist-server.toml`, `amc.json`, `primal-common.toml`, `wildernature-common.toml`, `clutterbestiary_config.json`, `crittersandcompanions-common.json5`, `adorablehamsterpets/worldgen.toml`, `fowlplay.json5`, `servercore/config.yml`.
- **1 Global Datapack (`52` files):** `minecraft/moonlight-global-datapacks/animal_deduplication/` (`8` Tide modifiers, `4` Naturalist tags, `1` Primal eagle tag, `9` Hybrid Birds modifiers, `3` WilderNature commissions, `9` recipe bridges, `17` loot tables, `pack.mcmeta`).
