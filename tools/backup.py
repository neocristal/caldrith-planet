#!/usr/bin/env python3
"""Bendro žemėlapio (serverio „duomenų bazės“) atsarginė kopija – į aplanką backups/ ir, jei norite, į GitHub.

    python3 tools/backup.py                                  # iš veikiančio serverio http://localhost:31101
    python3 tools/backup.py --url https://zemelapis.lt       # iš kito serverio
    python3 tools/backup.py --data /var/lib/caldrith         # tiesiai iš duomenų aplanko (systemd), be serverio
    python3 tools/backup.py --data /var/lib/caldrith --history   # kartu ir 30 senų versijų
    python3 tools/backup.py --git                            # ir įrašyti į GitHub (git add, commit, push)
    python3 tools/backup.py --sqlite backups/caldrith.db     # kopijas kaupti SQLite duomenų bazėje (vietoj JSON failų)

Kas įrašoma (backups/):
    caldrith_<data>_v<versija>.json   – bendras žemėlapis (projekto JSON, galima atidaryti redaktoriuje „Importuoti“)
    latest.json                       – paskutinė kopija
    index.json                        – visų kopijų sąrašas (data, versija, dydis, SHA-256)
    history/                          – su --history: serverio senos versijos
Su --sqlite – viena SQLite duomenų bazė (lentelė backups: id, version, saved_at, backup_at, size, objects, sha256, map);
miestų aprašymus į atskirą SQLite galima eksportuoti ir tools/cities_to_sqlite.py.
Jei serveryje žemėlapis nepasikeitė nuo paskutinės kopijos, nauja nedaroma. Senos kopijos trinamos, kai jų daugiau nei --keep (numatyta 60).
Docker: python3 tools/backup.py --url http://localhost:31101 (arba docker cp caldrith:/data ./caldrith-data).
Kas parą (cron): 17 3 * * * cd /kelias/caldrith-planet && python3 tools/backup.py --git
"""
import argparse, datetime, hashlib, json, os, pathlib, shutil, sqlite3, subprocess, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def fetch(url):
    """Žemėlapis ir jo duomenys iš serverio API."""
    with urllib.request.urlopen(url.rstrip("/") + "/api/map/info", timeout=30) as r:
        meta = json.loads(r.read().decode("utf-8"))
    if not meta.get("version"):
        return meta, None
    with urllib.request.urlopen(url.rstrip("/") + "/api/map", timeout=120) as r:
        return meta, r.read()


def read_dir(d):
    """Žemėlapis ir jo duomenys tiesiai iš serverio duomenų aplanko (map.json, meta.json)."""
    d = pathlib.Path(d); mp, me = d / "map.json", d / "meta.json"
    if not mp.exists():
        return {"version": 0}, None
    meta = json.loads(me.read_text(encoding="utf-8")) if me.exists() else {"version": 0}
    return meta, mp.read_bytes()


def check(body):
    """Tik Caldrith projektas: JSON su feats ir layers."""
    d = json.loads(body.decode("utf-8"))
    if not isinstance(d, dict) or not isinstance(d.get("feats"), list) or not isinstance(d.get("layers"), list):
        raise ValueError("tai ne Caldrith žemėlapis")
    return len(d["feats"])


SQL = """CREATE TABLE IF NOT EXISTS backups (id INTEGER PRIMARY KEY AUTOINCREMENT, version INTEGER, saved_at TEXT, backup_at TEXT NOT NULL,
  size INTEGER, objects INTEGER, sha256 TEXT NOT NULL, map BLOB NOT NULL)"""


