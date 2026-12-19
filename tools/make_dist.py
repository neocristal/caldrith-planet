#!/usr/bin/env python3
"""Paketas Linux serveriui: dist/caldrith-planet-<versija>.zip

    python3 tools/make_dist.py            # su 4K žemėlapiais (maps/4k)
    python3 tools/make_dist.py --no-maps  # be jų (~3 MB): dist/caldrith-planet-<versija>-lite.zip

ZIP viduje – katalogas caldrith-planet/: app/ (index.html, ikonų atlasai), maps/4k, tools/serve.py,
deploy/ (install.sh, caldrith.service), Dockerfile, SERVER.md, LICENSE.
"""
import os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ver = re.search(r"^## \[(\d+\.\d+\.\d+)\]", open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8").read(), re.M).group(1)
out = os.path.join(ROOT, "dist", f"caldrith-planet-{ver}" + ("-lite" if "--no-maps" in sys.argv else "") + ".zip")
os.makedirs(os.path.dirname(out), exist_ok=True)
files = ["app/index.html", "app/icons/atlas.webp", "app/icons/city_atlas.webp", "app/icons/manifest.json",
         "tools/serve.py", "deploy/install.sh", "deploy/caldrith.service", "Dockerfile", "SERVER.md", "LICENSE"]
if "--no-maps" not in sys.argv:
    files += sorted(os.path.join("maps/4k", f) for f in os.listdir(os.path.join(ROOT, "maps/4k")))
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        zi = zipfile.ZipInfo.from_file(os.path.join(ROOT, f), "caldrith-planet/" + f)
        if f.endswith(".sh") or f == "tools/serve.py": zi.external_attr = 0o100755 << 16
        else: zi.external_attr = 0o100644 << 16
        comp = zipfile.ZIP_STORED if f.endswith(".webp") else zipfile.ZIP_DEFLATED
        with open(os.path.join(ROOT, f), "rb") as fh: z.writestr(zi, fh.read(), compress_type=comp)
    if "--no-maps" in sys.argv: z.writestr("caldrith-planet/maps/4k/.keep", "")
print(out, round(os.path.getsize(out) / 1048576, 1), "MB,", len(files), "failai")
