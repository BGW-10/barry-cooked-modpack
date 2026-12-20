# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow>=11.0"]
# ///
"""Render crisp Minecraft-styled pixel-art FTB Quests section banners.

Uses Minecraft 1.21.1's `ascii.png` bitmap font and 16x16 item textures from the
installed client/mod jars, writing PNG banners into:
  minecraft/resourcepacks/barry_cooked_resources/assets/barry_cooked/textures/quests/banners/
"""

from __future__ import annotations

import argparse
import glob
import io
import os
import zipfile
from pathlib import Path

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = (
    REPO_ROOT
    / "minecraft"
    / "resourcepacks"
    / "barry_cooked_resources"
    / "assets"
    / "barry_cooked"
    / "textures"
    / "quests"
    / "banners"
)

THEMES = {
    "oak": {
        "outline": (0x2C, 0x1B, 0x0E, 255),
        "highlight": (0x9A, 0x6B, 0x3F, 255),
        "shadow": (0x39, 0x22, 0x11, 255),
        "fill_top": (0x5C, 0x3B, 0x21, 255),
        "fill_bot": (0x4D, 0x30, 0x1A, 255),
        "trim": (0xD9, 0xA7, 0x4A, 255),
        "medallion": (0x36, 0x21, 0x11, 255),
        "title": (0xFF, 0xF7, 0xE6, 255),
        "title_shadow": (0x22, 0x13, 0x09, 255),
        "subtitle": (0xE2, 0xC7, 0x99, 255),
        "subtitle_shadow": (0x24, 0x15, 0x0B, 255),
    },
    "forest": {
        "outline": (0x14, 0x26, 0x1C, 255),
        "highlight": (0x58, 0x8B, 0x68, 255),
        "shadow": (0x19, 0x2F, 0x22, 255),
        "fill_top": (0x2B, 0x4A, 0x38, 255),
        "fill_bot": (0x22, 0x3C, 0x2D, 255),
        "trim": (0x8E, 0xC4, 0x7A, 255),
        "medallion": (0x1A, 0x2E, 0x23, 255),
        "title": (0xF4, 0xFF, 0xF2, 255),
        "title_shadow": (0x0F, 0x1D, 0x15, 255),
        "subtitle": (0xB9, 0xD9, 0xB8, 255),
        "subtitle_shadow": (0x12, 0x22, 0x18, 255),
    },
    "ocean": {
        "outline": (0x0E, 0x22, 0x30, 255),
        "highlight": (0x3F, 0x97, 0xA8, 255),
        "shadow": (0x0F, 0x2B, 0x3A, 255),
        "fill_top": (0x1B, 0x49, 0x5E, 255),
        "fill_bot": (0x14, 0x3A, 0x4C, 255),
        "trim": (0x5B, 0xD1, 0xC8, 255),
        "medallion": (0x0F, 0x2D, 0x3C, 255),
        "title": (0xEE, 0xFF, 0xFF, 255),
        "title_shadow": (0x09, 0x19, 0x24, 255),
        "subtitle": (0xA6, 0xDC, 0xE3, 255),
        "subtitle_shadow": (0x0B, 0x1E, 0x2B, 255),
    },
    "brass": {
        "outline": (0x2B, 0x1A, 0x0A, 255),
        "highlight": (0xC9, 0x96, 0x4A, 255),
        "shadow": (0x3E, 0x25, 0x0E, 255),
        "fill_top": (0x6B, 0x45, 0x1E, 255),
        "fill_bot": (0x55, 0x36, 0x16, 255),
        "trim": (0xF2, 0xC1, 0x5A, 255),
        "medallion": (0x3A, 0x22, 0x0D, 255),
        "title": (0xFF, 0xF5, 0xDC, 255),
        "title_shadow": (0x22, 0x14, 0x07, 255),
        "subtitle": (0xE8, 0xC8, 0x8A, 255),
        "subtitle_shadow": (0x24, 0x16, 0x08, 255),
    },
    "volt": {
        "outline": (0x28, 0x1D, 0x0A, 255),
        "highlight": (0xC4, 0x98, 0x2F, 255),
        "shadow": (0x33, 0x25, 0x0B, 255),
        "fill_top": (0x52, 0x42, 0x17, 255),
        "fill_bot": (0x41, 0x33, 0x11, 255),
        "trim": (0xFF, 0xD2, 0x4C, 255),
        "medallion": (0x2B, 0x21, 0x0A, 255),
        "title": (0xFF, 0xFB, 0xDF, 255),
        "title_shadow": (0x1E, 0x16, 0x06, 255),
        "subtitle": (0xEA, 0xD4, 0x8E, 255),
        "subtitle_shadow": (0x21, 0x19, 0x07, 255),
    },
    "quartz": {
        "outline": (0x10, 0x23, 0x2E, 255),
        "highlight": (0x50, 0x9D, 0xB8, 255),
        "shadow": (0x13, 0x2E, 0x3D, 255),
        "fill_top": (0x23, 0x4F, 0x66, 255),
        "fill_bot": (0x1B, 0x3F, 0x52, 255),
        "trim": (0x72, 0xDC, 0xF5, 255),
        "medallion": (0x12, 0x2B, 0x38, 255),
        "title": (0xF2, 0xFC, 0xFF, 255),
        "title_shadow": (0x0A, 0x1A, 0x23, 255),
        "subtitle": (0xB0, 0xDF, 0xED, 255),
        "subtitle_shadow": (0x0D, 0x1F, 0x29, 255),
    },
    "steel": {
        "outline": (0x17, 0x1C, 0x24, 255),
        "highlight": (0x66, 0x76, 0x8A, 255),
        "shadow": (0x1E, 0x24, 0x2E, 255),
        "fill_top": (0x36, 0x40, 0x4E, 255),
        "fill_bot": (0x2B, 0x33, 0x40, 255),
        "trim": (0xE0, 0x9B, 0x4A, 255),
        "medallion": (0x1F, 0x25, 0x2E, 255),
        "title": (0xF4, 0xF6, 0xF9, 255),
        "title_shadow": (0x10, 0x14, 0x1A, 255),
        "subtitle": (0xC0, 0xCB, 0xD8, 255),
        "subtitle_shadow": (0x13, 0x17, 0x1E, 255),
    },
    "royal": {
        "outline": (0x1F, 0x12, 0x2D, 255),
        "highlight": (0x8D, 0x62, 0xAD, 255),
        "shadow": (0x25, 0x15, 0x36, 255),
        "fill_top": (0x44, 0x29, 0x5E, 255),
        "fill_bot": (0x36, 0x20, 0x4B, 255),
        "trim": (0xF2, 0xC6, 0x5E, 255),
        "medallion": (0x24, 0x14, 0x33, 255),
        "title": (0xFF, 0xF6, 0xE3, 255),
        "title_shadow": (0x15, 0x0B, 0x1F, 255),
        "subtitle": (0xD6, 0xC0, 0xE6, 255),
        "subtitle_shadow": (0x18, 0x0D, 0x24, 255),
    },
}

