#!/usr/bin/env python3
"""
EnGarde žemėlapis: pikselių (x, y) -> lon/lat, išvestis GeoJSON + .osm (JOSM).

Naudojimas:
    python px_to_osm.py data.json
    python px_to_osm.py data.json --width 14736 --span 10 --out engarde

Prielaidos (kaip jūsų Leaflet L.CRS.Simple žemėlapyje):
  * x eina į dešinę, y eina AUKŠTYN nuo apatinio kairiojo kampo -> y neapverčiamas
  * taškai `base_locations` yra {x, y}; teritorijų taškai `user_areas[].points` yra [y, x]
  * mastelis: `span` laipsnių sutalpinama į paveikslėlio plotį (lon = x * span / width)
"""
import argparse
import json
from xml.sax.saxutils import quoteattr


def signed_area(ring):
    return sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1])) / 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data", nargs="?", default="data.json")
    ap.add_argument("--width", type=int, default=14736, help="paveikslėlio plotis px")
    ap.add_argument("--span", type=float, default=10.0, help="kiek laipsnių užima plotis")
    ap.add_argument("--out", default="engarde", help="išvesties failų prefiksas")
    a = ap.parse_args()

    s = a.span / a.width
    ll = lambda x, y: (round(x * s, 7), round(y * s, 7))  # (lon, lat)

    with open(a.data, encoding="utf-8") as f:
        d = json.load(f)
    # palaiko ir eksporto formatą, ir seną {"locations": [...]}
    locs = d.get("base_locations") or d.get("locations") or []
    areas = d.get("user_areas", [])

    feats, osm, nid, wid = [], [], -1, -100000

    for l in locs:
        lon, lat = ll(l["x"], l["y"])
        props = {"name": l["name"], "fantasy:type": l.get("type"), "fantasy:icon": l.get("icon"),
                 "fantasy:color": l.get("color"), "x_px": l["x"], "y_px": l["y"]}
        feats.append({"type": "Feature", "properties": props,
                      "geometry": {"type": "Point", "coordinates": [lon, lat]}})
        tags = "".join(f"<tag k={quoteattr(k)} v={quoteattr(str(v))}/>"
                       for k, v in props.items() if v is not None and k not in ("x_px", "y_px"))
        osm.append(f"<node id='{nid}' action='modify' visible='true' lat='{lat}' lon='{lon}'>{tags}</node>")
        nid -= 1

    for ar in areas:
        ring = [ll(x, y) for y, x in ar["points"]]  # taškai saugomi [y, x]
        if signed_area(ring) < 0:                   # GeoJSON: išorinis žiedas prieš laikrodį
            ring.reverse()
        closed = ring + [ring[0]]
        props = {"name": ar["name"], "fantasy:type": ar["type"]}
        feats.append({"type": "Feature", "properties": props,
                      "geometry": {"type": "Polygon", "coordinates": [[list(p) for p in closed]]}})
        refs = []
        for lon, lat in ring:
            osm.append(f"<node id='{nid}' action='modify' visible='true' lat='{lat}' lon='{lon}'/>")
            refs.append(nid)
            nid -= 1
        nds = "".join(f"<nd ref='{r}'/>" for r in refs + [refs[0]])
        tags = "<tag k='area' v='yes'/>" + "".join(
            f"<tag k={quoteattr(k)} v={quoteattr(str(v))}/>" for k, v in props.items())
        osm.append(f"<way id='{wid}' action='modify' visible='true'>{nds}{tags}</way>")
        wid -= 1

    with open(f"{a.out}.geojson", "w", encoding="utf-8") as f:
        json.dump({"type": "FeatureCollection", "features": feats}, f, ensure_ascii=False, indent=2)
    with open(f"{a.out}.osm", "w", encoding="utf-8") as f:
        f.write("<?xml version='1.0' encoding='UTF-8'?>\n<osm version='0.6' generator='engarde-px2osm'>\n")
        f.write("\n".join(osm))
        f.write("\n</osm>\n")

    print(f"Taškų: {len(locs)}, teritorijų: {len(areas)}, mastelis: {s:.9f} °/px")
    print(f"-> {a.out}.geojson, {a.out}.osm")


if __name__ == "__main__":
    main()
