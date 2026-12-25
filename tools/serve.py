#!/usr/bin/env python3
"""Caldrith redaktoriaus serveris – prievadas 31101, su bendru žemėlapiu.

    python3 tools/serve.py                                   # http://localhost:31101/
    python3 tools/serve.py --host 0.0.0.0                    # pasiekiamas ir iš kitų tinklo kompiuterių
    CALDRITH_TOKEN=slaptas python3 tools/serve.py --host 0.0.0.0   # bendras žemėlapis: įrašyti gali tik žinantys raktą

Šaknyje – redaktorius (app/), /maps/ – 4K WebP žemėlapiai (maps/).

Bendras žemėlapis (API, tik šiame serveryje – statiniame talpinime jo nėra):
    GET  /api/map/info   {"version", "savedAt", "size", "writable"}   – visiems
    GET  /api/map        bendras žemėlapis (projekto JSON)             – visiems
    PUT  /api/map        įrašyti; antraštės: Authorization: Bearer <raktas>, If-Match: <versija>
                         409 – kažkas įrašė naujesnę versiją (atsakyme – dabartinė versija)
Duomenys: CALDRITH_DATA (numatyta – data_shared/ šalia projekto): map.json, meta.json, history/ (30 paskutinių kopijų).
Be rakto (CALDRITH_TOKEN arba --token) įrašymas išjungtas – žemėlapį galima tik skaityti.
Prievadas – --port arba CALDRITH_PORT.
"""
import argparse, functools, hmac, http.server, json, os, posixpath, threading, time, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP, MAPS = os.path.join(ROOT, "app"), os.path.join(ROOT, "maps")
MAX_BODY = 40 * 1024 * 1024          # didžiausias žemėlapis, baitais
KEEP = 30                            # kiek senų versijų laikyti
MAX_CONN = 32                        # kiek užklausų aptarnaujama vienu metu
LOCK = threading.Lock()