def to_sqlite(db, meta, body, n, sha, keep):
    """Kopija į SQLite: viena eilutė – vienas žemėlapio variantas (be dublikatų)."""
    pathlib.Path(db).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db) as c:
        c.execute(SQL)
        last = c.execute("SELECT sha256 FROM backups ORDER BY id DESC LIMIT 1").fetchone()
        if last and last[0] == sha: return None
        now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        cur = c.execute("INSERT INTO backups (version, saved_at, backup_at, size, objects, sha256, map) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (int(meta.get("version") or 0), meta.get("savedAt"), now, len(body), n, sha, body))
        c.execute("DELETE FROM backups WHERE id NOT IN (SELECT id FROM backups ORDER BY id DESC LIMIT ?)", (keep,))
        return cur.lastrowid


def git(out, msg):
    """Įrašyti kopiją į saugyklą ir išsiųsti į GitHub."""
    rel = os.path.relpath(out, ROOT)
    subprocess.run(["git", "-C", str(ROOT), "add", rel], check=True)
    if subprocess.run(["git", "-C", str(ROOT), "diff", "--cached", "--quiet", "--", rel]).returncode == 0:
        print("git: pakeitimų nėra"); return
    subprocess.run(["git", "-C", str(ROOT), "commit", "-q", "-m", msg, "--", rel], check=True)
    for i in range(4):                                  # tinklo klaidos – bandoma dar kartą
        if subprocess.run(["git", "-C", str(ROOT), "push", "-q"]).returncode == 0:
            print("git: išsiųsta į GitHub"); return
        import time; time.sleep(2 ** (i + 1))
    sys.exit("git push nepavyko – kopija įrašyta į commit, išsiųskite vėliau: git push")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", default=os.environ.get("CALDRITH_URL", "http://localhost:31101"), help="serverio adresas")
    ap.add_argument("--data", default=None, help="serverio duomenų aplankas (vietoj --url)")
    ap.add_argument("--out", default=str(ROOT / "backups"), help="kur dėti kopijas")
    ap.add_argument("--history", action="store_true", help="kartu nukopijuoti ir serverio senas versijas (tik su --data)")
    ap.add_argument("--keep", type=int, default=60, help="kiek kopijų laikyti")
    ap.add_argument("--git", action="store_true", help="įrašyti į GitHub (git add, commit, push)")
    ap.add_argument("--sqlite", default=None, help="kopijas kaupti šioje SQLite duomenų bazėje (vietoj JSON failų)")
    a = ap.parse_args(argv)

    meta, body = read_dir(a.data) if a.data else fetch(a.url)
    if body is None:
        print("Bendras žemėlapis dar neįrašytas (versija 0) – kopijuoti nėra ko."); return 0
    n = check(body); ver = int(meta.get("version") or 0); sha = hashlib.sha256(body).hexdigest()
    if a.sqlite:
        rid = to_sqlite(a.sqlite, meta, body, n, sha, a.keep)
        print(f"SQLite kopija: {a.sqlite}, eilutė {rid} (versija {ver}, {n} objektai)" if rid else f"Nepasikeitė nuo paskutinės kopijos (versija {ver}) – nauja nedaroma.")
        if a.git: git(pathlib.Path(a.sqlite), f"Atsarginė kopija (SQLite): bendras žemėlapis v{ver}")
        return 0
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    idx_p = out / "index.json"; idx = json.loads(idx_p.read_text(encoding="utf-8")) if idx_p.exists() else []
    if idx and idx[-1].get("sha256") == sha:
        print(f"Nepasikeitė nuo paskutinės kopijos (versija {ver}) – nauja nedaroma.")
    else:
        now = datetime.datetime.now(datetime.timezone.utc); name = f"caldrith_{now:%Y-%m-%d_%H%M}_v{ver}.json"
        (out / name).write_bytes(body); (out / "latest.json").write_bytes(body)
        idx.append({"file": name, "version": ver, "savedAt": meta.get("savedAt"), "backupAt": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "size": len(body), "objects": n, "sha256": sha})
        for old in idx[:-a.keep]:
            p = out / old["file"]
            if p.exists(): p.unlink()
        idx = idx[-a.keep:]
        idx_p.write_text(json.dumps(idx, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"Kopija: {out / name} (versija {ver}, {n} objektai, {len(body) // 1024} KB)")
    if a.history and a.data and (pathlib.Path(a.data) / "history").is_dir():
        h = out / "history"; h.mkdir(exist_ok=True)
        for f in sorted((pathlib.Path(a.data) / "history").glob("map_v*.json")): shutil.copy2(f, h / f.name)
    if a.git:
        git(out, f"Atsarginė kopija: bendras žemėlapis v{ver}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
