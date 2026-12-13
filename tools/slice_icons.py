#!/usr/bin/env python3
"""EnGarde: ikonų rinkinių paruošimas žemėlapiui.

Paima aplankus ir paveikslus (png, jpg, webp, gif, bmp), rinkinių lapus (kelios ikonos viename paveiksle)
sukarpo į atskiras ikonas, nuima foną, apkarpo, sumažina ir išsaugo kaip webp.
Sukuria icons/manifest.json, kurį žemėlapio puslapis perskaito ir ikonas įdeda į paletę.

Naudojimas:
    python slice_icons.py ŠALTINIS [ŠALTINIS ...] --out icons
    pvz.: python slice_icons.py Documents/icons --out icons

Kategorija imama iš poaplankio pavadinimo (aplinka, miestu, pozemiai ...), lapas su „medieval“
pavadinime – „Viduramžių rinkinys“, kiti – „Kitos ikonos“.
"""
import argparse
import json
import os
import re
import sys
import unicodedata

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff"}
CAT_NAMES = {"aplinka": "Aplinka", "miestu": "Miestai", "miestai": "Miestai", "pozemiai": "Požemiai", "požemiai": "Požemiai"}
MAX = 160          # didžiausia ikonos kraštinė px
GAP = 0.004        # kiek arti esančios dalys laikomos viena ikona (lapo dydžio dalis)


def category(path, root):
    rel = os.path.relpath(path, root)
    parts = rel.replace("\\", "/").split("/")
    if "medieval" in os.path.basename(path).lower():
        return "Viduramžių rinkinys"
    if len(parts) > 1:
        k = parts[0].lower()
        return CAT_NAMES.get(k, parts[0].capitalize())
    return "Kitos ikonos"


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^0-9A-Za-z]+", "_", s).strip("_").lower()
    return s or "ikona"


