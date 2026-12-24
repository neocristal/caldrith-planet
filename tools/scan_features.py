#!/usr/bin/env python3
"""Ranka piešto Caldrith skeno turinys -> upės, ežerai, kalnai, sienos, miestai (lapo koordinatėmis).

    python3 tools/scan_features.py source/caldrith_scan_center_hi.webp data/scan_features.json [peržiūra.png]

Skene pilku pieštuku nubrėžtos upės ir užtušuoti ežerai, juodu rašalu – kalnų viršūnės, sienos,
raidės, miestų apskritimai (◎ – miestas, ○ – miestelis) ir tinklelis. Brūkšnys priskiriamas pagal
tamsiausią jo vidurį: rašalas < 92, pieštukas ≥ 100. Kalnai – ten, kur tankiai trumpų rašalo brūkšnių.
Didelės raiškos centro skenas sutapdinamas su source/caldrith_scan_2000px.jpg (SIFT + RANSAC);
lapo taškas = 2000 px skeno taškas × W/2000.
"""
import json, sys, math
import pathlib
import cv2, numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
from skimage.morphology import skeletonize

HI, OUT = sys.argv[1], sys.argv[2]
PREV = sys.argv[3] if len(sys.argv) > 3 else None
ROOT = __file__.rsplit('/tools/', 1)[0] if '/tools/' in __file__ else '.'
wd = json.loads(pathlib.Path(ROOT + '/data/world_data.json').read_text()); W = wd['W']; S = W / 2000

# Miestai, perskaityti iš skeno (vieta – didelės raiškos skeno taškais, patikslinama pagal apskritimą)
CITIES = [  # vardas, x, y, ◎ (True) ar ○
 ('Suplan', 347, 591, 1), ('Sanamin', 1019, 590, 1), ('Anadga', 1062, 639, 0), ('Nakoli', 792, 669, 0), ('Norneling', 540, 706, 1),
 ('Vuetrauks', 967, 710, 0), ('Tunuja', 975, 761, 0), ('Tanu', 394, 778, 1), ('Meneburg', 566, 792, 0), ('Navgad', 1206, 838, 0),
 ('Alkorf', 623, 876, 0), ('Henri', 74, 904, 0), ('Masar', 1193, 928, 0), ('Bodesberg', 501, 929, 0), ('Gabenhafen', 685, 958, 0),
 ('Paf', 625, 986, 0), ('Danei', 936, 994, 0), ('Šanava', 847, 1015, 1), ('Kapernik', 184, 1025, 1), ('Zukov', 749, 1027, 1),
 ('Varen', 836, 1030, 0), ('Avinal', 505, 1065, 0), ('Engora', 705, 1067, 1), ('Vitogol', 1195, 1068, 0), ('Stašuv', 1000, 1085, 0),
 ('Surensk', 1302, 1112, 0), ('Avorov', 915, 1112, 0), ('Dumule', 725, 1134, 0), ('Raveno', 226, 1136, 0), ('Lemje', 438, 1149, 0),
 ('Iloar', 1062, 1158, 0), ('Astorga', 158, 1196, 1), ('Geror', 318, 1202, 0), ('Novobarsk', 1007, 1214, 0), ('Chaleg', 658, 1216, 0),
 ('Berubal', 86, 1259, 0), ('Degele', 1303, 1263, 0), ('Balesko', 389, 1264, 0), ('Valokos', 201, 1268, 1), ('Kalidar', 1211, 1278, 0),
 ('Avlad', 1312, 1280, 1), ('Vaskeu', 677, 1304, 1), ('Vaziru', 573, 1308, 0), ('Bušir', 1162, 1316, 0), ('Skurela', 368, 1356, 1),
 ('Kalesija', 265, 1362, 0), ('Curecija', 490, 1384, 0), ('Sapa', 753, 1388, 1), ('Teres', 474, 1421, 0), ('Jundala', 549, 1434, 0),
 ('Kedesa', 1216, 1442, 1), ('Vegeacija', 704, 1452, 1), ('Delf', 600, 1464, 0), ('Karsal', 526, 1496, 0), ('Luva', 622, 1525, 0),
 ('Ketuan', 443, 1538, 1), ('Felido', 715, 1555, 1), ('Kesana', 509, 1569, 0), ('Pestina', 647, 1584, 0), ('Gadames', 420, 1651, 0),
 ('El-Chaif', 1204, 1652, 1), ('Mekns', 596, 1695, 0), ('Tamis', 516, 1760, 0), ('Debdu', 766, 1775, 0), ('Kalsat-Biša', 922, 1831, 1),
 ('Abcha', 752, 1840, 0), ('Es-Nasr', 1091, 1869, 0), ('Halidan', 1331, 1896, 0), ('Brezina', 871, 1922, 0), ('Asgazi', 475, 1955, 1),
]

