# Barry Cooked — Future Ideas & Watchlist

Park here any progression tweaks, cross-mod integrations, or upstream mod fixes we may revisit later without cluttering the live pack.

---

## 1. Cross-Mod Progression Ideas

- **Mob Lassos — Mechanical Crafter & Tech-Magic Fusion *(deferred from current 3×3 Create ladder)*:**
  - Move `moblassos:diamond_lasso` (unlimited hold timer) from a 3×3 Crafting Table recipe into a **Create Mechanical Crafter** (`create:mechanical_crafting`) recipe as a mid-late factory milestone.
  - Weave **Ars Nouveau** magic components (`ars_nouveau:source_gem`, `ars_nouveau:conjuration_essence`, or `ars_nouveau:manipulation_essence`) into higher lasso tiers (`Emerald`, `Hostile`, and/or `Diamond`) to create a Create + Ars Nouveau tech-magic fusion loop.
  - Keep `moblassos:golden_lasso` at Early Create (`create:golden_sheet` + `#c:ropes`) so cozy/exploration players aren't gated behind late automation or magic.

---

## 2. Upstream Fixes & PR Ideas to Watch

- **Just Enough Breeding (`1.21.1` NeoForge):** Update to the upstream release once `BGW-10/JustEnoughBreeding` PR (`fix/entity-cache-emf-animations`, commit `8eeb4c2d`) is merged and published on Modrinth/CurseForge to fix EMF/Fresh Animations jitter and 20 Hz `tickCount` flicker in EMI.
- **ETF/EMF (`FA+All_Extensions` GUI Sheep Dye Preview):** Watch for ETF/EMF updates that evaluate `colors.*` random-texture swaps on custom CEM submodel textures inside `InventoryScreen.renderEntityInInventory` GUI renders.
- **Stone Zone (`Create Deco` Brick Roofs / Macaw's Roofs):** No existing issues or PRs exist on `MehVahdJukaar/StoneZone` for `createdeco` or `BrickType` (closest open request is `#218` for Blue Nether Bricks). Open an issue first to check whether the maintainer prefers registering Create Deco's 8 brick palettes (`blue`, `dean`, `dusk`, `pearl`, `red`, `scarlet`, `umber`, `verdant`) via `CompatStoneType` or a new `BrickTypeRegistry` (modeled on `MudTypeRegistry`), then submit a PR so `MacawRoofsModule` (and Macaw's Bridges/Fences) generate Create Deco brick variants automatically.

---

## 3. Next Fresh World Cleanups

- **Remove `Fish of Thieves` (`fish_of_thieves`) completely:** Currently kept installed with all `10` fake fish species, shoals, Tide rod catches/journal entries, and EMI entries disabled via datapacks (`animal_deduplication/`, `pack_cohesion/`, `tide/tide_server.json`) so existing worlds keep `Tropical Island` biomes, `Coconut` wood, tropical fruits/crops, `Seapost` structures, and `Fish Plaques` intact without registry warnings. On a brand-new world:
  - Delete the `fish_of_thieves` `.jar` from `minecraft/mods/` and `minecraft/config/fishofthieves.json` (plus its entry in `tracked-configs.txt`).
  - Delete `minecraft/moonlight-global-datapacks/animal_deduplication/data/fishofthieves/` (`10` biome modifiers, `spawns_shoal.json`, and `10` Tide fish overrides).
  - Clean out `fishofthieves` references from `minecraft/config/tide/tide_server.json` (`autoFishDataBlacklist`), `minecraft/config/everycomp-entries.toml`, `food_unification/` (`c:foods/banana`, `c:fruits/banana`, `raw_fish`/`cooked_fish` tags), `pack_cohesion/` (`fermentable`, `sereneseasons`, `net_catchable`, `hidden_from_recipe_viewers` incl. `smallships:fishofthieves_coconut_*`), and re-sync via `scripts/sync_from_prism.py --no-git`.
