# Barry Cooked — Animal Mod Deduplication Report

**Minecraft / Loader:** Minecraft `1.21.1` / NeoForge `21.1.268`  
**Instance Path:** `c:\Users\barry\AppData\Roaming\PrismLauncher\instances\Barry Cooked`  
**Mechanism:** Native mod config overrides + a **Moonlight Global Datapack** (`minecraft/moonlight-global-datapacks/animal_deduplication/`) — **no surviving mod `.jar` files were altered**, preserving every mod's blocks, items, recipes, structures, and unique mobs.

> **Cleanup Note:** `Luminous Butterflies` (`Luminous Butterflies V1.2.1 - NeoForge 1.21.1.jar`) and `Re:Animal` (`reanimal-0.6.0.jar`) were later removed from `minecraft/mods/` by the user. All 23 `luminous_butterflies` biome modifiers, 16 `reanimal` biome modifiers, and the `reanimal_jellyfish_jelly.json` recipe bridge were removed from the global datapack to prevent dangling references.

---

## 1. Confirming the "Naturalist Is Best" Baseline

Your earlier Gemini session recommended **Naturalist (`naturalist-2.0.7-neoforge-1.21.1.jar`)** as the baseline. That assessment is **largely confirmed**, with important nuances for this pack's specific mod list:

- **Why Naturalist is the right pack-wide baseline:**
  - **Visual & stylistic cohesion:** 320 entity textures designed to match vanilla Mojang proportions, animations, and biome feel without clashing with vanilla or `[Let's Do]` mods.
  - **Clean ecosystem AI & low friction:** Lightweight performance, clear biome-tag spawning, straightforward drops (`naturalist:fur`, `naturalist:hide`, `naturalist:venison`, `naturalist:bushmeat`), and individual per-mob toggles in `minecraft/config/naturalist-server.toml`.
  - **Best all-around coverage:** Provides clean, non-bloated implementations for Giraffe, Hippo, Hedgehog, Capybara, Boar, Ostrich, Vulture, Turkey, Snail, Jellyfish, Starfish, Anglerfish, Bass, Rhino, and Tiger.

