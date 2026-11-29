"""Builds every collection pack and the catalog for a release:

    python tools/build_release.py <version> [out dir, default dist]

Packs follow collections.json order (the suggested release order). The
catalog (catalog.json) is what the game reads to list and download
collections; see the game's docs/sdd/collection-packs.md.
"""
import json, os, subprocess, sys

version = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else "dist"
os.makedirs(out, exist_ok=True)
order = json.load(open("collections.json", encoding="utf-8"))["collections"]
items = []
for i, f in enumerate(order):
    r = subprocess.run([sys.executable, "tools/make_collection_pack.py", f, out, "--foil-rects", "foil_rects.json"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("%s: %s%s" % (f, r.stdout, r.stderr))
    info = json.loads(r.stdout.strip().splitlines()[-1])
    raw = json.load(open(f, encoding="utf-8"))
    items.append({"id": info["id"], "name": info["name"], "releaseDate": raw.get("releaseDate"), "releaseYear": raw.get("releaseYear"), "order": i,
                  "cards": len(raw.get("cards", [])), "file": info["file"], "size": info["size"], "sha256": info["sha256"]})
    print(info["file"], info["size"])
catalog = {"format": 1, "version": version,
           "source": json.load(open("source.json", encoding="utf-8")),
           "collections": items}
json.dump(catalog, open(os.path.join(out, "catalog.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("catalog: %d collections" % len(items))
