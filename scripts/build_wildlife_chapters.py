"""Generate the 3 Wildlife & Menagerie FTB Quests chapters and 67 hidden quest_triggers:tame/* advancements.

Merges cleanly into minecraft/config/ftbquests/quests/lang/en_us.snbt so any other chapters or quests
added in-game via /ftbquests editing_mode are preserved verbatim.
"""

import glob
import json
import os
import re
import struct
import zipfile

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(REPO_ROOT)

GROUP_ID = "1900000000000001"
CH1_ID = "1A00000000000001"
CH2_ID = "1A00000000000002"
CH3_ID = "1A00000000000003"

q_counter = 0
t_counter = 0


def next_qid():
    global q_counter
    q_counter += 1
    return f"2A0000000000{q_counter:04X}"


def next_tid():
    global t_counter
    t_counter += 1
    return f"3A0000000000{t_counter:04X}"


def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"').replace("&", "\\\\&")


lang = {
    f"chapter_group.{GROUP_ID}.title": "Wildlife & Menagerie",
    f"chapter.{CH1_ID}.title": "Menagerie: Tame Every Animal",
    f"chapter.{CH1_ID}.chapter_subtitle": [
        "Tame every Canonical pet, mount, bug, bird, and mythical companion in the pack."
    ],
    f"chapter.{CH2_ID}.title": "Land & Sky Wildlife Safari",
    f"chapter.{CH2_ID}.chapter_subtitle": [
        "Look directly at every Canonical land, sky, and dimension creature to log it in your Pokedex."
    ],
    f"chapter.{CH3_ID}.title": "Ocean & Reef Encyclopedia",
    f"chapter.{CH3_ID}.chapter_subtitle": [
        "Spot every Canonical shark, whale, reef critter, and fish, and collect rare axolotls."
    ],
}


def add_quest(qlist, title, x, y, icon, task, subtitle=None, desc=None, shape=None, size=None, deps=None):
    qid = next_qid()
    tid = next_tid()
    qlist.append(
        {
            "id": qid,
            "x": round(x, 2),
            "y": round(y, 2),
            "icon": icon,
            "shape": shape,
            "size": size,
            "deps": deps or [],
            "task_id": tid,
            "task": task,
        }
    )
    lang[f"quest.{qid}.title"] = title
    if subtitle:
        lang[f"quest.{qid}.quest_subtitle"] = subtitle
    if desc:
        lang[f"quest.{qid}.quest_desc"] = desc if isinstance(desc, list) else [desc]
    return qid


def chk():
    return {"type": "checkmark"}


def itm(item_id, count=1, components=None, match_components=None):
    return {
        "type": "item",
        "item": item_id,
        "count": count,
        "components": components,
        "match_components": match_components,
    }


BANNER_DIR = "minecraft/resourcepacks/barry_cooked_resources/assets/barry_cooked/textures/quests/banners"


def add_banner(img_list, slug, y, hover_lines):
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


def obs(entity_id):
    return {"type": "observation", "entity": entity_id}


def adv(adv_id):
    return {"type": "advancement", "advancement": adv_id}


TAME_ADV_DIR = "minecraft/moonlight-global-datapacks/quest_triggers/data/quest_triggers/advancement/tame"
os.makedirs(TAME_ADV_DIR, exist_ok=True)
for old_f in glob.glob(os.path.join(TAME_ADV_DIR, "*.json")):
    os.remove(old_f)