BANNERS = [
    ("ch1_land_pets", "oak", "Land Pets & Companions", "Tame One of Every Animal", "minecraft:bone"),
    ("ch1_doggy_talents", "oak", "Doggy Talents Next", "Train & Equip Your Pack", "doggytalents:training_treat"),
    ("ch1_pet_gear", "oak", "Pet Care, Gear & Transport", "Feeding, Lassos, Armor & Toys", "moblassos:golden_lasso"),
    (
        "ch1_bugs_critters",
        "oak",
        "Bugs & Tiny Critters",
        "Spiders, Beetles & Pocket Bugs",
        "crittersandcompanions:dragonfly_wing",
    ),
    ("ch1_birds_mounts", "oak", "Birds & Mounts", "Feathered Friends & Overworld Rides", "minecraft:saddle"),
    (
        "ch1_mythical_pets",
        "oak",
        "Aquatic, Dimension & Mythical Pets",
        "Ocean Companions, Aether Mounts & Boss Trophies",
        "aether:golden_feather",
    ),
    (
        "ch2_safari_gear",
        "forest",
        "Safari Field Gear",
        "Field Observation, Photography & Bounties",
        "minecraft:spyglass",
    ),
    (
        "ch2_vanilla_land",
        "forest",
        "Vanilla Overworld & Nether Animals",
        "Spot Every Vanilla Land & Sky Mob",
        "minecraft:wheat",
    ),
    (
        "ch2_mod_mammals",
        "forest",
        "Modded Land Mammals & Livestock",
        "Canonical Pack Mammals & Villagers",
        "naturalist:antler",
    ),
    (
        "ch2_reptiles_bugs",
        "forest",
        "Reptiles, Amphibians & Wild Bugs",
        "Crocs, Snakes, Scorpions & Insects",
        "primal:crocodile_scute",
    ),
    ("ch2_wild_birds", "forest", "Wild Birds", "Songbirds, Waterfowl & Raptors", "minecraft:feather"),
    (
        "ch2_exotic_dim",
        "forest",
        "Underground, Nether, End & Aether",
        "Cave, Mushroom, Nether, End & Aether Creatures",
        "minecraft:ender_pearl",
    ),
    ("ch3_reef_gear", "ocean", "Reef Gear", "Catch Small Reef, Bird & Critter Mobs", "hapi:creature_net"),
    (
        "ch3_shark_plushies",
        "ocean",
        "Shark Plushie Collector",
        "Collect All 8 Hybrid Aquatic Shark Plushies",
        "hybrid_aquatic:shark_tooth",
    ),
    (
        "ch3_axolotl_buckets",
        "ocean",
        "Axolotl Bucket Collector",
        "Collect All 15 Vanilla & More Axolotl Variants",
        "minecraft:axolotl_bucket",
    ),
    (
        "ch3_vanilla_aquatic",
        "ocean",
        "Vanilla & Multi-Mod Aquatic Life",
        "Vanilla, Naturalist, Alex's Mobs, Critters & More",
        "minecraft:heart_of_the_sea",
    ),
    (
        "ch3_sharks",
        "ocean",
        "Sharks & Apex Ocean Wildlife",
        "Ben's Sharks, Hybrid Aquatic & Alex's Mobs",
        "benssharks:shark_tooth",
    ),
    (
        "ch3_rays_jellies",
        "ocean",
        "Hybrid Aquatic: Rays, Mammals & Jellies",
        "Rays, Dugongs, Cephalopods & Jellyfish",
        "minecraft:glow_ink_sac",
    ),
    (
        "ch3_crabs_critters",
        "ocean",
        "Hybrid Aquatic: Crabs & Reef Critters",
        "Crabs, Crustaceans, Seahorses & Seafloor Critters",
        "minecraft:nautilus_shell",
    ),
    (
        "ch3_reef_fish",
        "ocean",
        "Hybrid Aquatic: Reef, River & Deep Fish",
        "Reef, River & Deep-Trench Fish",
        "hybrid_aquatic:clownfish",
    ),
    # Industry & Engineering banners
    (
        "ind_ch1_andesite",
        "brass",
        "Andesite Age Foundations",
        "Kinetic Power, Pressing & Rolling",
        "create:andesite_alloy",
    ),
    (
        "ind_ch1_copper",
        "brass",
        "Copper & Steam Engineering",
        "Fluid Pipes, Spouts & Boilers",
        "create:copper_sheet",
    ),
    (
        "ind_ch1_brass",
        "brass",
        "Brass & Precision Age",
        "Sequenced Assembly, Crafters & Crushing",
        "create:precision_mechanism",
    ),
    (
        "ind_ch1_workshop",
        "brass",
        "Workshop Addons & Decor",
        "Connected, Encased, Copycats, Escalators & Loaders",
        "create:wrench",
    ),
    (
        "ind_ch2_kinetic_fe",
        "volt",
        "Early Kinetic Power & Batteries",
        "Alternators, Wires, Accumulators & Coils",
        "createaddition:copper_spool",
    ),
    (
        "ind_ch2_oil_diesel",
        "volt",
        "Biofuel, Oil & Diesel Engines",
        "Fermenters, Pumpjacks & Distillation Towers",
        "minecraft:blaze_powder",
    ),
    (
        "ind_ch2_nuclear",
        "volt",
        "High-Voltage Magnetics & Nuclear",
        "Energisers, Netherite Magnets & Reactors",
        "create_new_age:nuclear_fuel",
    ),
    (
        "ind_ch3_physical",
        "quartz",
        "Sophisticated Storage & Backpacks",
        "Tiered Barrels, Controllers & Stack Upgrades",
        "sophisticatedbackpacks:upgrade_base",
    ),
    (
        "ind_ch3_rs_core",
        "quartz",
        "Refined Storage 2: Create Core",
        "Milled Silicon, Sequenced Processors & Controller",
        "refinedstorage:advanced_processor",
    ),
    (
        "ind_ch3_autocraft",
        "quartz",
        "Autocrafting, ExtraStorage & Tiers",
        "Patterns, Neural Processors, Requester & Mega Cables",
        "extrastorage:neural_processor",
    ),
    (
        "ind_ch3_wireless",
        "quartz",
        "Wireless, Cross-Type & Dimensional",
        "Universal Grid, Energy/Source Disks & Dimension Card",
        "rsinfinitybooster:dimension_card",
    ),
    (
        "ind_ch4_packages",
        "steel",
        "Factory Logistics & Robo-Bees",
        "Packagers, Frogports, Fluid Gauges & Mobile Delivery",
        "create_mobile_packages:robo_bee",
    ),
    (
        "ind_ch4_rails",
        "steel",
        "Trains, Steam 'n' Rails & Hypertubes",
        "Stations, Schedules, Couplers & Rapid Transit",
        "create:schedule",
    ),
    (
        "ind_ch4_routers",
        "steel",
        "Modular Routers (Brass Age)",
        "Sequenced Routers, Deployed Cores & Smart Modules",
        "modularrouters:augment_core",
    ),
    (
        "ind_ch4_crossmod",
        "steel",
        "Trade, Kitchen, Enchanting & Alloys",
        "Trading Depots, Slicers, Blaze Enchanters & Tyrian Steel",
        "silentgear:tyrian_steel_ingot",
    ),
    (
        "ind_ch5_mobility",
        "royal",
        "Personal Mobility & Compasses",
        "Jetpacks, Ornithopter Glider & Create Compasses",
        "create:goggles",
    ),
    (
        "ind_ch5_ships",
        "royal",
        "Naval Engineering (Small Ships)",
        "Cotton Sails, Scantlings, Cannons & Fleet",
        "smallships:cannon_ball",
    ),
    (
        "ind_ch5_aviation",
        "royal",
        "Aviation Engineering (Aircraft)",
        "Create Airframes, Engines, Biplanes & Warships",
        "immersive_aircraft:biplane",
    ),
    (
        "ind_ch5_mastery",
        "royal",
        "Master Engineer Capstones",
        "Endgame Cross-Chapter Industrial Trophies",
        "minecraft:nether_star",
    ),
]


