"""Įrankių testai:  python -m pytest tests"""
import json, math, os, sqlite3, subprocess, sys
import pathlib
import numpy as np
import pytest
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cities_to_sqlite as C  # noqa: E402
import slice_icons as SI  # noqa: E402

W, H, EXT = 14736, 13976, 150


def test_lonlat_center_is_zero():
    assert C.lonlat(W / 2, H / 2, W, H, EXT) == (0.0, 0.0)


def test_lonlat_top_edge_is_half_sheet_height():
    lon, lat = C.lonlat(W / 2, 0, W, H, EXT)
    assert abs(lon) < 1e-9 and abs(lat - EXT / 2) < 1e-6


def test_lonlat_distance_is_azimuthal_equidistant():
    # bet kuria kryptimi tas pats atstumas nuo centro duoda tą patį lanko kampą
    d = 3000
    angs = []
    for a in (0, 1, 2, 3):
        x, y = W / 2 + d * math.cos(a), H / 2 + d * math.sin(a)
        lon, lat = C.lonlat(x, y, W, H, EXT)
        p, q = math.radians(lat), math.radians(lon)
        angs.append(math.degrees(math.acos(math.cos(p) * math.cos(q))))
    assert max(angs) - min(angs) < 1e-6
    assert abs(angs[0] - d * EXT / H) < 1e-6


def test_city_type_mapping():
    assert C.city_type("sym:capital") == "capital"
    assert C.city_type("sym:img_dist_walled") == "capital"
    assert C.city_type("sym:img_dist_harbor2") == "port"
    assert C.city_type("sym:img_dist_cluster") == "town"
    assert C.city_type("sym:img_house_cottage") == "village"


def test_cities_to_sqlite(tmp_path):
    st = {"W": W, "H": H, "ext": EXT, "feats": [
        {"id": 1, "t": "pt", "p": [[W / 2, H / 2]], "n": "Sostinė", "ic": "sym:capital"},
        {"id": 2, "t": "pt", "p": [[100, 100]], "n": "Kalnas", "ic": "sym:mountain"},
        {"id": 3, "t": "pt", "p": [[200, 300]], "n": "", "ic": "sym:img_dist_harbor"}],
        "cities": {"1": {"pop": 42000, "ruler": "Karalius 'O'", "history": "Sena"}}}
    src, db = tmp_path / "p.json", tmp_path / "c.db"
    src.write_text(json.dumps(st), encoding="utf-8")
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "cities_to_sqlite.py"), str(src), str(db)], check=True)
    rows = sqlite3.connect(db).execute("select id, name, type, lon, lat, population, ruler from cities order by id").fetchall()
    assert rows == [(1, "Sostinė", "capital", 0.0, 0.0, 42000, "Karalius 'O'"), (3, None, "port", rows[1][3], rows[1][4], None, None)]


def _sheet(tmp_path, rows=2, cols=3, bg=(255, 255, 255, 0)):
    im = Image.new("RGBA", (cols * 120, rows * 120), bg)
    d = ImageDraw.Draw(im)
    for r in range(rows):
        for c in range(cols):
            x, y = c * 120 + 20, r * 120 + 20
            d.rectangle([x, y, x + 80, y + 80], outline=(40, 30, 20, 255), width=5)
            d.ellipse([x + 20, y + 20, x + 60, y + 60], fill=(90, 120, 150, 255))
    p = tmp_path / "lapas.png"
    im.save(p)
    return p


@pytest.mark.parametrize("bg", [(255, 255, 255, 0), (244, 238, 220, 255)])
def test_slice_icons_cuts_every_icon(tmp_path, bg):
    p = _sheet(tmp_path, bg=bg)
    out = tmp_path / "out"
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "slice_icons.py"), str(p), "--out", str(out)], check=True, capture_output=True)
    man = json.loads(pathlib.Path(out / "manifest.json").read_text(encoding="utf-8"))
    assert len(man) == 6
    for e in man:
        im = Image.open(out / e["file"])
        assert im.format == "WEBP" and max(im.size) <= SI.MAX
        a = np.asarray(im.convert("RGBA"))[..., 3]
        assert a[0, 0] < 50 and a.max() > 200   # fonas nuimtas, piešinys liko


