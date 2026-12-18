#!/usr/bin/env python3
"""Caldrith redaktoriaus vietinis serveris – prievadas 31101.

    python3 tools/serve.py                 # http://localhost:31101/
    python3 tools/serve.py --port 31101 --host 0.0.0.0   # pasiekiamas ir iš kitų tinklo kompiuterių

Šaknyje – redaktorius (app/), /maps/ – 4K WebP žemėlapiai (maps/).
Prievadą galima pakeisti ir aplinkos kintamuoju CALDRITH_PORT.
"""
import argparse, functools, http.server, os, posixpath, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP, MAPS = os.path.join(ROOT, "app"), os.path.join(ROOT, "maps")


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".webp": "image/webp", ".json": "application/json", ".js": "text/javascript"}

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
        super().end_headers()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=int(os.environ.get("CALDRITH_PORT", 31101)))
    ap.add_argument("--host", default="127.0.0.1")
    a = ap.parse_args()
    srv = http.server.ThreadingHTTPServer((a.host, a.port), functools.partial(Handler))
    print(f"Caldrith: http://{'localhost' if a.host in ('127.0.0.1', '0.0.0.0') else a.host}:{a.port}/  (4K: /maps/4k/)  – Ctrl+C sustabdo", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
