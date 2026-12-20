# Barry Cooked — Agent Maintenance & Modpack Rules

Baseline: **Minecraft `1.21.1` / NeoForge `21.1.268`** managed in **PrismLauncher** (`minecraft/`) and synced to Packwiz (`pack/`). Follow these rules whenever adding, updating, removing, or configuring mods, configs, resource packs, shaders, or datapacks.

---

## 1. Source of Truth, Sync & Git Rules

- **Edit `minecraft/` only:** Never hand-edit `pack/` (`pack.toml`, `index.toml`, `pack/config/`, `pack/moonlight-global-datapacks/`, or `pack/patchouli_books/`) or `docs/MODLIST.md`; `scripts/sync_from_prism.py` mirrors `minecraft/` into `pack/` and regenerates `docs/MODLIST.md` via `scripts/generate_modlist.py`.
- **Track every edited config/folder:** Any new config path customized under `minecraft/` must be added to `tracked-configs.txt` (relative to `minecraft/`).
- **Personal player configs stay untouched:** Never overwrite `minecraft/config/DistantHorizons.toml` or `minecraft/config/iris.properties`. First-launch defaults for new players (`options.txt`, keybinds, resource pack order, `emi.css`, Xaero/IPN/DH/Iris defaults) go in `minecraft/config/yosbr/`.
- **Gitignore allowlist:** `.gitignore` uses `/*`. Any new root-level file tracked in Git must be explicitly allowlisted (`!filename`) in `.gitignore`.
- **Windows Python & PowerShell rules:** Always run `C:\Users\barry\AppData\Local\Python\bin\python.exe` (bare `python` hits a broken WindowsApps stub). Pipe multi-line Python checks via `@' ... '@ | & 'C:\Users\barry\AppData\Local\Python\bin\python.exe' -`.
- **Never commit or push unless asked:** Sync with `--no-git`:
  ```powershell
  C:\Users\barry\AppData\Local\Python\bin\python.exe scripts\sync_from_prism.py --no-git
  ```
  Barry commits and pushes via `Publish-Pack.bat`; provide a concise one-line commit message when requested.

---

## 2. Moonlight Global Datapacks (`minecraft/moonlight-global-datapacks/`, `pack_format: 48`)

All cross-mod data fixes and progression overrides go into these 15 tracked datapacks (avoid `kubejs` or redundant extra packs):
1. **`animal_deduplication/`:** Biome modifiers (`neoforge:none`), spawn biome tags, WilderNature guild commissions, drop-bridge crafting/cutting recipes, and wildlife loot upgrades.
2. **`food_unification/`:** Additive (`"replace": false`) `c:` / mod item tags, crop deduplication (biome modifiers, abandoned field overrides, loot-modifier disabling, progression bridges), Overworld `tall_grass` curated seed drops (`minecraft:blocks/tall_grass` + `food_unification:blocks/tall_grass_seeds`), and recipe overrides for crops, dairy, salt, eggs, meat, and seafood.
3. **`waystones_balance/`:** `neoforge:false` recipe overrides keeping Waystones & Sharestones discovery-only.
4. **`pack_cohesion/`:** Biofuel/fermentable tags, Serene Seasons crop tags, vanilla anti-grind loot tables, one-time pre-loaded 7-book starter Eccentric Tome advancement + loot table plus `barry_cooked_guide` crafting recipe (`Book + Stick`), one-time `playersSleepingPercentage 50` gamerule, `#hapi:net_catchable` (`"required": false`), `#c:hidden_from_recipe_viewers`, and Terralith toast suppression (`terralith:toast`).
5. **`quest_triggers/`:** Silent hidden FTB Quests advancement triggers (starting with `67` `quest_triggers:tame/*` taming/retroactive-credit advancements).
6. **`create_balance/`:** Create progression milestones (`createdieselgenerators:{hammer,wire_cutters}` & `silentgear:iron_rod` disable overrides + shaped `create:{,red_}sand_paper` collision fixes).
7. **`create_refined_storage/`:** Create 6 progression recipes for `refinedstorage` (`silicon` Milling, Heated Mixing alloys, Compacting `processor_binding`, Sequenced Assembly processors on `processor_binding` [`Redstone → Polished Rose Quartz → Electron Tube`] & `machine_casing` on `brass_casing`, Deploying cores, Vault/Display/Crafter/Redstone Link machines, Mechanical Crafting `controller`, and `2× #c:plates/brass` `upgrade`) and `extrastorage` (Sequenced Assembly `raw_neural_processor` on `precision_mechanism`).
8. **`create_immersive_aircraft/`:** Create-integrated `immersive_aircraft` and `man_of_many_planes` aircraft recipes (adapted from `nicky__21`).
9. **`create_mob_lassos/`:** Create-tiered 3×3 progression overrides for `moblassos`.
10. **`create_modular_routers/`:** Create 6 Brass-Age Sequenced Assembly, Deploying, and Redstone Link/Electron Tube overrides for `modularrouters`.
11. **`create_compasses/`:** Create 6 progression overrides for `naturescompass` (Brass + Polished Rose Quartz) and `explorerscompass` (Mechanical Crafting + Precision Mechanism).
12. **`create_sophisticated/`:** Create 6 automation & upgrade tier overrides for `sophisticatedstorage` (`controller`, `storage_link`, `storage_io/input/output`, `upgrade_base`, `advanced_{pickup,magnet}_upgrade`) and `sophisticatedbackpacks` (`upgrade_base`, `advanced_{pickup,magnet}_upgrade`).
13. **`create_small_ships/`:** Create 6 ship fittings and naval ordnance overrides (`cotton_sails`, `cannon`, Compacting `cannon_ball`, Sequenced Assembly `copper_plating` & `iron_scantlings`) for `smallships`.
14. **`create_silent_gear/`:** Additive Create 6 Crushing Wheel (5 ores + 2 raw ores) and Heated/Superheated Mechanical Mixer (4 alloys) compatibility for `silentgear`.
15. **`create_ore_compat/`:** Additive Create 6 Crushing Wheel compatibility for `meadow` Alpine Ores (`9` ores).

