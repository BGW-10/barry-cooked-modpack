# Barry Cooked — Future Ideas & Watchlist

Park here any progression tweaks, cross-mod integrations, or upstream mod fixes we may revisit later without cluttering the live pack.

---

## 1. Cross-Mod Progression Ideas

- **Mob Lassos — Mechanical Crafter & Tech-Magic Fusion *(deferred from current 3×3 Create ladder)*:**
  - Move `moblassos:diamond_lasso` (unlimited hold timer) from a 3×3 Crafting Table recipe into a **Create Mechanical Crafter** (`create:mechanical_crafting`) recipe as a mid-late factory milestone.
  - Weave **Ars Nouveau** magic components (`ars_nouveau:source_gem`, `ars_nouveau:conjuration_essence`, or `ars_nouveau:manipulation_essence`) into higher lasso tiers (`Emerald`, `Hostile`, and/or `Diamond`) to create a Create + Ars Nouveau tech-magic fusion loop.
  - Keep `moblassos:golden_lasso` at Early Create (`create:golden_sheet` + `#c:ropes`) so cozy/exploration players aren't gated behind late automation or magic.

---

## 2. Upstream Fixes to Watch

- **Just Enough Breeding (`1.21.1` NeoForge):** Update to the upstream release once `BGW-10/JustEnoughBreeding` PR (`fix/entity-cache-emf-animations`, commit `8eeb4c2d`) is merged and published on Modrinth/CurseForge to fix EMF/Fresh Animations jitter and 20 Hz `tickCount` flicker in EMI.
- **ETF/EMF (`FA+All_Extensions` GUI Sheep Dye Preview):** Watch for ETF/EMF updates that evaluate `colors.*` random-texture swaps on custom CEM submodel textures inside `InventoryScreen.renderEntityInInventory` GUI renders.
