#!/usr/bin/env python3
"""Sudeda vektorius (world_data.json) + užrašus + jūsų data.json į vieną index.html redaktorių.
Naudojimas: python build.py world_data.json [data.json]"""
import json, sys, os
import pathlib
wd = json.loads(pathlib.Path(sys.argv[1]).read_text())
W, H = wd["W"], wd["H"]; S = W / 2000
layers = [
 dict(id="land",  name="Sausuma",                 stroke="#5a4630", fill="#f0e3bf", fo=1,   w=1.2),
 dict(id="water", name="Ežerai ir vidaus jūros",  stroke="#5f7b76", fill="#b9cdbf", fo=1,   w=1),
 dict(id="lines", name="Sienos, upės, kalnai",    stroke="#8a5a3c", fill="#8a5a3c", fo=0,   w=1),
 dict(id="detail",name="Smulkios detalės",        stroke="#a9a08c", fill="#a9a08c", fo=0,   w=1, vis=False),
 dict(id="seas",  name="Vandenų pavadinimai",     stroke="#4a6d6a", fill="#4a6d6a", fo=0,   w=1, it=True),
 dict(id="labels",name="Kraštų pavadinimai",      stroke="#3a3327", fill="#3a3327", fo=0,   w=1),
 dict(id="physlabels", name="Gamtiniai pavadinimai (kalnai, miškai, dykumos)", stroke="#7a4a24", fill="#7a4a24", fo=0, w=1, it=True, add=7),
 dict(id="user",  name="Mano objektai",           stroke="#b02a55", fill="#d6336c", fo=0.2, w=2),
]
for l in layers: l.setdefault("vis", True); l["lock"] = False
feats = []; nid = 1
def add(l, t, p, n="", **x):
    global nid
    feats.append(dict(id=nid, l=l, t=t, p=p, n=n, **x)); nid += 1
for f in wd["features"]:
    add(f["layer"], "poly" if f["type"] == "polygon" else "line", f["pts"], f.get("name", ""))
# pavadinimai, perskaityti iš skenuoto lapo (vieta apytikslė, 2000 px rėmelyje)
BIG = {"OMOGAL", "ARADIJA", "BRUKANAR", "DAGLAGA", "RIGAN", "DAKENIJA"}
LAB = [("KANLARA",954,799),("KLAGAR",858,785),("BOUTA",1034,774),("MILTA",1086,786),("ŠENE",1134,792),("ALOGEJA",1182,753),
 ("EGNI",1235,753),("BLADAI",1232,794),("TADUR",1171,824),("EVLIN",1196,842),("RUNUSIJA",1210,885),("KALGUNDA",1253,876),
 ("LUKVIDIJA",1205,938),("WARUTA",977,895),("BRITALIJA",732,908),("DAGLAGA",917,995),("ADLIJA",995,1032),("ERUSKUL",1077,981),
 ("OMOGAL",1210,1011),("PINIGAR",1264,1074),("RIGAN",817,1109),("PUR",1000,1084),("AZADIKAN",1041,1107),("VEGENIJA",1041,1155),
 ("DILAN",1132,1146),("BRUKANAR",1251,1175),("LIKRA",917,1139),("DIMANGA",1041,1210),("AMANDA",899,1287),("ŽENE",947,1274),
 ("SUNDOSO",984,1261),("NIBULA",1027,1306),("DAKENIJA",1100,1338),("ARADIJA",1264,1338),("MIGLOS SALA",850,668)]
SEA = [("MILTOS JŪRA",1077,863),("NEPRASIOVICŲ JŪRA",845,925),("NAŠLAIČIŲ JŪRA",892,700),("ARYNO JŪRA",1343,1108),
 ("DIMANO ĮLANKA",825,1215),("DAKENIJOS ĮLANKA",963,1410)]
for n, x, y in LAB: add("labels", "text", [[round(x*S), round(y*S)]], n, s=170 if n in BIG else 95)
for n, x, y in SEA: add("seas", "text", [[round(x*S), round(y*S)]], n, s=105)
if len(sys.argv) > 2:      # Leaflet duomenys: y skaičiuojamas nuo apačios, teritorijų taškai [y, x]
    d = json.loads(pathlib.Path(sys.argv[2]).read_text())
    for l in d.get("base_locations") or d.get("locations") or []:
        add("user", "pt", [[l["x"], H - l["y"]]], l["name"], ic=l.get("icon") or "")
    for a in d.get("user_areas", []):
        add("user", "poly", [[round(x), round(H - y)] for y, x in a["points"]], a["name"])

# --- sugeneruotos žemės kitoje planetos pusėje (lapo centras = ilguma 0, platuma 0; lapo aukštis 150°)
import math, random
K = math.radians(150) / H
def to_px(lon, lat):
    a, b = math.radians(lon), math.radians(lat)
    vx, vy, vz = math.sin(a)*math.cos(b), math.sin(b), math.cos(a)*math.cos(b)
    rho, s = math.acos(max(-1, min(1, vz))), math.hypot(vx, vy)
    return [round(W/2 + vx/s*rho/K), round(H/2 - vy/s*rho/K)], math.degrees(rho)
