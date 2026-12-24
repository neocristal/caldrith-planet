#!/usr/bin/env python3
"""Miestų ikonos: sukarpytus vasaros / rudens / žiemos lapus susieja pagal prasmę (tas pats pastatas skirtingais metų laikais),
priskiria žemėlapio rūšims, išsaugo webp ir sudeda į atlasą. Papildo esamą icons/manifest.json.
Naudojimas: python make_city_atlas.py VASARA_DIR RUDUO_DIR ZIEMA_DIR VASARA2_DIR IŠVESTIS"""
import json, os, sys
import pathlib
from PIL import Image

V, R, Z, V2, out = sys.argv[1:6]
# prasmė: (pavadinimas, kategorija, žemėlapio rūšis arba None)
SEM = {
 "road_straight": ("Gatvė", "keliai", None), "road_x": ("Sankryža", "keliai", None), "road_t": ("T sankryža", "keliai", None), "road_curve": ("Gatvės vingis", "keliai", None),
 "road_y": ("Y sankryža", "keliai", None), "road_narrow": ("Siaura gatvė", "keliai", None), "road_round": ("Aikštės sankryža", "keliai", None), "stairs": ("Laiptai", "keliai", None),
 "bridge_stone": ("Akmeninis tiltas", "keliai", "bridge"), "bridge_wood": ("Medinis tiltas", "keliai", "bridge"), "road_dirt": ("Žvyrkelis", "keliai", None),
 "arcade": ("Arkada", "keliai", None), "lane": ("Gatvelė tarp sienų", "keliai", None),
 "house_cottage": ("Šiaudinė trobelė", "namai", "village"), "house_timber": ("Karkasinis namas", "namai", None), "house_slate": ("Namas skalūno stogu", "namai", None),
 "house_row": ("Namų eilė", "namai", None), "house_corner": ("Kampinis namas", "namai", None), "house_tall": ("Aukštas namas", "namai", None), "house_l": ("Namas L formos", "namai", None),
 "house_court": ("Namas su kiemu", "namai", None), "house_terrace": ("Sublokuoti namai", "namai", None), "house_barn": ("Namas su daržine", "namai", "village"),
 "townhouse": ("Miestiečio namas", "namai", None), "cottage_garden": ("Trobelė su daržu", "namai", "village"), "row_houses": ("Spalvota namų eilė", "namai", None),
 "house_cottage2": ("Trobelė", "namai", "village"), "cottage_garden2": ("Trobelė su sodeliu", "namai", "village"),
 "church": ("Bažnyčia", "pastatai", "temple"), "chapel": ("Koplyčia", "pastatai", "temple"), "smithy": ("Kalvė", "pastatai", "smithy"), "tower": ("Bokštas", "pastatai", "tower"),
 "inn": ("Karčema", "pastatai", None), "market_hall": ("Turgaus stoginė", "pastatai", None), "granary": ("Klėtis", "pastatai", None), "watermill": ("Vandens malūnas", "pastatai", "mill"),
 "dock": ("Prieplauka", "pastatai", None), "manor": ("Dvaras, rotušė", "pastatai", None), "gatehouse_city": ("Miesto vartai", "pastatai", "post"), "warehouse": ("Sandėlis", "pastatai", None),
 "market": ("Turgus", "aikštės", None), "fountain": ("Fontanas", "aikštės", None), "cross": ("Kryžius aikštėje", "aikštės", None), "courtyard": ("Kiemas", "aikštės", None),
 "tree_plaza": ("Aikštė su medžiu", "aikštės", None), "cloister": ("Vienuolyno kiemas", "aikštės", None), "well_market": ("Šulinys ir prekeiviai", "aikštės", None),
 "arena": ("Arena", "aikštės", None), "garden": ("Sodas", "aikštės", None), "pen": ("Gardas", "aikštės", None),
 "wall_tower_sq": ("Keturkampis bokštas", "mūro sienos", "tower"), "wall_with_tower": ("Siena su bokštu", "mūro sienos", None), "wall": ("Mūro siena", "mūro sienos", None),
 "wall_corner": ("Sienos kampas", "mūro sienos", None), "wall_curve": ("Lenkta siena", "mūro sienos", None), "castle_gate": ("Pilies vartai", "mūro sienos", "fortress"),
 "wall_gate": ("Vartai sienoje", "mūro sienos", None), "round_tower": ("Apvalus bokštas", "mūro sienos", "tower"), "wall_covered": ("Dengta siena", "mūro sienos", None),
 "water_gate": ("Vandens vartai", "mūro sienos", None), "wall_stairs": ("Sienos laiptai", "mūro sienos", None), "wall_broken": ("Pramušta siena", "mūro sienos", None),
 "pal": ("Palisada", "palisados", None), "pal_curve": ("Lenkta palisada", "palisados", None), "pal_corner": ("Palisados kampas", "palisados", None), "pal_gate": ("Palisados vartai", "palisados", None),
 "watchtower": ("Sargybos bokštelis", "palisados", "post"), "rampart": ("Gynybinis takas", "palisados", None), "chevaux": ("Ežiai", "palisados", None), "pal_earth": ("Palisada ant pylimo", "palisados", None),
 "pal_broken": ("Išgriauta palisada", "palisados", None), "pal_tower": ("Medinis bokštas", "palisados", "post"), "pal_gate2": ("Mediniai vartai", "palisados", None),
 "ruin_burnt": ("Sudegęs namas", "griuvėsiai", None), "ruin_house": ("Griuvęs namas", "griuvėsiai", None), "ruin_tower": ("Griuvęs bokštas", "griuvėsiai", "ruins"),
 "ruin_wall": ("Griuvusi siena", "griuvėsiai", None), "ruin_pal": ("Sulaužyta palisada", "griuvėsiai", None), "ruin_castle": ("Pilies griuvėsiai", "griuvėsiai", "ruins"),
 "ruin_chimney": ("Išdegęs namas", "griuvėsiai", None), "ruin_arch": ("Griuvusi arka", "griuvėsiai", "ruins"), "rubble": ("Nuolaužos", "griuvėsiai", None),
 "ruin_townhouse": ("Griuvęs miesto namas", "griuvėsiai", None),
 "dist_cluster": ("Miestelio kvartalas", "kvartalai", "town"), "dist_streets": ("Gatvių kvartalas", "kvartalai", "city"), "dist_curve": ("Gatvės kvartalas", "kvartalai", "city"),
 "dist_walled": ("Įtvirtintas miestas", "kvartalai", "capital"), "dist_harbor": ("Uosto kvartalas", "kvartalai", "port"), "dist_plaza": ("Aikštės kvartalas", "kvartalai", "city"),
 "dist_ruined": ("Griuvęs kvartalas", "kvartalai", "ruins"),
 "dist_streets2": ("Miesto kvartalas", "kvartalai", "city"), "dist_streets3": ("Kvartalas prie gatvės", "kvartalai", "city"), "dist_curve2": ("Lenkta gatvė", "kvartalai", "city"),
 "dist_walled2": ("Miestas su siena", "kvartalai", "capital"), "dist_harbor2": ("Uostas su prieplauka", "kvartalai", "port"), "dist_plaza2": ("Aikštė su šuliniu", "kvartalai", "city"),
 "dist_market": ("Turgaus gatvė", "kvartalai", "town"),
}
VASARA = "road_x road_narrow road_round road_straight road_t road_curve road_y stairs bridge_stone road_dirt arcade lane house_cottage house_timber house_slate house_row house_corner house_tall house_l house_court house_terrace house_barn townhouse cottage_garden row_houses church chapel smithy tower inn market_hall granary watermill dock manor gatehouse_city warehouse market fountain cross courtyard tree_plaza cloister well_market arena garden pen wall_tower_sq wall_with_tower wall wall_corner wall_curve castle_gate wall_gate round_tower wall_covered water_gate wall_stairs pal pal_curve pal_corner pal_gate watchtower rampart chevaux pal_earth pal_tower pal_gate2 ruin_burnt ruin_house ruin_tower ruin_wall ruin_pal ruin_castle ruin_chimney ruin_arch ruin_townhouse rubble wall_broken dist_cluster dist_streets dist_curve dist_walled dist_harbor dist_plaza dist_ruined".split()
RUDUO = "road_straight road_x road_t road_curve road_y road_narrow stairs bridge_stone road_dirt arcade lane road_round bridge_wood house_cottage house_timber house_slate house_row house_corner house_tall house_l house_court house_terrace house_barn townhouse cottage_garden row_houses church chapel inn smithy watermill manor gatehouse_city tower market_hall granary dock warehouse market fountain cross courtyard tree_plaza cloister well_market arena garden pen castle_gate round_tower wall_tower_sq wall wall_corner wall_curve wall_gate wall_covered water_gate wall_stairs wall_broken pal pal_curve pal_corner pal_gate watchtower rampart chevaux pal_earth pal_broken pal_tower pal_gate2 ruin_burnt ruin_house ruin_tower ruin_castle ruin_chimney ruin_arch ruin_townhouse ruin_wall ruin_pal rubble dist_cluster dist_streets dist_curve dist_walled dist_harbor dist_plaza dist_ruined".split()
ZIEMA = "road_straight road_x road_t road_curve road_y road_narrow stairs bridge_stone road_dirt arcade lane road_round bridge_wood house_cottage house_timber house_slate house_row house_corner house_tall house_l house_court house_terrace house_barn townhouse row_houses church chapel inn market_hall smithy granary watermill dock manor gatehouse_city tower warehouse market fountain cross courtyard tree_plaza cloister well_market arena garden pen wall wall_corner wall_curve castle_gate wall_gate round_tower wall_tower_sq wall_covered water_gate wall_stairs wall_broken pal pal_curve pal_corner watchtower rampart chevaux pal_earth pal_broken pal_tower pal_gate2 ruin_burnt ruin_house ruin_tower ruin_wall ruin_pal ruin_castle ruin_chimney ruin_arch rubble ruin_townhouse dist_cluster dist_streets dist_curve dist_walled dist_harbor dist_plaza dist_ruined".split()
V2MAP = {10: "house_cottage2", 21: "cottage_garden2", 65: "dist_streets2", 66: "dist_streets3", 67: "dist_curve2", 68: "dist_walled2", 69: "dist_harbor2", 70: "dist_plaza2", 71: "dist_market"}
SRC = [(V, "v", dict(enumerate(VASARA, 1))), (R, "r", dict(enumerate(RUDUO, 1))), (Z, "z", dict(enumerate(ZIEMA, 1))), (V2, "v", V2MAP)]
MAXC = 128
ALIAS = {"house_cottage2": "house_cottage", "cottage_garden2": "cottage_garden", "dist_streets2": "dist_streets", "dist_streets3": "dist_streets", "dist_curve2": "dist_curve", "dist_walled2": "dist_walled", "dist_harbor2": "dist_harbor", "dist_plaza2": "dist_plaza", "dist_market": "dist_cluster"}
os.makedirs(os.path.join(out, "miestai"), exist_ok=True)
items = []
for d, season, M in SRC:
    man = json.loads(pathlib.Path(os.path.join(d, "manifest.json")).read_text(encoding="utf-8"))
    assert len(man) >= max(M), (d, len(man), max(M))
    for i, e in enumerate(man, 1):
        sem = M.get(i)
        if not sem:
            continue
        name, cat, kind = SEM[sem]
        im = Image.open(os.path.join(d, e["file"])).convert("RGBA")
        s = MAXC / max(im.size)
        if s < 1:
            im = im.resize((round(im.size[0] * s), round(im.size[1] * s)), Image.LANCZOS)
        fn = f"{sem}_{season}.webp"
        im.save(os.path.join(out, "miestai", fn), "WEBP", quality=90, method=6)
        items.append(dict(id=f"{sem}_{season}", sem=sem, alias=ALIAS.get(sem), season=season, kind=kind, name=name, cat="Miestai: " + cat, file="miestai/" + fn, im=im))
