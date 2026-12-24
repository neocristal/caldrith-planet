#!/usr/bin/env python3
"""Atkurti bendrą žemėlapį iš atsarginės kopijos – įkelti atgal į serverio „duomenų bazę“.

    CALDRITH_TOKEN=raktas python3 tools/restore.py                     # backups/latest.json -> http://localhost:31101
    CALDRITH_TOKEN=raktas python3 tools/restore.py backups/caldrith_2026-12-24_0317_v12.json --url https://zemelapis.lt
    python3 tools/restore.py backups/latest.json --data /var/lib/caldrith  # tiesiai į duomenų aplanką (serveris gali ir neveikti)
    python3 tools/restore.py projektas.json                              # ir redaktoriaus „Eksportuoti“ projektą
    CALDRITH_TOKEN=raktas python3 tools/restore.py --sqlite backups/caldrith.db          # paskutinė kopija iš SQLite
    python3 tools/restore.py --sqlite backups/caldrith.db --id 7 --data /var/lib/caldrith  # pasirinkta eilutė
    python3 tools/restore.py --sqlite backups/caldrith.db --list                          # kopijų sąrašas

Per serverį (--url) reikia rakto: CALDRITH_TOKEN arba --token. Įrašoma kaip nauja versija; ankstesnė lieka serverio istorijoje
(history/), todėl atkūrimą galima atšaukti. Su --data įrašoma tiesiai į aplanką tuo pačiu būdu (atominiu, su istorija).
"""
import argparse, importlib.util, json, os, pathlib, sqlite3, sys, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def from_sqlite(db, rid):
    with sqlite3.connect(db) as c:
        row = c.execute("SELECT map FROM backups WHERE id = ?", (rid,)).fetchone() if rid else c.execute("SELECT map FROM backups ORDER BY id DESC LIMIT 1").fetchone()
    if not row: sys.exit(f"{db}: kopijos nėra")
    return row[0]


def load(path, body=None):
    body = body if body is not None else pathlib.Path(path).read_bytes(); d = json.loads(body.decode("utf-8"))
    if not isinstance(d, dict) or not isinstance(d.get("feats"), list) or not isinstance(d.get("layers"), list):
        sys.exit(f"{path}: tai ne Caldrith žemėlapis (projekto JSON)")
    return body, len(d["feats"])


def to_server(url, token, body):
    if not token: sys.exit("Reikia rakto: CALDRITH_TOKEN=... arba --token ...")
    req = urllib.request.Request(url.rstrip("/") + "/api/map", data=body, method="PUT",
                                 headers={"Content-Type": "application/json", "Authorization": "Bearer " + token})
    try:
        with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"Serveris atsakė {e.code}: {e.read().decode('utf-8', 'replace')}")


def to_dir(d, body):
    spec = importlib.util.spec_from_file_location("serve", ROOT / "tools" / "serve.py"); sv = importlib.util.module_from_spec(spec); spec.loader.exec_module(sv)
    code, meta = sv.Store(str(d), "").write(body, None)
    return meta


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", default=str(ROOT / "backups" / "latest.json"), help="kopija (numatyta – backups/latest.json)")
    ap.add_argument("--url", default=os.environ.get("CALDRITH_URL", "http://localhost:31101"))
    ap.add_argument("--token", default=os.environ.get("CALDRITH_TOKEN", ""))
    ap.add_argument("--data", default=None, help="serverio duomenų aplankas (vietoj --url)")
    ap.add_argument("--sqlite", default=None, help="atkurti iš SQLite kopijų duomenų bazės (backup.py --sqlite)")
    ap.add_argument("--id", type=int, default=None, help="SQLite eilutė (numatyta – paskutinė)")
    ap.add_argument("--list", action="store_true", help="parodyti SQLite kopijų sąrašą")
    a = ap.parse_args(argv)
    if a.sqlite and a.list:
        with sqlite3.connect(a.sqlite) as c:
            for r in c.execute("SELECT id, version, backup_at, objects, size FROM backups ORDER BY id"): print(f"{r[0]:>4}  v{r[1]:<5} {r[2]}  {r[3]} objektai  {r[4] // 1024} KB")
        return 0
    src = f"{a.sqlite}#{a.id or 'paskutinė'}" if a.sqlite else a.file
    body, n = load(src, from_sqlite(a.sqlite, a.id)) if a.sqlite else load(a.file)
    meta = to_dir(a.data, body) if a.data else to_server(a.url, a.token, body)
    print(f"Atkurta: {src} ({n} objektai) -> versija {meta.get('version')}. Ankstesnė versija liko serverio istorijoje.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