---

## 3. Checklist When Adding or Updating Mods

**Always audit new and updated mods for duplicates across entities, crops/seeds, materials/blocks, particles, and EMI/JEI tabs before finishing.**

### Deduplication Terminology & Retired Contract
Use these exact terms across requests, docs, and audits:
- **Canonical (`canonical` item / entity / crop):** The single decided-upon owner kept active in the pack (worldgen, natural spawns, loot, and visible in EMI/JEI).
- **Retired (`retired` item / entity / crop):** A deduplicated duplicate replaced by a Canonical owner. Every Retired entry must satisfy the **Retired Contract**:
  1. **No new generation/spawns (and Canonical block drops):** Worldgen, natural spawns, abandoned fields, grass loot modifiers, and crafting recipes that *output* the Retired item are disabled (`neoforge:none`, `neoforge:false`, or `0` weight), and any Retired crop/wild-plant block loot tables are overridden so already-placed Retired plants drop Canonical seeds/crops/wild blocks when broken.
  2. **Hidden from recipe viewers:** Added to `pack_cohesion/data/c/tags/item/hidden_from_recipe_viewers.json` (`"required": false`) — including spawn eggs for Retired entities — so Retired variants behave as if they don't exist.
  3. **Full functional parity:** Additive (`"replace": false`) `#c:` tags + recipe overrides (including hardcoded Canonical recipes across crafting, cooking, cutting, milling, haunting, compacting, aging, and storage blocks/crates) ensure existing Retired items work identically to the Canonical item.
  4. **1:1 migration bridges:** Add 1:1 shapeless conversions in `food_unification/` (or `animal_deduplication/`) from Retired seeds/bulbs (and non-colliding Retired crop items) to the Canonical item.
  5. **System repointing:** Repoint mod progression hooks (Guild Commissions, Bounty Board `bounty_huntable` tags, entity hunt targets, cross-mod bridges) from Retired IDs to Canonical IDs.
- **Steer toward Canonical / Retired definitions:** When the user expresses deduplication intent informally (e.g., *"the decided-upon crop/animal"*, *"the default one"*, *"the duplicate/disabled version"*, *"make it work like the real one"*, or *"make it act like it doesn't exist"*), explicitly adopt and restate their decision using **Canonical** and **Retired**, confirm which owner is Canonical if ambiguous, and apply all 5 requirements of the **Retired Contract** by default unless the user explicitly asks to skip a step.