def test_runs_merges_small_gaps():
    prof = np.array([0, 5, 5, 0, 5, 5, 0, 0, 0, 0, 5])
    assert SI.runs(prof, 1, 2) == [[1, 6], [10, 11]]


def test_scan_features(tmp_path):
    """Skeno įrankis: sutapdinimas, upės, kalnai, 70 miestų lapo ribose."""
    pytest.importorskip("cv2"); pytest.importorskip("skimage")
    out = tmp_path / "sf.json"
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "scan_features.py"), os.path.join(ROOT, "source", "caldrith_scan_center_hi.webp"), str(out)], check=True, cwd=ROOT)
    d = json.loads(out.read_text(encoding="utf-8"))
    assert len(d["cities"]) == 70 and len(d["rivers"]) >= 10 and len(d["mountains"]) > 1000
    b = d["box"]
    assert all(b[0] <= c["p"][0] <= b[2] and b[1] <= c["p"][1] <= b[3] for c in d["cities"])
    assert 4 < d["km_per_px"] < 7


def test_shared_map_api(tmp_path):
    """Bendras žemėlapis: skaityti visiems, įrašyti tik su raktu, versijų konfliktas, istorija."""
    import importlib.util, threading, urllib.request, urllib.error, http.server, functools
    spec = importlib.util.spec_from_file_location("serve", os.path.join(ROOT, "tools", "serve.py")); sv = importlib.util.module_from_spec(spec); spec.loader.exec_module(sv)
    sv.Handler.store = sv.Store(str(tmp_path), "raktas")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(sv.Handler)); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{port}/api/map"
    def req(method, url, body=None, headers=None):
        r = urllib.request.Request(url, data=body, method=method, headers=headers or {})
        try:
            with urllib.request.urlopen(r) as f: return f.status, f.read()
        except urllib.error.HTTPError as e: return e.code, e.read()
    try:
        assert json.loads(req("GET", base + "/info")[1])["version"] == 0
        assert req("GET", base)[0] == 404
        m = json.dumps({"layers": [], "feats": [{"id": 1}]}).encode()
        assert req("PUT", base, m, {"Content-Type": "application/json"})[0] == 401                       # be rakto
        assert req("PUT", base, m, {"Authorization": "Bearer blogas"})[0] == 401
        assert req("PUT", base, b'{"kitas": 1}', {"Authorization": "Bearer raktas"})[0] == 400             # ne žemėlapis
        c, b = req("PUT", base, m, {"Authorization": "Bearer raktas", "If-Match": "0"}); assert c == 200 and json.loads(b)["version"] == 1
        c, b = req("PUT", base, m, {"Authorization": "Bearer raktas", "If-Match": "0"}); assert c == 409 and json.loads(b)["version"] == 1   # pasenusi versija
        c, b = req("PUT", base, m.replace(b'1}', b'2}'), {"Authorization": "Bearer raktas", "If-Match": "1"}); assert c == 200 and json.loads(b)["version"] == 2
        c, b = req("GET", base); assert c == 200 and json.loads(b)["feats"][0]["id"] == 2
        assert os.listdir(tmp_path / "history") == ["map_v000001.json"]
        assert json.loads(req("GET", base + "/info")[1])["writable"] is True
        assert req("GET", f"http://127.0.0.1:{port}/api/../../etc/passwd")[0] in (404, 400)
        sv.Handler.store = sv.Store(str(tmp_path), "")                                                       # be rakto – tik skaityti
        assert req("PUT", base, m, {"Authorization": "Bearer "})[0] == 403
    finally:
        srv.shutdown()


