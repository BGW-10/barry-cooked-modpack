"""Generate the 5 Industry & Engineering FTB Quests chapters.

Merges cleanly into minecraft/config/ftbquests/quests/lang/en_us.snbt so Wildlife & Menagerie
and any chapters/quests added in-game via /ftbquests editing_mode are preserved verbatim.
"""

from __future__ import annotations

import glob
import os
import re
import struct

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO_ROOT)

GROUP_ID = "1900000000000002"
CH1_ID = "1B00000000000001"
CH2_ID = "1B00000000000002"
CH3_ID = "1B00000000000003"
CH4_ID = "1B00000000000004"
CH5_ID = "1B00000000000005"

BANNER_DIR = "minecraft/resourcepacks/barry_cooked_resources/assets/barry_cooked/textures/quests/banners"

q_counter = 0
t_counter = 0


def next_qid() -> str:
    global q_counter
    q_counter += 1
    return f"2B0000000000{q_counter:04X}"


def next_tid() -> str:
    global t_counter
    t_counter += 1
    return f"3B0000000000{t_counter:04X}"


def esc(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("&", "\\\\&")


lang: dict[str, str | list[str]] = {
    f"chapter_group.{GROUP_ID}.title": "Industry & Engineering",
    f"chapter.{CH1_ID}.title": "Mechanical Foundations",
    f"chapter.{CH1_ID}.chapter_subtitle": [
        "Master Create 6's Andesite, Copper/Steam, and Brass Ages plus workshop addons."
    ],
    f"chapter.{CH2_ID}.title": "Power, Oil & Nuclear Energy",
    f"chapter.{CH2_ID}.chapter_subtitle": [
        "Scale from kinetic alternators and biofuels to pumpjacks, diesel engines, and nuclear reactors."
    ],
    f"chapter.{CH3_ID}.title": "Storage & Digital Networks",
    f"chapter.{CH3_ID}.chapter_subtitle": [
        "Progress from Sophisticated Storage to Create-gated Refined Storage 2, autocrafting, and dimensional wireless."
    ],
    f"chapter.{CH4_ID}.title": "Logistics, Rails & Smart Automation",
    f"chapter.{CH4_ID}.chapter_subtitle": [
        "Build package networks, Robo-Bees, trains, hypertubes, Modular Routers, and cross-mod automation."
    ],
    f"chapter.{CH5_ID}.title": "Skies, Seas & Master Engineering",
    f"chapter.{CH5_ID}.chapter_subtitle": [
        "Conquer air and ocean with jetpacks, ships, and aircraft, then claim the 6 Master Engineer capstones."
    ],
}


def add_banner(img_list: list[dict], slug: str, y: float, hover_lines: str | list[str]) -> None:
    png_path = os.path.join(BANNER_DIR, f"{slug}.png")
    with open(png_path, "rb") as f:
        hdr = f.read(24)
    w, h = struct.unpack(">II", hdr[16:24])
    img_h = 0.95
    img_w = round(img_h * (w / h), 2)
    img_list.append(
        {
            # FTB Quests draws ChapterImages centered on (x, y) at ~0.862x their configured size,
            # so offset the center by half the rendered width to pin the left edge to the
            # left edge of column-0 quest circles (x = -0.46, tuned in-game).
            "x": round(-0.46 + img_w * 0.431, 2),
            "y": round(y + 0.05, 2),
            "width": img_w,
            "height": img_h,
            "image": f"barry_cooked:textures/quests/banners/{slug}.png",
            "hover": hover_lines if isinstance(hover_lines, list) else [hover_lines],
        }
    )


def add_item_quest(
    qlist: list[dict],
    title: str,
    x: float,
    y: float,
    item_id: str,
    *,
    count: int = 1,
    icon: str | None = None,
    desc: str | list[str] | None = None,
    subtitle: str | None = None,
    shape: str | None = None,
    size: float | None = None,
    deps: list[str] | None = None,
    extra_items: list[tuple[str, int]] | None = None,
) -> str:
    qid = next_qid()
    task_items = extra_items if extra_items is not None else [(item_id, count)]
    tasks = [{"id": next_tid(), "item": iid, "count": cnt} for iid, cnt in task_items]
    qlist.append(
        {
            "id": qid,
            "x": round(x, 2),
            "y": round(y, 2),
            "icon": icon or item_id,
            "shape": shape,
            "size": size,
            "deps": deps or [],
            "tasks": tasks,
        }
    )
    lang[f"quest.{qid}.title"] = title
    if subtitle:
        lang[f"quest.{qid}.quest_subtitle"] = subtitle
    if desc:
        lang[f"quest.{qid}.quest_desc"] = desc if isinstance(desc, list) else [desc]
    return qid


DX = 1.45

# ==============================================================================
# CHAPTER 1: MECHANICAL FOUNDATIONS (Create 6 Ages + Workshop Addons)
# ==============================================================================
ch1: list[dict] = []
ch1_imgs: list[dict] = []

add_banner(
    ch1_imgs,
    "ind_ch1_andesite",
    0.0,
    "Start Create 6: craft Andesite Alloy, generate rotation, and unlock the Mechanical Press & Rolling Mill (manual hammers/wire cutters are disabled).",
)
q_alloy = add_item_quest(
    ch1,
    "Andesite Alloy",
    0.0,
    1.25,
    "create:andesite_alloy",
    shape="rsquare",
    desc="The backbone of early Create machinery. Craft from Andesite and Iron/Zinc Nuggets.",
)
q_ww = add_item_quest(
    ch1,
    "Water Wheel",
    DX * 1,
    1.25,
    "create:water_wheel",
    shape="rsquare",
    deps=[q_alloy],
    desc="Steady, renewable rotational power from flowing water.",
)
q_press = add_item_quest(
    ch1,
    "Mechanical Press",
    DX * 2,
    1.25,
    "create:mechanical_press",
    shape="rsquare",
    deps=[q_ww],
    desc="Unlocks all metal sheets! Diesel Generators' manual hand-hammer is disabled so the Press stays your milestone.",
)
q_roll = add_item_quest(
    ch1,
    "Rolling Mill",
    DX * 3,
    1.25,
    "createaddition:rolling_mill",
    shape="rsquare",
    deps=[q_press],
    desc="Unlocks all metal rods & wires! Diesel Generators' wire cutters and Silent Gear's iron rod recipe are disabled.",
)
q_mixer = add_item_quest(
    ch1,
    "Mechanical Mixer",
    DX * 4,
    1.25,
    "create:mechanical_mixer",
    shape="rsquare",
    deps=[q_press],
    desc="Required for mixing Andesite Alloy cheaply, Brass Ingots, food, and potions inside a Basin.",
)
q_lww = add_item_quest(
    ch1,
    "Large Water Wheel",
    DX * 0,
    2.5,
    "create:large_water_wheel",
    deps=[q_ww],
    desc="High-torque water wheel for heavier early factory setups.",
)
q_wind = add_item_quest(
    ch1,
    "Windmill Bearing",
    DX * 1,
    2.5,
    "create:windmill_bearing",
    deps=[q_ww],
    desc="Attach sails or wool blocks for massive, scalable rotational stress capacity.",
)
q_mill = add_item_quest(
    ch1,
    "Millstone",
    DX * 2,
    2.5,
    "create:millstone",
    deps=[q_alloy],
    desc="Grinds wheat into flour, cobble into gravel, and quartz into Refined Storage silicon.",
)
q_saw = add_item_quest(
    ch1,
    "Mechanical Saw",
    DX * 3,
    2.5,
    "create:mechanical_saw",
    deps=[q_press],
    desc="Automatically fells trees and cuts logs, planks, and stripped wood.",
)
q_drill = add_item_quest(
    ch1,
    "Mechanical Drill",
    DX * 4,
    2.5,
    "create:mechanical_drill",
    deps=[q_press],
    desc="Breaks blocks for cobble generators, tunnel bores, and quarry contraptions.",
)
q_fan = add_item_quest(
    ch1,
    "Encased Fan",
    DX * 5,
    2.5,
    "create:encased_fan",
    deps=[q_press],
    desc="Bulk washing, blasting, smoking, and haunting items with water, lava, fire, or soul fire.",
)
add_item_quest(
    ch1,
    "Belt Connector",
    DX * 5,
    1.25,
    "create:belt_connector",
    deps=[q_alloy],
    desc="Link shafts horizontally or diagonally to move items and transmit rotation.",
)
add_item_quest(
    ch1,
    "Depot",
    DX * 6,
    1.25,
    "create:depot",
    deps=[q_alloy],
    desc="Holds a single stack under Presses, Spouts, Deployers, and Fans.",
)
add_item_quest(
    ch1,
    "Chute",
    DX * 6,
    2.5,
    "create:chute",
    deps=[q_press],
    desc="Simple vertical item hopper that pulls from inventories above.",
)
add_item_quest(
    ch1,
    "Engineer's Wrench",
    DX * 7,
    1.25,
    "create:wrench",
    deps=[q_press],
    desc="Rotate, configure, and instantly pick up Create blocks.",
)
add_item_quest(
    ch1,
    "Engineer's Goggles",
    DX * 7,
    2.5,
    "create:goggles",
    deps=[q_press],
    desc="Inspect Stress Units, RPM, tank volumes, and machine contents on look.",
)

add_banner(
    ch1_imgs,
    "ind_ch1_copper",
    4.0,
    "Move fluids, build high-output Steam Engines, and equip your first Copper Backtank.",
)
q_ccase = add_item_quest(
    ch1,
    "Copper Casing",
    DX * 0,
    5.25,
    "create:copper_casing",
    shape="rsquare",
    deps=[q_press],
    desc="Apply a Copper Ingot to stripped wood to unlock fluid logistics.",
)
q_pipe = add_item_quest(
    ch1,
    "Fluid Pipe",
    DX * 1,
    5.25,
    "create:fluid_pipe",
    shape="rsquare",
    deps=[q_ccase],
    desc="Transports water, lava, milk, oil, biofuels, and experience.",
)
q_pump = add_item_quest(
    ch1,
    "Mechanical Pump",
    DX * 2,
    5.25,
    "create:mechanical_pump",
    shape="rsquare",
    deps=[q_pipe],
    desc="Drives fluid direction and pressure along your pipe network.",
)
q_tank = add_item_quest(
    ch1,
    "Fluid Tank",
    DX * 3,
    5.25,
    "create:fluid_tank",
    shape="rsquare",
    deps=[q_pump],
    desc="Stackable multiblock fluid storage and the body of every Steam Engine boiler.",
)
q_steam = add_item_quest(
    ch1,
    "Steam Engine",
    DX * 4,
    5.25,
    "create:steam_engine",
    shape="rsquare",
    deps=[q_tank],
    desc="Heat a Fluid Tank filled with water over campfires or Blaze Burners for huge SU!",
)
add_item_quest(
    ch1,
    "Spout",
    DX * 5,
    5.25,
    "create:spout",
    deps=[q_tank],
    desc="Fills buckets, bottles, and Sequenced Assembly items with fluids.",
)
add_item_quest(
    ch1,
    "Item Drain",
    DX * 6,
    5.25,
    "create:item_drain",
    deps=[q_pipe],
    desc="Empties fluid containers into pipes or tanks below.",
)
add_item_quest(
    ch1,
    "Hose Pulley",
    DX * 7,
    5.25,
    "create:hose_pulley",
    deps=[q_pump],
    desc="Drains or fills large fluid pools (10,000+ source blocks count as infinite!).",
)
q_backtank = add_item_quest(
    ch1,
    "Copper Backtank",
    DX * 8,
    5.25,
    "create:copper_backtank",
    deps=[q_ccase],
    desc="Store pressurized air for diving helmets, Extendo Grips, and your Jetpack upgrade.",
)

add_banner(
    ch1_imgs,
    "ind_ch1_brass",
    6.75,
    "Capture a Blaze, mix Brass, and build Precision Mechanisms, Deployers, Crafters & Crushing Wheels.",
)
q_burner = add_item_quest(
    ch1,
    "Blaze Burner",
    DX * 0,
    8.0,
    "create:blaze_burner",
    shape="rsquare",
    deps=[q_mixer],
    desc="Right-click a Blaze or Blaze Spawner with an Empty Blaze Burner to heat Basins and boilers.",
)
q_brass = add_item_quest(
    ch1,
    "Brass Ingot",
    DX * 1,
    8.0,
    "create:brass_ingot",
    shape="rsquare",
    deps=[q_burner],
    desc="Heated-mix Copper and Zinc to unlock Create's smartest machines.",
)
q_bcase = add_item_quest(
    ch1,
    "Brass Casing",
    DX * 2,
    8.0,
    "create:brass_casing",
    shape="rsquare",
    deps=[q_brass],
    desc="Foundation of Precision Age machinery, Modular Routers, and Refined Storage 2 casings.",
)
q_prq = add_item_quest(
    ch1,
    "Polished Rose Quartz",
    DX * 3,
    8.0,
    "create:polished_rose_quartz",
    shape="rsquare",
    deps=[q_brass],
    desc="Polish Rose Quartz with shaped Sand Paper (2x2 SS/PP) for Electron Tubes.",
)
q_etube = add_item_quest(
    ch1,
    "Electron Tube",
    DX * 4,
    8.0,
    "create:electron_tube",
    shape="rsquare",
    deps=[q_prq],
    desc="Core circuit component across Create, RS2 processors, and Modular Routers.",
)
q_prec = add_item_quest(
    ch1,
    "Precision Mechanism",
    DX * 5,
    8.0,
    "create:precision_mechanism",
    shape="rsquare",
    deps=[q_etube],
    desc="Sequenced Assembly masterpiece — unlocks high-tier Create, aircraft, and RS2 recipes.",
)
q_dep = add_item_quest(
    ch1,
    "Deployer",
    DX * 6,
    8.0,
    "create:deployer",
    shape="rsquare",
    deps=[q_etube],
    desc="Automates right-click placement, crafting steps, and Sequenced Assembly lines.",
)
q_crafter = add_item_quest(
    ch1,
    "Mechanical Crafter",
    DX * 7,
    8.0,
    "create:mechanical_crafter",
    shape="rsquare",
    deps=[q_prec],
    desc="Connect into oversized crafting grids for Crushing Wheels, RS2 Controller, and airplanes.",
)
q_crusher = add_item_quest(
    ch1,
    "Crushing Wheel",
    DX * 8,
    8.0,
    "create:crushing_wheel",
    shape="rsquare",
    deps=[q_crafter],
    desc="High-efficiency ore doubling & byproduct extraction (including Silent Gear & Meadow ores!).",
)
add_item_quest(
    ch1,
    "Mechanical Arm",
    DX * 5,
    9.25,
    "create:mechanical_arm",
    deps=[q_prec],
    desc="Multi-target robotic arm ideal for feeding Blaze Burners and complex assembly loops.",
)
add_item_quest(
    ch1,
    "Brass Funnel",
    DX * 6,
    9.25,
    "create:brass_funnel",
    deps=[q_bcase],
    desc="Filtered, exact-count item input/output for belts and inventories.",
)
add_item_quest(
    ch1,
    "Smart Chute",
    DX * 7,
    9.25,
    "create:smart_chute",
    deps=[q_bcase],
    desc="Filtered vertical item mover with stack-size control.",
)
add_item_quest(
    ch1,
    "Redstone Link",
    DX * 8,
    9.25,
    "create:redstone_link",
    deps=[q_bcase],
    desc="Wireless redstone signal transmission used in RS2 wireless tech and Modular Routers.",
)

add_banner(
    ch1_imgs,
    "ind_ch1_workshop",
    10.75,
    "Optional quality-of-life addons, architectural building blocks, escalators, pipe organs, and chunk loaders.",
)
add_item_quest(
    ch1,
    "Six-Way Gearbox",
    DX * 0,
    12.0,
    "create_connected:six_way_gearbox",
    deps=[q_alloy],
    desc="Create: Connected — Compact rotational splitting in all 6 directions.",
)
add_item_quest(
    ch1,
    "Overstress Clutch",
    DX * 1,
    12.0,
    "create_connected:overstress_clutch",
    deps=[q_bcase],
    desc="Create: Connected — Auto-disconnects a branch if your network overstresses.",
)
add_item_quest(
    ch1,
    "Item Silo",
    DX * 2,
    12.0,
    "create_connected:item_silo",
    deps=[q_press],
    desc="Create: Connected — Vertical alternative to Item Vaults for compact bases.",
)
add_item_quest(
    ch1,
    "Fluid Vessel",
    DX * 3,
    12.0,
    "create_connected:fluid_vessel",
    deps=[q_tank],
    desc="Create: Connected — Horizontal pressurized fluid tank.",
)
add_item_quest(
    ch1,
    "Configurable Gearbox",
    DX * 4,
    12.0,
    "createcasing:brass_configurable_gearbox",
    deps=[q_bcase],
    desc="Create Encased — Toggle individual gearbox faces on the fly with a Wrench.",
)
add_item_quest(
    ch1,
    "Copycat Block",
    DX * 5,
    12.0,
    "copycats:copycat_block",
    deps=[q_alloy],
    desc="Create: Copycats+ — Mimics any block texture for custom factory facades.",
)
add_item_quest(
    ch1,
    "Andesite Catwalk",
    DX * 6,
    12.0,
    "createdeco:andesite_catwalk",
    deps=[q_press],
    desc="Create: Deco — Industrial catwalks, sheet metal, doors, and decals.",
)
add_item_quest(
    ch1,
    "Nixie Board",
    DX * 7,
    12.0,
    "bits_n_bobs:black_nixie_board",
    deps=[q_etube],
    desc="Create: Bits 'n' Bobs — Retro display boards and industrial lamps.",
)
add_item_quest(
    ch1,
    "Comfort Chair",
    DX * 0,
    13.25,
    "interiors:black_chair",
    deps=[q_alloy],
    desc="Create: Interiors — Cozy seats, chairs, and padded floor tiles for trains and workshops.",
)
add_item_quest(
    ch1,
    "Metal Escalator Steps",
    DX * 1,
    13.25,
    "escalated:metal_walkway_steps",
    deps=[q_press],
    desc="Create: Escalated — Working mechanical escalators and moving walkways.",
)
add_item_quest(
    ch1,
    "Organ Windchest",
    DX * 2,
    13.25,
    "pipeorgans:windchest",
    deps=[q_steam],
    desc="Create: Pipe Organs — Build playable steam-powered pipe organs!",
)
add_item_quest(
    ch1,
    "Pattern Schematic",
    DX * 3,
    13.25,
    "create_pattern_schematics:pattern_schematic_and_quill",
    deps=[q_alloy],
    desc="Create: Pattern Schematics — Tile repeatable bridge, wall, and tunnel blueprints.",
)
q_aload = add_item_quest(
    ch1,
    "Andesite Chunk Loader",
    DX * 4,
    13.25,
    "create_power_loader:andesite_chunk_loader",
    shape="rsquare",
    deps=[q_alloy],
    desc="Create: Power Loader — Keep your starter kinetic plant loaded while rotating.",
)
q_bload = add_item_quest(
    ch1,
    "Brass Chunk Loader",
    DX * 5,
    13.25,
    "create_power_loader:brass_chunk_loader",
    shape="rsquare",
    deps=[q_aload, q_bcase],
    desc="Create: Power Loader — Configurable 3x3 or 5x5 chunk loading for factories & RS2 servers.",
)


# ==============================================================================
# CHAPTER 2: POWER, OIL & NUCLEAR ENERGY
# ==============================================================================
ch2: list[dict] = []
ch2_imgs: list[dict] = []

add_banner(
    ch2_imgs,
    "ind_ch2_kinetic_fe",
    0.0,
    "Convert rotational SU into Forge Energy (FE) to power Refined Storage 2, chargers, and induction coils.",
)
q_cspool = add_item_quest(
    ch2,
    "Copper Spool",
    DX * 0,
    1.25,
    "createaddition:copper_spool",
    shape="rsquare",
    deps=[q_roll],
    desc="Wires rolled on the Rolling Mill — links Connectors to move FE.",
)
q_conn = add_item_quest(
    ch2,
    "Connector",
    DX * 1,
    1.25,
    "createaddition:connector",
    shape="rsquare",
    deps=[q_cspool],
    desc="Attach to power producers, batteries, and consumers to string overhead wires.",
)
q_alt = add_item_quest(
    ch2,
    "Alternator",
    DX * 2,
    1.25,
    "createaddition:alternator",
    shape="rsquare",
    deps=[q_conn],
    desc="Converts rotational energy (SU) directly into Forge Energy (FE).",
)
q_accum = add_item_quest(
    ch2,
    "Modular Accumulator",
    DX * 3,
    1.25,
    "createaddition:modular_accumulator",
    shape="rsquare",
    deps=[q_alt],
    desc="Expandable multiblock battery bank — buffer power before running Dimensional RS2!",
)
q_emotor = add_item_quest(
    ch2,
    "Electric Motor",
    DX * 4,
    1.25,
    "createaddition:electric_motor",
    shape="rsquare",
    deps=[q_accum],
    desc="Converts FE back into crisp, speed-controlled rotational SU anywhere.",
)
add_item_quest(
    ch2,
    "Tesla Coil",
    DX * 5,
    1.25,
    "createaddition:tesla_coil",
    deps=[q_accum],
    desc="Wirelessly charges FE tools, armor, and items placed on a Depot below.",
)
q_gspool = add_item_quest(
    ch2,
    "Gold Spool",
    DX * 0,
    2.5,
    "createaddition:gold_spool",
    deps=[q_cspool],
    desc="Higher-throughput wiring for mid-tier power grids.",
)
add_item_quest(
    ch2,
    "Electrum Spool",
    DX * 1,
    2.5,
    "createaddition:electrum_spool",
    deps=[q_gspool],
    desc="High-voltage power line wire with generous transfer capacity.",
)
add_item_quest(
    ch2,
    "Large Connector",
    DX * 2,
    2.5,
    "createaddition:large_connector",
    deps=[q_conn],
    desc="High-capacity connector for Alternators, Accumulators, and Diesel plants.",
)
q_mag = add_item_quest(
    ch2,
    "Magnetite Block",
    DX * 3,
    2.5,
    "create_new_age:magnetite_block",
    deps=[q_press],
    desc="Create: New Age — Surround a Generator Coil with magnets to generate FE.",
)
q_brushes = add_item_quest(
    ch2,
    "Carbon Brushes",
    DX * 4,
    2.5,
    "create_new_age:carbon_brushes",
    deps=[q_mag],
    desc="Pulls generated FE off a spinning Generator Coil.",
)
q_gcoil = add_item_quest(
    ch2,
    "Generator Coil",
    DX * 5,
    2.5,
    "create_new_age:generator_coil",
    deps=[q_brushes],
    desc="Spin inside a ring of Magnets to scale kinetic FE generation far beyond Alternators.",
)

add_banner(
    ch2_imgs,
    "ind_ch2_oil_diesel",
    4.0,
    "Ferment crops into biodiesel, locate underground crude oil veins, refine Diesel & Gasoline, and run Huge Diesel Engines.",
)
q_lid = add_item_quest(
    ch2,
    "Basin Lid",
    DX * 0,
    5.25,
    "createdieselgenerators:basin_lid",
    shape="rsquare",
    deps=[q_mixer],
    desc="Seals a Basin to ferment crops into Bioethanol or press seeds into Plant Oil.",
)
q_poil = add_item_quest(
    ch2,
    "Plant Oil Bucket",
    DX * 1,
    5.25,
    "createdieselgenerators:plant_oil_bucket",
    shape="rsquare",
    deps=[q_lid],
    desc="Combine with Bioethanol to synthesize Biodiesel right on your farm.",
)
q_eth = add_item_quest(
    ch2,
    "Bioethanol Bucket",
    DX * 2,
    5.25,
    "createdieselgenerators:ethanol_bucket",
    shape="rsquare",
    deps=[q_lid],
    desc="Ferment pack-unified #createdieselgenerators:fermentable crops for renewable fuel.",
)
add_item_quest(
    ch2,
    "Bulk Fermenter",
    DX * 3,
    5.25,
    "createdieselgenerators:bulk_fermenter",
    deps=[q_eth],
    desc="Industrial-scale multiblock fermenter for high-volume biofuel production.",
)
add_item_quest(
    ch2,
    "Oil Canister",
    DX * 4,
    5.25,
    "createdieselgenerators:canister",
    deps=[q_ccase],
    desc="Portable fuel drum for refueling Aircraft and storing liquids.",
)
add_item_quest(
    ch2,
    "Oil Burner",
    DX * 5,
    5.25,
    "createdieselgenerators:burner",
    deps=[q_burner],
    desc="Burn liquid fuels under Steam Engines or Distillation Towers.",
)
q_scan = add_item_quest(
    ch2,
    "Oil Scanner",
    DX * 0,
    6.5,
    "createdieselgenerators:oil_scanner",
    shape="rsquare",
    deps=[q_bcase],
    desc="Right-click to survey the current chunk for underground Crude Oil deposits.",
)
q_pj = add_item_quest(
    ch2,
    "Pumpjack Bearing",
    DX * 1,
    6.5,
    "createdieselgenerators:pumpjack_bearing",
    shape="rsquare",
    deps=[q_scan],
    desc="Core rotating hinge of a Crude Oil Pumpjack rig.",
)
add_item_quest(
    ch2,
    "Pumpjack Head",
    DX * 2,
    6.5,
    "createdieselgenerators:pumpjack_head",
    deps=[q_pj],
    desc="Connects down into the oil well via vertical Fluid Pipes.",
)
add_item_quest(
    ch2,
    "Pumpjack Crank",
    DX * 3,
    6.5,
    "createdieselgenerators:pumpjack_crank",
    deps=[q_pj],
    desc="Drives the rocking motion of the Pumpjack.",
)
q_crude = add_item_quest(
    ch2,
    "Crude Oil Bucket",
    DX * 4,
    6.5,
    "createdieselgenerators:crude_oil_bucket",
    shape="rsquare",
    deps=[q_pj],
    desc="Raw oil pumped from the earth — ready for fractional distillation.",
)
q_dist = add_item_quest(
    ch2,
    "Distillation Controller",
    DX * 5,
    6.5,
    "createdieselgenerators:distillation_controller",
    shape="rsquare",
    deps=[q_crude],
    desc="Convert a heated Fluid Tank stack into a Distillation Tower yielding Diesel & Gasoline.",
)
q_diesel = add_item_quest(
    ch2,
    "Diesel Bucket",
    DX * 6,
    6.5,
    "createdieselgenerators:diesel_bucket",
    shape="rsquare",
    deps=[q_dist],
    desc="High-efficiency fuel for Diesel Engines and Immersive Aircraft.",
)
q_gas = add_item_quest(
    ch2,
    "Gasoline Bucket",
    DX * 6,
    5.25,
    "createdieselgenerators:gasoline_bucket",
    deps=[q_dist],
    desc="High-RPM volatile fuel for maximum burst power.",
)
q_deng = add_item_quest(
    ch2,
    "Diesel Engine",
    DX * 7,
    6.5,
    "createdieselgenerators:diesel_engine",
    shape="rsquare",
    deps=[q_diesel],
    desc="Compact liquid-fueled rotational engine with massive SU output.",
)
q_ldeng = add_item_quest(
    ch2,
    "Modular Diesel Engine",
    DX * 8,
    6.5,
    "createdieselgenerators:large_diesel_engine",
    shape="rsquare",
    deps=[q_deng],
    desc="Stack multiple modules together for scalable power generation.",
)
q_hdeng = add_item_quest(
    ch2,
    "Huge Diesel Engine",
    DX * 9,
    6.5,
    "createdieselgenerators:huge_diesel_engine",
    shape="rsquare",
    deps=[q_ldeng],
    desc="Colossal piston engine — pair with an Alternator or New Age Generator Coil for endgame FE!",
)

add_banner(
    ch2_imgs,
    "ind_ch2_nuclear",
    8.0,
    "Energise metals, upgrade Magnet arrays to Netherite, and build a Thorium Nuclear Reactor.",
)
q_e1 = add_item_quest(
    ch2,
    "Basic Energiser",
    DX * 0,
    9.25,
    "create_new_age:basic_energiser",
    shape="rsquare",
    deps=[q_gcoil],
    desc="Overcharges gold, iron, and diamond with FE to craft New Age magnetic alloys.",
)
q_e2 = add_item_quest(
    ch2,
    "Advanced Energiser",
    DX * 1,
    9.25,
    "create_new_age:advanced_energiser",
    shape="rsquare",
    deps=[q_e1],
    desc="Faster energising for larger factory setups.",
)
q_e3 = add_item_quest(
    ch2,
    "Reinforced Energiser",
    DX * 2,
    9.25,
    "create_new_age:reinforced_energiser",
    shape="rsquare",
    deps=[q_e2],
    desc="Top-tier high-speed energising station.",
)
q_rmag = add_item_quest(
    ch2,
    "Redstone Magnet",
    DX * 3,
    9.25,
    "create_new_age:redstone_magnet",
    shape="rsquare",
    deps=[q_e1],
    desc="First magnetic upgrade over raw Magnetite for stronger Generator Coils.",
)
q_lmag = add_item_quest(
    ch2,
    "Layered Magnet",
    DX * 4,
    9.25,
    "create_new_age:layered_magnet",
    shape="rsquare",
    deps=[q_rmag],
    desc="Mid-tier magnet crafted with overcharged Gold and Iron.",
)
q_fmag = add_item_quest(
    ch2,
    "Fluxuated Magnetite",
    DX * 5,
    9.25,
    "create_new_age:fluxuated_magnetite",
    shape="rsquare",
    deps=[q_lmag],
    desc="High-flux magnet using overcharged Diamonds.",
)
q_nmag = add_item_quest(
    ch2,
    "Netherite Magnet",
    DX * 6,
    9.25,
    "create_new_age:netherite_magnet",
    shape="rsquare",
    deps=[q_fmag],
    desc="Peak magnetic efficiency for mega Generator Coil power plants.",
)
q_bmot = add_item_quest(
    ch2,
    "Basic Electric Motor",
    DX * 7,
    9.25,
    "create_new_age:basic_motor",
    deps=[q_e1],
    desc="Create: New Age — FE-to-SU motor; pair with extensions for higher stress capacity.",
)
q_amot = add_item_quest(
    ch2,
    "Advanced Motor",
    DX * 8,
    9.25,
    "create_new_age:advanced_motor",
    deps=[q_bmot],
    desc="Higher-torque FE motor for heavy Brass Age assembly lines.",
)
add_item_quest(
    ch2,
    "Reinforced Motor",
    DX * 9,
    9.25,
    "create_new_age:reinforced_motor",
    deps=[q_amot],
    desc="Endgame FE-driven rotational powerhouse.",
)
q_thor = add_item_quest(
    ch2,
    "Thorium",
    DX * 0,
    10.5,
    "create_new_age:thorium",
    shape="rsquare",
    deps=[q_e1],
    desc="Mine underground Thorium Ore or multiply it with Crushing Wheels to fuel reactors.",
)
q_nfuel = add_item_quest(
    ch2,
    "Nuclear Fuel",
    DX * 1,
    10.5,
    "create_new_age:nuclear_fuel",
    shape="rsquare",
    deps=[q_thor],
    desc="Fissile rod fuel — handle safely and keep your reactor properly vented!",
)
q_rcase = add_item_quest(
    ch2,
    "Reactor Casing",
    DX * 2,
    10.5,
    "create_new_age:reactor_casing",
    shape="rsquare",
    deps=[q_nfuel],
    desc="Radiation-shielded shell surrounding every reactor structure.",
)
add_item_quest(
    ch2,
    "Reactor Glass",
    DX * 3,
    10.5,
    "create_new_age:reactor_glass",
    deps=[q_rcase],
    desc="Watch your reactor core glow safely from outside.",
)
q_rrod = add_item_quest(
    ch2,
    "Reactor Rod",
    DX * 4,
    10.5,
    "create_new_age:reactor_rod",
    shape="rsquare",
    deps=[q_rcase],
    desc="Houses Nuclear Fuel and outputs intense thermal energy.",
)
q_racc = add_item_quest(
    ch2,
    "Fuel Acceptor",
    DX * 5,
    10.5,
    "create_new_age:reactor_fuel_acceptor",
    shape="rsquare",
    deps=[q_rrod],
    desc="Feeds fresh Nuclear Fuel into connected Reactor Rods automatically.",
)
q_rvent = add_item_quest(
    ch2,
    "Reactor Heat Vent",
    DX * 6,
    10.5,
    "create_new_age:reactor_heat_vent",
    shape="rsquare",
    deps=[q_rrod],
    desc="Extracts reactor heat safely into Heat Pipes.",
)
q_hpipe = add_item_quest(
    ch2,
    "Heat Pipe",
    DX * 7,
    10.5,
    "create_new_age:heat_pipe",
    shape="rsquare",
    deps=[q_rvent],
    desc="Conducts thermal energy from reactors or Solar Heating Plates to boilers.",
)
add_item_quest(
    ch2,
    "Heat Pump",
    DX * 8,
    10.5,
    "create_new_age:heat_pump",
    deps=[q_hpipe],
    desc="Actively pushes heat further along long pipe runs.",
)
q_heater = add_item_quest(
    ch2,
    "Boiler Heater",
    DX * 9,
    10.5,
    "create_new_age:heater",
    shape="rsquare",
    deps=[q_hpipe],
    desc="Places directly under Fluid Tanks to boil Steam Engines cleanly off nuclear or solar heat!",
)
q_s1 = add_item_quest(
    ch2,
    "Solar Heating Plate",
    DX * 0,
    11.75,
    "create_new_age:basic_solar_heating_plate",
    deps=[q_hpipe],
    desc="Passive daytime heat source to drive Steam Engines via Heat Pipes.",
)
add_item_quest(
    ch2,
    "Advanced Solar Plate",
    DX * 1,
    11.75,
    "create_new_age:advanced_solar_heating_plate",
    deps=[q_s1],
    desc="Stronger thermal collection for clean daylight boilers.",
)


# ==============================================================================
# CHAPTER 3: STORAGE & DIGITAL NETWORKS
# ==============================================================================
ch3: list[dict] = []
ch3_imgs: list[dict] = []

add_banner(
    ch3_imgs,
    "ind_ch3_physical",
    0.0,
    "Upgrade physical barrels & backpacks first, then link them to Create via the Brass Storage Controller.",
)
q_scb = add_item_quest(
    ch3,
    "Copper Barrel",
    DX * 0,
    1.25,
    "sophisticatedstorage:copper_barrel",
    shape="rsquare",
    desc="First tiered upgrade over vanilla chests/barrels — supports upgrades and packing tape.",
)
q_sib = add_item_quest(
    ch3,
    "Iron Barrel",
    DX * 1,
    1.25,
    "sophisticatedstorage:iron_barrel",
    shape="rsquare",
    deps=[q_scb],
    desc="Solid mid-game bulk storage.",
)
q_sgb = add_item_quest(
    ch3,
    "Gold Barrel",
    DX * 2,
    1.25,
    "sophisticatedstorage:gold_barrel",
    shape="rsquare",
    deps=[q_sib],
    desc="Roomy storage with 3 upgrade slots.",
)
q_sdb = add_item_quest(
    ch3,
    "Diamond Barrel",
    DX * 3,
    1.25,
    "sophisticatedstorage:diamond_barrel",
    shape="rsquare",
    deps=[q_sgb],
    desc="Massive capacity ready for automated farms and quarries.",
)
add_item_quest(
    ch3,
    "Netherite Barrel",
    DX * 4,
    1.25,
    "sophisticatedstorage:netherite_barrel",
    shape="rsquare",
    deps=[q_sdb],
    desc="Top-tier single-block barrel — pair with Stack Upgrades for millions of items.",
)
q_supg = add_item_quest(
    ch3,
    "Storage Upgrade Base",
    DX * 5,
    1.25,
    "sophisticatedstorage:upgrade_base",
    shape="rsquare",
    deps=[q_press],
    desc="Create-integrated base using Iron Plates for all Sophisticated Storage upgrades.",
)
q_sctrl = add_item_quest(
    ch3,
    "Storage Controller",
    DX * 6,
    1.25,
    "sophisticatedstorage:controller",
    shape="rsquare",
    deps=[q_supg, q_bcase],
    desc="Create-gated hub (Brass Casing + Stock Link) uniting every adjacent barrel & chest!",
)
q_slink = add_item_quest(
    ch3,
    "Storage Link",
    DX * 7,
    1.25,
    "sophisticatedstorage:storage_link",
    deps=[q_sctrl],
    desc="Wireless link connecting remote barrels back to your Storage Controller.",
)
add_item_quest(
    ch3,
    "Storage I/O",
    DX * 8,
    1.25,
    "sophisticatedstorage:storage_io",
    deps=[q_slink],
    desc="Expose the entire Storage Controller network to pipes, funnels, and RS2 External Storage.",
)
q_bp = add_item_quest(
    ch3,
    "Backpack",
    DX * 0,
    2.5,
    "sophisticatedbackpacks:backpack",
    shape="rsquare",
    desc="Wearable, dyeable mobile storage — opens right from your Curios/Accessories slot!",
)
q_bpi = add_item_quest(
    ch3,
    "Iron Backpack",
    DX * 1,
    2.5,
    "sophisticatedbackpacks:iron_backpack",
    shape="rsquare",
    deps=[q_bp],
    desc="Expanded adventure pack with more upgrade slots.",
)
q_bpd = add_item_quest(
    ch3,
    "Diamond Backpack",
    DX * 2,
    2.5,
    "sophisticatedbackpacks:diamond_backpack",
    shape="rsquare",
    deps=[q_bpi],
    desc="Serious expedition capacity with plenty of utility slots.",
)
add_item_quest(
    ch3,
    "Netherite Backpack",
    DX * 3,
    2.5,
    "sophisticatedbackpacks:netherite_backpack",
    shape="rsquare",
    deps=[q_bpd],
    desc="Fireproof endgame backpack.",
)
q_st1 = add_item_quest(
    ch3,
    "Stack Upgrade T1",
    DX * 5,
    2.5,
    "sophisticatedstorage:stack_upgrade_tier_1",
    deps=[q_supg],
    desc="Doubles stack sizes per slot inside Sophisticated Storage.",
)
add_item_quest(
    ch3,
    "Stack Upgrade T5",
    DX * 6,
    2.5,
    "sophisticatedstorage:stack_upgrade_tier_5",
    deps=[q_st1],
    desc="Netherite-tier 32x stack multiplier for industrial bulk barrels!",
)
add_item_quest(
    ch3,
    "Adv. Pickup Upgrade",
    DX * 7,
    2.5,
    "sophisticatedstorage:advanced_pickup_upgrade",
    deps=[q_supg, q_etube],
    desc="Filtered auto-pickup (Create Brass + Electron Tube).",
)
add_item_quest(
    ch3,
    "Adv. Magnet Upgrade",
    DX * 8,
    2.5,
    "sophisticatedstorage:advanced_magnet_upgrade",
    deps=[q_supg, q_etube],
    desc="Pulls filtered loot directly into your storage or backpack.",
)

add_banner(
    ch3_imgs,
    "ind_ch3_rs_core",
    4.0,
    "Progress through our custom Create 6 Refined Storage 2 recipes: Milling, Heated Mixing, Compacting & Sequenced Assembly!",
)
q_sil = add_item_quest(
    ch3,
    "Silicon",
    DX * 0,
    5.25,
    "refinedstorage:silicon",
    shape="rsquare",
    deps=[q_mill],
    desc="Milled from Nether Quartz in a Create Millstone or Crushing Wheel (with 25% bonus!).",
)
q_qei = add_item_quest(
    ch3,
    "Quartz Enriched Iron",
    DX * 1,
    5.25,
    "refinedstorage:quartz_enriched_iron",
    shape="rsquare",
    deps=[q_burner],
    desc="Heated-mixed in a Create Basin — structural alloy of Refined Storage 2.",
)
q_pb = add_item_quest(
    ch3,
    "Processor Binding",
    DX * 2,
    5.25,
    "refinedstorage:processor_binding",
    shape="rsquare",
    deps=[q_press],
    desc="Compacted in a heated/unheated Basin as the base of every RS2 processor.",
)
q_p1 = add_item_quest(
    ch3,
    "Basic Processor",
    DX * 3,
    5.25,
    "refinedstorage:basic_processor",
    shape="rsquare",
    deps=[q_sil, q_pb, q_etube],
    desc="Sequenced Assembly on Processor Binding (Redstone -> Polished Rose Quartz -> Electron Tube -> Press).",
)
q_p2 = add_item_quest(
    ch3,
    "Improved Processor",
    DX * 4,
    5.25,
    "refinedstorage:improved_processor",
    shape="rsquare",
    deps=[q_p1],
    desc="Gold-tier Sequenced Assembly processor for Grids, Drives, and Upgrades.",
)
q_p3 = add_item_quest(
    ch3,
    "Advanced Processor",
    DX * 5,
    5.25,
    "refinedstorage:advanced_processor",
    shape="rsquare",
    deps=[q_p2],
    desc="Diamond-tier Sequenced Assembly processor for Controllers, Autocrafters & Mega Disks.",
)
q_mc = add_item_quest(
    ch3,
    "RS Machine Casing",
    DX * 6,
    5.25,
    "refinedstorage:machine_casing",
    shape="rsquare",
    deps=[q_bcase, q_qei],
    desc="2-loop Sequenced Assembly on a Brass Casing with Quartz Enriched Iron.",
)
q_rsctrl = add_item_quest(
    ch3,
    "RS2 Controller",
    DX * 7,
    5.25,
    "refinedstorage:controller",
    shape="rsquare",
    deps=[q_mc, q_p3, q_crafter, q_accum],
    desc="Mechanical Crafted heart of your digital network — feed it steady FE power!",
)
q_drive = add_item_quest(
    ch3,
    "Disk Drive",
    DX * 8,
    5.25,
    "refinedstorage:disk_drive",
    shape="rsquare",
    deps=[q_rsctrl],
    desc="Create-integrated using an Item Vault — holds up to 8 item, fluid, energy, or Source disks.",
)
add_item_quest(
    ch3,
    "Construction Core",
    DX * 0,
    6.5,
    "refinedstorage:construction_core",
    deps=[q_dep, q_p1],
    desc="Deployed processor core used for placement, exporting, and building machines.",
)
add_item_quest(
    ch3,
    "Destruction Core",
    DX * 1,
    6.5,
    "refinedstorage:destruction_core",
    deps=[q_dep, q_p1],
    desc="Deployed processor core used for importing and breaking blocks.",
)
q_1k = add_item_quest(
    ch3,
    "1k Storage Disk",
    DX * 2,
    6.5,
    "refinedstorage:1k_storage_disk",
    shape="rsquare",
    deps=[q_drive],
    desc="Your very first digital storage disk.",
)
add_item_quest(
    ch3,
    "64k Storage Disk",
    DX * 3,
    6.5,
    "refinedstorage:64k_storage_disk",
    shape="rsquare",
    deps=[q_1k],
    desc="Core base-mod maximum item disk — plenty for mid-game before ExtraStorage!",
)
add_item_quest(
    ch3,
    "64B Fluid Disk",
    DX * 4,
    6.5,
    "refinedstorage:64b_fluid_storage_disk",
    deps=[q_drive],
    desc="Store water, diesel, biofuels, and liquid experience digitally.",
)
add_item_quest(
    ch3,
    "Crafting Grid",
    DX * 5,
    6.5,
    "refinedstorage:crafting_grid",
    deps=[q_rsctrl],
    desc="Access and craft across every item in your entire network from one screen.",
)
add_item_quest(
    ch3,
    "Importer",
    DX * 6,
    6.5,
    "refinedstorage:importer",
    deps=[q_rsctrl],
    desc="Pulls items or fluids from chests and machines into your network.",
)
add_item_quest(
    ch3,
    "Exporter",
    DX * 7,
    6.5,
    "refinedstorage:exporter",
    deps=[q_rsctrl],
    desc="Pushes requested items or fluids out into machines automatically.",
)
add_item_quest(
    ch3,
    "External Storage",
    DX * 8,
    6.5,
    "refinedstorage:external_storage",
    deps=[q_rsctrl],
    desc="Attach directly to your Sophisticated Storage Controller so barrels appear inside RS2!",
)
q_rsupg = add_item_quest(
    ch3,
    "RS Upgrade Base",
    DX * 9,
    5.25,
    "refinedstorage:upgrade",
    deps=[q_p2],
    desc="Create-gated using 2x Brass Plates.",
)
add_item_quest(
    ch3,
    "Speed Upgrade",
    DX * 9,
    6.5,
    "refinedstorage:speed_upgrade",
    deps=[q_rsupg],
    desc="Dramatically accelerates Importers, Exporters, and Destructors.",
)

add_banner(
    ch3_imgs,
    "ind_ch3_autocraft",
    8.0,
    "Automate crafting recipes, maintain stock levels with RSRequestify, and scale to 16,384k disks & Mega Cable Tiers.",
)
q_pgrid = add_item_quest(
    ch3,
    "Pattern Grid",
    DX * 0,
    9.25,
    "refinedstorage:pattern_grid",
    shape="rsquare",
    deps=[q_rsctrl],
    desc="Encode crafting and processing patterns for automated production.",
)
q_auto = add_item_quest(
    ch3,
    "Autocrafter",
    DX * 1,
    9.25,
    "refinedstorage:autocrafter",
    shape="rsquare",
    deps=[q_pgrid],
    desc="Craft items on demand or attach to Create Mixers, Presses, and Mechanical Crafters.",
)
q_amgr = add_item_quest(
    ch3,
    "Autocrafter Manager",
    DX * 2,
    9.25,
    "refinedstorage:autocrafter_manager",
    shape="rsquare",
    deps=[q_auto],
    desc="Organize and edit every Autocrafter pattern across your entire base from one terminal.",
)
q_req = add_item_quest(
    ch3,
    "RS Requester",
    DX * 3,
    9.25,
    "rsrequestify:requester",
    shape="rsquare",
    deps=[q_auto],
    desc="RSRequestify — Automatically triggers autocrafting to keep target stock levels topped up!",
)
add_item_quest(
    ch3,
    "Crafting Emitter",
    DX * 4,
    9.25,
    "rsrequestify:crafting_emitter",
    deps=[q_req],
    desc="RSRequestify — Outputs redstone whenever a specific autocraft is active.",
)
q_np = add_item_quest(
    ch3,
    "Neural Processor",
    DX * 5,
    9.25,
    "extrastorage:neural_processor",
    shape="rsquare",
    deps=[q_p3, q_prec],
    desc="ExtraStorage — Sequenced Assembly on a Precision Mechanism!",
)
q_256 = add_item_quest(
    ch3,
    "256k Storage Disk",
    DX * 6,
    9.25,
    "extrastorage:disk_256k",
    shape="rsquare",
    deps=[q_np],
    desc="First ExtraStorage mega-capacity tier.",
)
q_1024 = add_item_quest(
    ch3,
    "1024k Storage Disk",
    DX * 7,
    9.25,
    "extrastorage:disk_1024k",
    shape="rsquare",
    deps=[q_256],
    desc="Million-item digital disk.",
)
q_4096 = add_item_quest(
    ch3,
    "4096k Storage Disk",
    DX * 8,
    9.25,
    "extrastorage:disk_4096k",
    shape="rsquare",
    deps=[q_1024],
    desc="Massive multi-million item storage.",
)
q_16m = add_item_quest(
    ch3,
    "16384k Storage Disk",
    DX * 9,
    9.25,
    "extrastorage:disk_16384k",
    shape="rsquare",
    deps=[q_4096],
    desc="Endgame hoarders' dream — 16 million items in a single slot.",
)
q_dc = add_item_quest(
    ch3,
    "Diamond Crafter",
    DX * 0,
    10.5,
    "extrastorage:diamond_crafter",
    deps=[q_np],
    desc="High-speed, high-slot autocrafter upgrade.",
)
add_item_quest(
    ch3,
    "Netherite Crafter",
    DX * 1,
    10.5,
    "extrastorage:netherite_crafter",
    deps=[q_dc],
    desc="Blazing-fast endgame autocrafter with massive pattern capacity.",
)
q_ei = add_item_quest(
    ch3,
    "Elite Importer",
    DX * 3,
    10.5,
    "cabletiers:elite_importer",
    deps=[q_auto],
    desc="Cable Tiers — Multi-slot high-speed importer.",
)
q_ui = add_item_quest(
    ch3,
    "Ultra Importer",
    DX * 4,
    10.5,
    "cabletiers:ultra_importer",
    deps=[q_ei],
    desc="Cable Tiers — Stack-per-tick throughput for huge farms.",
)
add_item_quest(
    ch3,
    "Mega Importer",
    DX * 5,
    10.5,
    "cabletiers:mega_importer",
    deps=[q_ui],
    desc="Cable Tiers — Extreme industrial import speed.",
)
q_ea = add_item_quest(
    ch3,
    "Elite Autocrafter",
    DX * 6,
    10.5,
    "cabletiers:elite_autocrafter",
    deps=[q_auto],
    desc="Cable Tiers — Upgraded multi-speed autocrafter.",
)
q_ma = add_item_quest(
    ch3,
    "Mega Autocrafter",
    DX * 7,
    10.5,
    "cabletiers:mega_autocrafter",
    shape="rsquare",
    deps=[q_ea],
    desc="Cable Tiers — Endgame parallel crafting monster.",
)

add_banner(
    ch3_imgs,
    "ind_ch3_wireless",
    12.0,
    "Go fully wireless across dimensions, store FE & Ars Nouveau Source on RS2 disks, and cook straight from storage.",
)
q_wt = add_item_quest(
    ch3,
    "Wireless Transmitter",
    DX * 0,
    13.25,
    "refinedstorage:wireless_transmitter",
    shape="rsquare",
    deps=[q_rsctrl],
    desc="Broadcasts your RS2 network locally using Create Redstone Links.",
)
q_wg = add_item_quest(
    ch3,
    "Wireless Grid",
    DX * 1,
    13.25,
    "refinedstorage:wireless_grid",
    shape="rsquare",
    deps=[q_wt],
    desc="Pocket access to your entire storage network.",
)
q_wcg = add_item_quest(
    ch3,
    "Wireless Crafting Grid",
    DX * 2,
    13.25,
    "refinedstorage_quartz_arsenal:wireless_crafting_grid",
    shape="rsquare",
    deps=[q_wg],
    desc="Quartz Arsenal — Full 3x3 crafting anywhere inside wireless range.",
)
q_ug = add_item_quest(
    ch3,
    "Wireless Universal Grid",
    DX * 3,
    13.25,
    "universalgrid:wireless_universal_grid",
    shape="rsquare",
    deps=[q_wcg],
    desc="Universal Grid — Switches between Grid, Crafting, Pattern & Autocrafting Monitor in one device!",
)
q_inf = add_item_quest(
    ch3,
    "Infinity Range Booster",
    DX * 4,
    13.25,
    "rsinfinitybooster:infinity_card",
    shape="rsquare",
    deps=[q_ug],
    desc="Unlimited same-dimension range (power-gated at 512 FE/t — keep your power plant running!).",
)
q_dim = add_item_quest(
    ch3,
    "Dimension Card",
    DX * 5,
    13.25,
    "rsinfinitybooster:dimension_card",
    shape="rsquare",
    deps=[q_inf],
    desc="Cross-dimensional RS2 access from the Nether, End, or Aether (power-gated at 2,048 FE/t!).",
)
q_edisk = add_item_quest(
    ch3,
    "64k Energy Disk",
    DX * 6,
    13.25,
    "refinedtypes:64k_energy_storage_disk",
    deps=[q_drive],
    desc="Refined Types — Store Forge Energy directly inside your RS2 Disk Drive!",
)
add_item_quest(
    ch3,
    "1024k Energy Disk",
    DX * 7,
    13.25,
    "refinedtypes:1024k_energy_storage_disk",
    deps=[q_edisk],
    desc="Refined Types — Massive digital FE battery bank.",
)
q_sdisk = add_item_quest(
    ch3,
    "64B Source Disk",
    DX * 8,
    13.25,
    "refinedtypes:64b_source_storage_disk",
    deps=[q_drive],
    desc="Refined Types — Light bridge to Ars Nouveau: store Source inside your RS2 network!",
)
q_sdisk2 = add_item_quest(
    ch3,
    "1024B Source Disk",
    DX * 9,
    13.25,
    "refinedtypes:1024b_source_storage_disk",
    deps=[q_sdisk],
    desc="Refined Types — Endgame Ars Nouveau Source archive on a single disk.",
)
add_item_quest(
    ch3,
    "Wireless Cooking Pot",
    DX * 0,
    14.5,
    "refineddelight:wireless_cooking_pot",
    deps=[q_wt],
    desc="Refined Delight — Light Culinary bridge: cook Farmer's Delight meals straight from RS2!",
)


# ==============================================================================
# CHAPTER 4: LOGISTICS, RAILS & SMART AUTOMATION
# ==============================================================================
ch4: list[dict] = []
ch4_imgs: list[dict] = []

add_banner(
    ch4_imgs,
    "ind_ch4_packages",
    0.0,
    "Automate physical item & fluid routing with Create 6 Packagers, Frogports, Factory Gauges, and Robo-Bees.",
)
q_pkg = add_item_quest(
    ch4,
    "Packager",
    DX * 0,
    1.25,
    "create:packager",
    shape="rsquare",
    deps=[q_bcase],
    desc="Boxes items from chests/vaults into addressed cardboard packages.",
)
q_frog = add_item_quest(
    ch4,
    "Package Frogport",
    DX * 1,
    1.25,
    "create:package_frogport",
    shape="rsquare",
    deps=[q_pkg],
    desc="Sends and grabs packages gliding overhead along Chain Conveyors.",
)
q_cconv = add_item_quest(
    ch4,
    "Chain Conveyor",
    DX * 2,
    1.25,
    "create:chain_conveyor",
    shape="rsquare",
    deps=[q_frog],
    desc="Overhead factory zipline for packages — players can ride them with a Wrench too!",
)
q_slink6 = add_item_quest(
    ch4,
    "Stock Link",
    DX * 3,
    1.25,
    "create:stock_link",
    shape="rsquare",
    deps=[q_cconv],
    desc="Exposes any attached vault, chest, or barrel to Create 6's wireless Stock Network.",
)
q_stick = add_item_quest(
    ch4,
    "Stock Ticker",
    DX * 4,
    1.25,
    "create:stock_ticker",
    shape="rsquare",
    deps=[q_slink6],
    desc="Staff it with a Blaze Burner or Mob to order packages from anywhere in your factory!",
)
q_fg = add_item_quest(
    ch4,
    "Factory Gauge",
    DX * 5,
    1.25,
    "create:factory_gauge",
    shape="rsquare",
    deps=[q_stick],
    desc="Set target stock levels and auto-request production across your entire factory.",
)
q_fmech = add_item_quest(
    ch4,
    "Fluid Mechanism",
    DX * 6,
    1.25,
    "create_factory_logistics:fluid_mechanism",
    deps=[q_prec],
    desc="Create: Factory Logistics — Unlocks packaged fluid transport.",
)
q_jpack = add_item_quest(
    ch4,
    "Jar Packager",
    DX * 7,
    1.25,
    "create_factory_logistics:jar_packager",
    deps=[q_fmech],
    desc="Boxes fluids into jars for Frogport & Chain Conveyor routing.",
)
add_item_quest(
    ch4,
    "Factory Fluid Gauge",
    DX * 8,
    1.25,
    "create_factory_logistics:factory_fluid_gauge",
    deps=[q_jpack],
    desc="Automatically maintains fluid stock levels across your network.",
)
q_bee = add_item_quest(
    ch4,
    "Robo-Bee",
    DX * 0,
    2.5,
    "create_mobile_packages:robo_bee",
    shape="rsquare",
    deps=[q_pkg],
    desc="Create: Mobile Packages — Autonomous delivery bee (range capped at 256 blocks).",
)
q_port = add_item_quest(
    ch4,
    "Robo-Bee Port",
    DX * 1,
    2.5,
    "create_mobile_packages:bee_port",
    shape="rsquare",
    deps=[q_bee],
    desc="Launches and receives Robo-Bees carrying packages directly to you or remote chests.",
)
add_item_quest(
    ch4,
    "Mobile Packager",
    DX * 2,
    2.5,
    "create_mobile_packages:mobile_packager",
    deps=[q_port],
    desc="Dispatch items from your inventory back into your storage network via Robo-Bee.",
)
add_item_quest(
    ch4,
    "Portable Stock Ticker",
    DX * 3,
    2.5,
    "create_mobile_packages:portable_stock_ticker",
    deps=[q_port, q_stick],
    desc="Order packages from your factory while exploring out in the field!",
)

add_banner(
    ch4_imgs,
    "ind_ch4_rails",
    4.0,
    "Lay automated freight trains with Steam 'n' Rails signals and zip across bases via Hypertubes.",
)
q_rcas = add_item_quest(
    ch4,
    "Train Casing",
    DX * 0,
    5.25,
    "create:railway_casing",
    shape="rsquare",
    deps=[q_bcase],
    desc="Crafted from Brass Casing and Sturdy Sheet — unlocks automated Create Trains.",
)
q_trk = add_item_quest(
    ch4,
    "Train Track",
    DX * 1,
    5.25,
    "create:track",
    shape="rsquare",
    deps=[q_rcas],
    desc="Curves smoothly over long distances and bridges across terrain.",
)
q_stat = add_item_quest(
    ch4,
    "Train Station",
    DX * 2,
    5.25,
    "create:track_station",
    shape="rsquare",
    deps=[q_trk],
    desc="Assemble train contraptions and define scheduled stops.",
)
q_ctrl = add_item_quest(
    ch4,
    "Train Controls",
    DX * 3,
    5.25,
    "create:controls",
    shape="rsquare",
    deps=[q_stat],
    desc="Drive manually or hand the seat to a Blaze Burner or Conductor.",
)
q_sched = add_item_quest(
    ch4,
    "Train Schedule",
    DX * 4,
    5.25,
    "create:schedule",
    shape="rsquare",
    deps=[q_ctrl],
    desc="Program autonomous round-trip freight & passenger routes.",
)
add_item_quest(
    ch4,
    "Conductor's Cap",
    DX * 5,
    5.25,
    "railways:white_conductor_cap",
    deps=[q_stat],
    desc="Steam 'n' Rails — Put on a Conductor to drive trains or trigger remote redstone!",
)
add_item_quest(
    ch4,
    "Track Coupler",
    DX * 6,
    5.25,
    "railways:track_coupler",
    deps=[q_trk],
    desc="Steam 'n' Rails — Dynamically couple and decouple rolling stock.",
)
add_item_quest(
    ch4,
    "Semaphore",
    DX * 7,
    5.25,
    "railways:semaphore",
    deps=[q_trk],
    desc="Steam 'n' Rails — Classic mechanical railway signal arms.",
)
add_item_quest(
    ch4,
    "Monorail Track",
    DX * 8,
    5.25,
    "railways:track_monorail",
    deps=[q_trk],
    desc="Steam 'n' Rails — Sleek elevated transit rails.",
)
add_item_quest(
    ch4,
    "Brass Pilot",
    DX * 9,
    5.25,
    "bellsandwhistles:brass_pilot",
    deps=[q_stat],
    desc="Bells & Whistles — Decorative cowcatchers & train headlights.",
)
q_ht = add_item_quest(
    ch4,
    "Hypertube",
    DX * 0,
    6.5,
    "create_hypertube:hypertube",
    shape="rsquare",
    deps=[q_bcase],
    desc="Create: Hypertube — High-speed pneumatic player transport tubes!",
)
q_hte = add_item_quest(
    ch4,
    "Hypertube Entrance",
    DX * 1,
    6.5,
    "create_hypertube:hypertube_entrance",
    shape="rsquare",
    deps=[q_ht],
    desc="Step in to get launched through your tube network.",
)
add_item_quest(
    ch4,
    "Hypertube Accelerator",
    DX * 2,
    6.5,
    "create_hypertube:hypertube_accelerator",
    deps=[q_hte],
    desc="Boosts travel speed across long-distance base links.",
)
add_item_quest(
    ch4,
    "Hypertube Junction",
    DX * 3,
    6.5,
    "create_hypertube:hypertube_junction",
    deps=[q_hte],
    desc="Split and route pneumatic transit lines between buildings.",
)

add_banner(
    ch4_imgs,
    "ind_ch4_routers",
    8.0,
    "Compact, Brass-Age wireless item manipulation via our create_modular_routers/ Sequenced Assembly recipes.",
)
q_bm = add_item_quest(
    ch4,
    "Blank Module",
    DX * 0,
    9.25,
    "modularrouters:blank_module",
    shape="rsquare",
    deps=[q_prq],
    desc="Sequenced Assembly base for every Modular Router module.",
)
q_bu = add_item_quest(
    ch4,
    "Blank Upgrade",
    DX * 1,
    9.25,
    "modularrouters:blank_upgrade",
    shape="rsquare",
    deps=[q_bcase],
    desc="Sequenced Assembly base for speed, stack, and range upgrades.",
)
q_ac = add_item_quest(
    ch4,
    "Augment Core",
    DX * 2,
    9.25,
    "modularrouters:augment_core",
    shape="rsquare",
    deps=[q_dep, q_bm],
    desc="Deployed core for advanced router augments.",
)
q_mr = add_item_quest(
    ch4,
    "Modular Router",
    DX * 3,
    9.25,
    "modularrouters:modular_router",
    shape="rsquare",
    deps=[q_ac, q_prec],
    desc="Brass-Age Sequenced Assembly powerhouse for compact automation.",
)
add_item_quest(
    ch4,
    "Puller Module Mk2",
    DX * 4,
    9.25,
    "modularrouters:puller_module_2",
    deps=[q_mr],
    desc="Ranged item pulling from any linked container.",
)
q_sm2 = add_item_quest(
    ch4,
    "Sender Module Mk2",
    DX * 5,
    9.25,
    "modularrouters:sender_module_2",
    deps=[q_mr],
    desc="Wirelessly sends items up to 24 blocks away.",
)
add_item_quest(
    ch4,
    "Sender Module Mk3",
    DX * 6,
    9.25,
    "modularrouters:sender_module_3",
    deps=[q_sm2],
    desc="Cross-dimensional wireless sender using a Create Redstone Link.",
)
add_item_quest(
    ch4,
    "Distributor Module",
    DX * 7,
    9.25,
    "modularrouters:distributor_module",
    deps=[q_mr],
    desc="Round-robin distribution across multiple linked inventories.",
)
add_item_quest(
    ch4,
    "Vacuum Module",
    DX * 8,
    9.25,
    "modularrouters:vacuum_module",
    deps=[q_mr],
    desc="Collects dropped items around your farms silently.",
)
add_item_quest(
    ch4,
    "MR Speed Upgrade",
    DX * 9,
    9.25,
    "modularrouters:speed_upgrade",
    deps=[q_bu],
    desc="Makes routers tick up to every 2 ticks.",
)

add_banner(
    ch4_imgs,
    "ind_ch4_crossmod",
    10.75,
    "Light cross-mod bridges: automated villager trading, Slice & Dice farming, Enchantment Industry, and Silent Gear alloys.",
)
add_item_quest(
    ch4,
    "Trading Depot",
    DX * 0,
    12.0,
    "trading_floor:trading_depot",
    deps=[q_bcase],
    desc="Create: Trading Floor — Automate villager trades via belts, funnels, and depots.",
)
q_slc = add_item_quest(
    ch4,
    "Slicer",
    DX * 1,
    12.0,
    "sliceanddice:slicer",
    deps=[q_saw],
    desc="Slice & Dice — Automated Farmer's Delight cutting board for food & biofuel prep.",
)
add_item_quest(
    ch4,
    "Sprinkler",
    DX * 2,
    12.0,
    "sliceanddice:sprinkler",
    deps=[q_slc, q_pipe],
    desc="Slice & Dice — Fertilizes and waters surrounding farm plots automatically.",
)
q_mg = add_item_quest(
    ch4,
    "Mechanical Grindstone",
    DX * 3,
    12.0,
    "create_enchantment_industry:mechanical_grindstone",
    shape="rsquare",
    deps=[q_ccase],
    desc="Create: Enchantment Industry — Strips enchantments into liquid Experience.",
)
q_exh = add_item_quest(
    ch4,
    "Experience Hatch",
    DX * 4,
    12.0,
    "create_enchantment_industry:experience_hatch",
    shape="rsquare",
    deps=[q_mg],
    desc="Stand next to it to deposit or withdraw liquid XP from tanks.",
)
q_prt = add_item_quest(
    ch4,
    "Printer",
    DX * 5,
    12.0,
    "create_enchantment_industry:printer",
    shape="rsquare",
    deps=[q_exh],
    desc="Duplicate enchanted books, patterns, and nametags using liquid Experience.",
)
q_be = add_item_quest(
    ch4,
    "Blaze Enchanter",
    DX * 6,
    12.0,
    "create_enchantment_industry:blaze_enchanter",
    shape="rsquare",
    deps=[q_prt, q_burner],
    desc="Upgrades enchanted gear past vanilla limits with Super Experience!",
)
q_bf = add_item_quest(
    ch4,
    "Blaze Forger",
    DX * 7,
    12.0,
    "create_enchantment_industry:blaze_forger",
    shape="rsquare",
    deps=[q_be],
    desc="Combines high-level books and equipment using liquid Experience.",
)
q_sxb = add_item_quest(
    ch4,
    "Super Experience Block",
    DX * 8,
    12.0,
    "create_enchantment_industry:super_experience_block",
    shape="rsquare",
    deps=[q_bf],
    desc="Dense solidified Hyper/Super Experience — fuel for Apothic-tier enchanting!",
)
q_sg_ci = add_item_quest(
    ch4,
    "Crimson Iron Ingot",
    DX * 0,
    13.25,
    "silentgear:crimson_iron_ingot",
    shape="rsquare",
    deps=[q_crusher],
    desc="Crush Nether Crimson Iron Ore in Create Crushing Wheels for extra yield.",
)
q_sg_as = add_item_quest(
    ch4,
    "Azure Silver Ingot",
    DX * 1,
    13.25,
    "silentgear:azure_silver_ingot",
    shape="rsquare",
    deps=[q_crusher],
    desc="Crush End Azure Silver Ore in Create Crushing Wheels for extra yield.",
)
q_sg_bg = add_item_quest(
    ch4,
    "Blaze Gold Ingot",
    DX * 2,
    13.25,
    "silentgear:blaze_gold_ingot",
    shape="rsquare",
    deps=[q_burner],
    desc="Heated-mixed in a Create Basin (create_silent_gear/ compatibility).",
)
q_sg_cs = add_item_quest(
    ch4,
    "Crimson Steel Ingot",
    DX * 3,
    13.25,
    "silentgear:crimson_steel_ingot",
    shape="rsquare",
    deps=[q_sg_ci, q_sg_bg],
    desc="Superheated-mixed endgame Silent Gear Nether alloy.",
)
q_sg_ae = add_item_quest(
    ch4,
    "Azure Electrum Ingot",
    DX * 4,
    13.25,
    "silentgear:azure_electrum_ingot",
    shape="rsquare",
    deps=[q_sg_as],
    desc="Superheated-mixed high-speed End alloy.",
)
q_sg_ts = add_item_quest(
    ch4,
    "Tyrian Steel Ingot",
    DX * 5,
    13.25,
    "silentgear:tyrian_steel_ingot",
    shape="rsquare",
    deps=[q_sg_cs, q_sg_ae],
    desc="Apex Silent Gear alloy forged via Create Superheated Mixing!",
)
add_item_quest(
    ch4,
    "Fluid Hatch",
    DX * 6,
    13.25,
    "create_dragons_plus:fluid_hatch",
    deps=[q_ccase],
    desc="Create: Dragons Plus — Quick bucket/player fluid interface for any tank.",
)


# ==============================================================================
# CHAPTER 5: SKIES, SEAS & MASTER ENGINEERING
# ==============================================================================
ch5: list[dict] = []
ch5_imgs: list[dict] = []

add_banner(
    ch5_imgs,
    "ind_ch5_mobility",
    0.0,
    "Upgrade your Copper Backtank into a Netherite Jetpack, glide on an Ornithopter, and craft Create-gated Compasses.",
)
q_jp = add_item_quest(
    ch5,
    "Create Jetpack",
    DX * 0,
    1.25,
    "create_jetpack:jetpack",
    shape="rsquare",
    deps=[q_backtank, q_prec],
    desc="Hover and fly smoothly using pressurized air from a Backtank!",
)
q_njp = add_item_quest(
    ch5,
    "Netherite Jetpack",
    DX * 1,
    1.25,
    "create_jetpack:netherite_jetpack",
    shape="rsquare",
    deps=[q_jp],
    desc="Fireproof, armored endgame flight pack.",
)
q_orn = add_item_quest(
    ch5,
    "Ornithopter Glider",
    DX * 2,
    1.25,
    "createornithopterglider:ornithopterglider",
    shape="rsquare",
    deps=[q_prec],
    desc="Mechanical flapping glider — stylish alternative to Elytra across dimensions!",
)
q_nc = add_item_quest(
    ch5,
    "Nature's Compass",
    DX * 3,
    1.25,
    "naturescompass:naturescompass",
    shape="rsquare",
    deps=[q_prq, q_bcase],
    desc="Create-gated (Brass + Polished Rose Quartz) biome locator.",
)
add_item_quest(
    ch5,
    "Explorer's Compass",
    DX * 4,
    1.25,
    "explorerscompass:explorerscompass",
    shape="rsquare",
    deps=[q_nc, q_crafter],
    desc="Mechanical Crafted (Precision Mechanism + Ender Eye) structure locator.",
)

add_banner(
    ch5_imgs,
    "ind_ch5_ships",
    2.75,
    "Build your fleet through our create_small_ships/ recipes: cotton sails, copper plating, iron scantlings & cannons.",
)
q_sail = add_item_quest(
    ch5,
    "Ship Cotton Sail",
    DX * 0,
    4.0,
    "smallships:sail",
    shape="rsquare",
    deps=[q_alloy],
    desc="Create-integrated using White Sails and rope.",
)
q_cog = add_item_quest(
    ch5,
    "Oak Cog",
    DX * 1,
    4.0,
    "smallships:oak_cog",
    shape="rsquare",
    deps=[q_sail],
    desc="Reliable starter merchant vessel with cargo holds.",
)
q_gal = add_item_quest(
    ch5,
    "Oak Galley",
    DX * 2,
    4.0,
    "smallships:oak_galley",
    shape="rsquare",
    deps=[q_cog],
    desc="Oar-powered coastal cruiser that stays fast even against the wind.",
)
q_brigg = add_item_quest(
    ch5,
    "Oak Brigg",
    DX * 3,
    4.0,
    "smallships:oak_brigg",
    shape="rsquare",
    deps=[q_gal],
    desc="Flagship broadside warship with massive cargo and cannon mounts!",
)
add_item_quest(
    ch5,
    "Oak Drakkar",
    DX * 4,
    4.0,
    "smallships:oak_drakkar",
    deps=[q_gal],
    desc="Sleek Viking longship built for fast coastal exploration.",
)
q_can = add_item_quest(
    ch5,
    "Ship Cannon",
    DX * 5,
    4.0,
    "smallships:cannon",
    deps=[q_press],
    desc="Mount onto any Small Ship for naval artillery.",
)
add_item_quest(
    ch5,
    "Cannon Ball",
    DX * 6,
    4.0,
    "smallships:cannon_ball",
    deps=[q_can],
    desc="Compacted in a Create Basin — stock up before sailing into ocean danger!",
)

add_banner(
    ch5_imgs,
    "ind_ch5_aviation",
    5.5,
    "Construct all-Create aircraft from airframes and engines up to the Scarlet Biplane and flying Warship.",
)
q_hull = add_item_quest(
    ch5,
    "Aircraft Hull",
    DX * 0,
    6.75,
    "immersive_aircraft:hull",
    shape="rsquare",
    deps=[q_press],
    desc="Create-integrated reinforced fuselage frame.",
)
q_asail = add_item_quest(
    ch5,
    "Aircraft Sail",
    DX * 1,
    6.75,
    "immersive_aircraft:sail",
    shape="rsquare",
    deps=[q_hull],
    desc="Lightweight canvas fabric for gliders and airships.",
)
q_prop = add_item_quest(
    ch5,
    "Propeller",
    DX * 2,
    6.75,
    "immersive_aircraft:propeller",
    shape="rsquare",
    deps=[q_hull],
    desc="Balanced iron/brass blades required for powered flight.",
)
q_eng = add_item_quest(
    ch5,
    "Aircraft Engine",
    DX * 3,
    6.75,
    "immersive_aircraft:engine",
    shape="rsquare",
    deps=[q_prop, q_burner],
    desc="Create-powered liquid/coal propulsion core.",
)
q_gyro = add_item_quest(
    ch5,
    "Gyrodyne",
    DX * 4,
    6.75,
    "immersive_aircraft:gyrodyne",
    shape="rsquare",
    deps=[q_asail],
    desc="Human-powered pedal helicopter — no fuel needed!",
)
q_air = add_item_quest(
    ch5,
    "Airship",
    DX * 5,
    6.75,
    "immersive_aircraft:airship",
    shape="rsquare",
    deps=[q_eng, q_gyro],
    desc="Relaxed exploration balloon fueled by biofuels or diesel.",
)
q_cair = add_item_quest(
    ch5,
    "Cargo Airship",
    DX * 6,
    6.75,
    "immersive_aircraft:cargo_airship",
    shape="rsquare",
    deps=[q_air],
    desc="Mobile sky freighter with huge onboard storage.",
)
q_war = add_item_quest(
    ch5,
    "Warship",
    DX * 7,
    6.75,
    "immersive_aircraft:warship",
    shape="rsquare",
    deps=[q_cair, q_crafter],
    desc="Colossal armored sky-fortress capable of carrying friends and cannons!",
)
q_bip = add_item_quest(
    ch5,
    "Biplane",
    DX * 0,
    8.0,
    "immersive_aircraft:biplane",
    shape="rsquare",
    deps=[q_eng],
    desc="Fast, nimble fixed-wing aircraft.",
)
q_quad = add_item_quest(
    ch5,
    "Quadrocopter",
    DX * 1,
    8.0,
    "immersive_aircraft:quadrocopter",
    deps=[q_eng],
    desc="Agile four-rotor builder's drone for vertical construction.",
)
q_bh = add_item_quest(
    ch5,
    "Bamboo Hopper",
    DX * 2,
    8.0,
    "immersive_aircraft:bamboo_hopper",
    deps=[q_bip],
    desc="Amphibious floatplane that lands cleanly on oceans and rivers.",
)
q_scar = add_item_quest(
    ch5,
    "Scarlet Biplane",
    DX * 3,
    8.0,
    "man_of_many_planes:scarlet_biplane",
    shape="rsquare",
    deps=[q_bip, q_crafter],
    desc="Man of Many Planes — Mechanical Crafted classic crimson ace fighter!",
)
add_item_quest(
    ch5,
    "Eco Engine",
    DX * 4,
    8.0,
    "immersive_aircraft:eco_engine",
    deps=[q_eng],
    desc="High-efficiency upgrade burning less Create biofuel per flight.",
)
add_item_quest(
    ch5,
    "Nether Engine",
    DX * 5,
    8.0,
    "immersive_aircraft:nether_engine",
    deps=[q_eng],
    desc="High-speed heavy thrust upgrade for big airframes.",
)
q_gd = add_item_quest(
    ch5,
    "Gyroscope Dials",
    DX * 6,
    8.0,
    "immersive_aircraft:gyroscope_dials",
    deps=[q_prec],
    desc="Precision Mechanism-stabilized flight instruments.",
)
add_item_quest(
    ch5,
    "Gyroscope HUD",
    DX * 7,
    8.0,
    "immersive_aircraft:gyroscope_hud",
    deps=[q_gd],
    desc="Full cockpit artificial horizon & pitch indicator.",
)
add_item_quest(
    ch5,
    "Rotary Cannon",
    DX * 8,
    8.0,
    "immersive_aircraft:rotary_cannon",
    deps=[q_bip],
    desc="Non-destructive aerial defense turret (block damage disabled in pack config).",
)
add_item_quest(
    ch5,
    "Bomb Bay",
    DX * 9,
    8.0,
    "immersive_aircraft:bomb_bay",
    deps=[q_war],
    desc="Aerial payload bay for clearing mobs from above.",
)

add_banner(
    ch5_imgs,
    "ind_ch5_mastery",
    9.5,
    "Six cross-chapter endgame trophies proving total mastery of Create 6, power, storage, logistics, and transit.",
)
c1 = add_item_quest(
    ch5,
    "Omnipresent Storage",
    DX * 0,
    11.0,
    "rsinfinitybooster:dimension_card",
    shape="gear",
    size=1.25,
    deps=[q_dim, q_16m, q_ma],
    desc="Hold a Dimension Card, Wireless Universal Grid, 16384k Disk & Mega Autocrafter.",
    extra_items=[
        ("rsinfinitybooster:dimension_card", 1),
        ("universalgrid:wireless_universal_grid", 1),
        ("extrastorage:disk_16384k", 1),
        ("cabletiers:mega_autocrafter", 1),
    ],
)
c2 = add_item_quest(
    ch5,
    "Atomic & Diesel Grid",
    DX * 1.5,
    11.0,
    "create_new_age:nuclear_fuel",
    shape="gear",
    size=1.25,
    deps=[q_hdeng, q_nmag, q_heater],
    desc="Build a Huge Diesel Engine, 4x Reactor Rods, 4x Netherite Magnets & 4x Accumulators.",
    extra_items=[
        ("createdieselgenerators:huge_diesel_engine", 1),
        ("create_new_age:reactor_rod", 4),
        ("create_new_age:netherite_magnet", 4),
        ("createaddition:modular_accumulator", 4),
    ],
)
c3 = add_item_quest(
    ch5,
    "Factory Tycoon",
    DX * 3.0,
    11.0,
    "create:factory_gauge",
    shape="gear",
    size=1.25,
    deps=[q_fg, q_bload, q_port, q_crusher],
    desc="Assemble a full 21x Mechanical Crafter wall, Crushing Wheels, 4x Factory Gauges, Brass Chunk Loader & Bee Port.",
    extra_items=[
        ("create:mechanical_crafter", 21),
        ("create:crushing_wheel", 2),
        ("create:factory_gauge", 4),
        ("create_power_loader:brass_chunk_loader", 1),
        ("create_mobile_packages:bee_port", 1),
    ],
)
c4 = add_item_quest(
    ch5,
    "Master of Sky & Sea",
    DX * 4.5,
    11.0,
    "immersive_aircraft:warship",
    shape="gear",
    size=1.25,
    deps=[q_njp, q_orn, q_war, q_scar, q_brigg],
    desc="Command a Netherite Jetpack, Ornithopter Glider, Warship, Scarlet Biplane & Oak Brigg.",
    extra_items=[
        ("create_jetpack:netherite_jetpack", 1),
        ("createornithopterglider:ornithopterglider", 1),
        ("immersive_aircraft:warship", 1),
        ("man_of_many_planes:scarlet_biplane", 1),
        ("smallships:oak_brigg", 1),
    ],
)
c5 = add_item_quest(
    ch5,
    "Arcane Machinist",
    DX * 6.0,
    11.0,
    "silentgear:tyrian_steel_ingot",
    shape="gear",
    size=1.25,
    deps=[q_sxb, q_sg_ts, q_sdisk2],
    desc="Unite magic & metal: Blaze Enchanter, Blaze Forger, Super Experience Block, 4x Tyrian Steel & 1024B Source Disk.",
    extra_items=[
        ("create_enchantment_industry:blaze_enchanter", 1),
        ("create_enchantment_industry:blaze_forger", 1),
        ("create_enchantment_industry:super_experience_block", 1),
        ("silentgear:tyrian_steel_ingot", 4),
        ("refinedtypes:1024b_source_storage_disk", 1),
    ],
)
add_item_quest(
    ch5,
    "Grand Engineer",
    DX * 3.0,
    12.6,
    "minecraft:nether_star",
    shape="gear",
    size=1.5,
    deps=[c1, c2, c3, c4, c5],
    desc="The ultimate Industry & Engineering capstone! Complete all 5 Master goals and hold the core late-game components.",
    extra_items=[
        ("create:precision_mechanism", 16),
        ("extrastorage:neural_processor", 4),
        ("create_new_age:nuclear_fuel", 4),
        ("modularrouters:modular_router", 4),
    ],
)


def write_chapter(filename: str, cid: str, order_idx: int, icon_id: str, qlist: list[dict], images: list[dict]) -> None:
    lines = [
        "{",
        "\tdefault_hide_dependency_lines: false",
        '\tdefault_quest_shape: "circle"',
        f'\tfilename: "{filename}"',
        f'\tgroup: "{GROUP_ID}"',
        "\ticon: {",
        f'\t\tid: "{icon_id}"',
        "\t}",
        f'\tid: "{cid}"',
    ]
    if not images:
        lines.append("\timages: [ ]")
    else:
        lines.append("\timages: [")
        for img in images:
            lines.append("\t\t{")
            lines.append("\t\t\talpha: 255")
            lines.append("\t\t\tcorner: true")
            lines.append(f"\t\t\theight: {img['height']}d")
            if img.get("hover"):
                lines.append("\t\t\thover: [")
                for hl in img["hover"]:
                    lines.append(f'\t\t\t\t"{esc(hl)}"')
                lines.append("\t\t\t]")
            lines.append(f'\t\t\timage: "{img["image"]}"')
            lines.append("\t\t\torder: 0")
            lines.append("\t\t\trotation: 0.0d")
            lines.append(f"\t\t\twidth: {img['width']}d")
            lines.append(f"\t\t\tx: {img['x']}d")
            lines.append(f"\t\t\ty: {img['y']}d")
            lines.append("\t\t}")
        lines.append("\t]")
    lines.extend(
        [
            f"\torder_index: {order_idx}",
            "\tquest_links: [ ]",
            "\tquests: [",
        ]
    )
    for q in qlist:
        lines.append("\t\t{")
        if q["deps"]:
            lines.append("\t\t\tdependencies: [")
            for did in q["deps"]:
                lines.append(f'\t\t\t\t"{did}"')
            lines.append("\t\t\t]")
        lines.append("\t\t\ticon: {")
        lines.append(f'\t\t\t\tid: "{q["icon"]}"')
        lines.append("\t\t\t}")
        lines.append(f'\t\t\tid: "{q["id"]}"')
        if q["shape"]:
            lines.append(f'\t\t\tshape: "{q["shape"]}"')
        if q["size"] is not None:
            lines.append(f"\t\t\tsize: {q['size']}d")
        lines.append("\t\t\ttasks: [")
        for t in q["tasks"]:
            lines.append("\t\t\t\t{")
            lines.append(f'\t\t\t\t\tid: "{t["id"]}"')
            lines.append("\t\t\t\t\titem: {")
            lines.append(f"\t\t\t\t\t\tcount: {t['count']}")
            lines.append(f'\t\t\t\t\t\tid: "{t["item"]}"')
            lines.append("\t\t\t\t\t}")
            lines.append('\t\t\t\t\ttype: "item"')
            lines.append("\t\t\t\t}")
        lines.append("\t\t\t]")
        lines.append(f"\t\t\tx: {q['x']}d")
        lines.append(f"\t\t\ty: {q['y']}d")
        lines.append("\t\t}")
    lines.append("\t]")
    lines.append("}")
    out_p = f"minecraft/config/ftbquests/quests/chapters/{filename}.snbt"
    with open(out_p, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


INDUSTRIAL_CHAPTERS = [
    ("mechanical_foundations", CH1_ID, 3, "create:precision_mechanism", ch1, ch1_imgs),
    ("power_oil_and_nuclear", CH2_ID, 4, "create_new_age:nuclear_fuel", ch2, ch2_imgs),
    ("storage_and_digital_networks", CH3_ID, 5, "refinedstorage:controller", ch3, ch3_imgs),
    ("logistics_rails_and_automation", CH4_ID, 6, "create:factory_gauge", ch4, ch4_imgs),
    ("skies_seas_and_master_engineering", CH5_ID, 7, "immersive_aircraft:warship", ch5, ch5_imgs),
]

owned_prefixes = (
    f"chapter_group.{GROUP_ID}.",
    f"chapter.{CH1_ID}.",
    f"chapter.{CH2_ID}.",
    f"chapter.{CH3_ID}.",
    f"chapter.{CH4_ID}.",
    f"chapter.{CH5_ID}.",
    "quest.2B",
)
existing_qids: set[str] = set()
ind_names = {w[0] for w in INDUSTRIAL_CHAPTERS}
for fname, *_ in INDUSTRIAL_CHAPTERS:
    cp = f"minecraft/config/ftbquests/quests/chapters/{fname}.snbt"
    if os.path.isfile(cp):
        with open(cp, encoding="utf-8") as f:
            existing_qids.update(re.findall(r'^\t\tid:\s*"([0-9A-F]{16})"', f.read(), re.M))

other_chapter_ids: set[str] = set()
for cp in glob.glob("minecraft/config/ftbquests/quests/chapters/*.snbt"):
    if os.path.splitext(os.path.basename(cp))[0] in ind_names:
        continue
    with open(cp, encoding="utf-8") as f:
        other_chapter_ids.update(re.findall(r'\bid:\s*"([0-9A-F]{16})"', f.read()))

for fname, cid, order_idx, icon_id, qlist, images in INDUSTRIAL_CHAPTERS:
    write_chapter(fname, cid, order_idx, icon_id, qlist, images)


def is_industrial_lang_key(key: str) -> bool:
    if key.startswith(owned_prefixes):
        return True
    if key.startswith("image."):
        parts = key.split(".")
        if len(parts) >= 2 and parts[1] not in other_chapter_ids:
            return True
    if key.startswith("quest."):
        parts = key.split(".")
        if len(parts) >= 2 and parts[1] in existing_qids:
            return True
    return False


preserved_blocks: list[str] = []
lang_path = "minecraft/config/ftbquests/quests/lang/en_us.snbt"
if os.path.isfile(lang_path):
    with open(lang_path, encoding="utf-8") as f:
        raw_lines = f.read().splitlines()
    i = 0
    while i < len(raw_lines):
        line = raw_lines[i]
        m = re.match(r"^\t([A-Za-z0-9_.]+):\s*(.*)$", line)
        if m:
            k, rest = m.group(1), m.group(2)
            block = [line]
            if rest.strip() == "[":
                i += 1
                while i < len(raw_lines):
                    block.append(raw_lines[i])
                    if raw_lines[i].strip() == "]":
                        break
                    i += 1
            if not is_industrial_lang_key(k):
                preserved_blocks.extend(block)
        i += 1

lang_lines = ["{"]
for k, v in lang.items():
    if isinstance(v, list):
        lang_lines.append(f"\t{k}: [")
        for item in v:
            lang_lines.append(f'\t\t"{esc(item)}"')
        lang_lines.append("\t]")
    else:
        lang_lines.append(f'\t{k}: "{esc(v)}"')
lang_lines.extend(preserved_blocks)
lang_lines.append("}")
with open(lang_path, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lang_lines) + "\n")

total = sum(len(x[4]) for x in INDUSTRIAL_CHAPTERS)
print(
    f"Ch1={len(ch1)}, Ch2={len(ch2)}, Ch3={len(ch3)}, Ch4={len(ch4)}, Ch5={len(ch5)} | "
    f"Total={total} quests | Banners={sum(len(x[5]) for x in INDUSTRIAL_CHAPTERS)} | "
    f"Lang={len(lang)} (preserved={len(preserved_blocks)} lines)"
)