hi_c = cv2.imread(HI); g8 = cv2.cvtColor(hi_c, cv2.COLOR_BGR2GRAY); g = g8.astype(np.int16)
lo = cv2.imread(ROOT + '/source/caldrith_scan_2000px.jpg', cv2.IMREAD_GRAYSCALE)
h, w = g.shape

# --- 1. sutapdinimas
sift = cv2.SIFT_create(8000)
k1, d1 = sift.detectAndCompute(g8, None); k2, d2 = sift.detectAndCompute(lo, None)
good = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < 0.75 * b.distance]
src = np.float32([k1[m.queryIdx].pt for m in good]); dst = np.float32([k2[m.trainIdx].pt for m in good])
A, inl = cv2.estimateAffine2D(src, dst, ransacReprojThreshold=3, maxIters=20000)
assert A is not None and inl.sum() >= 12, 'nepavyko sutapdinti skeno'
Ai = cv2.invertAffineTransform(A)
def to_sheet(P): return [[round(float((A[0, 0] * x + A[0, 1] * y + A[0, 2]) * S)), round(float((A[1, 0] * x + A[1, 1] * y + A[1, 2]) * S))] for x, y in P]
px_km = abs(A[0, 0]) * S * (math.radians(150) / wd['H']) * 6371 * 1.3
print(f'sutapdinta: {int(inl.sum())} taškų, 1 px ≈ {px_km:.1f} km', file=sys.stderr)

# --- 2. kaukės: tinklelis, krantai, sausuma
def longlines(m, L=81):
    m = m.astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (L, 1))) | cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, L)))
grid = cv2.dilate(longlines(g < 200), np.ones((5, 5), np.uint8)).astype(bool)
coast = np.zeros((h, w), np.uint8); land = np.zeros((h, w), np.uint8); water = np.zeros((h, w), np.uint8)
for f in wd['features']:
    if f['layer'] not in ('land', 'water'): continue
    P = np.array(f['pts'], float) / S; q = (P @ Ai[:, :2].T + Ai[:, 2]).round().astype(np.int32).reshape(-1, 1, 2)
    cv2.polylines(coast, [q], True, 1, 9)
    cv2.fillPoly(land if f['layer'] == 'land' else water, [q], 1)
coast = coast.astype(bool); land = land.astype(bool) & ~water.astype(bool)