def test_backup_and_restore(tmp_path):
    """Bendro žemėlapio atsarginė kopija (per API ir iš aplanko) ir atkūrimas į kitą serverį."""
    import importlib.util, threading, http.server, functools, urllib.request
    def mod(n):
        spec = importlib.util.spec_from_file_location(n, os.path.join(ROOT, "tools", n + ".py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
    sv, bk, rs = mod("serve"), mod("backup"), mod("restore")
    def start(d, tok):
        h = type("H", (sv.Handler,), {"store": sv.Store(str(d), tok)})
        s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(h)); threading.Thread(target=s.serve_forever, daemon=True).start(); return s
    a, b = start(tmp_path / "a", "k1"), start(tmp_path / "b", "k2")
    ua, ub = f"http://127.0.0.1:{a.server_address[1]}", f"http://127.0.0.1:{b.server_address[1]}"
    try:
        out = tmp_path / "backups"
        assert bk.main(["--url", ua, "--out", str(out)]) == 0 and not out.exists()          # tuščias – kopijos nėra
        m = json.dumps({"layers": [], "feats": [{"id": 1, "n": "Engora"}]}).encode()
        urllib.request.urlopen(urllib.request.Request(ua + "/api/map", data=m, method="PUT", headers={"Authorization": "Bearer k1"})).read()
        bk.main(["--url", ua, "--out", str(out)]); bk.main(["--url", ua, "--out", str(out)])   # antras kartas – be dublikato
        idx = json.loads((out / "index.json").read_text(encoding="utf-8"))
        assert len(idx) == 1 and idx[0]["version"] == 1 and idx[0]["objects"] == 1 and (out / "latest.json").read_bytes() == m
        bk.main(["--data", str(tmp_path / "a"), "--out", str(tmp_path / "b2")])               # iš aplanko
        assert (tmp_path / "b2" / "latest.json").read_bytes() == m
        rs.main([str(out / "latest.json"), "--url", ub, "--token", "k2"])                       # atkurti į kitą serverį
        with urllib.request.urlopen(ub + "/api/map") as r: assert json.loads(r.read())["feats"][0]["n"] == "Engora"
        rs.main([str(out / "latest.json"), "--data", str(tmp_path / "c")])                      # tiesiai į aplanką
        assert json.loads((tmp_path / "c" / "meta.json").read_text())["version"] == 1
        db = str(tmp_path / "k.db"); bk.main(["--url", ua, "--sqlite", db]); bk.main(["--url", ua, "--sqlite", db])   # SQLite, be dublikato
        with sqlite3.connect(db) as c: assert c.execute("SELECT COUNT(*), MAX(version) FROM backups").fetchone() == (1, 1)
        rs.main(["--sqlite", db, "--data", str(tmp_path / "d")])
        assert json.loads((tmp_path / "d" / "map.json").read_text())["feats"][0]["n"] == "Engora"
    finally:
        a.shutdown(); b.shutdown()


def test_server_snapshot_and_limits(tmp_path):
    """Bendras žemėlapis skaitomas kartu su jo versija; serveris riboja vienalaikes užklausas ir laiką."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("serve", os.path.join(ROOT, "tools", "serve.py")); sv = importlib.util.module_from_spec(spec); spec.loader.exec_module(sv)
    st = sv.Store(str(tmp_path), "k")
    assert st.snapshot() == (None, {"version": 0, "savedAt": None, "size": 0})
    m = json.dumps({"layers": [], "feats": []}).encode()
    st.write(m, None); b1, m1 = st.snapshot(); assert b1 == m and m1["version"] == 1
    st.write(m + b" ", None); b2, m2 = st.snapshot(); assert b2 == m + b" " and m2["version"] == 2
    assert issubclass(sv.Server, sv.http.server.ThreadingHTTPServer) and sv.MAX_CONN >= 8 and sv.Handler.timeout


def test_build_script_embedding_is_safe():
    """build.py įterpia JSON į <script> taip, kad duomenys negalėtų jo užbaigti."""
    src = pathlib.Path(ROOT, "tools", "build.py").read_text(encoding="utf-8"); i = src.index("def js"); j = src.index("\n\n\n", i); ns = {"json": json}; exec(src[i:j], ns)
    o = {"n": "</script><script>alert(1)</script><!-- \u2028"}; t = ns["js"](o)
    assert "</" not in t and "<!--" not in t and "\u2028" not in t and json.loads(t) == o
    html = pathlib.Path(ROOT, "app", "index.html").read_text(encoding="utf-8")
    init = html[html.index("/*INIT>*/"):html.index("/*<INIT*/")]
    assert "</script" not in init.lower()

