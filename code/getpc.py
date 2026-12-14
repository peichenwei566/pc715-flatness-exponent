#!/usr/bin/env python3
"""Download one Physics Commons Founding problem package (public parts only).
Skips solution/, private/ and redteam/ directories as required by the rules.
usage: getpc.py PC-001816 [outdir]"""
import sys, os, json, urllib.request, urllib.parse
DS = "OpenPhysics-Bench/physics-commons-tasks"
SKIP = {"solution", "private", "redteam"}
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "python-urllib"})
    tok = os.environ.get("HF_TOKEN")
    if tok: req.add_header("Authorization", "Bearer " + tok)
    return urllib.request.urlopen(req, timeout=120).read()
def walk(path, out, listing):
    url = f"https://huggingface.co/api/datasets/{DS}/tree/main/{urllib.parse.quote(path)}?limit=1000"
    for e in json.loads(get(url)):
        name = e["path"].split("/")[-1]
        if e["type"] == "directory":
            if name in SKIP:
                listing.append(("SKIPPED-DIR", e["path"], 0)); continue
            walk(e["path"], out, listing)
        else:
            rel = e["path"].split("/", 2)[2]
            dst = os.path.join(out, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if e.get("size", 0) > 200e6:
                listing.append(("SKIPPED-BIG", e["path"], e["size"])); continue
            data = get(f"https://huggingface.co/datasets/{DS}/resolve/main/{urllib.parse.quote(e['path'])}")
            open(dst, "wb").write(data)
            listing.append(("file", e["path"], len(data)))
pid = sys.argv[1]
num = int(pid.split("-")[1]); pid = f"PC-{num:06d}"
out = sys.argv[2] if len(sys.argv) > 2 else f"/home/user/dl/pc/{pid}"
os.makedirs(out, exist_ok=True)
L = []
walk(f"tasks/{pid}", out, L)
for kind, p, s in L: print(kind, p, s)
