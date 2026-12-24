#!/usr/bin/env python3
"""EnGarde: rastrinis kontūrinis žemėlapis -> vektoriai (krantai, ežerai, vidinės linijos).
Naudojimas: python vectorize.py paveikslas.jpg world_data.json
Koordinatės išvedamos pilno žemėlapio pikseliais (14736 px pločio, y žemyn)."""
import sys, json, cv2, numpy as np
from scipy import ndimage as ndi
from skimage.morphology import skeletonize

src, out = sys.argv[1], sys.argv[2]
FULL_W = 14736
im = cv2.imread(src, 0)
H, W = im.shape
S = FULL_W / W
ell = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))

# --- 1. sausuma: užpilame vandenyną nuo kampo, tarpus krantuose uždaro išplėtimas
K = 2
wall = cv2.dilate((im < 200).astype(np.uint8), ell(K))
lab, _ = ndi.label(wall == 0)
ocean = (lab == lab[5, 5]).astype(np.uint8)
land = 1 - cv2.dilate(ocean, ell(K))
land = cv2.morphologyEx(land, cv2.MORPH_OPEN, ell(2))
# skenuotoje dalyje jūrose lieka užrašų raidės -> paliekame tik tikras salas
SCAN = (690, 470, 1355, 1440)
KEEP = [(832,745),(879,885),(1137,929),(790,963),(904,1206),(922,1375),(1083,1377),(964,1379),(1082,1401)]
ll, n = ndi.label(land)
for i, s in enumerate(ndi.find_objects(ll), 1):
    cy, cx = (s[0].start+s[0].stop)/2, (s[1].start+s[1].stop)/2
    a = (ll[s] == i).sum()
    if a < 15 or (SCAN[0] < cx < SCAN[2] and SCAN[1] < cy < SCAN[3] and a < 3000
                  and not any(abs(cx-kx) < 6 and abs(cy-ky) < 6 for kx, ky in KEEP)):
        land[ll == i] = 0

# --- 2. ežerai / vidaus jūros (sėklos taškai parinkti ranka)
LAKES = {"Aryno jūra": (1343, 1111), "Ežeras 1": (1455, 736), "Ežeras 2": (1400, 798), "Ežeras 3": (1354, 1445)}
lakes = {}
for name, (x, y) in LAKES.items():
    cand = [v for v in np.unique(lab[y-8:y+9, x-8:x+9]) if v and v != lab[5, 5]]
    v = min(cand, key=lambda v: (lab == v).sum())
    m = cv2.dilate((lab == v).astype(np.uint8), ell(K))
    print(name, int(m.sum()))
    lakes[name] = m
lakemask = np.clip(sum(lakes.values()), 0, 1).astype(np.uint8)

def contours(mask, eps=1.0, minarea=12):
    big = cv2.resize(mask.astype(np.float32), None, fx=4, fy=4, interpolation=cv2.INTER_LINEAR)
    big = (cv2.GaussianBlur(big, (0, 0), 2.5) > 0.5).astype(np.uint8)
    cs, _ = cv2.findContours(big, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    res = []
    for c in cs:
        if cv2.contourArea(c) < minarea*16: continue
        c = cv2.approxPolyDP(c, eps, True)[:, 0, :]
        if len(c) >= 3: res.append(np.round(c/4*S).astype(int).tolist())
    return res

feats = []
for ring in sorted(contours(land), key=lambda r: -cv2.contourArea(np.array(r, np.float32))):
    feats.append({"layer": "land", "type": "polygon", "pts": ring})
for name, m in lakes.items():
    for ring in contours(m):
        feats.append({"layer": "water", "type": "polygon", "pts": ring, "name": name})

# --- 3. vidinės linijos (sienos, upės, kalnų ženklai): rašalo ašinės linijos
ink = cv2.morphologyEx((im < 195).astype(np.uint8), cv2.MORPH_CLOSE, ell(1))
x0, y0, x1, y1 = SCAN
sub = ink[y0:y1, x0:x1]
cols = [797, 1012, 1226]          # skenuoto lapo tinklelio linijos (šiek tiek pasvirusios)
rows = [619, 764, 911, 1056, 1204, 1350]
vrun = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((9, 1), np.uint8))
hrun = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((1, 9), np.uint8))
for c in cols: ink[y0-10:y1+10, c-4:c+5] &= 1 - vrun[y0-10:y1+10, c-4:c+5]
for r in rows: ink[r-4:r+5, x0-10:x1+10] &= 1 - hrun[r-4:r+5, x0-10:x1+10]
inner = cv2.erode(land, ell(4)) & (1 - cv2.dilate(lakemask, ell(3)))
sk = skeletonize((ink & inner).astype(bool))

def trace(sk):
    """Skeleto pikseliai -> laužtės (grafas: mazgai = pikseliai, kurių laipsnis != 2)."""
    P = set(zip(*np.nonzero(sk)))
    nb = lambda p: [(p[0]+dy, p[1]+dx) for dy in (-1,0,1) for dx in (-1,0,1) if (dy or dx) and (p[0]+dy, p[1]+dx) in P]
    deg = {p: len(nb(p)) for p in P}
    used, lines = set(), []
    def walk(a, b):
        path = [a, b]; used.add((a, b)); used.add((b, a))
        while deg[path[-1]] == 2:
            nx = [q for q in nb(path[-1]) if q != path[-2]]
            if not nx or (path[-1], nx[0]) in used: break
            used.add((path[-1], nx[0])); used.add((nx[0], path[-1])); path.append(nx[0])
        return path
    for p in P:
        if deg[p] != 2:
            for q in nb(p):
                if (p, q) not in used: lines.append(walk(p, q))
    seen = set(q for l in lines for q in l)
    for p in P:                       # uždari žiedai be mazgų
        if p not in seen and deg[p] == 2:
            l = walk(p, nb(p)[0]); seen.update(l); lines.append(l)
    return lines

cl, _ = ndi.label(sk, structure=np.ones((3, 3)))
csize = np.bincount(cl.ravel())
nl = [0, 0]
for l in trace(sk):
    if len(l) < 4: continue
    comp = csize[cl[l[0]]]
    a = np.array([(x, y) for y, x in l], np.float32).reshape(-1, 1, 2)
    a = cv2.approxPolyDP(a, 0.7, False)[:, 0, :]
    big = int(comp >= 45)
    nl[big] += 1
    feats.append({"layer": "lines" if big else "detail", "type": "line", "pts": np.round(a*S).astype(int).tolist()})
print("linijos", nl, "taškų", sum(len(f["pts"]) for f in feats))
with open(out, "w") as fh:
    json.dump({"W": FULL_W, "H": round(H*S), "features": feats}, fh, separators=(",", ":"))

# peržiūros paveikslas
vis = np.full((H, W, 3), 255, np.uint8)
col = {"land": (200, 230, 200), "water": (255, 220, 170)}
for f in feats:
    p = (np.array(f["pts"])/S).astype(np.int32)
    if f["type"] == "polygon":
        cv2.fillPoly(vis, [p], col[f["layer"]]); cv2.polylines(vis, [p], True, (60, 90, 60), 1, cv2.LINE_AA)
    else:
        cv2.polylines(vis, [p], False, (40, 40, 200) if f["layer"] == "lines" else (170, 170, 170), 1, cv2.LINE_AA)
cv2.imwrite(out.replace(".json", "_preview.png"), vis)
cv2.imwrite(out.replace(".json", "_crop.png"), cv2.resize(vis[540:1440,690:1420],None,fx=2.3,fy=2.3,interpolation=cv2.INTER_NEAREST))
