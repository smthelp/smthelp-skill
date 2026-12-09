#!/usr/bin/env python3
"""Optional: reuse translations from an earlier kit for strings whose English text is identical.
tr/reuse-map.json = {"from": "../<other>-kit/landing-src/tr", "map": {"new_key": "old_key", ...}}  (paths relative to this kit)
New translations go in tr/<lang>.new.txt (key|value). Writes tr/<lang>.txt = reused + new (new wins).
usage: merge_tr.py es pt fr ar ru zh   (build_all.sh runs it only when tr/reuse-map.json exists)"""
import json, os, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg = json.load(open(os.path.join(K, "landing-src/tr/reuse-map.json"), encoding="utf-8"))
SRC = os.path.normpath(os.path.join(K, cfg["from"])); M = cfg["map"]
def load(p):
    d = {}
    if not os.path.exists(p): return d
    for ln in open(p, encoding="utf-8"):
        ln = ln.rstrip("\n")
        if ln.strip() and not ln.startswith("#"): k, v = ln.split("|", 1); d[k] = v
    return d
for l in sys.argv[1:]:
    old = load(os.path.join(SRC, l + ".txt")); new = load(os.path.join(K, "landing-src/tr", l + ".new.txt"))
    out = {k: old[src] for k, src in M.items() if src in old}
    lost = [k for k, src in M.items() if src not in old]
    if lost: print(l, "not in source kit:", lost)
    out.update(new)
    with open(os.path.join(K, "landing-src/tr", l + ".txt"), "w", encoding="utf-8") as f:
        for k, v in out.items(): f.write(f"{k}|{v}\n")
    print(l, len(out))