ink = (g < 200) & ~grid
sk = skeletonize(ink) & ~coast
core = ndi.minimum_filter(g, size=3)
# --- 3. pilkas pieštukas: ežerai (užtušuoti plotai) ir upės
shade = ((g < 205) & (core >= 100) & ~grid & land)
shade = cv2.morphologyEx(shade.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
dens_p = cv2.blur(shade.astype(np.float32), (9, 9))
lake_m = cv2.morphologyEx((dens_p > 0.55).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
lakes, lake_px = [], []
for c in cv2.findContours(lake_m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
    if cv2.contourArea(c) < 200: continue
    (_, _), (rw, rh), _ = cv2.minAreaRect(c)
    if max(rw, rh) / max(1, min(rw, rh)) > 3.2: continue          # pailgos dėmės – užrašai
    c = cv2.approxPolyDP(c, 1.5, True).reshape(-1, 2)
    if len(c) >= 4: lakes.append(to_sheet(c.tolist())); lake_px.append(c)
lake_d = cv2.dilate(lake_m, np.ones((7, 7), np.uint8)).astype(bool)

def paths_of(skel):
    """Skeletas -> šakos (pikselių grandinės) tarp galų ir sankryžų."""
    ys, xs = np.nonzero(skel); P = set(zip(ys.tolist(), xs.tolist()))
    nb = lambda p: [(p[0] + a, p[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a or b) and (p[0] + a, p[1] + b) in P]
    deg = {p: len(nb(p)) for p in P}; seen, out = set(), []
    for s0 in [p for p in P if deg[p] != 2] + [p for p in P if deg[p] == 2]:
        for n0 in nb(s0):
            if (s0, n0) in seen: continue
            path = [s0, n0]; seen.update({(s0, n0), (n0, s0)}); prev, cur = s0, n0
            while deg[cur] == 2:
                nx = [q for q in nb(cur) if q != prev]
                if not nx or (cur, nx[0]) in seen: break
                q = nx[0]; seen.update({(cur, q), (q, cur)}); path.append(q); prev, cur = cur, q
            out.append(np.array([(x, y) for y, x in path], float))
    return out
def join(P2, gap):
    """Sujungia galus iki `gap` taškų, kai kryptys tinka (tarpai per raides, apskritimus)."""
    def dirv(p, end):
        a, b = (p[-1], p[max(0, len(p) - 8)]) if end else (p[0], p[min(len(p) - 1, 7)])
        v = a - b; n = np.hypot(*v); return v / n if n else v
    ends = [(i, e) for i in range(len(P2)) for e in (0, 1)]
    if not ends: return P2
    pts = np.array([P2[i][-1] if e else P2[i][0] for i, e in ends]); pairs = []
    for u, v in cKDTree(pts).query_pairs(gap):
        (i, ea), (j, eb) = ends[u], ends[v]
        if i == j: continue
        d = np.hypot(*(pts[v] - pts[u]))
        if d < 1.5 or (dirv(P2[i], ea) @ ((pts[v] - pts[u]) / d) > 0.3 and -(dirv(P2[j], eb) @ ((pts[v] - pts[u]) / d)) > 0.3): pairs.append((d, u, v))
    pairs.sort(); used, parent, link = set(), list(range(len(P2))), {}
    def root(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for d, u, v in pairs:
        i, j = ends[u][0], ends[v][0]
        if u in used or v in used or root(i) == root(j): continue
        used |= {u, v}; parent[root(i)] = root(j); link[u] = v; link[v] = u
    out, done = [], set()
    for start in range(len(ends)):
        i, e = ends[start]
        if i in done or start in link: continue
        chain, cur = [], start
        while True:
            i, e = ends[cur]; done.add(i); chain.append(P2[i] if e == 0 else P2[i][::-1]); other = cur ^ 1
            if other not in link: break
            cur = link[other]
        out.append(np.vstack(chain))
    return out + [P2[i] for i in range(len(P2)) if i not in done]
def finish(P2, min_len, eps=1.3):
    out = []
    for p in P2:
        if np.hypot(*np.diff(p, axis=0).T).sum() >= min_len: out.append(cv2.approxPolyDP(p.astype(np.float32).reshape(-1, 1, 2), eps, False).reshape(-1, 2))
    return out

# brūkšnio šakos priskiriamos pagal tamsumo medianą: pieštukas (upės, šviesūs užrašai) ar rašalas
BR = [p for p in paths_of(sk) if len(p) >= 3]
def med(p): q = p.astype(int); return float(np.median(core[q[:, 1], q[:, 0]]))
def inland(p): q = p.astype(int); return land[q[:, 1], q[:, 0]].mean() > 0.6
def turn(p):                                              # staigių posūkių skaičius 100 taškų
    q = p[::4] if len(p) > 12 else p
    if len(q) < 3: return 0.0
    v = np.diff(q, axis=0); a = np.arctan2(v[:, 1], v[:, 0]); d = np.abs((np.diff(a) + np.pi) % (2 * np.pi) - np.pi)
    return (d > 1.0).sum() / max(1, len(p)) * 100
pen_br = [p for p in BR if med(p) >= 96 and inland(p)]
blk_br = [p for p in BR if med(p) < 96 and inland(p)]
lake_px_set = lake_d
pen_br = [p for p in pen_br if lake_d[p[:, 1].astype(int), p[:, 0].astype(int)].mean() < 0.5]
cand = join(pen_br, 14)
rivers_px = []
for p in cand:
    L = np.hypot(*np.diff(p, axis=0).T).sum(); e = np.hypot(*(p[-1] - p[0])); bb = np.ptp(p, axis=0).max()
    if L < 45 or bb < 30: continue                          # trumpi – užrašai
    if e < 0.25 * L and L < 260: continue                    # uždaros kilpos – raidės (O, D, G)
    rivers_px.append(cv2.approxPolyDP(p.astype(np.float32).reshape(-1, 1, 2), 1.3, False).reshape(-1, 2))

# --- 4. kalnai: trumpų rašalo brūkšnių tankis (ir ilgi zigzagai – sujungtos viršūnės)
short = np.zeros((h, w), np.uint8); longm = []
for p in join(blk_br, 3):
    L = np.hypot(*np.diff(p, axis=0).T).sum(); bb = np.ptp(p, axis=0).max(); q = p.astype(int)
    if L < 12: continue
    if (L <= 320 and bb <= 110) or turn(p) > 2.2: short[q[:, 1], q[:, 0]] = 1
    else: longm.append(p)
den = cv2.GaussianBlur(short.astype(np.float32), (0, 0), 18) * 1000
MT = 22
mts = []
for y in range(0, h, 10):
    for x in range(0, w, 10):
        v = den[y, x]
        if v > MT and land[y, x]: mts.append((x, y, float(v)))
# --- 5. sienos: ilgos tolygios rašalo linijos ne kalnų vietose
borders_px = []
for p in join(longm, 12):
    q = p.astype(int); inm = (den[q[:, 1], q[:, 0]] > MT * 0.9).mean()
    if inm > 0.5: continue
    if np.hypot(*np.diff(p, axis=0).T).sum() >= 70: borders_px.append(cv2.approxPolyDP(p.astype(np.float32).reshape(-1, 1, 2), 1.6, False).reshape(-1, 2))
# --- 6. miestai: vieta patikslinama pagal artimiausią žiedą (iki 12 taškų)
inv = (255 - g8.astype(np.float32)) / 255; Rm = np.full((h, w), -1, np.float32)
for r in (3.5, 4.5, 5.5):
    s = int(2 * r + 7); t = np.zeros((s, s), np.float32); cv2.circle(t, (s // 2, s // 2), int(round(r)), 1, 2, lineType=cv2.LINE_AA)
    res = cv2.matchTemplate(inv, t, cv2.TM_CCOEFF_NORMED); o = s // 2; sub = Rm[o:o + res.shape[0], o:o + res.shape[1]]; np.maximum(sub, res, out=sub)
cities = []
for nm, x, y, big in CITIES:
    win = Rm[y - 12:y + 13, x - 12:x + 13]; yy, xx = np.unravel_index(np.argmax(win), win.shape)
    if win.max() > 0.4: x, y = x - 12 + xx, y - 12 + yy
    q = to_sheet([[x, y]])[0]; cities.append(dict(n=nm, p=q, k='city' if big else 'town', hx=int(x), hy=int(y)))

box = to_sheet([[0, 0], [w, 0], [w, h], [0, h]]); box = [min(q[0] for q in box), min(q[1] for q in box), max(q[0] for q in box), max(q[1] for q in box)]
res = dict(source='caldrith_scan_center_hi.webp', box=box, affine_hi_to_2000=A.round(6).tolist(), km_per_px=round(px_km, 3),
           rivers=[to_sheet(p.tolist()) for p in rivers_px], lakes=lakes,
           mountains=[to_sheet([[x, y]])[0] + [round(v)] for x, y, v in mts],
           borders=[to_sheet(p.tolist()) for p in borders_px],
           cities=[dict(n=c['n'], p=c['p'], k=c['k']) for c in cities])
with open(OUT, 'w') as fh:
    json.dump(res, fh, ensure_ascii=False, separators=(',', ':'))
print(f"upių {len(res['rivers'])}, ežerų {len(lakes)}, kalnų taškų {len(mts)}, sienų {len(res['borders'])}, miestų {len(cities)}", file=sys.stderr)

if PREV:
    ov = cv2.addWeighted(hi_c, 0.45, np.full_like(hi_c, 255), 0.55, 0)
    m = np.clip((den - MT) / 30, 0, 1)[..., None]
    ov = (ov * (1 - 0.45 * m) + np.array([60, 110, 170]) * 0.45 * m).astype(np.uint8)
    for c in lake_px: cv2.fillPoly(ov, [c.astype(np.int32)], (230, 180, 80))
    for p in rivers_px: cv2.polylines(ov, [p.round().astype(np.int32).reshape(-1, 1, 2)], False, (210, 90, 20), 3)
    for p in borders_px: cv2.polylines(ov, [p.round().astype(np.int32).reshape(-1, 1, 2)], False, (40, 40, 200), 2)
    for c in cities:
        cv2.circle(ov, (c['hx'], c['hy']), 7 if c['k'] == 'city' else 5, (0, 140, 0), 2)
        cv2.putText(ov, c['n'], (c['hx'] + 8, c['hy'] - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 110, 0), 1)
    cv2.imwrite(PREV, ov)
