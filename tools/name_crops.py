#!/usr/bin/env python3
"""Miestų vardų patikrai: kiekvieno skeno miesto iškarpa (apskritimas ir užrašas šalia).

    python3 tools/name_crops.py      # -> app/icons/scan_names.webp (iškarpų lapas), data/scan_names.json

Iškarpos tvarka – tokia pati kaip tools/scan_features.py sąraše CITIES (ir data/scan_features.json „cities“).
build.py jas įdeda į app/index.html (redaktoriuje: „Miestai ir geografija“ → „Tikrinti vardus pagal skeną“).
"""
import json, os
import pathlib
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "source", "caldrith_scan_center_hi.webp")
TW, TH, CW, CH, COLS = 240, 120, 180, 90, 10         # iškarpa: 180×90 skeno taškų aplink miestą -> 240×120

def cities():
    src = pathlib.Path(os.path.join(ROOT, "tools", "scan_features.py")).read_text(encoding="utf-8")
    i = src.index("CITIES = ["); j = src.index("]\n", i)
    return eval(src[i + 9:j + 1])                  # vardas, x, y, ◎

def main():
    im = ImageOps.grayscale(Image.open(SRC)); C = cities(); rows = (len(C) + COLS - 1) // COLS
    sheet = Image.new("L", (COLS * TW, rows * TH), 255)
    for k, (nm, x, y, big) in enumerate(C):
        t = im.crop((x - CW // 2, y - CH // 2, x + CW // 2, y + CH // 2)).resize((TW, TH), Image.LANCZOS)
        t = ImageOps.autocontrast(t, cutoff=1)
        sheet.paste(t, ((k % COLS) * TW, (k // COLS) * TH))
    out = os.path.join(ROOT, "app", "icons", "scan_names.webp")
    sheet.save(out, quality=55, method=6)
    meta = dict(tile=[TW, TH], cols=COLS, src_px=[CW, CH], names=[c[0] for c in C])
    with open(os.path.join(ROOT, "data", "scan_names.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=1)
    print(out, os.path.getsize(out) // 1024, "KB,", len(C), "iškarpos")

if __name__ == "__main__":
    main()
