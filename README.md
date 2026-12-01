# Barry Cooked Modpack

**Minecraft:** `1.21.1`  
**Mod Loader:** NeoForge `21.1.268`  
**Contents:** `234` mods, `11` resource packs, `3` shader packs  
**Management:** 100% **PrismLauncher GUI** + whitelist Git tracking (no `.jar` or `.zip` binaries stored in Git) + **YOSBR** default client overlay + **`.mrpack`** export for easy sharing.

---

## 1. Pack Pillars

- **Tech, Logistics & Magic:** Create `6.0.10` (+ Crafts & Additions, Connected, Deco, Hypertube, Enchantment Industry, Dragons Plus, Central Kitchen, Slice & Dice, Steam 'n' Rails / Railways, Pipe Organs, Bits 'n' Bobs, Ornithopter Glider), Immersive Engineering, Refined Storage 2 (+ ExtraStorage, Cable Tiers, Quartz Arsenal, Curios Integration, Refined Delight), Ars Nouveau (+ Ars Elemental, Ars Creo, Ars Technica, Ars Delight), Silent Gear + Silent's Gems.
- **Farming, Cooking & Cozy Building:** Farmer's Delight (+ Ocean's Delight, End's Delight, Cultural Delights, Display Delight, Alex's Mobs Continued Delight, Naturalist Delight), the full `[Let's Do]` suite (Bakery, Beachparty, Brewery, Camping, Candlelight, Farm & Charm, HerbalBrews, Meadow, Vinery, WilderNature, Hands On!), Handcrafted, Another Furniture (trimmed via Every Compat), Macaw's structural mods (Bridges, Doors, Fences, Lights, Paintings, Paths, Roofs, Stairs, Trapdoors, Windows), Chimes, Fairy Lights, Comforts, Ribbits, Adorable Hamster Pets, Doggy Talents Next.
- **Worldgen, Dimensions & Adventure:** Terralith, Tectonic, StreamsReflowing, NeoReef Redux, Incendium (Nether), Nullscape (End), Deeper and Darker (The Otherside), ChoiceTheorem's Overhauled Village, Towns & Towers, Structory, all YUNG's Better structures, Mowzie's Mobs, L_Ender's Cataclysm (+ Mowzie's Cataclysm compat), Corpse (+ Curios Compat), Carry On, Waystones, Xaero's Minimap & World Map.
- **Deduplicated Wildlife & Fishing:** Naturalist baseline + Primal + Alex's Mobs + Critters & Companions + Friends&Foes + Clutter: Bestiary + WilderNature + Ben's Sharks + Tide, with overlapping spawns cleanly deduplicated and bridged (see [`ANIMAL_DEDUPLICATION_REPORT.md`](ANIMAL_DEDUPLICATION_REPORT.md)).
- **Visuals & Performance:** Sodium + Iris (`ComplementaryReimagined_r5.10.zip` default), Distant Horizons `3.3.3`, Colorwheel, Continuity, Entity Model/Texture Features (Fresh Animations), AmbientSounds 6, Sound Physics Remastered, Eating Animation, Beautiful Enchanted Books, Lithium, ModernFix, FerriteCore, ImmediatelyFast, BadOptimizations, EntityCulling, MoreCulling, ScalableLux, C2ME.

---

## 2. Customization Overlay Index (What This Pack Customizes)

Thanks to the whitelist [`.gitignore`](.gitignore), **only** PrismLauncher's `.pw.toml` download manifests, documentation, and your intentional customizations are tracked in Git—every untouched mod generates its default config cleanly on first launch.

### Tracked Gameplay Configs (`minecraft/config/`)
| File | What Was Customized |
| :--- | :--- |
| `minecraft/config/naturalist-server.toml` | Disabled 12 overlapping baseline spawns (`bear`, `blobfish`, `butterfly`, `catfish`, `crab`, `deer`, `dragonfly`, `elephant`, `great_white_shark`, `komodo_dragon`, `lion`, `snake`); kept `black_bear` and 35+ unique/best mobs. |
| `minecraft/config/amc.json` | Zeroed `grizzlyBearSpawnWeight`, `crocodileSpawnWeight`, `rhinocerosSpawnWeight`, and `tigerSpawnWeight`. |
| `minecraft/config/primal-common.toml` | Disabled `enableSingleSharkSpawn` and `enableSharkGroupSpawn` in favor of Ben's Sharks + Alex's Mobs Hammerhead/Frilled Sharks. |
| `minecraft/config/wildernature-common.toml` | Zeroed 12 overlapping spawn weights (`scorpion`, `giraffe`, `deer`, `raccoon`, `boar`, `bison`, `turkey`, `cassowary`, `hedgehog`, `hippo`, `elephant`, `lion`); kept Beaver, Dog, Minisheep, Squirrel, Swift Fox, and Termite mounds. |
| `minecraft/config/clutter/clutterbestiary_config.json` | Disabled 9 overlapping spawns (`beaver`, `capybara`, `crocodile`, `dragonfly`, `emperor_penguin`, `jellyfish`, `koi`, `manta_ray`, `red_panda`); kept Butterfly (for Butterfly Elytras), Kiwi Bird, and unique creatures. |
| `minecraft/config/crittersandcompanions-common.json5` | Emptied `snail` spawns (`snail: []`) in favor of Naturalist Snail (`snail_shell` / Shellstone); kept Dragonfly, Red Panda, Koi Fish, etc. |
| `minecraft/config/everycomp-entries.toml` | Under `[entries.wood_type.another_furniture]`, disabled modded-wood `bench`, `chair`, `table`, `drawer`, `shelf` (covered by Handcrafted) and `shutter` (covered by Macaw's Windows), while keeping `flower_box = true` and all base Another Furniture items intact. |

### YOSBR Default Client Overlay (`minecraft/config/yosbr/`)
`yosbr-neo` applies these defaults **only on first launch** if a file is missing, so updates never overwrite personal keybinds, volume, FOV, or shader choices:
- `minecraft/config/yosbr/options.txt` — Pre-orders `resourcePacks` and `incompatibleResourcePacks` (including `vinery:bushy_leaves`, Meadow's `betterleaves` & `connectedtexturesupport`, `eatinganimations_compat`, and all 11 resource packs) without locking personal settings.
- `minecraft/config/yosbr/config/iris.properties` — Enables shaders by default with `shaderPack=ComplementaryReimagined_r5.10.zip`.
- `minecraft/config/yosbr/config/DistantHorizons.toml` — Ships tuned Distant Horizons defaults.

### Moonlight Global Datapack (`minecraft/moonlight-global-datapacks/animal_deduplication/`)
Contains `22` files total (detailed in [`ANIMAL_DEDUPLICATION_REPORT.md`](ANIMAL_DEDUPLICATION_REPORT.md)):
- `8` Tide ambient-spawn disables (`neoforge:none`, keeping all fish catchable by Tide fishing rods).
- `2` surgical biome-tag overrides (`naturalist:has_bluejay` emptied for Alex's Mobs Blue Jay; `primal:has_mob/eagle` removes `minecraft:frozen_peaks` Bald Eagle for Alex's Mobs Falconry while keeping Golden, Harpy, and Philippine Eagles).
- `3` WilderNature Guild Commission repoints (`big_game_hunter` → `alexsmobs:elephant`, `boar_beneath_the_oaks` → `naturalist:boar`, `horn_of_the_plains` → `alexsmobs:bison`).
- `8` non-breaking crafting/cutting recipe bridges (`alexsmobs:bear_fur`, `alexsmobs:crocodile_scute`, `primal:shark_tooth` ×2, Naturalist Froglass ×3, and `primal:venison` → `farmerd_naturalist_compat:venison_strips`).

### Resource Pack Load Order (Bottom → Top Priority in `yosbr/options.txt`)
1. `vanilla`, `mod_resources`, `eatinganimations_compat`, `moonlight:merged_pack`, `vinery:bushy_leaves`, `mod/meadow:resourcepacks/betterleaves`, `mod/meadow:resourcepacks/connectedtexturesupport`
2. `Stay True 1.21.5.zip` → `GEO - ST - v1.4.0.zip` → `Stay True x §7Better§bOres§93D§0.zip`
3. `crops-3d(2).zip`
4. `Low Fire.zip` → `Low Shield.zip`
5. `MandalasGUI+Dakmode_1.21.6_v2.1.zip` → `mandala_utopia_1.21-1.21.1-0.12.zip`
6. `FreshAnimations_v1.11.2_1.20+.zip` → `FA+All_Extensions-v1.10.1.zip` → `FA+Player-v1.1.zip`

### Veinminer Enchantment Mode
- Confirmed active via `veinminer-enchant-2.14.0+1.21.1.jar` and `minecraft/config/Veinminer/settings.json` (`"minEnchantLevel": 1`, `"needCorrectTool": true`).

---

## 3. Managing & Version-Controlling the Pack in PrismLauncher

1. **Add, remove, or update mods/packs normally inside PrismLauncher.** PrismLauncher automatically updates `mmc-pack.json` and the `.pw.toml` files inside `.index/` / `shaderpacks/`.
2. **If you customize a new mod config file:** Add `!minecraft/config/<filename>` to [`.gitignore`](.gitignore) so Git tracks it (only customized configs appear in your Git history).
3. **If you change resource pack order or shader defaults:** Update `minecraft/config/yosbr/options.txt` or `minecraft/config/yosbr/config/iris.properties` to match.
4. **Commit & push changes:**
   ```powershell
   git add .
   git commit -m "Describe your pack change"
   git push
   ```
   *(Or use GitHub Desktop pointed at this instance folder.)*

---

## 4. Exporting a `.mrpack` to Share (1-Click PrismLauncher Import)

1. In PrismLauncher, right-click **Barry Cooked → Export → Modrinth Pack (`.mrpack`)**.
2. **Make sure these are included (checked):**
   - `minecraft/config/` (especially the 7 customized configs and `minecraft/config/yosbr/`)
   - `minecraft/moonlight-global-datapacks/`
   - `minecraft/icon.png`
3. **Uncheck personal/runtime folders before exporting:**
   - `saves/`, `logs/`, `crash-reports/`, `xaero/`, `.cache/`, `.mixin.out/`, `dynamic-resource-pack-cache/`, `Distant_Horizons_server_data/`
   - **`minecraft/options.txt`** *(unchecking `options.txt` lets YOSBR apply the clean pack defaults on first launch without copying your personal keybinds or volume!)*
4. **On the recipient's PC:** Drag and drop the `.mrpack` file into PrismLauncher → click **OK** → set **Maximum memory allocation** to `8192 MiB` (Java settings) → click **Play**.