### A. Guidebooks & Pre-Loaded Starter Eccentric Tome
- **Whitelist manuals:** Add read-only guidebooks/manuals from new mods to `items` in `minecraft/config/eccentrictome-common.toml` (and add mod ID mappings under `aliases` for addons of existing tome mods, like Ars Nouveau). Never whitelist functional item-holding books (e.g., `silentgear:blueprint_book`).
- **Centralize first-join overworld books:** If a new mod gives players a loose book on first world join:
  1. Disable its loose starter-book flag in the mod's config and track that config in `tracked-configs.txt`.
  2. Add that book (preserving required data components like `"patchouli:book"`) to `pack_cohesion/data/pack_cohesion/loot_table/starter_eccentric_tome.json`.
- **Keep dimension-entry / functional kits separate:** Leave dimension-entry welcome loot (e.g., Aether's Book of Lore + Golden Parachute) and non-manual starter kits (e.g., `silentgear` starter blueprints) in their native triggers.
- **Maintain `Barry Cooked Field Guide` (`minecraft/patchouli_books/barry_cooked_guide/`):** Whenever adding or changing default keybinds, major mod controls, or core pack rules, update the corresponding entry in `minecraft/patchouli_books/barry_cooked_guide/en_us/entries/` using Patchouli's dynamic `$(k:<key_name>)` macros so players always see live keybinds.
- **Maintain FTB Quests (`quests/` → `minecraft/config/ftbquests/quests/`):** Authoritative quest definitions live as declarative YAML under top-level `quests/<group>/` (`group.yaml` + one YAML per chapter, including inline `banner:` and `trigger:` specs). Shared build/banner/validation logic lives in `scripts/packlib/` (`pyproject.toml` + `.venv` via `uv`). Run `.\.venv\Scripts\python.exe scripts\build_quests.py` (or `uv run scripts/build_quests.py`) to compile all chapters, pixel-art `ChapterImage` banners into `barry_cooked_resources`, `quest_triggers/` silent advancements, and `lang/en_us.snbt`, and automatically run `scripts/validate_quests.py`. Use **Canonical** species/items only (zero Retired IDs) and keep 16-char uppercase hex IDs `< 0x7FFFFFFFFFFFFFFF` (compiled output under `minecraft/config/ftbquests/quests/` is synced to `pack/config/ftbquests/quests/`; per-world progress stays in `saves/<world>/ftbquests/`).

### B. Animal & Aquatic Deduplication Priorities
Check every new entity against all active animal/aquatic mods and enforce the pack priority hierarchy:
1. **Primal:** `bear` (except Black Bear), `lion`, `deer`, `crocodile`, `snake`, `cassowary`, Golden/Harpy/Philippine Eagles.
2. **Alex's Mobs:** `bald_eagle`, `bison`, `blobfish`, `blue_jay`, `catfish`, `crow`, `elephant`, `flying_fish`, `frilled_shark`, `hammerhead_shark`, `giant_squid`, `komodo_dragon`, `lobster`, `orca`, `raccoon`, `rhinoceros`, `seagull`, `tiger`.
3. **Hybrid Aquatic:** Reef/coastal/river/trench ecosystem — owns `anglerfish`, `giant_isopod`, `jellyfish`, `lionfish`, `manta_ray`, `stingray`, `piranha`, `seahorse`, `starfish`, + unique reef/deep fish & 7 unique sharks (`goblin`, `hound`, `lantern`, `sand_tiger`, `sixgill`, `sleeper`, `thresher`). Disable overlapping biome modifiers for species owned above.
4. **Ben's Sharks:** Classic sharks (`greatwhiteshark`, `bull_shark`, `basking_shark`, `whale_shark`, `tiger_shark`, `megalodon`, etc.) & `barracuda`.
5. **Specialists:** `Friends&Foes` (`crab`, `penguin`), `Critters & Companions` (`otter`, `red_panda`, `koi_fish`, `dragonfly`), `Fowl Play` (`cardinal`, `robin`, `sparrow`, `goose` via dedicated `AMBIENT_BIRDS` / `BIRDS` caps), `WilderNature` (`beaver`), `Clutter: Bestiary` (`butterfly` for Elytra Shards).
6. **Naturalist:** Vanilla+ land baseline (`black_bear`, `alligator`, `boar`, `capybara`, `duck`, `giraffe`, `hedgehog`, `hippo`, `desert_scorpion`, `jungle_scorpion`, `snail`, `turkey`, `whale`, etc.).
7. **Tide:** Rod-first progression — disable ambient world spawns for any species present in the world via another mod, while keeping Tide's fishing catches intact.
- **Bridge & Balance:** Bridge any stranded drops/recipes (`animal_deduplication/data/animal_deduplication/recipe/`), repoint affected `wildernature:guild_commission` targets, upgrade larger empty-drop wildlife loot tables (with Fire Aspect smelting + Looting), keep `#hapi:net_catchable` (`pack_cohesion/`, using `"required": false`) updated for small aquatic/critter/bird entities, and verify weights against `config/servercore/config.yml` (`CREATURE: 22`, `WATER_AMBIENT: 28`, `WATER_CREATURE: 8`).

### C. Materials, Copycats & AlmostUnified
- **Explicit priorities only:** Keep `mod_priorities` in `minecraft/config/almostunified/unification/materials.json` ordered (`minecraft > create > create_new_age > createdieselgenerators > createaddition > createdeco > createcasing > silentgear`). Never rely on alphabetical fallback for overlapping ingots, plates, rods, wires, or dusts.
- **Preserve intentional variants:** Keep `c:rods/wooden` (`aether:skyroot_stick`, `silentgear:netherwood_stick`) and crop crates vs burlap bags (`c:storage_blocks/{beetroot,carrot,onion,potato,tomato}`) in `ignored_tags`.
- **Single copycat owner:** **Create: Copycats+** owns copycats; disable competing copycat feature flags in other Create addons (like `create_connected-common.toml`).

### D. Crops, Food, Salt, Seafood, Biofuels & Seasons
- **Crop & seed deduplication:** Enforce canonical pack crop owners whenever a new mod adds crops, seeds, or wild plants:
  - **Farmer's Delight:** `tomato`, `onion`, `cabbage`, `rice`, wild vanilla `beetroot`/`carrot`/`potato`.
  - **Cultural Delights:** `corn`, `cucumber`, `eggplant`, `beans`, `avocado`, `lemon`, `mint`.
  - **Supplementaries:** `flax`.
  - **Adorable Hamster Pets:** `sunflower_seeds`, `green_beans`.
  - **Farm & Charm:** `barley`, `oat`, `lettuce`, `strawberry`, `emmer`, `nettle`, `ribwort`.
  - For overlapping duplicates: follow the **Retired Contract** above — disable worldgen (`neoforge:none`), remove from `abandoned_field_*` configured features, and zero grass loot modifiers (`random_chance: 0.0`); override Retired crop/wild-plant block loot tables to drop Canonical seeds/crops; add 1:1 shapeless seed/bulb (and non-colliding Retired crop) conversion recipes in `food_unification/data/food_unification/recipe/` to the Canonical item; cross-tag existing items via additive `"replace": false` `#c:` tags and override hardcoded Canonical/mod recipes to `#c:crops/*` / `#c:seeds/*` so Retired products work identically to Canonical ones; and hide all Retired items in `pack_cohesion/data/c/tags/item/hidden_from_recipe_viewers.json` (`"required": false`).
- **Additive tags only:** Put cross-mod bridges (`"replace": false`) in `food_unification/` (`c:salt`, `c:salts`, `c:dusts/salt`, dairy, dough/flour, crops, eggs, meats, `c:foods/raw_*` & `cooked_*`).
- **Fix hardcoded recipes:** If a new food mod hardcodes its own salt, milk, cheese, crop, or egg instead of a tag, override those recipes to accept `#c:*` tags.
- **Fuel & seasons:** Register new fermentable crops/fruits in `pack_cohesion/` under `#createdieselgenerators:fermentable` and Serene Seasons `spring/summer/autumn/winter_crops` tags (`out_of_season_crop_behavior = 0`).
- **Tall grass seed pool:** Keep `food_unification`'s Overworld `tall_grass` seed pool limited to common temperate staples (`wheat`, `barley`, `oat`, Canonical `flax`, `beetroot`), leaving `short_grass` wheat-only, specialty/regional crops exploration-gated, and the non-Overworld fallback intact (so Aether's `remove_seeds` modifier still applies cleanly).

