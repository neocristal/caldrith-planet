#!/usr/bin/env python3
"""Sukarpytas aplinkos ikonas (slice_icons.py išvestis) priskiria rūšims, pervadina ir sudeda į vieną atlasą žemėlapiui.
Naudojimas: python make_atlas.py SUKARPYTA/manifest.json IŠVESTIS"""
import json, os, sys
import pathlib
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
base = os.path.dirname(src)
man = json.loads(pathlib.Path(src).read_text(encoding="utf-8"))
NAMES = {"mountain": "Kalnai", "volcano": "Ugnikalnis", "hills": "Kalvos", "cave": "Urvas, pilkapis", "forest": "Miškas", "conifer": "Spygliuočių miškas",
         "jungle": "Atogrąžų miškas", "swamp": "Pelkė", "burnt": "Išdegęs miškas", "mystic": "Paslaptingas miškas", "desert": "Dykuma", "oasis": "Oazė",
         "lake": "Ežeras", "savanna": "Krūmynai", "glacier": "Ledynas", "ruins": "Griuvėsiai", "ship": "Laivas", "monster": "Jūrų pabaisa",
         "reef": "Uolos jūroje", "waves": "Bangos", "whirlpool": "Sūkurys", "island": "Sala", "current": "Jūros srovė", "cliff": "Uolos, skardžiai", "mesa": "Plokščiakalnis, kanjonas"}
CATS = {"waves": "Jūra", "ship": "Jūra", "monster": "Jūra", "whirlpool": "Jūra", "reef": "Jūra", "island": "Jūra", "current": "Jūra",
        "conifer": "Miškai", "forest": "Miškai", "jungle": "Miškai", "burnt": "Miškai", "mystic": "Miškai", "savanna": "Miškai",
        "mountain": "Kalnai", "volcano": "Kalnai", "glacier": "Kalnai", "mesa": "Kalnai", "cliff": "Kalnai",
        "hills": "Kalvos", "cave": "Kalvos", "desert": "Dykumos", "oasis": "Dykumos", "ruins": "Dykumos", "swamp": "Pelkės", "lake": "Pelkės"}
# lapo eilės numeris -> rūšis (pagal peržiūrą)
C = {1: "waves", 2: "waves", 3: "waves", 4: "waves", 5: "ship", 6: "ship", 7: "monster", 8: "monster", 9: "whirlpool", 10: "reef", 11: "cliff", 12: "island", 13: "island", 14: "island",
     15: "island", 16: "reef", 17: "island", 18: "reef", 19: "current", 20: "reef", 21: "conifer", 22: "conifer", 23: "conifer", 24: "burnt", 25: "forest", 26: "forest", 27: "forest",
     28: "forest", 29: "jungle", 30: "swamp", 31: "forest", 32: "savanna", 33: "mystic", 34: "savanna", 35: "mountain", 36: "mountain", 37: "mountain", 38: "volcano", 39: "mesa",
     40: "glacier", 41: "mesa", 42: "mountain", 43: "mountain", 44: "mountain", 45: "hills", 46: "hills", 47: "hills", 48: "hills", 49: "hills", 50: "hills", 51: "hills", 52: "cave",
     53: "cliff", 54: "hills", 55: "desert", 56: "desert", 57: "desert", 58: "oasis", 59: "mesa", 60: "mesa", 61: "savanna", 62: "desert", 63: "desert", 64: "ruins", 65: "swamp",
     66: "lake", 67: "swamp", 68: "swamp", 69: "swamp", 70: "swamp", 71: "swamp", 72: "swamp", 73: "swamp", 74: "swamp"}
D = {1: "ship", 2: "ship", 3: "waves", 4: "waves", 5: "waves", 6: "waves", 7: "ship", 8: "monster", 9: "monster", 10: "whirlpool", 11: "waves", 12: "reef", 13: "island", 14: "island",
     15: "island", 16: "island", 17: "reef", 18: "reef", 19: "current", 20: "cliff", 21: "conifer", 22: "conifer", 23: "forest", 24: "forest", 25: "swamp", 26: "burnt", 27: "forest",
     28: "forest", 29: "jungle", 30: "forest", 31: "conifer", 32: "conifer", 33: "mountain", 34: "mountain", 35: "mesa", 36: "glacier", 37: "forest", 38: "savanna", 39: "mystic",
     40: "savanna", 41: "volcano", 42: "mountain", 43: "mountain", 44: "mountain", 45: "mesa", 46: "glacier", 47: "mesa", 48: "mountain", 49: "cliff", 50: "mountain", 51: "hills",
     52: "hills", 53: "hills", 54: "hills", 55: "hills", 56: "hills", 57: "hills", 58: "cave", 59: "cliff", 60: "hills", 61: "desert", 62: "desert", 63: "desert", 64: "oasis",
     65: "mesa", 66: "mesa", 67: "savanna", 68: "desert", 69: "desert", 70: "ruins", 71: "swamp", 72: "lake", 73: "swamp", 74: "swamp", 75: "swamp", 76: "swamp", 77: "swamp",
     78: "swamp", 79: "swamp"}
MAP = {"lapas_c": C, "lapas_d": D}
os.makedirs(os.path.join(out, "aplinka"), exist_ok=True)
items, cnt = [], {}
for sheet, M in MAP.items():
    L = [e for e in man if ("_" + sheet + "_") in e["id"]]
    for i, e in enumerate(L, 1):
        k = M.get(i)
        if not k:
            continue
        cnt[k] = cnt.get(k, 0) + 1
        im = Image.open(os.path.join(base, e["file"])).convert("RGBA")
        fn = f"{k}_{cnt[k]:02d}.webp"
        im.save(os.path.join(out, "aplinka", fn), "WEBP", quality=90, method=6)
        items.append(dict(id=f"{k}_{cnt[k]:02d}", kind=k, name=f"{NAMES[k]} {cnt[k]}", cat="Aplinka: " + CATS[k], file="aplinka/" + fn, im=im))
# atlasas: eilėmis, iki 2048 px pločio
W, x, y, rowh, pad = 2048, 0, 0, 0, 2
for it in items:
    w, h = it["im"].size
    if x + w + pad > W:
        x, y, rowh = 0, y + rowh + pad, 0
    it["x"], it["y"], it["w"], it["h"] = x, y, w, h
    x += w + pad; rowh = max(rowh, h)
atlas = Image.new("RGBA", (W, y + rowh), (0, 0, 0, 0))
for it in items:
    atlas.paste(it["im"], (it["x"], it["y"]))
atlas.save(os.path.join(out, "atlas.webp"), "WEBP", quality=88, method=6)
for it in items:
    del it["im"]
with open(os.path.join(out, "manifest.json"), "w", encoding="utf-8") as fh:
    json.dump(items, fh, ensure_ascii=False, indent=0)
print(len(items), "ikonų,", "atlasas", atlas.size, os.path.getsize(os.path.join(out, "atlas.webp")) // 1024, "KB;", ", ".join(f"{k}: {v}" for k, v in sorted(cnt.items())))