class BitmapFont:
    """Minecraft `ascii.png` 8x8 bitmap font reader with tight glyph widths."""

    def __init__(self, ascii_img: Image.Image) -> None:
        self.sheet = ascii_img.convert("RGBA")
        cw, ch = self.sheet.width // 16, self.sheet.height // 16
        self.cell_w = cw
        self.cell_h = ch
        self.glyphs: dict[int, tuple[Image.Image, int]] = {}
        px = self.sheet.load()
        for code in range(256):
            gx = (code % 16) * cw
            gy = (code // 16) * ch
            if code == 32:
                self.glyphs[code] = (Image.new("RGBA", (4, ch), (0, 0, 0, 0)), 4)
                continue
            max_x = -1
            for x in range(cw):
                for y in range(ch):
                    if px[gx + x, gy + y][3] > 0:
                        if x > max_x:
                            max_x = x
            width = (max_x + 1) if max_x >= 0 else 4
            crop = self.sheet.crop((gx, gy, gx + width, gy + ch))
            self.glyphs[code] = (crop, width)

    def measure(self, text: str, scale: int = 1) -> int:
        if not text:
            return 0
        total = 0
        for i, ch in enumerate(text):
            code = ord(ch) if ord(ch) < 256 else ord("?")
            _, w = self.glyphs.get(code, self.glyphs[ord("?")])
            total += w * scale
            if i + 1 < len(text):
                total += 1 * scale
        return total

    def draw(
        self,
        canvas: Image.Image,
        x: int,
        y: int,
        text: str,
        color: tuple[int, int, int, int],
        shadow_color: tuple[int, int, int, int],
        scale: int = 1,
    ) -> None:
        cx = x
        for ch in text:
            code = ord(ch) if ord(ch) < 256 else ord("?")
            glyph, w = self.glyphs.get(code, self.glyphs[ord("?")])
            if scale != 1:
                glyph = glyph.resize((w * scale, self.cell_h * scale), Image.Resampling.NEAREST)
            alpha = glyph.getchannel("A")

            # Crisp 1-unit drop shadow
            shad = Image.new("RGBA", glyph.size, shadow_color)
            shad.putalpha(alpha)
            canvas.alpha_composite(shad, (cx + scale, y + scale))

            fg = Image.new("RGBA", glyph.size, color)
            fg.putalpha(alpha)
            canvas.alpha_composite(fg, (cx, y))
            cx += (w + 1) * scale


def find_vanilla_jar() -> Path:
    prism_root = REPO_ROOT.parent.parent
    cands = sorted((prism_root / "libraries" / "com" / "mojang" / "minecraft" / "1.21.1").glob("*.jar"))
    if not cands:
        raise FileNotFoundError("Could not locate minecraft-1.21.1-client.jar in PrismLauncher libraries")
    return cands[0]


def load_assets() -> tuple[BitmapFont, dict[str, Image.Image]]:
    vanilla_jar = find_vanilla_jar()
    # ReCreated / Create-style resource packs take priority so banners match in-game item art.
    rp_keywords = ("refined", "rs addons", "createsoph", "create immersive")
    style_packs = [
        Path(p)
        for p in sorted(glob.glob(str(REPO_ROOT / "minecraft" / "resourcepacks" / "*.zip")))
        if any(k in Path(p).name.lower() for k in rp_keywords)
    ]
    mod_jars = [Path(p) for p in sorted(glob.glob(str(REPO_ROOT / "minecraft" / "mods" / "*.jar")))]
    all_jars = [*style_packs, vanilla_jar, *mod_jars]
    ascii_img: Image.Image | None = None
    needed_icons = {icon for _, _, _, _, icon in BANNERS}
    icons: dict[str, Image.Image] = {}
    from_packs: list[str] = []

    for jp in all_jars:
        if not jp.is_file():
            continue
        with zipfile.ZipFile(jp) as z:
            for name in z.namelist():
                if name == "assets/minecraft/textures/font/ascii.png" and ascii_img is None and jp == vanilla_jar:
                    ascii_img = Image.open(io.BytesIO(z.read(name)))
                elif name.startswith("assets/") and "/textures/item/" in name and name.endswith(".png"):
                    parts = name.split("/")
                    key = f"{parts[1]}:{parts[-1][:-4]}"
                    if key in needed_icons and key not in icons:
                        img = Image.open(io.BytesIO(z.read(name))).convert("RGBA")
                        if img.size != (16, 16):
                            img = img.crop((0, 0, min(img.width, 16), min(img.height, 16))).resize(
                                (16, 16), Image.Resampling.NEAREST
                            )
                        icons[key] = img
                        if jp in style_packs:
                            from_packs.append(f"{key} <- {jp.name}")

    if ascii_img is None:
        raise RuntimeError("assets/minecraft/textures/font/ascii.png not found in vanilla jar")
    missing = sorted(needed_icons - icons.keys())
    if missing:
        raise RuntimeError(f"Missing icon textures in jars: {missing}")
    for line in from_packs:
        print(f"  resource pack icon: {line}")
    return BitmapFont(ascii_img), icons


def render_banner(
    font: BitmapFont,
    icon: Image.Image,
    theme_name: str,
    title: str,
    subtitle: str,
) -> Image.Image:
    t = THEMES[theme_name]
    h = 36
    title_w = font.measure(title, scale=2)
    sub_w = font.measure(subtitle, scale=1)
    w = max(188, 38 + max(title_w, sub_w) + 18)

    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = img.load()

    # Fill interior + beveled pixel frame with 1px notched corners
    for y in range(h):
        for x in range(w):
            # Notched 1px corners
            if (x == 0 or x == w - 1) and (y == 0 or y == h - 1):
                continue
            if y == 0 or y == h - 1 or x == 0 or x == w - 1 or (x in (1, w - 2) and y in (1, h - 2)):
                px[x, y] = t["outline"]
            elif y == 1 or x == 1:
                px[x, y] = t["highlight"]
            elif y == h - 2 or x == w - 2:
                px[x, y] = t["shadow"]
            elif y < h // 2:
                px[x, y] = t["fill_top"]
            else:
                px[x, y] = t["fill_bot"]

    # Subtle accent trim bar on the right & divider line under title
    for y in range(4, h - 4):
        px[w - 5, y] = t["trim"]
        px[w - 6, y] = t["trim"]
    for x in range(36, w - 10):
        px[x, 21] = t["shadow"]

    # Recessed 22x22 icon medallion (x=7..28, y=7..28)
    mx0, my0, mx1, my1 = 7, 7, 28, 28
    for y in range(my0, my1 + 1):
        for x in range(mx0, mx1 + 1):
            if y == my0 or x == mx0:
                px[x, y] = t["shadow"]
            elif y == my1 or x == mx1:
                px[x, y] = t["highlight"]
            else:
                px[x, y] = t["medallion"]
    # Corner rivets on medallion
    for rx, ry in [(mx0 + 1, my0 + 1), (mx1 - 1, my0 + 1), (mx0 + 1, my1 - 1), (mx1 - 1, my1 - 1)]:
        px[rx, ry] = t["trim"]

    img.alpha_composite(icon, (10, 10))
    font.draw(img, 36, 4, title, t["title"], t["title_shadow"], scale=2)
    font.draw(img, 36, 24, subtitle, t["subtitle"], t["subtitle_shadow"], scale=1)
    return img


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Minecraft pixel-art FTB Quests section banners.")
    parser.add_argument("--preview", type=Path, default=None, help="Optional path to save a 2x composite preview PNG.")
    args = parser.parse_args()

    os.chdir(REPO_ROOT)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    font, icons = load_assets()

    rendered: dict[str, Image.Image] = {}
    for slug, theme, title, subtitle, icon_id in BANNERS:
        banner = render_banner(font, icons[icon_id], theme, title, subtitle)
        banner.save(OUT_DIR / f"{slug}.png")
        rendered[slug] = banner

    if args.preview:
        samples = [rendered["ch1_land_pets"], rendered["ch2_safari_gear"], rendered["ch3_axolotl_buckets"]]
        pw = max(s.width for s in samples) * 2 + 24
        ph = sum(s.height * 2 for s in samples) + 48
        comp = Image.new("RGBA", (pw, ph), (28, 28, 34, 255))
        cy = 12
        for s in samples:
            up = s.resize((s.width * 2, s.height * 2), Image.Resampling.NEAREST)
            comp.alpha_composite(up, (12, cy))
            cy += up.height + 12
        args.preview.parent.mkdir(parents=True, exist_ok=True)
        comp.save(args.preview)

    print(f"Generated {len(rendered)} banners in {OUT_DIR.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