W, x, y, rowh, pad = 2048, 0, 0, 0, 2
for it in items:
    w, h = it["im"].size
    if x + w + pad > W:
        x, y, rowh = 0, y + rowh + pad, 0
    it["x"], it["y"], it["w"], it["h"], it["a"] = x, y, w, h, "city_atlas.webp"
    x += w + pad; rowh = max(rowh, h)
atlas = Image.new("RGBA", (W, y + rowh), (0, 0, 0, 0))
for it in items:
    atlas.paste(it.pop("im"), (it["x"], it["y"]))
atlas.save(os.path.join(out, "city_atlas.webp"), "WEBP", quality=86, method=6)
mp = os.path.join(out, "manifest.json")
old = [e for e in json.loads(pathlib.Path(mp).read_text(encoding="utf-8")) if not e.get("a") == "city_atlas.webp"] if os.path.exists(mp) else []
for e in old:
    e.setdefault("a", "atlas.webp"); e.setdefault("sem", e["id"]); e.setdefault("season", "v")
with open(mp, "w", encoding="utf-8") as fh:
    json.dump(old + [{k: v for k, v in it.items() if v is not None} for it in items], fh, ensure_ascii=False, indent=0)
sems = {it["sem"] for it in items}
print(len(items), "miestų ikonų,", len(sems), "skirtingų;", "atlasas", atlas.size, os.path.getsize(os.path.join(out, "city_atlas.webp")) // 1024, "KB")
missing = [s for s in SEM if s not in sems]
print("be ikonos:", missing)