### E. Progression, Tools, EMI & Client Polish
- **Progression invariants:** Keep Waystones discovery-only (`waystones_balance/` + `everycomp-entries.toml`), total max health capped at **21 hearts** (`10` base + `6` Spice of Life + `5` Aether), RSInfinityBooster power-gated (`512` / `2048` FE/t), Mobile Packages Robo-Bees capped (`256` blocks), `createdieselgenerators:{hammer,wire_cutters}` and `silentgear:iron_rod` disabled so the Mechanical Press & Rolling Mill stay Create's starting sheet/rod/wire milestones, and Create progression recipes maintained in `create_refined_storage/`, `create_immersive_aircraft/`, `create_mob_lassos/`, `create_modular_routers/`, `create_compasses/`, `create_sophisticated/`, and `create_small_ships/`.
- **EMI & viewer deduplication:** `EMI Ores` owns ore/geode generation (`config/jei_biome/features.toml` keeps `show_mob_spawns=true` with all block/ore pages disabled; never track the runtime cache `config/jei_biome/biome_blocks.json`); `EMI Loot` keeps `parseBlockLoot = false`. Hide noisy or overlapping EMI tabs in `minecraft/resourcepacks/barry_cooked_resources/assets/emi/recipe/filters/barry_cooked_filters.json` (keeping `emi:tag` enabled so clicking cycling tag slots opens the valid-item grid while keeping `minecraft:tag_recipes/{block,item,fluid}` hidden) and hide retired/untextured items in `#c:hidden_from_recipe_viewers`.
- **Tree felling:** Add any new modded saw/paxel/special axe tools to `config/fallingtrees/common.json`.
- **IPN integration hints:** Prefer `"hide": true` plus off-screen offsets (`"horizontalOffset": 10000, "top": -10000, "bottom": 10000`, since IPN `2.2.5` only checks `hide` on `PROFILE_SELECTOR`) over `"ignore": true` on storage screens (`sophisticated.json`) so bidirectional Shift+click-and-drag stays working.
- **Keybinds, Windows safety & Tide stacking:** Never bind `Alt + Left-Click` (window drag) or `Alt + Space` (Windows window menu); keep IPN slot locking on `LEFT_CONTROL` (`yosbr/config/inventoryprofilesnext/inventoryprofiles.json`), EMI Recipe Tree on `T` (`yosbr/config/emi.css`), and Tide `items.fishItemSizes = "IN_JOURNAL"` (`config/tide/tide_server.json`, so caught fish stack while keeping journal records).
- **Particles, resource packs & UI hygiene:** `Particular` owns water/splash/spore overlaps; `Subtle Effects` owns other ambient particles; `barry_cooked_resources/assets/minecraft/sounds.json` trims Nether portal ambient sound (`volume: 0.15`, `attenuation_distance: 5`). Disable debug overlays, update checker nags, and intrusive HUD notification bells in new mod configs. Verify new or updated resource packs against `1.21.1` (`pack_format: 34`) model compatibility (avoiding `1.21.4+` releases that drop `"parent": "builtin/entity"` / `"overrides"`). Keep keybinds and the **16-pack + `barry_cooked_resources`** resource priority order synced between `minecraft/options.txt` and `minecraft/config/yosbr/options.txt` (keeping `FreshAnimations` strictly below `FA+All_Extensions` and `FA+Player`), and preserve YOSBR/Prism performance defaults (Complementary `LOW` with shadows `OFF`, DH `128`/`LOW`, EMF `animationLODDistance = 12`, Xaero Vanilla colors with `arrow_color = 4` purple, and `2–8 GB` import-zip RAM).

---

## 4. Validation & Documentation Before Finishing

1. **Validate all edits:** Parse modified TOML (`tomllib`) and JSON (`json.load`) files, verify non-tag/non-vanilla datapack override paths match exact paths inside `minecraft/mods/*.jar`, confirm referenced item/block IDs exist, check any `$(k:...)` macros in `minecraft/patchouli_books/barry_cooked_guide/` against `minecraft/options.txt`, and check for duplicate or conflicting `key_*` entries when editing `options.txt` / `yosbr/options.txt`.
2. **Keep docs concise & accurate:** Update `README.md` and relevant files under `docs/` (`CUSTOMIZATIONS.md`, `BALANCE_AND_UNIFICATION.md`, `WORLDGEN_AND_CLIENT_DEFAULTS.md`, `ANIMAL_DEDUPLICATION_REPORT.md`, `docs/README.md`) with verified counts only (`docs/MODLIST.md` is auto-generated by `sync_from_prism.py`; never hand-edit it).
3. **Sync:** Run `C:\Users\barry\AppData\Local\Python\bin\python.exe scripts\sync_from_prism.py --no-git` and confirm `0` skipped mods, resource packs, shader packs, or tracked config entries.