def mask_of(img):
    """Grąžina (RGBA masyvą, priekinio plano kaukę 0..1)."""
    a = np.asarray(img.convert("RGBA")).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3]
    if (al < 250).mean() > 0.05:               # yra permatomas fonas
        return a, np.clip(al / 255.0, 0, 1)
    h, w = al.shape                            # fonas – vyraujanti kraštų spalva
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    q = (border // 16).astype(int)
    keys, cnt = np.unique(q[:, 0] * 256 + q[:, 1] * 16 + q[:, 2], return_counts=True)
    k = keys[cnt.argmax()]
    sel = (q[:, 0] * 256 + q[:, 1] * 16 + q[:, 2]) == k
    bg = border[sel].mean(0)
    d = np.sqrt(((rgb - bg) ** 2).sum(-1))
    m = np.clip((d - 18) / 40.0, 0, 1)        # švelnus perėjimas kraštuose
    return a, m


def pieces(a, m):
    """Suskaido lapą į atskiras ikonas pagal susijungusias sritis."""
    h, w = m.shape
    solid = m > 0.45
    r = max(2, int(round(min(h, w) * GAP)))
    grown = ndi.binary_dilation(solid, iterations=r)          # suklijuoja vienos ikonos dalis
    lab, n = ndi.label(grown)
    if n == 0:
        return []
    boxes = []
    min_area = max(30, h * w * 0.0004)
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        if ((lab[sl] == i) & solid[sl]).sum() >= min_area:
            boxes.append([sl[0].start, sl[0].stop, sl[1].start, sl[1].stop])
    # dalys, kurių rėmai persidengia (pvz. piešinys rėmelio viduje), sujungiamos į vieną ikoną
    mg = r
    merged = True
    while merged:
        merged = False
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a_, b_ = boxes[i], boxes[j]
                if a_[0] - mg < b_[1] and b_[0] - mg < a_[1] and a_[2] - mg < b_[3] and b_[2] - mg < a_[3]:
                    boxes[i] = [min(a_[0], b_[0]), max(a_[1], b_[1]), min(a_[2], b_[2]), max(a_[3], b_[3])]
                    del boxes[j]
                    merged = True
                    break
            if merged:
                break
    return [(slice(b[0], b[1]), slice(b[2], b[3])) for b in boxes]


def runs(prof, thr, gap):
    """Nenutrūkstamos atkarpos, kur profilis > thr; tarpai, trumpesni nei gap, sujungiami."""
    on = prof > thr
    out, i, n = [], 0, len(on)
    while i < n:
        if on[i]:
            j = i
            while j < n and on[j]:
                j += 1
            if out and i - out[-1][1] < gap:
                out[-1][1] = j
            else:
                out.append([i, j])
            i = j
        else:
            i += 1
    return out


def xy_cut(solid, depth=0):
    """Tinklelio lapai: karpo pagal tuščias eilutes, tada stulpelius, tada vėl eilutes kiekviename langelyje."""
    h, w = solid.shape
    gap = max(3, int(min(h, w) * 0.006)) if depth == 0 else 3
    rows = runs(solid.sum(1), max(1, w * 0.0015), gap)
    cells = []
    for r0, r1 in rows:
        band = solid[r0:r1]
        for c0, c1 in runs(band.sum(0), 0.5, gap):
            sub = band[:, c0:c1]
            rr = runs(sub.sum(1), 0.5, gap)
            if depth < 2 and len(rr) > 1:
                for s0, s1 in rr:
                    for sl in xy_cut(sub[s0:s1], depth + 1):
                        cells.append((slice(r0 + s0 + sl[0].start, r0 + s0 + sl[0].stop), slice(c0 + sl[1].start, c0 + sl[1].stop)))
            elif rr:
                cells.append((slice(r0 + rr[0][0], r0 + rr[-1][1]), slice(c0, c1)))
    return cells


def save_icon(a, m, sl, path):
    y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
    pad = 2
    y0, x0 = max(0, y0 - pad), max(0, x0 - pad)
    y1, x1 = min(a.shape[0], y1 + pad), min(a.shape[1], x1 + pad)
    rgba = a[y0:y1, x0:x1].copy()
    rgba[..., 3] = np.minimum(rgba[..., 3], m[y0:y1, x0:x1] * 255)
    im = Image.fromarray(rgba.astype(np.uint8), "RGBA")
    s = MAX / max(im.size)
    if s < 1:
        im = im.resize((max(1, round(im.size[0] * s)), max(1, round(im.size[1] * s))), Image.LANCZOS)
    im.save(path, "WEBP", quality=90, method=6)
    return im.size


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", nargs="+")
    ap.add_argument("--out", default="icons")
    ap.add_argument("--gap", type=float, default=0.004, help="jungimo atstumas, lapo dydžio dalimis")
    a = ap.parse_args()
    global GAP
    GAP = a.gap
    os.makedirs(a.out, exist_ok=True)
    files = []
    for s in a.src:
        if os.path.isdir(s):
            for d, _, fs in os.walk(s):
                for f in sorted(fs):
                    if os.path.splitext(f)[1].lower() in EXT:
                        files.append((os.path.join(d, f), s))
        elif os.path.splitext(s)[1].lower() in EXT:
            files.append((s, os.path.dirname(s) or "."))
    man, used = [], set()
    for path, root in files:
        try:
            img = Image.open(path)
            img.seek(0)
        except Exception as e:
            print("praleista:", path, e, file=sys.stderr)
            continue
        cat = category(path, root)
        arr, m = mask_of(img)
        ps = pieces(arr, m)
        if len(ps) > 1:                        # lapas – tikslesnis karpymas pagal tuščius tarpus
            solid = m > 0.45
            cut = [sl for sl in xy_cut(solid) if (sl[0].stop - sl[0].start) * (sl[1].stop - sl[1].start) > max(400, m.size * 0.0006) and solid[sl].sum() > 150]
            if len(cut) > len(ps):
                ps = cut
        h, w = m.shape
        if len(ps) <= 1:            # pavienė ikona – visas paveikslas be fono
            ys, xs = np.nonzero(m > 0.25)
            if not len(ys):
                continue
            ps = [(slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))]
        ps.sort(key=lambda sl: (round(sl[0].start / max(1, h * 0.08)), sl[1].start))   # eilėmis
        base = slug(os.path.splitext(os.path.basename(path))[0])
        cdir = os.path.join(a.out, slug(cat))
        os.makedirs(cdir, exist_ok=True)
        for i, sl in enumerate(ps, 1):
            name = base if len(ps) == 1 else f"{base}_{i}"
            iid = slug(cat) + "_" + name
            while iid in used:
                iid += "x"
            used.add(iid)
            fn = os.path.join(cdir, name + ".webp")
            size = save_icon(arr, m, sl, fn)
            nice = os.path.splitext(os.path.basename(path))[0].replace("_", " ").replace("-", " ").strip()
            man.append(dict(id=iid, cat=cat, name=(nice if len(ps) == 1 else f"{nice} {i}")[:40],
                            file=os.path.relpath(fn, a.out).replace("\\", "/"), w=size[0], h=size[1]))
        print(f"{path}: {len(ps)} ikon.")
    with open(os.path.join(a.out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
    cats = {}
    for e in man:
        cats[e["cat"]] = cats.get(e["cat"], 0) + 1
    print("Iš viso:", len(man), "ikonų;", ", ".join(f"{k}: {v}" for k, v in cats.items()))


if __name__ == "__main__":
    main()