class Store:
    def __init__(self, path, token):
        self.dir, self.token = path, token or ""
        os.makedirs(os.path.join(path, "history"), exist_ok=True)

    def meta(self):
        try:
            with open(os.path.join(self.dir, "meta.json"), encoding="utf-8") as f: return json.load(f)
        except (OSError, ValueError): return {"version": 0, "savedAt": None, "size": 0}

    def read(self):
        try:
            with open(os.path.join(self.dir, "map.json"), "rb") as f: return f.read()
        except OSError: return None

    def snapshot(self):
        """Žemėlapis ir jo versija kartu (po tuo pačiu užraktu kaip įrašymas – niekada nesumaišomos skirtingos versijos).
        Viena kopija atmintyje kiekvienai versijai: daug vienu metu skaitančių nebeskaito failo kiekvienas atskirai."""
        with LOCK:
            m = self.meta()
            c = getattr(self, "_cache", None)
            if c and c[0] == m.get("version"): return c[1], m
            body = self.read(); self._cache = (m.get("version"), body)
            return body, m

    def write(self, body, base):
        with LOCK:
            m = self.meta()
            if base is not None and base != str(m["version"]): return 409, m
            old = self.read()
            if old is not None:                       # sena versija – į istoriją
                with open(os.path.join(self.dir, "history", "map_v%06d.json" % m["version"]), "wb") as f: f.write(old)
                hist = sorted(os.listdir(os.path.join(self.dir, "history")))
                for h in hist[:-KEEP]: os.remove(os.path.join(self.dir, "history", h))
            tmp = os.path.join(self.dir, "map.json.tmp")
            with open(tmp, "wb") as f: f.write(body)
            os.replace(tmp, os.path.join(self.dir, "map.json"))
            m = {"version": m["version"] + 1, "savedAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "size": len(body)}
            with open(os.path.join(self.dir, "meta.json.tmp"), "w", encoding="utf-8") as f: json.dump(m, f)
            os.replace(os.path.join(self.dir, "meta.json.tmp"), os.path.join(self.dir, "meta.json"))
            return 200, m


class Server(http.server.ThreadingHTTPServer):
    """Gijų serveris su riba: vienu metu aptarnaujama ne daugiau kaip MAX_CONN užklausų, kitos laukia eilėje."""
    daemon_threads = True
    request_queue_size = 64

    def __init__(self, *a, **k):
        self._slots = threading.BoundedSemaphore(MAX_CONN)
        super().__init__(*a, **k)

    def process_request(self, request, client_address):
        if not self._slots.acquire(timeout=10):          # perkrautas – atmesti, o ne kurti vis naujas gijas
            self.shutdown_request(request); return
        try: super().process_request(request, client_address)
        except Exception: self._slots.release(); raise

    def process_request_thread(self, request, client_address):
        try: super().process_request_thread(request, client_address)
        finally: self._slots.release()


class Handler(http.server.SimpleHTTPRequestHandler):
    timeout = 30                                         # lėtas ar pakibęs klientas neužlaiko gijos amžinai
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".webp": "image/webp", ".json": "application/json", ".js": "text/javascript"}
    store = None

    def translate_path(self, path):
        p = posixpath.normpath(urllib.parse.unquote(urllib.parse.urlsplit(path).path))
        if p == "/maps" or p.startswith("/maps/"):
            base, rest = MAPS, p[len("/maps"):]
        else:
            base, rest = APP, p
        out = base
        for part in rest.split("/"):
            if part and part not in (".", "..") and not os.path.dirname(part):
                out = os.path.join(out, part)
        return out

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def _api(self):
        p = urllib.parse.urlsplit(self.path).path
        return p.rstrip("/") if p.startswith("/api/") else None

    def _json(self, code, obj, extra=None):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(b)))
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        a = self._api()
        if a is None: return super().do_GET()
        st = self.store
        if a == "/api/map/info":
            return self._json(200, dict(st.meta(), writable=bool(st.token)))
        if a == "/api/map":
            body, m = st.snapshot()
            if body is None: return self._json(404, {"error": "Bendras žemėlapis dar neįrašytas."})
            self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(body)))
            self.send_header("ETag", str(m["version"])); self.end_headers(); self.wfile.write(body); return None
        return self._json(404, {"error": "Nėra tokio API."})

    def do_HEAD(self):
        if self._api() is None: return super().do_HEAD()
        self.send_response(405); self.end_headers()
        return None

    def do_PUT(self):
        a, st = self._api(), self.store
        if a != "/api/map": return self._json(404, {"error": "Nėra tokio API."})
        if not st.token: return self._json(403, {"error": "Įrašymas išjungtas: serveris paleistas be rakto (CALDRITH_TOKEN)."})
        auth = self.headers.get("Authorization", "")
        if not hmac.compare_digest(auth.encode("utf-8"), ("Bearer " + st.token).encode("utf-8")):
            time.sleep(0.5); return self._json(401, {"error": "Neteisingas raktas."})
        try: n = int(self.headers.get("Content-Length", "0"))
        except ValueError: n = 0
        if n <= 0 or n > MAX_BODY: return self._json(413, {"error": "Per didelis arba tuščias žemėlapis."})
        body = self.rfile.read(n)
        try:
            d = json.loads(body.decode("utf-8"))
            if not isinstance(d, dict) or not isinstance(d.get("feats"), list) or not isinstance(d.get("layers"), list): raise ValueError
        except (ValueError, UnicodeDecodeError):
            return self._json(400, {"error": "Tai ne Caldrith žemėlapis (projekto JSON)."})
        code, m = st.write(body, self.headers.get("If-Match"))
        if code == 409: return self._json(409, dict(m, error="Kažkas įrašė naujesnę versiją."))
        return self._json(200, m)

    def log_message(self, fmt, *args):
        if self._api() is not None and self.command == "PUT": super().log_message(fmt, *args)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=int(os.environ.get("CALDRITH_PORT", 31101)))
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--data", default=os.environ.get("CALDRITH_DATA", os.path.join(ROOT, "data_shared")), help="bendro žemėlapio aplankas")
    ap.add_argument("--token", default=os.environ.get("CALDRITH_TOKEN", ""), help="raktas įrašymui (geriau – CALDRITH_TOKEN)")
    a = ap.parse_args()
    Handler.store = Store(a.data, a.token)
    srv = Server((a.host, a.port), functools.partial(Handler))
    host = "localhost" if a.host in ("127.0.0.1", "0.0.0.0") else a.host
    print(f"Caldrith: http://{host}:{a.port}/  (4K: /maps/4k/)  – Ctrl+C sustabdo", flush=True)
    print(f"Bendras žemėlapis: {a.data} – " + ("įrašyti galima su raktu" if a.token else "tik skaityti (be CALDRITH_TOKEN)"), flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass                                 # Ctrl+C – tvarkingai išjungti serverį


if __name__ == "__main__":
    main()