- **Where Naturalist is *not* the best implementation in this pack (surgical overrides kept instead):**
  1. **Primal (`primal-1.1.6+1.21.jar`)** — Only adds 9 mobs, but has the highest-craft vanilla+ implementations in the pack (230 textures, custom baby models, biome-specific variants, hollow tree logs, nests, chomp traps, barrel-carrying tamed bears, 4 Deer species including Reindeer, Savanna + Cave Lions, and 12+ Snake variants).
  2. **Alex's Mobs (`alexsmobs-2.3.0-neoforge+1.21.1.jar`)** — Unmatched gameplay utility, taming, and gear loops (tameable chested Elephants, rideable Komodo Dragons with Komodo Spit, Bison Fur/Boots, Falconry Bald Eagles, Raccoons, Seals, Catfish item/mob gobbling, Blobfish Fish Oil, Blue Jay).
  3. **Critters & Companions (`crittersandcompanions-neoforge-1.21.1-2.7.0.jar`)** — Best companion/pet mechanics for **Red Pandas** (cuddle/scare creepers), **Koi Fish** (grant Luck near ponds), and **Dragonflies** (tameable + Iron/Gold/Diamond/Netherite Dragonfly Armor).
  4. **Friends&Foes (`friendsandfoes-neoforge-5.0.6+mc1.21.1.jar`)** — Implements Mojang Mob Vote mechanics: **Crabs** (Crab Claw / Potion of Reaching) and **Penguins** (boat speed boost / Potion of Gliding).
  5. **Clutter: Bestiary (`clutterbestiary-1.2.0-neoforge-1.21.1.jar`)** — **Butterflies** are required to breed larvae/cocoons for Butterfly Elytra Smithing Template Shards (18 Butterfly Elytras), and its **Kiwi Bird** uses dedicated block eggs/loot cleanly.
  6. **[Let's Do] WilderNature (`letsdo-wildernature-neoforge-1.1.9.jar`)** — Its **Beaver** uniquely builds dams from logs, while its 12 overlapping animals were disabled and its 3 conflicting Guild Commissions were repointed to the surviving species.
  7. **Ben's Sharks (`benssharks-1.2.6-neoforge-1.21.1.jar`)** — Dedicated shark ecosystem (15+ shark species including Great White, Bull, Tiger, Hammerhead, Whale, Basking, Greenland, Lemon, Mako, Nurse, Bonnethead, Cookiecutter, Megalodon) with aquatic gear, food, and loot.

---

## 2. Installed Animal Mods Overview (14 Active Total)

### Overlapping Animal Mods (11)
1. `naturalist-2.0.7-neoforge-1.21.1.jar` — **Pack Baseline** (kept 35+ unique/best mobs; disabled 13 overlapping entities and superseded Bluejay/Cardinal/Robin/Sparrow songbirds; kept Canary & Finch)
2. `alexsmobs-2.3.0-neoforge+1.21.1.jar` — **Mechanics & Utility Specialist** (disabled 4 overlapped mobs; kept 80+ unique/utility mobs including Bald Eagle, Blue Jay, Crow, and Seagull)
3. `primal-1.1.6+1.21.jar` — **High-Craft Vanilla+ Wildlife** (disabled Sharks & Bald Eagle nest biome; kept Bear, Crocodile, Deer, Golden/Harpy/Philippine Eagle, Lion, Snake, Walrus, Cassowary)
4. `letsdo-wildernature-neoforge-1.1.9.jar` — **Bounty Board & Unique Critters** (disabled 12 overlapped mobs; kept Beaver, Dog, Minisheep, Squirrel, Swift Fox, Termite + Bounty Board)
5. `clutterbestiary-1.2.0-neoforge-1.21.1.jar` — **Cozy/Fantasy Bestiary & Butterfly Elytras** (disabled 9 overlapped mobs; kept Butterfly, Kiwi Bird, Woodpecker/Chameleon/Coati/Stoat/Seahorse/Echofin/Mossbloom/etc.)
6. `crittersandcompanions-neoforge-1.21.1-2.7.0.jar` — **Pets & Pond Critters** (disabled Snail; kept Dragonfly, Red Panda, Koi Fish, Ferret, Otter, Sea Bunny, Dumbo Octopus, Shima Enaga, bugs)
7. `friendsandfoes-neoforge-5.0.6+mc1.21.1.jar` — **Mob Vote Mobs** (kept Crab & Penguin + Copper/Tuff Golems, Glare, Moobloom, Barnacle, Mauler, etc.)
8. `benssharks-1.2.6-neoforge-1.21.1.jar` — **Shark Specialist** (kept all sharks, Krill, Barracuda, Pilot Fish, Remora, Axodile)
9. `tide-neoforge-1.21.1-2.1.1.jar` — **Fishing Overhaul** (disabled 8 overlapping *ambient world-spawn* biome modifiers; all fish remain catchable via Tide fishing rods)
10. `fowlplay-1.2.4+1.21.1-neoforge.jar` — **Flocking & Perching Songbirds/Raptors** (disabled 5 overlapped birds — Blue Jay, Crow, Duck, Gull, Penguin — and `customChickenModel`; kept Cardinal, Chickadee, Goose, Hawk, Pigeon, Raven, Robin, Sparrow in separate `BIRDS` / `AMBIENT_BIRDS` spawn caps)
11. `hybrid_birds-neoforge-1.21.1-1.3.4.jar` — **Waterfowl & Exotic Birds** (disabled 4 overlapped birds — Duck, Goose, Seagull, Turkey — via `neoforge:none`; kept & weight-tuned Albatross, Guinea Fowl, Peacock, Pelican, Puffin, Rooster, Swan, plus Turducken recipe bridged to Naturalist)

### Non-Overlapping Animal Mods (3 — Left Tuned / Untouched)
- `adorablehamsterpets-3.7.0-1.21.1+neoforge.jar` (Hamster — `spawnWeight` tuned from `30 → 10` and `minecraft:deep_dark` removed in `config/adorablehamsterpets/worldgen.toml` so Deep Dark ambience stays intact)
- `letsdo-meadow-neoforge-1.4.11.jar` (Wooly Cows & Water Buffalo)
- `Ribbits-1.21.1-NeoForge-4.1.6.jar` (Ribbit swamp villagers)

> **Final Modpack Audit (284 Mods):** Additions (`The Aether`, `Supplementaries`, `YUNG's Cave Biomes`, `Artifacts`, `Exposure + Polaroid + Space`, `Create: New Age / Diesel Generators / Addons`) introduced **zero** real-world wildlife overlaps; `Fowl Play` + `Hybrid Birds` were fully deduplicated and mob-cap balanced below.

### Removed Mods (Cleaned from Datapack)
- `Luminous Butterflies V1.2.1 - NeoForge 1.21.1.jar` (removed by user; all 23 datapack overrides deleted)
- `reanimal-0.6.0.jar` (removed by user; all 16 datapack overrides and `reanimal_jellyfish_jelly.json` bridge deleted)

---

## 3. Species-by-Species Deduplication Matrix

| Animal / Group | Kept Mod(s) | Disabled Mod(s) | Method Used | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **Bear** | Primal (`primal:bear`) | Naturalist (`naturalist:bear`), Alex's Mobs (`alexsmobs:grizzly_bear`) | `naturalist-server.toml`, `amc.json` | Primal bears have hibernation/sleep states, berry/honey behaviors, custom cubs, and barrel-carrying tamed mechanics. *(Naturalist Black Bear is kept as a distinct species.)* |
| **Beaver** | WilderNature (`wildernature:beaver`) | Clutter: Bestiary (`clutterbestiary:beaver`) | `clutterbestiary_config.json` | WilderNature beavers actively build dams from logs (`enableBeaverDams = true`). |
| **Bison** | Alex's Mobs (`alexsmobs:bison`) | WilderNature (`wildernature:bison`) | `wildernature-common.toml` | Alex's Mobs Bison has charging/stampede AI and Bison Fur/Boots crafting; WilderNature bounty repointed. |
| **Blobfish** | Alex's Mobs (`alexsmobs:blobfish`) | Naturalist (`naturalist:blobfish`) | `naturalist-server.toml` | Alex's Mobs Blobfish crafts Fish Oil and is bucketable with unique deep-sea mechanics. |
| **Blue Jay** | Alex's Mobs (`alexsmobs:blue_jay`) | Naturalist (`naturalist:bird` Bluejay variant), Fowl Play (`fowlplay:blue_jay`) | `fowlplay.json5`, Datapack (`data/naturalist/tags/worldgen/biome/has_bluejay.json`) | Alex's Mobs Blue Jay can be fed/tamed with glow berries and highlights nearby mobs; Fowl Play Blue Jay is zeroed (`blueJaySpawnWeight: 0`). |
| **Boar** | Naturalist (`naturalist:boar`) | WilderNature (`wildernature:boar`) | `wildernature-common.toml` | Naturalist Boar provides fat, hide, and porkchop cleanly; WilderNature bounty repointed to `naturalist:boar`. |
| **Butterfly** | Clutter: Bestiary (`clutterbestiary:butterfly`) | Naturalist (`naturalist:butterfly`) | `naturalist-server.toml` | Required for larvae/cocoon hatching to obtain Butterfly Elytra Smithing Template Shards and 18 Butterfly Elytra variants. |
| **Capybara** | Naturalist (`naturalist:capybara`) | Clutter: Bestiary (`clutterbestiary:capybara`) | `clutterbestiary_config.json` | Naturalist baseline capybara with citrus/chill interactions and 28 texture variants. |
| **Cardinal** | Fowl Play (`fowlplay:cardinal`) | Naturalist (`naturalist:bird` Cardinal variant) | Datapack (`data/naturalist/tags/worldgen/biome/has_cardinal.json`) | Fowl Play uses dedicated `AMBIENT_BIRDS` cap + flocking/perching AI instead of consuming the vanilla `CREATURE` cap. |
| **Cassowary** | Primal (`primal:cassowary`) | WilderNature (`wildernature:cassowary`) | `wildernature-common.toml` | Primal Cassowary features nests, hatchable eggs, and custom chick models. |
| **Catfish** | Alex's Mobs (`alexsmobs:catfish`) | Naturalist (`naturalist:catfish`), Tide (ambient spawn) | `naturalist-server.toml`, Datapack (`tide`) | Alex's Mobs Catfish grows in size and swallows items/small mobs; Tide Catfish remains catchable by rod. |
| **Crab** | Friends&Foes (`friendsandfoes:crab`) | Naturalist (`naturalist:crab`) | `naturalist-server.toml` | Friends&Foes Crab drops Crab Claw for Potion of Reaching. |
| **Crocodile** | Primal (`primal:crocodile`) | Alex's Mobs (`alexsmobs:crocodile`), Clutter: Bestiary (`clutterbestiary:crocodile`) | `amc.json`, `clutterbestiary_config.json` | Primal Crocodile has 4 color variants, ambush behavior, scute building blocks, and Chomp Traps; `alexsmobs:crocodile_scute` bridged in datapack. *(Naturalist Alligator & Alex's Mobs Caiman kept as distinct cousins.)* |
| **Crow** | Alex's Mobs (`alexsmobs:crow`) | Fowl Play (`fowlplay:crow`) | `fowlplay.json5` | Alex's Mobs Crow supports taming & item gathering; Fowl Play keeps Raven (`ravenSpawnWeight: 2`) cleanly as a distinct cousin. |
| **Deer** | Primal (`primal:deer`) | Naturalist (`naturalist:deer`), WilderNature (`wildernature:deer`) | `naturalist-server.toml`, `wildernature-common.toml` | Primal adds 4 species (Fallow, Whitetail, Musk, Reindeer) with antlers for Dreamcatchers and custom fawn models. |
| **Dragonfly** | Critters & Companions (`crittersandcompanions:dragonfly`) | Naturalist (`naturalist:dragonfly`), Clutter: Bestiary (`clutterbestiary:dragonfly`) | `naturalist-server.toml`, `clutterbestiary_config.json` | Critters & Companions Dragonfly is tameable and equips Iron/Gold/Diamond/Netherite Dragonfly Armor. |
| **Duck** | Naturalist (`naturalist:duck`) | Fowl Play (`fowlplay:duck`), Hybrid Birds (`hybrid_birds:duck`) | `fowlplay.json5`, Datapack (`hybrid_birds`) | Naturalist Duck drops `naturalist:duck` meat/feathers cleanly with Farmer's Delight integration; Hybrid Birds' Turducken recipe is bridged to `naturalist:duck`. |
| **Eagle (Bald)** | Alex's Mobs (`alexsmobs:bald_eagle`) | Primal (`minecraft:frozen_peaks` Bald Eagle variant) | Datapack (`data/primal/tags/worldgen/biome/has_mob/eagle.json`) | Alex's Mobs Bald Eagle supports full Falconry (glove + hood); Primal keeps Golden, Harpy, and Philippine Eagles on mountain nests. |
| **Elephant** | Alex's Mobs (`alexsmobs:elephant`) | Naturalist (`naturalist:elephant`), WilderNature (`wildernature:elephant`) | `naturalist-server.toml`, `wildernature-common.toml` | Alex's Mobs Elephant can be tamed, equipped with chests/carpets, and fights hostile mobs; WilderNature commission repointed. |
| **Giraffe** | Naturalist (`naturalist:giraffe`) | WilderNature (`wildernature:giraffe`) | `wildernature-common.toml` | Naturalist Giraffe is rideable with a map/compass advancement and clean savanna ecosystem AI. |
| **Goose** | Fowl Play (`fowlplay:goose`) | Hybrid Birds (`hybrid_birds:goose`) | Datapack (`hybrid_birds`) | Fowl Play Goose runs in the separate `BIRDS` spawn cap with richer AI instead of competing with livestock in the `CREATURE` cap. |
| **Hedgehog** | Naturalist (`naturalist:hedgehog`) | WilderNature (`wildernature:hedgehog`) | `wildernature-common.toml` | Naturalist Hedgehog has 19 texture variants and cohesive Vanilla+ behavior. |
| **Hippo** | Naturalist (`naturalist:hippo`) | WilderNature (`wildernature:hippo`) | `wildernature-common.toml` | Naturalist Hippo has melon-feeding mechanics, swimming AI, and strong savanna/river integration. |
| **Jellyfish** | Naturalist (`naturalist:jellyfish`) | Clutter: Bestiary (`clutterbestiary:jellyfish`), Tide (ambient spawn) | `clutterbestiary_config.json`, Datapack (`tide`) | Naturalist Jellyfish has multiple color variants, bucket support, and slime drops. |
| **Koi Fish** | Critters & Companions (`crittersandcompanions:koi_fish`) | Clutter: Bestiary (`clutterbestiary:koi`) | `clutterbestiary_config.json` | Critters & Companions Koi grants Luck when kept in groups; Clutter's Koi was redundant. |
| **Komodo Dragon** | Alex's Mobs (`alexsmobs:komodo_dragon`) | Naturalist (`naturalist:komodo_dragon`) | `naturalist-server.toml` | Alex's Mobs Komodo Dragon is tameable, rideable, and drops Komodo Spit. |
| **Lion** | Primal (`primal:lion`) | Naturalist (`naturalist:lion`), WilderNature (`wildernature:lion` / `lioness`) | `naturalist-server.toml`, `wildernature-common.toml` | Primal Lions include mane/maneless pride variants plus Cave Lions in snowy biomes. |
| **Manta Ray / Ray** | Naturalist (`naturalist:ray`) | Clutter: Bestiary (`clutterbestiary:manta_ray`), Tide (ambient spawn) | `clutterbestiary_config.json`, Datapack (`tide`) | Naturalist Ray includes Stingray, Eagle Ray, and Mobula Ray variants cleanly; Tide Manta Ray remains fishable by rod. |
| **Penguin** | Friends&Foes (`friendsandfoes:penguin`) | Clutter: Bestiary (`clutterbestiary:emperor_penguin`), Fowl Play (`fowlplay:penguin`) | `clutterbestiary_config.json`, `fowlplay.json5` | Friends&Foes Penguin provides Mob Vote boat-speed buff and Penguin Feather (Potion of Gliding). |
| **Raccoon** | Alex's Mobs (`alexsmobs:raccoon`) | WilderNature (`wildernature:raccoon`) | `wildernature-common.toml` | Alex's Mobs Raccoon washes food in water, begs, and drops Raccoon Tails (Frontier Cap). |
| **Red Panda** | Critters & Companions (`crittersandcompanions:red_panda`) | Clutter: Bestiary (`clutterbestiary:red_panda`) | `clutterbestiary_config.json` | Critters & Companions Red Panda is tameable, scares Creepers, and sleeps on heads. |
| **Rhino** | Naturalist (`naturalist:rhino`) | Alex's Mobs (`alexsmobs:rhinoceros`) | `amc.json` | Naturalist Rhino fits the vanilla+ savanna/baseline cleanly without Alex's Mobs Potion-triggered charging clutter. |
| **Robin** | Fowl Play (`fowlplay:robin`) | Naturalist (`naturalist:bird` Robin variant) | Datapack (`data/naturalist/tags/worldgen/biome/has_robin.json`) | Fowl Play Robin runs in `AMBIENT_BIRDS` cap with realistic songbird AI, freeing vanilla `CREATURE` cap slots. |
| **Scorpion** | Naturalist (`naturalist:desert_scorpion`, `naturalist:jungle_scorpion`) | WilderNature (`wildernature:scorpion`) | `wildernature-common.toml` | Naturalist provides both Desert and Jungle Scorpions with Scorpion Poison Glands. |
| **Seagull / Gull** | Alex's Mobs (`alexsmobs:seagull`) | Fowl Play (`fowlplay:gull`), Hybrid Birds (`hybrid_birds:seagull`) | `fowlplay.json5`, Datapack (`hybrid_birds`) | Alex's Mobs Seagull steals food & locates buried treasure with treasure maps; Hybrid Birds keeps Puffin, Pelican, and Albatross as distinct seabirds. |
| **Sharks (All)** | Ben's Sharks (`benssharks:*`) + Alex's Mobs (`hammerhead_shark`, `frilled_shark`) | Naturalist (`great_white_shark`), Primal (`primal:shark`), Tide (`great_white_shark`, `bull_shark` ambient spawns) | `naturalist-server.toml`, `primal-common.toml`, Datapack (`tide`) | Ben's Sharks covers Great White, Bull, Tiger, Lemon, Blue, Mako, Nurse, Whale, Basking, Greenland, Bonnethead, Whitetip, Blacktip Reef, Cookiecutter, and Megalodon; `primal:shark_tooth` is bridged. |
| **Snail** | Naturalist (`naturalist:snail`) | Critters & Companions (`crittersandcompanions:snail`) | `crittersandcompanions-common.json5` | Naturalist Snail drops `naturalist:snail_shell` used for 18+ Shellstone building blocks and dye recipes. |
| **Snake** | Primal (`primal:snake`) + Alex's Mobs (`rattlesnake`, `anaconda`) | Naturalist (`naturalist:snake`) | `naturalist-server.toml` | Primal Snakes have 12+ variants, spawn inside hollow logs, and can be chested/carried; Alex's Mobs adds distinct Rattlesnake & Anaconda. |
| **Sparrow** | Fowl Play (`fowlplay:sparrow`) | Naturalist (`naturalist:bird` Sparrow variant) | `fowlplay.json5`, Datapack (`data/naturalist/tags/worldgen/biome/has_sparrow.json`) | Fowl Play Sparrow runs in `AMBIENT_BIRDS` cap (weight tuned `20 → 10`, max group `4`), freeing vanilla `CREATURE` cap slots. |
| **Tiger** | Naturalist (`naturalist:tiger`) | Alex's Mobs (`alexsmobs:tiger`) | `amc.json` | Naturalist Tiger includes standard, White Tiger, Leopard, and Black Panther variants with cleaner Vanilla+ AI. |
| **Turkey** | Naturalist (`naturalist:turkey`) | WilderNature (`wildernature:turkey`), Hybrid Birds (`hybrid_birds:turkey`) | `wildernature-common.toml`, Datapack (`hybrid_birds`) | Naturalist Turkey fits baseline wildlife cleanly and drops `naturalist:drumstick` (bridged to Hybrid Birds' Turducken recipe). |
| **Tide Ambient Fish** | Naturalist / Alex's Mobs | Tide ambient world spawns (`anglerfish`, `largemouth_bass`, `smallmouth_bass`, `catfish`, `manta_ray`, `luminescent_jellyfish`, `great_white_shark`, `bull_shark`) | Datapack (`tide`) | Prevents duplicate entities swimming alongside Naturalist/Alex's Mobs/Ben's Sharks while keeping **100% of Tide's fish catchable via fishing rods**. |

---

## 4. Distinct Biological Cousins Intentionally Kept

These share a broad category but are distinct species with different biomes, roles, or models — keeping them enriches the pack without feeling redundant:
- **Primal Bear** (Grizzly/Warm) + **Naturalist Black Bear** (distinct smaller forest bear)
- **Primal Crocodile** + **Naturalist Alligator** + **Alex's Mobs Caiman**
- **Primal Eagle** (Golden, Harpy, Philippine on peaks/savannas) + **Alex's Mobs Bald Eagle** (coniferous hills/groves, Falconry)
- **Primal Snake** + **Alex's Mobs Rattlesnake** (desert/badlands) + **Alex's Mobs Anaconda** (swamp/jungle water)
- **Naturalist Whale** + **Alex's Mobs Cachalot Whale** + **Alex's Mobs Orca**
- **Naturalist Ant** + **Alex's Mobs Leafcutter Ant** (fungus-farming colonies)
- **Alex's Mobs Hammerhead & Frilled Sharks** alongside **Ben's Sharks** (distinct species not in Ben's Sharks)

---

## 5. Non-Breaking Compatibility Bridges Added

### Crafting Recipe Bridges (`data/animal_deduplication/recipe/`)
1. **`alexsmobs_bear_fur_from_naturalist.json`**: `naturalist:fur` + `minecraft:honeycomb` → `2x alexsmobs:bear_fur` *(keeps Alex's Mobs Falconry Glove, Frontier Cap, and Bear Banner Pattern craftable)*
2. **`alexsmobs_crocodile_scute_from_primal.json`**: `primal:crocodile_scute` → `1x alexsmobs:crocodile_scute` *(keeps Alex's Mobs Crocodile Chestplate craftable)*
3. **`primal_shark_tooth_from_benssharks.json`**: `benssharks:shark_tooth` → `1x primal:shark_tooth` *(keeps Primal Chomp Traps, Conch Shells, Trident, Jaws Banner Pattern craftable)*
4. **`primal_shark_tooth_from_alexsmobs.json`**: `alexsmobs:shark_tooth` → `1x primal:shark_tooth` *(secondary shark tooth bridge)*
5. **`naturalist_azure_froglass.json`**: `minecraft:pearlescent_froglight` + 4× `minecraft:glass` → `4x naturalist:azure_froglass`
6. **`naturalist_verdant_froglass.json`**: `minecraft:verdant_froglight` + 4× `minecraft:glass` → `4x naturalist:verdant_froglass`
7. **`naturalist_crimson_froglass.json`**: `minecraft:ochre_froglight` + 4× `minecraft:glass` → `4x naturalist:crimson_froglass`
   *(Bridges 5–7 keep Naturalist Froglass & Froglass Panes obtainable without Naturalist Dragonflies.)*
8. **`primal_venison_to_strips.json`** (`farmersdelight:cutting`): `primal:venison` + knife → `2x farmerd_naturalist_compat:venison_strips` *(keeps Naturalist Delight's Venison Strips & Deer Jerky craftable from Primal Deer)*
9. **`hybrid_birds_turducken_from_naturalist.json`** (`minecraft:crafting_shapeless`): `naturalist:drumstick` + `naturalist:duck` + `minecraft:chicken` → `1x hybrid_birds:turducken` *(keeps Hybrid Birds' Turducken craftable without Hybrid Birds Ducks or Turkeys)*

---

## 5b. Protecting Useful Animal Spawns (`CREATURE` Mob Cap)

Minecraft's passive farm animals (cows, pigs, sheep, chickens, horses) share the **vanilla `CREATURE` mob cap**:
- **ServerCore `CREATURE` Cap Bump (`config/servercore/config.yml`):** Bumped `CREATURE` `mobcap` from `10` → **`15`** and lowered `spawn-interval` from `400` → **`300`** ticks so **Respawning Animals** and passive livestock respawns have breathing room in a 14-animal-mod world without adding noticeable TPS cost.
- **Fowl Play (`BIRDS` / `AMBIENT_BIRDS`):** Verified in bytecode (`FPEntityTypes.class`) to use its **own dedicated spawn categories** (`ambientBirdsSpawnCap: 12`, `birdsSpawnCap: 14`), so surviving Fowl Play birds **never** compete with cows/pigs/sheep/chickens for spawns. Moving Cardinal, Robin, and Sparrow off Naturalist (`CREATURE` category) onto Fowl Play actively **freed up** vanilla `CREATURE` slots.
- **Hybrid Birds (`CREATURE`):** Since Hybrid Birds uses `CREATURE`, all 4 overlapping species (`duck`, `goose`, `seagull`, `turkey`) were disabled (`neoforge:none`), and the 5 higher-weight surviving species (`albatross`, `guinea_fowl`, `pelican`, `puffin`, `rooster`) were lowered to **`weight: 2`** with tighter `maxCount` (`1–3`) alongside Swan (`weight: 1`) and Peacock (`weight: 2`) so decorative coastal/savanna birds add ambience without crowding out useful livestock.

---

## 5c. Wildlife Loot Table Upgrades (`data/*/loot_table/entities/`)

To make ambient and decorative wildlife rewarding when hunted — while leaving tiny songbirds (`cardinal`, `chickadee`, `robin`, `sparrow`, `shima_enaga`, `kiwi_bird`, `woodpecker`) as feather-only ambience and keeping `clutterbestiary:butterfly` non-lethal for cocoon breeding — **12 loot table overrides** were added inside `animal_deduplication/` (all with **Looting** scaling and **`furnace_smelt` when killed on fire** where cooked meat applies):

| Entity | Upgraded Drops | Rationale |
| :--- | :--- | :--- |
| **`fowlplay:goose`** | `1–2x hybrid_birds:goose` (smelts if burning) + `1–2x minecraft:feather` | Restores `hybrid_birds:goose` / `cooked_goose` after disabling Hybrid Birds' Goose so Fowl Play Geese are rewarding poultry. |
| **`hybrid_birds:swan`** | `1–2x hybrid_birds:goose` (smelts if burning) + `2–4x minecraft:feather` | Stock Swan dropped feathers only; matches large waterfowl drop expectations. |
| **`hybrid_birds:peacock`** | `1x minecraft:chicken` (smelts if burning) + `1–5x minecraft:feather` | Retains stock `1–5` feathers while adding poultry meat drop. |
| **`hybrid_birds:puffin`** | `1x hybrid_birds:puffin` (smelts if burning) + `0–2x minecraft:feather` | Adds Fire Aspect smelting and Looting support missing from the stock table. |
| **`hybrid_birds:guinea_fowl`** | `1x minecraft:chicken` (smelts if burning) + `0–2x minecraft:feather` | Adds Fire Aspect smelting and Looting support missing from the stock table. |
| **`clutterbestiary:coati`** | `1x naturalist:bushmeat` (smelts if burning) + `0–1x naturalist:fur` | Replaces empty (`[]`) stock loot table with forest/jungle fur + meat drops. |
| **`clutterbestiary:stoat`** | `0–1x naturalist:bushmeat` (smelts if burning) + `0–1x naturalist:fur` | Replaces empty (`[]`) stock loot table with early-game fur/leather craft material. |
| **`clutterbestiary:river_turtle`** | `1–2x minecraft:seagrass` + `30%` chance `minecraft:turtle_scute` | Replaces empty (`[]`) stock loot table cleanly without invalidating sea turtle breeding. |
| **`clutterbestiary:seahorse`** | `1x minecraft:kelp` + `25%` chance `minecraft:prismarine_crystals` | Replaces empty (`[]`) stock loot table with small aquatic reward. |
| **`wildernature:beaver`** | `1–3x minecraft:stick` (stock) + `0–1x naturalist:fur` | Adds pelt utility (`naturalist:fur`) alongside its stock stick drop. |
| **`wildernature:swift_fox`** | `1–3x minecraft:bone` (stock) + `0–1x naturalist:fur` | Adds pelt utility (`naturalist:fur`) alongside its stock bone drop. |
| **`naturalist:hippo`** | `1–5x minecraft:melon_slice` (stock) + `1–2x naturalist:hide` | Adds heavy hide (`naturalist:hide` → leather) so river hippos drop useful hide alongside melons. |

*(Hybrid Birds' `goose_egg`, `guinea_fowl_egg`, `peacock_egg`, `swan_egg` and `goose` / `puffin` / `turducken` raw & cooked meats are also bridged into `c:eggs`, `c:foods/*_meat`, `c:foods/*_chicken`, and `minecraft:meat` inside `food_unification/`.)*

### WilderNature Guild Commission Repointing (`data/wildernature/guild_commission/`)
- **`big_game_hunter.json`**: `wildernature:elephant` → `alexsmobs:elephant` *(reward: `wildernature:blunderbuss`)*
- **`boar_beneath_the_oaks.json`**: `wildernature:boar` → `naturalist:boar` *(reward: `wildernature:truffle_bag`)*
- **`horn_of_the_plains.json`**: `wildernature:bison` → `alexsmobs:bison` *(reward: `wildernature:bison_horn`)*

---

## 6. Files Modified & Created

### Native Config Files Edited (9)
- `minecraft/config/naturalist-server.toml`
- `minecraft/config/amc.json`
- `minecraft/config/primal-common.toml`
- `minecraft/config/wildernature-common.toml`
- `minecraft/config/clutter/clutterbestiary_config.json`
- `minecraft/config/crittersandcompanions-common.json5`
- `minecraft/config/adorablehamsterpets/worldgen.toml` (`spawnWeight = 10`, removed `minecraft:deep_dark`)
- `minecraft/config/fowlplay.json5` (`customChickenModel = false`, 5 overlaps zeroed, `ambientBirdsSpawnCap = 12`, `birdsSpawnCap = 14`, Sparrow `weight = 10`)
- `minecraft/config/servercore/config.yml` (`CREATURE` `mobcap = 15`, `spawn-interval = 300`)

### Moonlight Global Datapack (`47` Files Total)
- Root: `minecraft/moonlight-global-datapacks/animal_deduplication/`
  - `pack.mcmeta` (`pack_format: 48`)
  - `data/tide/neoforge/biome_modifier/*.json` (8 files set to `neoforge:none`)
  - `data/naturalist/tags/worldgen/biome/{has_bluejay,has_cardinal,has_robin,has_sparrow}.json` (`replace: true`, `values: []`)
  - `data/primal/tags/worldgen/biome/has_mob/eagle.json` (removed `minecraft:frozen_peaks`)
  - `data/hybrid_birds/neoforge/biome_modifier/*.json` (4 disabled via `neoforge:none`, 5 throttled to `weight: 2`)
  - `data/wildernature/guild_commission/{big_game_hunter,boar_beneath_the_oaks,horn_of_the_plains}.json` (3 files)
  - `data/animal_deduplication/recipe/*.json` (9 non-breaking compatibility bridges)
  - `data/*/loot_table/entities/*.json` (12 wildlife loot table upgrades)

---

## 7. How to Adjust or Revert Later

- **Swap a single animal between Naturalist / Primal / Alex's Mobs / WilderNature / Clutter / Critters:** Toggle its flag/weight in the corresponding `minecraft/config/*` file (e.g., set `tigerSpawnWeight` back to `30` in `amc.json` and `tiger_removed = true` in `naturalist-server.toml` if you prefer Alex's Mobs Tigers).
- **Re-enable a Tide ambient mob:** Delete that specific `.json` file inside `minecraft/moonlight-global-datapacks/animal_deduplication/data/tide/neoforge/biome_modifier/`.
- **Existing worlds:** No world saves existed in `minecraft/saves/` at the time of configuration, so new worlds will generate cleanly with zero duplicate spawns from day one.