def blob(lon, lat, R, seed, elong=0.0, n=170):
    rnd = random.Random(seed)
    har = [(0.34/k**1.15*rnd.uniform(0.5, 1), rnd.uniform(0, 6.283)) for k in range(1, 34)]
    th0 = rnd.uniform(0, 3.14)
    while True:
        pts, ok = [], True
        for i in range(n):
            t = 2*math.pi*i/n
            r = math.radians(R) * math.exp(sum(a*math.cos(k*t + ph) for k, (a, ph) in enumerate(har, 1))) * (1 + elong*math.cos(2*(t - th0)))
            la, lo = math.radians(lat), math.radians(lon)       # taškas atstumu r, azimutu t nuo centro
            la2 = math.asin(math.sin(la)*math.cos(r) + math.cos(la)*math.sin(r)*math.cos(t))
            lo2 = lo + math.atan2(math.sin(t)*math.sin(r)*math.cos(la), math.cos(r) - math.sin(la)*math.sin(la2))
            p, rho = to_px(math.degrees(lo2), math.degrees(la2))
            ok &= 96 < rho < 174          # nei ant esamo lapo, nei per priešingą planetos tašką
            pts.append(p)
        if ok: return pts
        R *= 0.9
GEN = [("Naujas žemynas 1", 150, 22, 21, 0.35), ("Naujas žemynas 2", -138, -18, 19, 0.30), ("Naujas žemynas 3", -128, 42, 12, 0.25),
       ("Naujas žemynas 4", 132, -42, 13, 0.30), ("Sala", 168, -14, 4.0, 0.2), ("Sala", -168, 12, 3.2, 0.2), 
       ("Sala", -158, -50, 5.0, 0.3), ("Sala", 165, 58, 5.5, 0.4), ("Sala", -172, -68, 7.0, 0.3), ("Sala", -160, 5, 1.8, 0.2),
       ("Sala", 172, -30, 2.2, 0.3), ("Sala", -150, 22, 2.4, 0.2), ("Sala", 158, -10, 1.6, 0.2), ("Sala", -112, 12, 3.0, 0.3)]
layers.insert(1, dict(id="gen", name="Naujos žemės (sugeneruotos)", stroke="#5a4630", fill="#eee0ba", fo=1, w=1.2, vis=True, lock=False, add=1))
# persidengiančias sugeneruotas žemes suliejame į vieną masyvą (sąsmauka suapvalinama)
from shapely.geometry import Polygon
blobs = [[n, blob(lo, la, R, 1000 + i, e)] for i, (n, lo, la, R, e) in enumerate(GEN)]
sig = lambda p: "%d:%s:%s" % (len(p), ",".join(map(str, p[0])), ",".join(map(str, p[len(p) >> 1])))
patches, i = [], 0
while i < len(blobs):
    A = Polygon(blobs[i][1]).buffer(0); j = i + 1; merged = False
    while j < len(blobs):
        B = Polygon(blobs[j][1]).buffer(0)
        if A.intersects(B):
            U = A.union(B).buffer(90).buffer(-180).buffer(90).simplify(6)
            U = max(U.geoms, key=lambda g: g.area) if U.geom_type == "MultiPolygon" else U
            pts = [[round(x), round(y)] for x, y in list(U.exterior.coords)[:-1]]
            patches.append(dict(old=[sig(blobs[i][1]), sig(blobs[j][1])], np=pts, n=blobs[i][0]))
            blobs[i][1] = pts; del blobs[j]; merged = True; break
        j += 1
    if not merged: i += 1
