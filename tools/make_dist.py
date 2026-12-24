#!/usr/bin/env python3
"""Paketas Linux serveriui: dist/caldrith-planet-<versija>.zip

    python3 tools/make_dist.py            # su 4K žemėlapiais (maps/4k)
    python3 tools/make_dist.py --no-maps  # be jų (~3 MB): dist/caldrith-planet-<versija>-lite.zip
    python3 tools/make_dist.py --web      # svetainei: dist/caldrith-web-<versija>.zip (index.html šaknyje, .htaccess, _headers)

ZIP viduje – katalogas caldrith-planet/: app/ (index.html, ikonų atlasai), maps/4k, tools/serve.py,
deploy/ (install.sh, caldrith.service), Dockerfile, SERVER.md, LICENSE.
"""
import os, re, sys, zipfile
import pathlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ver = re.search(r"^## \[(\d+\.\d+\.\d+)\]", pathlib.Path(os.path.join(ROOT, "CHANGELOG.md")).read_text(encoding="utf-8"), re.M).group(1)
out = os.path.join(ROOT, "dist", f"caldrith-planet-{ver}" + ("-lite" if "--no-maps" in sys.argv else "") + ".zip")
if "--web" in sys.argv:                     # svetainės paketas: viskas šaknyje, tinka įkelti per FTP ar į Netlify
    out = os.path.join(ROOT, "dist", f"caldrith-web-{ver}.zip"); os.makedirs(os.path.dirname(out), exist_ok=True)
    web = [("app/index.html", "index.html"), ("app/icons/atlas.webp", "icons/atlas.webp"), ("app/icons/city_atlas.webp", "icons/city_atlas.webp"),
           ("app/icons/manifest.json", "icons/manifest.json"), ("app/favicon.svg", "favicon.svg"), ("app/apple-touch-icon.png", "apple-touch-icon.png"), ("deploy/web/.htaccess", ".htaccess"), ("deploy/web/_headers", "_headers"),
           ("deploy/web/nginx-caldrith.conf", "nginx-caldrith.conf"), ("deploy/web/embed-example.html", "embed-example.html"), ("WEB.md", "WEB.md"), ("LICENSE", "LICENSE")]
    if "--no-maps" not in sys.argv: web += [(os.path.join("maps/4k", f), os.path.join("maps/4k", f)) for f in sorted(os.listdir(os.path.join(ROOT, "maps/4k")))]
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for src, dst in web:
            zi = zipfile.ZipInfo.from_file(os.path.join(ROOT, src), "caldrith-web/" + dst); zi.external_attr = 0o100644 << 16
            with open(os.path.join(ROOT, src), "rb") as fh: z.writestr(zi, fh.read(), compress_type=zipfile.ZIP_STORED if src.endswith(".webp") else zipfile.ZIP_DEFLATED)
    print(out, round(os.path.getsize(out) / 1048576, 1), "MB,", len(web), "failai"); sys.exit(0)
os.makedirs(os.path.dirname(out), exist_ok=True)
files = ["app/index.html", "app/favicon.svg", "app/apple-touch-icon.png", "app/icons/atlas.webp", "app/icons/city_atlas.webp", "app/icons/manifest.json",
         "tools/serve.py", "tools/backup.py", "tools/restore.py", "deploy/install.sh", "deploy/caldrith.service",
         "deploy/install-backup.sh", "deploy/caldrith-backup.service", "deploy/caldrith-backup.timer", "Dockerfile", "SERVER.md", "BACKUP.md", "LICENSE"]
if "--no-maps" not in sys.argv:
    files += sorted(os.path.join("maps/4k", f) for f in os.listdir(os.path.join(ROOT, "maps/4k")))
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        zi = zipfile.ZipInfo.from_file(os.path.join(ROOT, f), "caldrith-planet/" + f)
        if f.endswith(".sh") or f in ("tools/serve.py", "tools/backup.py", "tools/restore.py"): zi.external_attr = 0o100755 << 16
        else: zi.external_attr = 0o100644 << 16
        comp = zipfile.ZIP_STORED if f.endswith(".webp") else zipfile.ZIP_DEFLATED
        with open(os.path.join(ROOT, f), "rb") as fh: z.writestr(zi, fh.read(), compress_type=comp)
    if "--no-maps" in sys.argv: z.writestr("caldrith-planet/maps/4k/.keep", "")
print(out, round(os.path.getsize(out) / 1048576, 1), "MB,", len(files), "failai")
