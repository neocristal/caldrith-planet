#!/usr/bin/env python3
"""Caldrith: miestų aprašymai iš projekto JSON (Eksportuoti -> Projektas) į SQLite duomenų bazę.

Naudojimas:
    python tools/cities_to_sqlite.py engarde_projektas.json caldrith.db

Sukuria (arba atnaujina) lentelę `cities`: pavadinimas, tipas, koordinatės (ilguma/platuma ir lapo pikseliai),
gyventojai, valdovas, valstybė, frakcijos, prekės, gynyba, istorija, pastabos, miesto plano sėkla.
Tą patį SQL galima gauti ir redaktoriuje: Eksportuoti -> „Miestai (SQLite .sql)“.
"""
import json
import pathlib
import math
import sqlite3
import sys

CITY_KINDS = {"capital", "city", "town", "village", "port", "fortress"}


def lonlat(x, y, W, H, ext):
    """Lapo pikseliai -> ilguma, platuma (azimutinė vienodų atstumų projekcija nuo lapo centro, kaip redaktoriuje)."""
    k = math.radians(ext) / H
    dx, dy = x - W / 2, H / 2 - y
    r = math.hypot(dx, dy)
    if r == 0:
        return 0.0, 0.0
    rho = r * k
    s = math.sin(rho) / r
    vx, vy, vz = dx * s, dy * s, math.cos(rho)
    return math.degrees(math.atan2(vx, vz)), math.degrees(math.asin(max(-1, min(1, vy))))


def city_type(ic):
    k = ic[4:] if ic.startswith("sym:") else ic
    if k in CITY_KINDS:
        return k
    if "walled" in k:
        return "capital"
    if "harbor" in k:
        return "port"
    if "castle" in k:
        return "fortress"
    if "dist_cluster" in k or "dist_market" in k:
        return "town"
    if "dist_" in k:
        return "city"
    return "village"


def is_city(f):
    ic = f.get("ic") or ""
    if f.get("t") != "pt" or not ic.startswith("sym:"):
        return False
    k = ic[4:]
    return k in CITY_KINDS or k.startswith(("img_dist_", "img_house_cottage", "img_cottage_garden", "img_house_barn", "img_manor", "img_castle_gate"))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    st = json.loads(pathlib.Path(src).read_text(encoding="utf-8"))
    W, H, ext = st["W"], st["H"], st.get("ext", 150)
    recs = st.get("cities", {})
    db = sqlite3.connect(dst)
    db.execute("""CREATE TABLE IF NOT EXISTS cities (
        id INTEGER PRIMARY KEY, name TEXT, type TEXT, lon REAL, lat REAL, x_px INTEGER, y_px INTEGER,
        population INTEGER, ruler TEXT, state TEXT, factions TEXT, goods TEXT, defense TEXT, history TEXT, notes TEXT, map_seed INTEGER)""")
    n = 0
    for f in st["feats"]:
        if not is_city(f):
            continue
        r = recs.get(str(f["id"]), {})
        x, y = f["p"][0]
        lon, lat = lonlat(x, y, W, H, ext)
        db.execute("INSERT OR REPLACE INTO cities VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            f["id"], f.get("n") or None, r.get("type") or city_type(f["ic"]), round(lon, 5), round(lat, 5), x, y,
            r.get("pop") or None, r.get("ruler") or None, r.get("state") or None, r.get("factions") or None,
            r.get("goods") or None, r.get("defense") or None, r.get("history") or None, r.get("notes") or None, r.get("seed")))
        n += 1
    db.commit()
    db.close()
    print(f"{dst}: įrašyta miestų {n}")


if __name__ == "__main__":
    main()