def tame_crit(ent):
    return {
        "trigger": "minecraft:tame_animal",
        "conditions": {
            "entity": [{"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"type": ent}}]
        },
    }


def interact_crit(ent, nbt=None, item=None):
    pred = {"type": ent}
    if nbt:
        pred["nbt"] = nbt
    cond = {"entity": [{"condition": "minecraft:entity_properties", "entity": "this", "predicate": pred}]}
    if item:
        cond["item"] = item
    return {"trigger": "minecraft:player_interacted_with_entity", "conditions": cond}


def ride_crit(ent, nbt=None):
    veh = {"type": ent}
    if nbt:
        veh["nbt"] = nbt
    return {
        "trigger": "minecraft:started_riding",
        "conditions": {
            "player": [{"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"vehicle": veh}}]
        },
    }


def am_crits(ent):
    return {
        "tamed": tame_crit(ent),
        "sit_pet": interact_crit(ent, "{Sitting:1b}"),
        "cmd_stay": interact_crit(ent, "{Command:1}"),
        "cmd_follow": interact_crit(ent, "{Command:2}"),
    }


def std_crits(ent):
    return {
        "tamed": tame_crit(ent),
        "sit_pet": interact_crit(ent, "{Sitting:1b}"),
    }


tame_adv_count = 0


def make_tame_adv(slug, criteria):
    global tame_adv_count
    doc = {
        "criteria": criteria,
        "requirements": [list(criteria.keys())],
        "sends_telemetry_event": False,
    }
    with open(os.path.join(TAME_ADV_DIR, f"{slug}.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
    tame_adv_count += 1
    return adv(f"quest_triggers:tame/{slug}")


def add_obs_grid(qlist, start_y, items):
    rows = (len(items) + 9) // 10
    for idx, (title, icon, ent, desc) in enumerate(items):
        r = idx // 10
        c = idx % 10
        add_quest(qlist, title, c * 1.15, start_y + r * 1.25, icon, obs(ent), desc=desc)
    return start_y + rows * 1.25 + 0.5


ent_names = {}
for p in glob.glob("minecraft/mods/*.jar"):
    with zipfile.ZipFile(p) as z:
        for n in z.namelist():
            if n.endswith("lang/en_us.json") and n.startswith("assets/"):
                try:
                    d = json.loads(z.read(n).decode("utf-8-sig"))
                except Exception:
                    continue
                for k, v in d.items():
                    parts = k.split(".")
                    if len(parts) == 3 and parts[0] == "entity":
                        ent_names[f"{parts[1]}:{parts[2]}"] = v

# CHAPTER 1: MENAGERIE: TAME EVERY ANIMAL
ch1 = []
ch1_imgs = []
add_banner(
    ch1_imgs,
    "ch1_land_pets",
    0.0,
    "Co-op checklist covering Canonical pack species only (skipping all Retired duplicates). Taming quests auto-complete when you tame a pet — for already-tamed pets, right-click or mount them for retroactive credit!",
)

land_r1 = [
    (
        "Wolf",
        "minecraft:wolf_spawn_egg",
        "Vanilla — Tame with Bones.",
        "wolf",
        {**std_crits("minecraft:wolf"), "interact_dtn_dog": interact_crit("doggytalents:dog")},
    ),
    (
        "Cat",
        "minecraft:cat_spawn_egg",
        "Vanilla — Tame with Raw Cod or Salmon in villages.",
        "cat",
        std_crits("minecraft:cat"),
    ),
    (
        "Hamster",
        "adorablehamsterpets:hamster_spawn_egg",
        "Adorable Hamster Pets — Tame with Sliced Cucumber or Sunflower Seeds; rides on your shoulder!",
        "hamster",
        std_crits("adorablehamsterpets:hamster"),
    ),
    (
        "Ferret",
        "crittersandcompanions:ferret_spawn_egg",
        "Critters & Companions — Tame with Raw Rabbit or Raw Chicken in plains/forests.",
        "ferret",
        std_crits("crittersandcompanions:ferret"),
    ),
    (
        "Red Panda",
        "crittersandcompanions:red_panda_spawn_egg",
        "Critters & Companions — Tame with Bamboo in bamboo jungles; scares Creepers!",
        "red_panda",
        std_crits("crittersandcompanions:red_panda"),
    ),
    (
        "Capybara",
        "naturalist:capybara_spawn_egg",
        "Naturalist — Tameable with Apples or Melons near swamps and rivers.",
        "capybara",
        std_crits("naturalist:capybara"),
    ),
    (
        "Hedgehog",
        "naturalist:hedgehog_spawn_egg",
        "Naturalist — Tame with Sweet Berries or Apples in forests; 19 variants!",
        "hedgehog",
        std_crits("naturalist:hedgehog"),
    ),
    (
        "WilderNature Dog",
        "wildernature:dog_spawn_egg",
        "WilderNature — Canonical WilderNature Dog; tame with Bones or Meat.",
        "wildernature_dog",
        std_crits("wildernature:dog"),
    ),
    (
        "Coati",
        "clutterbestiary:coati_spawn_egg",
        "Clutter: Bestiary — Tame in jungles/forests; can carry a chest!",
        "coati",
        std_crits("clutterbestiary:coati"),
    ),
]
for i, (name, egg, d, slug, crits) in enumerate(land_r1):
    add_quest(ch1, name, i * 1.15, 1.25, egg, make_tame_adv(slug, crits), desc=d)

land_r2 = [
    (
        "Stoat",
        "clutterbestiary:stoat_spawn_egg",
        "Clutter: Bestiary — Tame with Raw Rabbit or Chicken; changes coat by biome!",
        "stoat",
        {**std_crits("clutterbestiary:stoat"), "sit_pet_alt": interact_crit("clutterbestiary:stoat", "{IsSitting:1b}")},
    ),
    (
        "Raccoon",
        "alexsmobs:spawn_egg_raccoon",
        "Alex's Mobs — Wash food near water and tame with Eggs.",
        "raccoon",
        am_crits("alexsmobs:raccoon"),
    ),
    (
        "Capuchin Monkey",
        "alexsmobs:spawn_egg_capuchin_monkey",
        "Alex's Mobs — Tame with Bananas in jungles.",
        "capuchin_monkey",
        am_crits("alexsmobs:capuchin_monkey"),
    ),
    (
        "Sugar Glider",
        "alexsmobs:spawn_egg_sugar_glider",
        "Alex's Mobs — Tame with Honeycombs in forests; glides on your shoulder.",
        "sugar_glider",
        am_crits("alexsmobs:sugar_glider"),
    ),
    (
        "Flutter",
        "alexsmobs:spawn_egg_flutter",
        "Alex's Mobs — Tame in Lush Caves by feeding 4-6 different kinds of flowers (no repeats; right-click with a Flower Pot to pot it).",
        "flutter",
        am_crits("alexsmobs:flutter"),
    ),
    (
        "Rat",
        "naturalist:rat_spawn_egg",
        "Naturalist — Tame in caves/villages; climbs walls.",
        "rat",
        std_crits("naturalist:rat"),
    ),
    (
        "Lizard",
        "naturalist:lizard_spawn_egg",
        "Naturalist — Tame in deserts/badlands.",
        "lizard",
        std_crits("naturalist:lizard"),
    ),
    (
        "Chameleon",
        "clutterbestiary:chameleon_spawn_egg",
        "Clutter: Bestiary — Tame in jungles; shifts colors!",
        "chameleon",
        std_crits("clutterbestiary:chameleon"),
    ),
    (
        "Tortoise",
        "naturalist:tortoise_spawn_egg",
        "Naturalist — Tame near beaches/swamps; hides in its shell.",
        "tortoise",
        std_crits("naturalist:tortoise"),
    ),
]
for i, (name, egg, d, slug, crits) in enumerate(land_r2):
    add_quest(ch1, name, i * 1.15, 2.5, egg, make_tame_adv(slug, crits), desc=d)

land_r3 = [
    (
        "Primal Bear",
        "primal:bear_spawn_egg",
        "Primal — Raise or tame cubs with Honeycombs / Sweet Berries.",
        "primal_bear",
        std_crits("primal:bear"),
    ),
    (
        "Primal Lion",
        "primal:lion_spawn_egg",
        "Primal — Raise or tame cubs with Raw Meat in savannas.",
        "primal_lion",
        std_crits("primal:lion"),
    ),
    (
        "Primal Snake",
        "primal:snake_spawn_egg",
        "Primal — Tame from hollow logs; rides around your neck!",
        "primal_snake",
        std_crits("primal:snake"),
    ),
    (
        "Komodo Dragon",
        "alexsmobs:spawn_egg_komodo_dragon",
        "Alex's Mobs — Tame with Rotten Flesh in badlands/swamps; rideable!",
        "komodo_dragon",
        {**am_crits("alexsmobs:komodo_dragon"), "ride": ride_crit("alexsmobs:komodo_dragon", "{Saddle:1b}")},
    ),
    (
        "Kangaroo",
        "alexsmobs:spawn_egg_kangaroo",
        "Alex's Mobs — Tame with Carrots or Grass in savannas/deserts; carries a chest.",
        "kangaroo",
        am_crits("alexsmobs:kangaroo"),
    ),
    (
        "Gorilla",
        "alexsmobs:spawn_egg_gorilla",
        "Alex's Mobs — Tame with Bananas in jungles.",
        "gorilla",
        am_crits("alexsmobs:gorilla"),
    ),
    (
        "Caiman",
        "alexsmobs:spawn_egg_caiman",
        "Alex's Mobs — Hatch and tame a Caiman egg near swamps.",
        "caiman",
        {
            **std_crits("alexsmobs:caiman"),
            "caiman_sit": interact_crit("alexsmobs:caiman", "{CaimanSitting:1b}"),
            "caiman_cmd1": interact_crit("alexsmobs:caiman", "{CaimanCommand:1}"),
            "caiman_cmd2": interact_crit("alexsmobs:caiman", "{CaimanCommand:2}"),
        },
    ),
    (
        "Mudskipper",
        "alexsmobs:spawn_egg_mudskipper",
        "Alex's Mobs — Bucketable mangrove pet; tame with Lobster Tail / Fish.",
        "mudskipper",
        am_crits("alexsmobs:mudskipper"),
    ),
]
for i, (name, egg, d, slug, crits) in enumerate(land_r3):
    add_quest(ch1, name, i * 1.15, 3.75, egg, make_tame_adv(slug, crits), desc=d)

add_banner(
    ch1_imgs, "ch1_doggy_talents", 5.5, "Upgrade your tamed Wolves with Doggy Talents Next gear, beds, and talents."
)
q_treat = add_quest(
    ch1,
    "Training Treat",
    0.0,
    6.75,
    "doggytalents:training_treat",
    itm("doggytalents:training_treat"),
    desc="Craft a Training Treat to level up your tamed dog.",
    shape="rsquare",
)
q_bed = add_quest(
    ch1,
    "Cozy Dog Bed",
    1.25,
    6.75,
    "doggytalents:dog_bed",
    itm("doggytalents:dog_bed"),
    desc="Craft any Dog Bed so your dog has a safe respawn point.",
    shape="rsquare",
    deps=[q_treat],
)
q_whistle = add_quest(
    ch1,
    "Dog Whistle",
    2.5,
    6.75,
    "doggytalents:whistle",
    itm("doggytalents:whistle"),
    desc="Craft a Whistle to command and call your pack.",
    shape="rsquare",
    deps=[q_bed],
)
q_bag = add_quest(
    ch1,
    "Treat Bag",
    3.75,
    6.75,
    "doggytalents:treat_bag",
    itm("doggytalents:treat_bag"),
    desc="Craft a Treat Bag to store dog treats cleanly in your inventory.",
    shape="rsquare",
    deps=[q_whistle],
)
q_collar = add_quest(
    ch1,
    "Radio Collar",
    5.0,
    6.75,
    "doggytalents:radio_collar",
    itm("doggytalents:radio_collar"),
    desc="Craft a Radio Collar so you can track your dog with a Radar.",
    shape="rsquare",
    deps=[q_bag],
)
add_quest(
    ch1,
    "Unlock Your First Talent",
    6.25,
    6.75,
    "doggytalents:super_treat",
    chk(),
    desc="Right-click your trained dog with a Stick to open its Talent GUI and spend your first point!",
    shape="rsquare",
    deps=[q_collar],
)

add_banner(
    ch1_imgs, "ch1_pet_gear", 8.5, "Craft useful pet care tools, transport lassos, and companion armor across mods."
)
pet_gear = [
    (
        "Feeding Trough",
        "animal_feeding_trough:feeding_trough",
        "Animal Feeding Trough — Automatically feeds nearby livestock for effortless breeding.",
    ),
    ("Golden Lasso", "moblassos:golden_lasso", "Mob Lassos — Safely pick up and transport passive animals."),
    ("Aqua Lasso", "moblassos:aqua_lasso", "Mob Lassos — Safely pick up and transport aquatic creatures."),
    ("Diamond Lasso", "moblassos:diamond_lasso", "Mob Lassos — Transport tougher mobs and companions."),
    (
        "Hamster Food Mix",
        "adorablehamsterpets:hamster_food_mix",
        "Adorable Hamster Pets — Craft nutritious hamster food mix for your shoulder buddies.",
    ),
    (
        "Acorn Hamster Armor",
        "adorablehamsterpets:hamster_armor_acorn",
        "Adorable Hamster Pets — Protect your tiny hamster with Acorn Hamster Armor.",
    ),
    (
        "Iron Dragonfly Armor",
        "crittersandcompanions:iron_dragonfly_armor",
        "Critters & Companions — Equip your tamed Dragonfly with Iron Dragonfly Armor.",
    ),
    (
        "Falconry Glove",
        "alexsmobs:falconry_glove",
        "Alex's Mobs — Pair with a tamed Bald Eagle to launch and recall it from your arm.",
    ),
    (
        "Dog Plushie Toy",
        "doggytalents:dog_plushie_toy_item",
        "Doggy Talents Next — Craft a squeaky plushie toy for your dogs to play with.",
    ),
]
for i, (name, item_id, d) in enumerate(pet_gear):
    add_quest(ch1, name, i * 1.15, 9.75, item_id, itm(item_id), desc=d)

add_banner(
    ch1_imgs, "ch1_bugs_critters", 11.5, "Tame tiny bugs and critters from Critters & Companions and Alex's Mobs."
)
bugs = [
    (
        "Jumping Spider",
        "crittersandcompanions:jumping_spider_spawn_egg",
        "Critters & Companions — Tameable tiny spider found in forests/plains.",
        "jumping_spider",
        std_crits("crittersandcompanions:jumping_spider"),
    ),
    (
        "Dragonfly",
        "crittersandcompanions:dragonfly_spawn_egg",
        "Critters & Companions — Tame with Spider Eyes near rivers and swamps.",
        "dragonfly",
        std_crits("crittersandcompanions:dragonfly"),
    ),
    (
        "Ladybug",
        "crittersandcompanions:ladybug_spawn_egg",
        "Critters & Companions — Tameable garden bug with a gentle healing aura!",
        "ladybug",
        std_crits("crittersandcompanions:ladybug"),
    ),
    (
        "Roly Poly",
        "crittersandcompanions:roly_poly_spawn_egg",
        "Critters & Companions — Tameable pill bug; curls into a ball.",
        "roly_poly",
        std_crits("crittersandcompanions:roly_poly"),
    ),
    (
        "Stag Beetle",
        "crittersandcompanions:stag_beetle_spawn_egg",
        "Critters & Companions — Tameable forest beetle.",
        "stag_beetle",
        std_crits("crittersandcompanions:stag_beetle"),
    ),
    (
        "Stick Bug",
        "crittersandcompanions:stick_bug_spawn_egg",
        "Critters & Companions — Tameable camouflaged forest bug.",
        "stick_bug",
        std_crits("crittersandcompanions:stick_bug"),
    ),
    (
        "Weevil",
        "crittersandcompanions:weevil_spawn_egg",
        "Critters & Companions — Tameable tiny beetle.",
        "weevil",
        std_crits("crittersandcompanions:weevil"),
    ),
    (
        "Tarantula Hawk",
        "alexsmobs:spawn_egg_tarantula_hawk",
        "Alex's Mobs — Tame with Fermented Spider Eyes in deserts.",
        "tarantula_hawk",
        am_crits("alexsmobs:tarantula_hawk"),
    ),
]
for i, (name, egg, d, slug, crits) in enumerate(bugs):
    add_quest(ch1, name, i * 1.15, 12.75, egg, make_tame_adv(slug, crits), desc=d)

add_banner(ch1_imgs, "ch1_birds_mounts", 14.5, "Tame Canonical birds and rideable mounts across biomes.")
birds = [
    (
        "Parrot",
        "minecraft:parrot_spawn_egg",
        "Vanilla — Tame with Seeds in jungles.",
        "parrot",
        std_crits("minecraft:parrot"),
    ),
    (
        "Shima Enaga",
        "crittersandcompanions:shima_enaga_spawn_egg",
        "Critters & Companions — Tameable snowy snow-tit bird.",
        "shima_enaga",
        std_crits("crittersandcompanions:shima_enaga"),
    ),
    (
        "Bald Eagle",
        "alexsmobs:spawn_egg_bald_eagle",
        "Alex's Mobs — Tame with Fish in mountains; pair with a Falconry Glove!",
        "bald_eagle",
        am_crits("alexsmobs:bald_eagle"),
    ),
    (
        "Primal Eagle",
        "primal:eagle_spawn_egg",
        "Primal — Golden, Harpy & Philippine Eagles; tame chicks from mountain/jungle nests.",
        "primal_eagle",
        std_crits("primal:eagle"),
    ),
    (
        "Blue Jay",
        "alexsmobs:spawn_egg_blue_jay",
        "Alex's Mobs — Feed Glow Berries to gain trust and track this quest.",
        "blue_jay",
        {"feed_glow_berries": interact_crit("alexsmobs:blue_jay", item={"items": ["minecraft:glow_berries"]})},
    ),
    (
        "Crow",
        "alexsmobs:spawn_egg_crow",
        "Alex's Mobs — Tame with Pumpkin Seeds; gathers dropped items.",
        "crow",
        am_crits("alexsmobs:crow"),
    ),
    (
        "Pigeon",
        "fowlplay:pigeon_spawn_egg",
        "Fowl Play — Tame with Seeds in villages/plains.",
        "pigeon",
        std_crits("fowlplay:pigeon"),
    ),
    (
        "Raven",
        "fowlplay:raven_spawn_egg",
        "Fowl Play — Gains trust (like Foxes/Ocelots) when fed in forests & mountains.",
        "raven",
        {"interact_raven": interact_crit("fowlplay:raven")},
    ),
]
for i, (name, egg, d, slug, crits) in enumerate(birds):
    add_quest(ch1, name, i * 1.15, 15.75, egg, make_tame_adv(slug, crits), desc=d)

mounts = [
    (
        "Horse",
        "minecraft:horse_spawn_egg",
        "Vanilla — Ride until hearts appear, then equip a Saddle.",
        "horse",
        {"tamed": tame_crit("minecraft:horse"), "ride_tamed": ride_crit("minecraft:horse", "{Tame:1b}")},
    ),
    (
        "Donkey or Mule",
        "minecraft:donkey_spawn_egg",
        "Vanilla — Tame and equip a Chest for mobile storage.",
        "donkey_or_mule",
        {
            "tamed_donkey": tame_crit("minecraft:donkey"),
            "tamed_mule": tame_crit("minecraft:mule"),
            "ride_donkey": ride_crit("minecraft:donkey", "{Tame:1b}"),
            "ride_mule": ride_crit("minecraft:mule", "{Tame:1b}"),
        },
    ),
    (
        "Llama",
        "minecraft:llama_spawn_egg",
        "Vanilla — Tame and equip a Carpet for a caravan.",
        "llama",
        {"tamed": tame_crit("minecraft:llama"), "ride_tamed": ride_crit("minecraft:llama", "{Tame:1b}")},
    ),
    (
        "Camel",
        "minecraft:camel_spawn_egg",
        "Vanilla — Two-seater desert mount; mount up to track!",
        "camel",
        {"ride": ride_crit("minecraft:camel")},
    ),
    (
        "Zebra",
        "naturalist:zebra_spawn_egg",
        "Naturalist — Tameable chested savanna mount.",
        "zebra",
        {"tamed": tame_crit("naturalist:zebra"), "ride_tamed": ride_crit("naturalist:zebra", "{Tame:1b}")},
    ),
    (
        "Elephant",
        "alexsmobs:spawn_egg_elephant",
        "Alex's Mobs — Tame with Acacia Blossoms in savannas; two-seater + chested!",
        "elephant",
        {
            "tamed": tame_crit("alexsmobs:elephant"),
            "sit_pet": interact_crit("alexsmobs:elephant", "{Sitting:1b}"),
            "interact_tamed": interact_crit("alexsmobs:elephant", "{Tamed:1b}"),
            "ride_tamed": ride_crit("alexsmobs:elephant", "{Tamed:1b}"),
        },
    ),
    (
        "Giraffe",
        "naturalist:giraffe_spawn_egg",
        "Naturalist — Rideable savanna giant; feed Hay or Leaves.",
        "giraffe",
        {"tamed": tame_crit("naturalist:giraffe"), "ride_tamed": ride_crit("naturalist:giraffe", "{Tame:1b}")},
    ),
    (
        "Ostrich",
        "naturalist:ostrich_spawn_egg",
        "Naturalist — Fast savanna mount; saddle up after taming.",
        "ostrich",
        {
            "tamed": tame_crit("naturalist:ostrich"),
            "sit_pet": interact_crit("naturalist:ostrich", "{Sitting:1b}"),
            "ride_saddled": ride_crit("naturalist:ostrich", "{Saddled:1b}"),
        },
    ),
    (
        "Primal Walrus",
        "primal:walrus_spawn_egg",
        "Primal — Tameable & rideable icy-ocean mount.",
        "primal_walrus",
        {"tamed": tame_crit("primal:walrus"), "ride_tamed": ride_crit("primal:walrus", "{Tame:1b}")},
    ),
    (
        "Mossbloom",
        "clutterbestiary:mossbloom_spawn_egg",
        "Clutter: Bestiary — Tameable, rideable forest deer-mount.",
        "mossbloom",
        {
            "tamed": tame_crit("clutterbestiary:mossbloom"),
            "ride_saddled": ride_crit("clutterbestiary:mossbloom", "{IsSaddled:1b}"),
        },
    ),
]
for i, (name, egg, d, slug, crits) in enumerate(mounts):
    add_quest(ch1, name, i * 1.15, 17.0, egg, make_tame_adv(slug, crits), desc=d)

add_banner(
    ch1_imgs,
    "ch1_mythical_pets",
    18.75,
    "Tame aquatic friends, Nether/End/Aether creatures, and rare Cataclysm boss trophy pets.",
)
aquatic_nether = [
    (
        "Mantis Shrimp",
        "alexsmobs:spawn_egg_mantis_shrimp",
        "Alex's Mobs — Tame with Tropical Fish in warm oceans.",
        "mantis_shrimp",
        am_crits("alexsmobs:mantis_shrimp"),
    ),
    (
        "Mimic Octopus",
        "alexsmobs:spawn_egg_mimic_octopus",
        "Alex's Mobs — Tame with Tropical Fish or Lobster Tail in oceans.",
        "mimic_octopus",
        am_crits("alexsmobs:mimic_octopus"),
    ),
    (
        "Land Shark",
        "benssharks:land_shark_spawn_egg",
        "Ben's Sharks — Tameable amphibious shark pup!",
        "land_shark",
        std_crits("benssharks:land_shark"),
    ),
    (
        "Nurse Shark",
        "benssharks:nurse_shark_spawn_egg",
        "Ben's Sharks — Gentle, tameable ocean shark.",
        "nurse_shark",
        std_crits("benssharks:nurse_shark"),
    ),
    (
        "Warped Toad",
        "alexsmobs:spawn_egg_warped_toad",
        "Alex's Mobs — Tame with Crimson Mosquito Larva in Warped Forests.",
        "warped_toad",
        am_crits("alexsmobs:warped_toad"),
    ),
    (
        "Crimson Newt",
        "clutterbestiary:crimson_newt_spawn_egg",
        "Clutter: Bestiary — Tameable Nether pet in Crimson Forests.",
        "crimson_newt",
        std_crits("clutterbestiary:crimson_newt"),
    ),
    (
        "Warped Newt",
        "clutterbestiary:warped_newt_spawn_egg",
        "Clutter: Bestiary — Tameable Nether pet in Warped Forests.",
        "warped_newt",
        std_crits("clutterbestiary:warped_newt"),
    ),
]
for i, (name, egg, d, slug, crits) in enumerate(aquatic_nether):
    add_quest(ch1, name, i * 1.15, 20.0, egg, make_tame_adv(slug, crits), desc=d)

mythical_dim = [
    (
        "Aerbunny",
        "aether:aerbunny_spawn_egg",
        "The Aether — Right-click to scoop onto your head and slow your fall!",
        "aerbunny",
        {"interact": interact_crit("aether:aerbunny")},
    ),
    (
        "Moa",
        "aether:moa_spawn_egg",
        "The Aether — Hatch a Moa Egg and raise a multi-jump flying mount.",
        "moa",
        {
            "incubate": {"trigger": "aether:incubation_trigger", "conditions": {"item": {"items": "#aether:moa_eggs"}}},
            "ride_grown": ride_crit("aether:moa", "{PlayerGrown:1b}"),
        },
    ),
    (
        "Phyg",
        "aether:phyg_spawn_egg",
        "The Aether — Winged Aether pig mount; equip a Saddle and ride.",
        "phyg",
        {"ride": ride_crit("aether:phyg")},
    ),
    (
        "Flying Cow",
        "aether:flying_cow_spawn_egg",
        "The Aether — Winged Aether cow mount; equip a Saddle and ride.",
        "flying_cow",
        {"ride": ride_crit("aether:flying_cow")},
    ),
    (
        "Cosmaw",
        "alexsmobs:spawn_egg_cosmaw",
        "Alex's Mobs — End-dimension flyer; tame with Cosmic Cod.",
        "cosmaw",
        am_crits("alexsmobs:cosmaw"),
    ),
    (
        "Modern Remnant",
        "cataclysm:modern_remnant_spawn_egg",
        "L_Ender's Cataclysm — Hatch & tame from the Ancient Remnant boss!",
        "modern_remnant",
        am_crits("cataclysm:modern_remnant"),
    ),
    (
        "The Baby Leviathan",
        "cataclysm:the_baby_leviathan_spawn_egg",
        "L_Ender's Cataclysm — Aquatic pet unlocked after defeating The Leviathan.",
        "the_baby_leviathan",
        am_crits("cataclysm:the_baby_leviathan"),
    ),
    (
        "Netherite Ministrosity",
        "cataclysm:netherite_ministrosity_spawn_egg",
        "L_Ender's Cataclysm — Tiny chested pet unlocked from the Netherite Monstrosity.",
        "netherite_ministrosity",
        am_crits("cataclysm:netherite_ministrosity"),
    ),
]
for i, (name, egg, d, slug, crits) in enumerate(mythical_dim):
    add_quest(ch1, name, i * 1.15, 21.25, egg, make_tame_adv(slug, crits), desc=d)

# CHAPTER 2: LAND & SKY WILDLIFE SAFARI
ch2 = []
ch2_imgs = []
add_banner(
    ch2_imgs,
    "ch2_safari_gear",
    0.0,
    "Equip yourself with field tools for spotting wildlife, snapping photos, and tracking bounties.",
)
safari_gear = [
    ("Spyglass", "minecraft:spyglass", "Vanilla — Zoom in to spot distant birds, whales, and shy wildlife."),
    ("Camera", "exposure:camera", "Exposure — Snap real photographs of the rare animals you discover."),
    (
        "Bounty Board",
        "wildernature:bounty_board",
        "WilderNature — Craft a Bounty Board to take on wildlife guild commissions.",
    ),
    (
        "Butterfly Elytra Template",
        "clutterbestiary:butterfly_elytra_smithing_template",
        "Clutter: Bestiary — Craft or find the template to apply Butterfly Wing trims to your Elytra.",
    ),
]
for i, (name, item_id, d) in enumerate(safari_gear):
    add_quest(ch2, name, i * 1.15, 1.25, item_id, itm(item_id), desc=d)

y = 3.0
add_banner(ch2_imgs, "ch2_vanilla_land", y, "Look directly at each Vanilla animal in the wild to log it.")
vanilla_land = [
    ("Cow", "minecraft:cow_spawn_egg", "minecraft:cow", "Vanilla — Plains & pastures."),
    ("Mooshroom", "minecraft:mooshroom_spawn_egg", "minecraft:mooshroom", "Vanilla — Mushroom Fields."),
    ("Pig", "minecraft:pig_spawn_egg", "minecraft:pig", "Vanilla — Plains & forests."),
    ("Sheep", "minecraft:sheep_spawn_egg", "minecraft:sheep", "Vanilla — Plains & meadows."),
    ("Chicken", "minecraft:chicken_spawn_egg", "minecraft:chicken", "Vanilla — Overworld grasslands."),
    ("Rabbit", "minecraft:rabbit_spawn_egg", "minecraft:rabbit", "Vanilla — Deserts, snowy plains & flower forests."),
    ("Fox", "minecraft:fox_spawn_egg", "minecraft:fox", "Vanilla — Taiga & snowy taiga."),
    ("Ocelot", "minecraft:ocelot_spawn_egg", "minecraft:ocelot", "Vanilla — Jungles."),
    ("Panda", "minecraft:panda_spawn_egg", "minecraft:panda", "Vanilla — Bamboo jungles."),
    ("Polar Bear", "minecraft:polar_bear_spawn_egg", "minecraft:polar_bear", "Vanilla — Frozen oceans & snowy plains."),
    ("Goat", "minecraft:goat_spawn_egg", "minecraft:goat", "Vanilla — Jagged & frozen mountain peaks."),
    ("Bee", "minecraft:bee_spawn_egg", "minecraft:bee", "Vanilla — Flower forests & meadows."),
    ("Bat", "minecraft:bat_spawn_egg", "minecraft:bat", "Vanilla — Underground caves."),
    ("Armadillo", "minecraft:armadillo_spawn_egg", "minecraft:armadillo", "Vanilla — Savannas & badlands."),
    (
        "Sniffer",
        "minecraft:sniffer_spawn_egg",
        "minecraft:sniffer",
        "Vanilla — Hatch a Sniffer Egg from Warm Ocean Ruins.",
    ),
    ("Frog", "minecraft:frog_spawn_egg", "minecraft:frog", "Vanilla — Swamps & mangrove swamps."),
    ("Tadpole", "minecraft:tadpole_spawn_egg", "minecraft:tadpole", "Vanilla — Bred from Frogs in water."),
    ("Turtle", "minecraft:turtle_spawn_egg", "minecraft:turtle", "Vanilla — Warm sandy beaches."),
    ("Allay", "minecraft:allay_spawn_egg", "minecraft:allay", "Vanilla — Woodland Mansions & Pillager Outposts."),
    ("Strider", "minecraft:strider_spawn_egg", "minecraft:strider", "Vanilla — Nether lava oceans."),
]
y = add_obs_grid(ch2, y + 1.25, vanilla_land)

add_banner(
    ch2_imgs, "ch2_mod_mammals", y, "Spot every Canonical modded land mammal, livestock breed, and Ribbit villager."
)
mod_mammals = [
    ("Deer", "primal:deer_spawn_egg", "primal:deer", "Primal — Forests, taigas & snowy biomes (4 species)."),
    ("Black Bear", "naturalist:black_bear_spawn_egg", "naturalist:black_bear", "Naturalist — Temperate forests."),
    ("Boar", "naturalist:boar_spawn_egg", "naturalist:boar", "Naturalist — Savannas & forests."),
    ("Hippo", "naturalist:hippo_spawn_egg", "naturalist:hippo", "Naturalist — Savanna rivers."),
    ("Mammoth", "naturalist:mammoth_spawn_egg", "naturalist:mammoth", "Naturalist — Rare snowy biomes."),
    ("Mole", "naturalist:mole_spawn_egg", "naturalist:mole", "Naturalist — Underground / dirt."),
    ("Ant", "naturalist:ant_spawn_egg", "naturalist:ant", "Naturalist — Savannas & anthills."),
    ("Anteater", "alexsmobs:spawn_egg_anteater", "alexsmobs:anteater", "Alex's Mobs — Savannas."),
    ("Bison", "alexsmobs:spawn_egg_bison", "alexsmobs:bison", "Alex's Mobs — Plains."),
    ("Gazelle", "alexsmobs:spawn_egg_gazelle", "alexsmobs:gazelle", "Alex's Mobs — Savannas."),
    (
        "Gelada Monkey",
        "alexsmobs:spawn_egg_gelada_monkey",
        "alexsmobs:gelada_monkey",
        "Alex's Mobs — Mountain plateaus.",
    ),
    ("Jerboa", "alexsmobs:spawn_egg_jerboa", "alexsmobs:jerboa", "Alex's Mobs — Deserts at night."),
    ("Maned Wolf", "alexsmobs:spawn_egg_maned_wolf", "alexsmobs:maned_wolf", "Alex's Mobs — Savannas."),
    ("Moose", "alexsmobs:spawn_egg_moose", "alexsmobs:moose", "Alex's Mobs — Snowy taigas."),
    ("Platypus", "alexsmobs:spawn_egg_platypus", "alexsmobs:platypus", "Alex's Mobs — Rivers."),
    ("Rhinoceros", "alexsmobs:spawn_egg_rhinoceros", "alexsmobs:rhinoceros", "Alex's Mobs — Savannas."),
    ("Seal", "alexsmobs:spawn_egg_seal", "alexsmobs:seal", "Alex's Mobs — Frozen beaches."),
    ("Skunk", "alexsmobs:spawn_egg_skunk", "alexsmobs:skunk", "Alex's Mobs — Forests."),
    ("Snow Leopard", "alexsmobs:spawn_egg_snow_leopard", "alexsmobs:snow_leopard", "Alex's Mobs — Snowy mountains."),
    ("Tasmanian Devil", "alexsmobs:spawn_egg_tasmanian_devil", "alexsmobs:tasmanian_devil", "Alex's Mobs — Forests."),
    ("Tiger", "alexsmobs:spawn_egg_tiger", "alexsmobs:tiger", "Alex's Mobs — Jungles & bamboo forests."),
    ("Beaver", "wildernature:beaver_spawn_egg", "wildernature:beaver", "WilderNature — Rivers & dams."),
    ("Minisheep", "wildernature:minisheep_spawn_egg", "wildernature:minisheep", "WilderNature — Plains & meadows."),
    ("Squirrel", "wildernature:squirrel_spawn_egg", "wildernature:squirrel", "WilderNature — Forests."),
    ("Swift Fox", "wildernature:swift_fox_spawn_egg", "wildernature:swift_fox", "WilderNature — Plains & savannas."),
    (
        "Otter",
        "crittersandcompanions:otter_spawn_egg",
        "crittersandcompanions:otter",
        "Critters & Companions — Rivers.",
    ),
    (
        "Highland Cattle",
        "meadow:highland_wooly_cow_spawn_egg",
        "meadow:wooly_cow",
        "[Let's Do] Meadow — Alpine meadows.",
    ),
    ("Umbra Cattle", "meadow:umbra_wooly_cow_spawn_egg", "meadow:umbra_cow", "[Let's Do] Meadow — Alpine meadows."),
    ("Warped Cow", "meadow:warped_wooly_cow_spawn_egg", "meadow:warped_cow", "[Let's Do] Meadow — Warped Forests."),
    (
        "Water Buffalo",
        "meadow:water_buffalo_spawn_egg",
        "meadow:water_buffalo",
        "[Let's Do] Meadow — Rivers & wetlands.",
    ),
    ("Glare", "friendsandfoes:glare_spawn_egg", "friendsandfoes:glare", "Friends&Foes — Lush caves."),
    ("Moobloom", "friendsandfoes:moobloom_spawn_egg", "friendsandfoes:moobloom", "Friends&Foes — Flower forests."),
    ("Mauler", "friendsandfoes:mauler_spawn_egg", "friendsandfoes:mauler", "Friends&Foes — Savannas & badlands."),
    ("Ribbit Villager", "ribbits:ribbit_fisherman_spawn_egg", "ribbits:ribbit", "Ribbits — Swamp villages."),
]
y = add_obs_grid(ch2, y + 1.25, mod_mammals)

add_banner(ch2_imgs, "ch2_reptiles_bugs", y, "Spot every Canonical wild reptile, amphibian, and bug.")
reptiles_bugs = [
    (
        "Crocodile",
        "primal:crocodile_spawn_egg",
        "primal:crocodile",
        "Primal — Swamps, rivers & mangroves (4 variants).",
    ),
    ("Alligator", "naturalist:alligator_spawn_egg", "naturalist:alligator", "Naturalist — Swamps."),
    ("Desert Scorpion", "naturalist:desert_scorpion_spawn_egg", "naturalist:desert_scorpion", "Naturalist — Deserts."),
    ("Jungle Scorpion", "naturalist:jungle_scorpion_spawn_egg", "naturalist:jungle_scorpion", "Naturalist — Jungles."),
    ("Firefly", "naturalist:firefly_spawn_egg", "naturalist:firefly", "Naturalist — Forests & swamps at night."),
    ("Snail", "naturalist:snail_spawn_egg", "naturalist:snail", "Naturalist — Beaches & forests."),
    (
        "Alligator Snapping Turtle",
        "alexsmobs:spawn_egg_alligator_snapping_turtle",
        "alexsmobs:alligator_snapping_turtle",
        "Alex's Mobs — Swamps.",
    ),
    ("Anaconda", "alexsmobs:spawn_egg_anaconda", "alexsmobs:anaconda", "Alex's Mobs — Mangroves & jungles."),
    ("Banana Slug", "alexsmobs:spawn_egg_banana_slug", "alexsmobs:banana_slug", "Alex's Mobs — Old growth taigas."),
    ("Cockroach", "alexsmobs:spawn_egg_cockroach", "alexsmobs:cockroach", "Alex's Mobs — Underground caves."),
    ("Fly", "alexsmobs:spawn_egg_fly", "alexsmobs:fly", "Alex's Mobs — Overworld."),
    ("Leafcutter Ant", "alexsmobs:spawn_egg_leafcutter_ant", "alexsmobs:leafcutter_ant", "Alex's Mobs — Jungles."),
    ("Rain Frog", "alexsmobs:spawn_egg_rain_frog", "alexsmobs:rain_frog", "Alex's Mobs — Deserts during rain."),
    ("Rattlesnake", "alexsmobs:spawn_egg_rattlesnake", "alexsmobs:rattlesnake", "Alex's Mobs — Deserts & badlands."),
    ("Terrapin", "alexsmobs:spawn_egg_terrapin", "alexsmobs:terrapin", "Alex's Mobs — Rivers & swamps."),
    ("Termite", "wildernature:termite_spawn_egg", "wildernature:termite", "WilderNature — Savannas."),
    (
        "Leaf Insect",
        "crittersandcompanions:leaf_insect_spawn_egg",
        "crittersandcompanions:leaf_insect",
        "Critters & Companions — Forests.",
    ),
    (
        "Butterfly",
        "clutterbestiary:butterfly_spawn_egg",
        "clutterbestiary:butterfly",
        "Clutter: Bestiary — 18 variants; drops Elytra Shards.",
    ),
    (
        "River Turtle",
        "clutterbestiary:river_turtle_spawn_egg",
        "clutterbestiary:river_turtle",
        "Clutter: Bestiary — Rivers.",
    ),
]
y = add_obs_grid(ch2, y + 1.25, reptiles_bugs)

add_banner(
    ch2_imgs,
    "ch2_wild_birds",
    y,
    "Spot every Canonical wild bird across Fowl Play, Hybrid Birds, Alex's Mobs, Primal, Naturalist, Clutter, and Friends&Foes.",
)
wild_birds = [
    ("Cassowary", "primal:cassowary_spawn_egg", "primal:cassowary", "Primal — Jungles & savannas."),
    ("Duck", "naturalist:duck_spawn_egg", "naturalist:duck", "Naturalist — Rivers & swamps."),
    ("Turkey", "naturalist:turkey_spawn_egg", "naturalist:turkey", "Naturalist — Forests."),
    ("Vulture", "naturalist:vulture_spawn_egg", "naturalist:vulture", "Naturalist — Deserts & badlands."),
    ("Cardinal", "fowlplay:cardinal_spawn_egg", "fowlplay:cardinal", "Fowl Play — Forests."),
    ("Chickadee", "fowlplay:chickadee_spawn_egg", "fowlplay:chickadee", "Fowl Play — Taigas & forests."),
    ("Goose", "fowlplay:goose_spawn_egg", "fowlplay:goose", "Fowl Play — Rivers & lakes."),
    ("Hawk", "fowlplay:hawk_spawn_egg", "fowlplay:hawk", "Fowl Play — Plains & mountains."),
    ("Robin", "fowlplay:robin_spawn_egg", "fowlplay:robin", "Fowl Play — Forests & gardens."),
    ("Sparrow", "fowlplay:sparrow_spawn_egg", "fowlplay:sparrow", "Fowl Play — Plains & villages."),
    ("Albatross", "hybrid_birds:albatross_spawn_egg", "hybrid_birds:albatross", "Hybrid Birds — Open oceans."),
    ("Guinea Fowl", "hybrid_birds:guinea_fowl_spawn_egg", "hybrid_birds:guinea_fowl", "Hybrid Birds — Savannas."),
    ("Peacock", "hybrid_birds:peacock_spawn_egg", "hybrid_birds:peacock", "Hybrid Birds — Jungles & flower forests."),
    ("Pelican", "hybrid_birds:pelican_spawn_egg", "hybrid_birds:pelican", "Hybrid Birds — Beaches & coasts."),
    ("Puffin", "hybrid_birds:puffin_spawn_egg", "hybrid_birds:puffin", "Hybrid Birds — Stony shores & cold oceans."),
    ("Rooster", "hybrid_birds:rooster_spawn_egg", "hybrid_birds:rooster", "Hybrid Birds — Plains & villages."),
    ("Swan", "hybrid_birds:swan_spawn_egg", "hybrid_birds:swan", "Hybrid Birds — Rivers & lakes."),
    ("Emu", "alexsmobs:spawn_egg_emu", "alexsmobs:emu", "Alex's Mobs — Savannas & badlands."),
    (
        "Hummingbird",
        "alexsmobs:spawn_egg_hummingbird",
        "alexsmobs:hummingbird",
        "Alex's Mobs — Jungles & flower forests.",
    ),
    ("Potoo", "alexsmobs:spawn_egg_potoo", "alexsmobs:potoo", "Alex's Mobs — Jungles."),
    ("Roadrunner", "alexsmobs:spawn_egg_roadrunner", "alexsmobs:roadrunner", "Alex's Mobs — Deserts & badlands."),
    ("Seagull", "alexsmobs:spawn_egg_seagull", "alexsmobs:seagull", "Alex's Mobs — Beaches."),
    ("Shoebill", "alexsmobs:spawn_egg_shoebill", "alexsmobs:shoebill", "Alex's Mobs — Swamps."),
    ("Toucan", "alexsmobs:spawn_egg_toucan", "alexsmobs:toucan", "Alex's Mobs — Jungles."),
    ("Kiwi", "clutterbestiary:kiwi_bird_spawn_egg", "clutterbestiary:kiwi_bird", "Clutter: Bestiary — Forests."),
    (
        "Woodpecker",
        "clutterbestiary:woodpecker_spawn_egg",
        "clutterbestiary:woodpecker",
        "Clutter: Bestiary — Forests.",
    ),
    (
        "Penguin",
        "friendsandfoes:penguin_spawn_egg",
        "friendsandfoes:penguin",
        "Friends&Foes — Snowy beaches & icebergs.",
    ),
]
y = add_obs_grid(ch2, y + 1.25, wild_birds)

add_banner(ch2_imgs, "ch2_exotic_dim", y, "Spot every remaining exotic and cross-dimensional creature.")
exotic_dim = [
    ("Aerwhale", "aether:aerwhale_spawn_egg", "aether:aerwhale", "The Aether — Gentle sky whale."),
    ("Sheepuff", "aether:sheepuff_spawn_egg", "aether:sheepuff", "The Aether — Puffy Aether sheep."),
    (
        "Ember Tortoise",
        "clutterbestiary:ember_tortoise_spawn_egg",
        "clutterbestiary:ember_tortoise",
        "Clutter: Bestiary — Nether.",
    ),
    (
        "Chorus Beetle",
        "clutterbestiary:chorus_beetle_spawn_egg",
        "clutterbestiary:chorus_beetle",
        "Clutter: Bestiary — The End.",
    ),
    ("Echofin", "clutterbestiary:echofin_spawn_egg", "clutterbestiary:echofin", "Clutter: Bestiary — The End."),
    (
        "Booplet",
        "clutterbestiary:booplet_spawn_egg",
        "clutterbestiary:booplet",
        "Clutter: Bestiary — Deep Dark / Lush.",
    ),
    (
        "Potion Wasp",
        "clutterbestiary:potion_wasp_spawn_egg",
        "clutterbestiary:potion_wasp",
        "Clutter: Bestiary — Swamps / Magical.",
    ),
    ("Bunfungus", "alexsmobs:spawn_egg_bunfungus", "alexsmobs:bunfungus", "Alex's Mobs — Mushroom Fields."),
    ("Bone Serpent", "alexsmobs:spawn_egg_bone_serpent", "alexsmobs:bone_serpent", "Alex's Mobs — Nether lava oceans."),
    ("Cave Centipede", "alexsmobs:spawn_egg_centipede", "alexsmobs:centipede_head", "Alex's Mobs — Deep caves."),
    (
        "Crimson Mosquito",
        "alexsmobs:spawn_egg_crimson_mosquito",
        "alexsmobs:crimson_mosquito",
        "Alex's Mobs — Crimson Forests.",
    ),
    ("Dropbear", "alexsmobs:spawn_egg_dropbear", "alexsmobs:dropbear", "Alex's Mobs — Crimson Forests."),
    ("Endergrade", "alexsmobs:spawn_egg_endergrade", "alexsmobs:endergrade", "Alex's Mobs — End islands."),
    ("Enderiophage", "alexsmobs:spawn_egg_enderiophage", "alexsmobs:enderiophage", "Alex's Mobs — End islands."),
    ("Farseer", "alexsmobs:spawn_egg_farseer", "alexsmobs:farseer", "Alex's Mobs — Shattered End / World border."),
    ("Froststalker", "alexsmobs:spawn_egg_froststalker", "alexsmobs:froststalker", "Alex's Mobs — Ice spikes."),
    ("Guster", "alexsmobs:spawn_egg_guster", "alexsmobs:guster", "Alex's Mobs — Deserts."),
    ("Laviathan", "alexsmobs:spawn_egg_laviathan", "alexsmobs:laviathan", "Alex's Mobs — Nether lava oceans."),
    ("Mimicube", "alexsmobs:spawn_egg_mimicube", "alexsmobs:mimicube", "Alex's Mobs — End Cities."),
    ("Mungus", "alexsmobs:spawn_egg_mungus", "alexsmobs:mungus", "Alex's Mobs — Mushroom Fields."),
    ("Murmur", "alexsmobs:spawn_egg_murmur", "alexsmobs:murmur", "Alex's Mobs — Deep caves."),
    ("Rocky Roller", "alexsmobs:spawn_egg_rocky_roller", "alexsmobs:rocky_roller", "Alex's Mobs — Dripstone caves."),
    ("Skreecher", "alexsmobs:spawn_egg_skreecher", "alexsmobs:skreecher", "Alex's Mobs — Deep Dark."),
    ("Soul Vulture", "alexsmobs:spawn_egg_soul_vulture", "alexsmobs:soul_vulture", "Alex's Mobs — Soul Sand Valleys."),
    ("Spectre", "alexsmobs:spawn_egg_spectre", "alexsmobs:spectre", "Alex's Mobs — High End skies."),
    ("Straddler", "alexsmobs:spawn_egg_straddler", "alexsmobs:straddler", "Alex's Mobs — Basalt Deltas."),
    ("Stradpole", "alexsmobs:spawn_egg_stradpole", "alexsmobs:stradpole", "Alex's Mobs — Nether lava."),
    ("Sunbird", "alexsmobs:spawn_egg_sunbird", "alexsmobs:sunbird", "Alex's Mobs — High mountain skies."),
    ("Tusklin", "alexsmobs:spawn_egg_tusklin", "alexsmobs:tusklin", "Alex's Mobs — Snowy plains."),
    ("Underminer", "alexsmobs:spawn_egg_underminer", "alexsmobs:underminer", "Alex's Mobs — Deep mineshafts."),
    ("Void Worm", "alexsmobs:spawn_egg_void_worm", "alexsmobs:void_worm", "Alex's Mobs — The End void."),
    ("Warped Mosco", "alexsmobs:spawn_egg_warped_mosco", "alexsmobs:warped_mosco", "Alex's Mobs — Warped Forests."),
]
y = add_obs_grid(ch2, y + 1.25, exotic_dim)

# CHAPTER 3: OCEAN & REEF ENCYCLOPEDIA
ch3 = []
ch3_imgs = []
add_banner(
    ch3_imgs,
    "ch3_reef_gear",
    0.0,
    "Craft a Hybrid API Creature Net to safely scoop up small aquatic, bird, and critter mobs.",
)
add_quest(
    ch3,
    "Craft a Creature Net",
    0.0,
    1.25,
    "hapi:creature_net",
    itm("hapi:creature_net"),
    desc="Craft a Hybrid API Creature Net to safely scoop up small aquatic, bird, and critter mobs.",
)

add_banner(
    ch3_imgs,
    "ch3_shark_plushies",
    3.0,
    "Find and hold each of the 8 Hybrid Aquatic Shark Plushies (you can even wear them as hats!).",
)
shark_plushies = [
    ("Basking Shark Plushie", "hybrid_aquatic:basking_shark_plushie"),
    ("Bull Shark Plushie", "hybrid_aquatic:bull_shark_plushie"),
    ("Frilled Shark Plushie", "hybrid_aquatic:frilled_shark_plushie"),
    ("Great White Shark Plushie", "hybrid_aquatic:great_white_shark_plushie"),
    ("Hammerhead Shark Plushie", "hybrid_aquatic:hammerhead_shark_plushie"),
    ("Thresher Shark Plushie", "hybrid_aquatic:thresher_shark_plushie"),
    ("Tiger Shark Plushie", "hybrid_aquatic:tiger_shark_plushie"),
    ("Whale Shark Plushie", "hybrid_aquatic:whale_shark_plushie"),
]
for i, (name, item_id) in enumerate(shark_plushies):
    add_quest(ch3, name, i * 1.15, 4.25, item_id, itm(item_id), desc=f"Hybrid Aquatic — Collect a {name}!")

add_banner(
    ch3_imgs,
    "ch3_axolotl_buckets",
    6.0,
    "Bucket all 5 Vanilla axolotls and all 10 More Axolotl Variants morphs in Lush Caves and oceans.",
)
axolotl_variants = [
    ("Lucy Axolotl Bucket", "minecraft:lucy", "Vanilla — Pink Leucistic axolotl found in Lush Caves."),
    ("Wild Axolotl Bucket", "minecraft:wild", "Vanilla — Brown Wild axolotl found in Lush Caves."),
    ("Gold Axolotl Bucket", "minecraft:gold", "Vanilla — Golden axolotl found in Lush Caves."),
    ("Cyan Axolotl Bucket", "minecraft:cyan", "Vanilla — Cyan axolotl found in Lush Caves."),
    ("Blue Axolotl Bucket", "minecraft:blue", "Vanilla — Ultra-rare Blue axolotl (1/1200 breeding chance!)."),
    ("Lucia Axolotl Bucket", "mavm:lucia", "More Axolotl Variants — Rare Lucia variant."),
    ("Wilder Axolotl Bucket", "mavm:wilder", "More Axolotl Variants — Rare Wilder variant."),
    ("Golden Axolotl Bucket", "mavm:golden", "More Axolotl Variants — Rare Golden variant."),
    ("Green Axolotl Bucket", "mavm:green", "More Axolotl Variants — Rare Green variant."),
    ("Black Axolotl Bucket", "mavm:black", "More Axolotl Variants — Rare Black variant."),
    ("Red Axolotl Bucket", "mavm:red", "More Axolotl Variants — Rare Red variant."),
    ("White Axolotl Bucket", "mavm:white", "More Axolotl Variants — Rare White variant."),
    ("Cyanide Axolotl Bucket", "mavm:cyanide", "More Axolotl Variants — Rare Cyanide variant."),
    ("Glowxolotl Bucket", "mavm:glowxolotl", "More Axolotl Variants — Rare bioluminescent Glowxolotl variant."),
    ("Sculk Axolotl Bucket", "mavm:sculk", "More Axolotl Variants — Rare Deep Dark Sculk axolotl variant."),
]
for idx, (name, variant_id, d) in enumerate(axolotl_variants):
    r = idx // 10
    c = idx % 10
    comp = {"minecraft:bucket_entity_data": {"variant": variant_id}}
    icon_obj = {"id": "minecraft:axolotl_bucket", "count": 1, "components": comp}
    add_quest(
        ch3,
        name,
        c * 1.15,
        7.25 + r * 1.25,
        icon_obj,
        itm("minecraft:axolotl_bucket", components=comp, match_components="fuzzy"),
        desc=d,
    )
y3 = 10.25

add_banner(
    ch3_imgs, "ch3_vanilla_aquatic", y3, "Spot every Canonical non-shark aquatic creature outside Hybrid Aquatic."
)
vanilla_multimod_aq = [
    ("Squid", "minecraft:squid_spawn_egg", "minecraft:squid", "Vanilla — Oceans & rivers."),
    ("Glow Squid", "minecraft:glow_squid_spawn_egg", "minecraft:glow_squid", "Vanilla — Dark underwater caves."),
    ("Dolphin", "minecraft:dolphin_spawn_egg", "minecraft:dolphin", "Vanilla — Oceans."),
    ("Axolotl", "minecraft:axolotl_spawn_egg", "minecraft:axolotl", "Vanilla — Lush caves."),
    ("Cod", "minecraft:cod_spawn_egg", "minecraft:cod", "Vanilla — Cold & temperate oceans."),
    ("Salmon", "minecraft:salmon_spawn_egg", "minecraft:salmon", "Vanilla — Rivers & cold oceans."),
    ("Pufferfish", "minecraft:pufferfish_spawn_egg", "minecraft:pufferfish", "Vanilla — Warm oceans."),
    (
        "Tropical Fish",
        "minecraft:tropical_fish_spawn_egg",
        "minecraft:tropical_fish",
        "Vanilla — Warm oceans & lush caves.",
    ),
    ("Whale", "naturalist:whale_spawn_egg", "naturalist:whale", "Naturalist — Deep oceans."),
    ("Bass", "naturalist:bass_spawn_egg", "naturalist:bass", "Naturalist — Rivers & lakes."),
    ("Clam", "naturalist:clam_spawn_egg", "naturalist:clam", "Naturalist — Ocean & river beds."),
    ("Orca", "alexsmobs:spawn_egg_orca", "alexsmobs:orca", "Alex's Mobs — Cold oceans."),
    ("Cachalot Whale", "alexsmobs:spawn_egg_cachalot_whale", "alexsmobs:cachalot_whale", "Alex's Mobs — Deep oceans."),
    ("Giant Squid", "alexsmobs:spawn_egg_giant_squid", "alexsmobs:giant_squid", "Alex's Mobs — Deep oceans."),
    ("Blobfish", "alexsmobs:spawn_egg_blobfish", "alexsmobs:blobfish", "Alex's Mobs — Deep ocean trenches."),
    ("Catfish", "alexsmobs:spawn_egg_catfish", "alexsmobs:catfish", "Alex's Mobs — Rivers & swamps."),
    ("Comb Jelly (AM)", "alexsmobs:spawn_egg_comb_jelly", "alexsmobs:comb_jelly", "Alex's Mobs — Frozen oceans."),
    ("Cosmic Cod", "alexsmobs:spawn_egg_cosmic_cod", "alexsmobs:cosmic_cod", "Alex's Mobs — The End."),
    (
        "Devil's Hole Pupfish",
        "alexsmobs:spawn_egg_devils_hole_pupfish",
        "alexsmobs:devils_hole_pupfish",
        "Alex's Mobs — Desert springs.",
    ),
    ("Flying Fish", "alexsmobs:spawn_egg_flying_fish", "alexsmobs:flying_fish", "Alex's Mobs — Warm oceans."),
    ("Frilled Shark", "alexsmobs:spawn_egg_frilled_shark", "alexsmobs:frilled_shark", "Alex's Mobs — Deep oceans."),
    (
        "Hammerhead Shark",
        "alexsmobs:spawn_egg_hammerhead_shark",
        "alexsmobs:hammerhead_shark",
        "Alex's Mobs — Warm oceans.",
    ),
    ("Lobster", "alexsmobs:spawn_egg_lobster", "alexsmobs:lobster", "Alex's Mobs — Beaches & coasts."),
    ("Skelewag", "alexsmobs:spawn_egg_skelewag", "alexsmobs:skelewag", "Alex's Mobs — Shipwrecks."),
    ("Triops", "alexsmobs:spawn_egg_triops", "alexsmobs:triops", "Alex's Mobs — Desert pools."),
    (
        "Dumbo Octopus",
        "crittersandcompanions:dumbo_octopus_spawn_egg",
        "crittersandcompanions:dumbo_octopus",
        "Critters & Companions — Deep oceans.",
    ),
    (
        "Koi Fish",
        "crittersandcompanions:koi_fish_spawn_egg",
        "crittersandcompanions:koi_fish",
        "Critters & Companions — Rivers & ponds.",
    ),
    (
        "Sea Bunny",
        "crittersandcompanions:sea_bunny_spawn_egg",
        "crittersandcompanions:sea_bunny",
        "Critters & Companions — Oceans.",
    ),
    (
        "Nautilus (UA)",
        "upgrade_aquatic:nautilus_spawn_egg",
        "upgrade_aquatic:nautilus",
        "Upgrade Aquatic — Deep oceans.",
    ),
    ("Perch", "upgrade_aquatic:perch_spawn_egg", "upgrade_aquatic:perch", "Upgrade Aquatic — Rivers & swamps."),
    ("Pike", "upgrade_aquatic:pike_spawn_egg", "upgrade_aquatic:pike", "Upgrade Aquatic — Rivers & swamps."),
    (
        "Thrasher",
        "upgrade_aquatic:thrasher_spawn_egg",
        "upgrade_aquatic:thrasher",
        "Upgrade Aquatic — Cold deep oceans.",
    ),
    (
        "Great Thrasher",
        "upgrade_aquatic:great_thrasher_spawn_egg",
        "upgrade_aquatic:great_thrasher",
        "Upgrade Aquatic — Frozen deep oceans.",
    ),
    ("Crab", "friendsandfoes:crab_spawn_egg", "friendsandfoes:crab", "Friends&Foes — Mangrove swamps & beaches."),
    ("Arrowfish", "clutterbestiary:arrowfish_spawn_egg", "clutterbestiary:arrowfish", "Clutter: Bestiary — Oceans."),
]
y3 = add_obs_grid(ch3, y3 + 1.25, vanilla_multimod_aq)

add_banner(ch3_imgs, "ch3_sharks", y3, "Spot every Canonical wild shark and ocean companion.")
sharks = [
    (
        "Great White Shark",
        "benssharks:greatwhiteshark_spawn_egg",
        "benssharks:greatwhiteshark",
        "Ben's Sharks — Open oceans.",
    ),
    (
        "Whale Shark",
        "benssharks:whale_shark_spawn_egg",
        "benssharks:whale_shark",
        "Ben's Sharks — Warm/temperate oceans.",
    ),
    ("Basking Shark", "benssharks:basking_shark_spawn_egg", "benssharks:basking_shark", "Ben's Sharks — Cold oceans."),
    (
        "Blacktip Reef Shark",
        "benssharks:blacktip_reef_shark_spawn_egg",
        "benssharks:blacktip_reef_shark",
        "Ben's Sharks — Coral reefs.",
    ),
    ("Blue Shark", "benssharks:blue_shark_spawn_egg", "benssharks:blue_shark", "Ben's Sharks — Deep oceans."),
    (
        "Bonnethead Shark",
        "benssharks:bonnethead_shark_spawn_egg",
        "benssharks:bonnethead_shark",
        "Ben's Sharks — Shallow coasts.",
    ),
    ("Bull Shark", "benssharks:bull_shark_spawn_egg", "benssharks:bull_shark", "Ben's Sharks — Coasts & rivers."),
    (
        "Cookiecutter Shark",
        "benssharks:cookiecutter_shark_spawn_egg",
        "benssharks:cookiecutter_shark",
        "Ben's Sharks — Deep oceans.",
    ),
    (
        "Greenland Shark",
        "benssharks:greenland_shark_spawn_egg",
        "benssharks:greenland_shark",
        "Ben's Sharks — Frozen oceans.",
    ),
    ("Lemon Shark", "benssharks:lemon_shark_spawn_egg", "benssharks:lemon_shark", "Ben's Sharks — Warm coasts."),
    ("Mako Shark", "benssharks:mako_shark_spawn_egg", "benssharks:mako_shark", "Ben's Sharks — Open oceans."),
    ("Megalodon", "benssharks:megalodon_spawn_egg", "benssharks:megalodon", "Ben's Sharks — Rare deep ocean titan."),
    ("Tiger Shark", "benssharks:tiger_shark_spawn_egg", "benssharks:tiger_shark", "Ben's Sharks — Warm oceans."),
    (
        "Oceanic Whitetip Shark",
        "benssharks:whitetip_shark_spawn_egg",
        "benssharks:whitetip_shark",
        "Ben's Sharks — Deep oceans.",
    ),
    ("Barracuda", "benssharks:barracuda_spawn_egg", "benssharks:barracuda", "Ben's Sharks — Warm oceans."),
    ("Axodile", "benssharks:axodile_spawn_egg", "benssharks:axodile", "Ben's Sharks — Lush/swamp waters."),
    (
        "Greater Axodile",
        "benssharks:greater_axodile_spawn_egg",
        "benssharks:greater_axodile",
        "Ben's Sharks — Rare Axodile.",
    ),
    ("Pilot Fish", "benssharks:pilot_fish_spawn_egg", "benssharks:pilot_fish", "Ben's Sharks — Swims near sharks."),
    ("Remora", "benssharks:remora_spawn_egg", "benssharks:remora", "Ben's Sharks — Swims near sharks."),
    ("Krill", "benssharks:krill_spawn_egg", "benssharks:krill", "Ben's Sharks — Cold ocean swarms."),
    ("Thalassoger", "benssharks:thalassoger_spawn_egg", "benssharks:thalassoger", "Ben's Sharks — Deep sea."),
    (
        "Goblin Shark",
        "hybrid_aquatic:goblin_shark_spawn_egg",
        "hybrid_aquatic:goblin_shark",
        "Hybrid Aquatic — Deep trenches.",
    ),
    (
        "Hound Shark",
        "hybrid_aquatic:hound_shark_spawn_egg",
        "hybrid_aquatic:hound_shark",
        "Hybrid Aquatic — Temperate coasts.",
    ),
    (
        "Lantern Shark",
        "hybrid_aquatic:lantern_shark_spawn_egg",
        "hybrid_aquatic:lantern_shark",
        "Hybrid Aquatic — Bioluminescent deep sea.",
    ),
    (
        "Sand Tiger Shark",
        "hybrid_aquatic:sand_tiger_shark_spawn_egg",
        "hybrid_aquatic:sand_tiger_shark",
        "Hybrid Aquatic — Coasts & reefs.",
    ),
    (
        "Sixgill Shark",
        "hybrid_aquatic:sixgill_shark_spawn_egg",
        "hybrid_aquatic:sixgill_shark",
        "Hybrid Aquatic — Deep oceans.",
    ),
    (
        "Sleeper Shark",
        "hybrid_aquatic:sleeper_shark_spawn_egg",
        "hybrid_aquatic:sleeper_shark",
        "Hybrid Aquatic — Cold deep oceans.",
    ),
    (
        "Thresher Shark",
        "hybrid_aquatic:thresher_shark_spawn_egg",
        "hybrid_aquatic:thresher_shark",
        "Hybrid Aquatic — Open oceans.",
    ),
]
y3 = add_obs_grid(ch3, y3 + 1.25, sharks)

hidden = set(
    v["id"]
    for v in json.load(
        open("minecraft/moonlight-global-datapacks/pack_cohesion/data/c/tags/item/hidden_from_recipe_viewers.json")
    )["values"]
)
ha_jar = glob.glob("minecraft/mods/*hybrid_aquatic*")[0]
ha_non_living = {"cavitation_bubble", "depth_charge", "small_tnt", "starfish_projectile"}
ha_sharks = {
    "goblin_shark",
    "hound_shark",
    "lantern_shark",
    "sand_tiger_shark",
    "sixgill_shark",
    "sleeper_shark",
    "thresher_shark",
}

ha_mammals_ceph_jelly = []
ha_crabs_critters = []
ha_fish = []

with zipfile.ZipFile(ha_jar) as z:
    d = json.loads(z.read("assets/hybrid_aquatic/lang/en_us.json").decode("utf-8-sig"))
    eggs = sorted(
        k.split(".")[2][: -len("_spawn_egg")]
        for k in d
        if k.startswith("item.hybrid_aquatic.")
        and k.endswith("_spawn_egg")
        and f"hybrid_aquatic:{k.split('.')[2]}" not in hidden
    )
    for eid in eggs:
        if eid in ha_non_living or eid in ha_sharks:
            continue
        disp = ent_names.get(f"hybrid_aquatic:{eid}", eid.replace("_", " ").title())
        icon = f"hybrid_aquatic:{eid}_spawn_egg"
        full_ent = f"hybrid_aquatic:{eid}"
        entry = (disp, icon, full_ent, "Hybrid Aquatic — Spot in oceans, rivers, or deep trenches.")
        if any(
            w in eid
            for w in (
                "dugong",
                "manatee",
                "manta",
                "stingray",
                "squid",
                "octopus",
                "cuttlefish",
                "jellyfish",
                "comb_jelly",
                "stinger",
                "sea_nettle",
            )
        ):
            ha_mammals_ceph_jelly.append(entry)
        elif any(
            w in eid
            for w in (
                "crab",
                "crayfish",
                "shrimp",
                "isopod",
                "nautilus",
                "argonaut",
                "beakling",
                "karcin",
                "karkinos",
                "snail",
                "sea_angel",
                "sea_cucumber",
                "sea_slug",
                "sea_urchin",
                "seadragon",
                "seahorse",
                "shell_beast",
                "starfish",
            )
        ):
            ha_crabs_critters.append(entry)
        else:
            ha_fish.append(entry)

add_banner(
    ch3_imgs,
    "ch3_rays_jellies",
    y3,
    f"{len(ha_mammals_ceph_jelly)} Species — Spot every Canonical ray, sea cow, octopus, squid, and jellyfish in Hybrid Aquatic.",
)
y3 = add_obs_grid(ch3, y3 + 1.25, ha_mammals_ceph_jelly)

add_banner(
    ch3_imgs,
    "ch3_crabs_critters",
    y3,
    f"{len(ha_crabs_critters)} Species — Spot every Canonical crab, crustacean, seahorse, starfish, and seafloor critter in Hybrid Aquatic.",
)
y3 = add_obs_grid(ch3, y3 + 1.25, ha_crabs_critters)

add_banner(
    ch3_imgs,
    "ch3_reef_fish",
    y3,
    f"{len(ha_fish)} Species — Spot every Canonical reef, river, and deep-trench fish in Hybrid Aquatic.",
)
y3 = add_obs_grid(ch3, y3 + 1.25, ha_fish)


def write_chapter(filename, cid, order_idx, icon_id, qlist, images):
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
        def emit_components(comp_dict, indent):
            lines.append(f"{indent}components: {{")
            for ck, cv in comp_dict.items():
                if isinstance(cv, dict):
                    lines.append(f'{indent}\t"{ck}": {{')
                    for nk, nv in cv.items():
                        nv_str = f'"{nv}"' if isinstance(nv, str) else str(nv)
                        lines.append(f"{indent}\t\t{nk}: {nv_str}")
                    lines.append(f"{indent}\t}}")
                else:
                    cv_str = f'"{cv}"' if isinstance(cv, str) else str(cv)
                    lines.append(f'{indent}\t"{ck}": {cv_str}')
            lines.append(f"{indent}}}")

        lines.append("\t\t\ticon: {")
        if isinstance(q["icon"], dict):
            if q["icon"].get("components"):
                emit_components(q["icon"]["components"], "\t\t\t\t")
            lines.append(f"\t\t\t\tcount: {q['icon'].get('count', 1)}")
            lines.append(f'\t\t\t\tid: "{q["icon"]["id"]}"')
        else:
            lines.append(f'\t\t\t\tid: "{q["icon"]}"')
        lines.append("\t\t\t}")
        lines.append(f'\t\t\tid: "{q["id"]}"')
        if q["shape"]:
            lines.append(f'\t\t\tshape: "{q["shape"]}"')
        if q["size"] is not None:
            lines.append(f"\t\t\tsize: {q['size']}d")
        lines.append("\t\t\ttasks: [{")
        lines.append(f'\t\t\t\tid: "{q["task_id"]}"')
        t = q["task"]
        if t["type"] == "checkmark":
            lines.append('\t\t\t\ttype: "checkmark"')
        elif t["type"] == "item":
            lines.append("\t\t\t\titem: {")
            if t.get("components"):
                emit_components(t["components"], "\t\t\t\t\t")
            lines.append(f"\t\t\t\t\tcount: {t['count']}")
            lines.append(f'\t\t\t\t\tid: "{t["item"]}"')
            lines.append("\t\t\t\t}")
            if t.get("match_components"):
                lines.append(f'\t\t\t\tmatch_components: "{t["match_components"]}"')
            lines.append('\t\t\t\ttype: "item"')
        elif t["type"] == "observation":
            lines.append('\t\t\t\tobservation_type: "entity_type"')
            lines.append("\t\t\t\tobserve_type: 5")
            lines.append("\t\t\t\ttimer: 0L")
            lines.append(f'\t\t\t\tto_observe: "{t["entity"]}"')
            lines.append('\t\t\t\ttype: "observation"')
        elif t["type"] == "advancement":
            lines.append(f'\t\t\t\tadvancement: "{t["advancement"]}"')
            lines.append('\t\t\t\tcriterion: ""')
            lines.append('\t\t\t\ttype: "advancement"')
        lines.append("\t\t\t}]")
        lines.append(f"\t\t\tx: {q['x']}d")
        lines.append(f"\t\t\ty: {q['y']}d")
        lines.append("\t\t}")
    lines.append("\t]")
    lines.append("}")
    out_p = f"minecraft/config/ftbquests/quests/chapters/{filename}.snbt"
    with open(out_p, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


WILDLIFE_CHAPTERS = [
    ("menagerie_and_wildlife", CH1_ID, 0, "minecraft:lead", ch1, ch1_imgs),
    ("land_and_sky_safari", CH2_ID, 1, "minecraft:spyglass", ch2, ch2_imgs),
    ("ocean_and_reef_encyclopedia", CH3_ID, 2, "hapi:creature_net", ch3, ch3_imgs),
]

# Capture any existing quest IDs from these 3 chapters before overwriting so their old lang keys are replaced cleanly
owned_prefixes = (
    f"chapter_group.{GROUP_ID}.",
    f"chapter.{CH1_ID}.",
    f"chapter.{CH2_ID}.",
    f"chapter.{CH3_ID}.",
    "quest.2A",
)
existing_qids = set()
for fname, *_ in WILDLIFE_CHAPTERS:
    cp = f"minecraft/config/ftbquests/quests/chapters/{fname}.snbt"
    if os.path.isfile(cp):
        with open(cp, encoding="utf-8") as f:
            existing_qids.update(re.findall(r'^\t\tid:\s*"([0-9A-F]{16})"', f.read(), re.M))

for fname, cid, order_idx, icon_id, qlist, images in WILDLIFE_CHAPTERS:
    write_chapter(fname, cid, order_idx, icon_id, qlist, images)

other_chapter_ids = set()
for cp in glob.glob("minecraft/config/ftbquests/quests/chapters/*.snbt"):
    if os.path.splitext(os.path.basename(cp))[0] in {w[0] for w in WILDLIFE_CHAPTERS}:
        continue
    with open(cp, encoding="utf-8") as f:
        other_chapter_ids.update(re.findall(r'\bid:\s*"([0-9A-F]{16})"', f.read()))


def is_wildlife_lang_key(key):
    if key.startswith(owned_prefixes):
        return True
    # FTB Quests migrates ChapterImage hover text into image.<id>.* keys when saving in-game;
    # drop any that don't belong to a non-Wildlife chapter so they don't pile up as orphans.
    if key.startswith("image."):
        parts = key.split(".")
        if len(parts) >= 2 and parts[1] not in other_chapter_ids:
            return True
    if key.startswith("quest."):
        parts = key.split(".")
        if len(parts) >= 2 and parts[1] in existing_qids:
            return True
    return False


preserved_blocks = []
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
            if not is_wildlife_lang_key(k):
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

print(
    f"Ch1={len(ch1)} quests, Ch2={len(ch2)} quests, Ch3={len(ch3)} quests | Total={len(ch1) + len(ch2) + len(ch3)} quests | TameAdvs={tame_adv_count} | Lang={len(lang)} (preserved={len(preserved_blocks)} lines)"
)