for n, pts in blobs: add("gen", "poly", pts, n)
print("sulieta masyvų:", len(patches))
i = [l["id"] for l in layers].index("lines") + 1     # tušti sluoksniai upėms ir keliams braižyti
layers.insert(i, dict(id="rivers", name="Upės", stroke="#3f7fa8", fill="#9cc7e0", fo=0, w=2, vis=True, lock=False, add=i))
layers.insert(i + 1, dict(id="roads", name="Keliai", stroke="#7a5230", fill="#7a5230", fo=0, w=1.8, vis=True, lock=False, add=i + 1))
layers.insert(i + 2, dict(id="trails", name="Takai", stroke="#7a5230", fill="#7a5230", fo=0, w=1.5, dash=[2, 4], vis=True, lock=False, add=i + 2))
layers.insert(i + 3, dict(id="searoutes", name="Jūrų maršrutai", stroke="#4a6d6a", fill="#4a6d6a", fo=0, w=1.3, dash=[8, 6], vis=True, lock=False, add=i + 3))
layers.insert(i + 4, dict(id="borders", name="Sienos ir ribos", stroke="#9a3b2e", fill="#9a3b2e", fo=0, w=1.7, dash=[10, 4, 2, 4], vis=True, lock=False, add=i + 4))
j = [l["id"] for l in layers].index("seas")
layers.insert(j, dict(id="terra", name="Terra incognita", stroke="#6b5a45", fill="#d8c9a3", fo=1, w=1.2, hatch=True, dash=[5, 4], vis=True, lock=False, add=j))
# --- ranka piešto skeno turinys (tools/scan_features.py): upės, ežerai, sienos, miestai, kalnų tankis
import os
SF = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "scan_features.json")
mtns, scanbox = [], None
if os.path.exists(SF):
    sf = json.loads(pathlib.Path(SF).read_text(encoding="utf-8"))
    for p in sf.get("rivers", []): add("rivers", "line", p, "", g="scan")
    for p in sf.get("lakes", []): add("water", "poly", p, "", g="scan")
    for p in sf.get("borders", []): add("borders", "line", p, "", g="scan")
    k = [l["id"] for l in layers].index("labels")
    layers.insert(k, dict(id="towns", name="Miestai (iš skeno)", stroke="#3a2a1c", fill="#3a2a1c", fo=0, w=1, vis=True, lock=False, add=k))
    for i, c in enumerate(sf.get("cities", [])): add("towns", "pt", [c["p"]], c["n"], ic="sym:" + c["k"], g="scan", sn=i)   # sn – skeno miesto numeris (vardų patikrai)
    mtns = sf.get("mountains", []); scanbox = sf.get("box")
    for l in layers:                       # seni sutrupėję vektoriai – paslėpti (lieka sluoksnių sąraše)
        if l["id"] in ("lines", "detail"): l["vis"] = False
    print("skenas:", len(sf.get("rivers", [])), "upės,", len(sf.get("cities", [])), "miestai,", len(mtns), "kalnų taškai")
state = dict(W=W, H=H, ext=150, nid=nid, layers=layers, feats=feats, patches=patches, mtns=mtns, scanbox=scanbox, fixScan=1)
def js(obj, **kw):
    """JSON saugiai įterpti į <script>: „</“, „<!--“ ir eilučių skirtukai U+2028/U+2029 pabėgami (duomenys negali užbaigti skripto)."""
    return (json.dumps(obj, ensure_ascii=False, **kw).replace("</", "<\\/").replace("<!--", "<\\u0021--")
            .replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


html = pathlib.Path("app_template.html").read_text(encoding="utf-8").replace("/*DATA*/", "/*INIT>*/" + js(state, separators=(",", ":")) + "/*<INIT*/")
# serverio paketo failai (redaktoriaus mygtukas „Serverio paketas (ZIP)“)
RT = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "..")
srv = {}
for f in ["tools/serve.py", "deploy/install.sh", "deploy/caldrith.service", "Dockerfile", "SERVER.md", "LICENSE", "WEB.md",
          "deploy/web/.htaccess", "deploy/web/_headers", "deploy/web/nginx-caldrith.conf", "deploy/web/embed-example.html"]:
    q = os.path.join(RT, f)
    if os.path.exists(q): srv[f] = pathlib.Path(q).read_text(encoding="utf-8")
html = html.replace("/*SRVFILES*/{}", js(srv))
# --- vertimai: i18n/<kalba>.json (raktas – lietuviškas tekstas)
I18 = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "..", "i18n")
tr = {}
if os.path.isdir(I18):
    for fn in sorted(os.listdir(I18)):
        if fn.endswith(".json") and fn not in ("keys.json", "names.json"): tr[fn[:-5]] = json.loads(pathlib.Path(os.path.join(I18, fn)).read_text(encoding="utf-8"))
html = html.replace("/*I18N*/{}", js(tr, separators=(",", ":")))
NM = os.path.join(I18, "names.json")
# skeno miestų iškarpos vardų patikrai (tools/name_crops.py)
SN, SNI = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "scan_names.json"), os.path.join("icons", "scan_names.webp")
if os.path.exists(SN) and os.path.exists(SNI) and os.path.exists(SF):
    import base64
    sn = json.loads(pathlib.Path(SN).read_text(encoding="utf-8")); sn["img"] = "data:image/webp;base64," + base64.b64encode(pathlib.Path(SNI).read_bytes()).decode()
    sn["p"] = [c["p"] for c in json.loads(pathlib.Path(SF).read_text(encoding="utf-8")).get("cities", [])]
    html = html.replace("/*SCANNAMES*/null", js(sn, separators=(",", ":")))
html = html.replace("/*NAMES*/{}", js(json.loads(pathlib.Path(NM).read_text(encoding="utf-8")) if os.path.exists(NM) else {}, separators=(",", ":")))
print("vertimai:", ", ".join("%s %d" % (k, len(v)) for k, v in tr.items()))
pathlib.Path("index.html").write_text(html, encoding="utf-8")
print("index.html", len(html)//1024, "KB,", len(feats), "objektai")
