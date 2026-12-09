#!/usr/bin/env python3
"""Convert landing-src/tr/<lang>.txt (key|value per line) into landing/i18n/<lang>.json and check key parity with en.
usage: tr2json.py es pt fr ar ru zh
Language-neutral keys (codes, numbers, units) may be left out of tr/<lang>.txt: they are copied from en when
  * listed in landing-src/neutral_keys.txt (one key per line), or
  * the English value has no letters except units (e.g. "7,200", "5-30 mm", "220 VAC 50 Hz").
Exit 1 on duplicates, missing or extra keys. ar must stay rtl (META below)."""
import json, sys, os, re
META = {"es": ("ltr", "Español", "ES"), "pt": ("ltr", "Português", "PT"), "fr": ("ltr", "Français", "FR"),
        "ar": ("rtl", "العربية", "AR"), "ru": ("ltr", "Русский", "RU"), "zh": ("ltr", "中文", "ZH")}
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
en = json.load(open(os.path.join(KIT, "landing/i18n/en.json"), encoding="utf-8"))
nf = os.path.join(KIT, "landing-src", "neutral_keys.txt")
NEUTRAL = {l.strip() for l in open(nf, encoding="utf-8") if l.strip() and not l.startswith("#")} if os.path.exists(nf) else set()
UNIT = re.compile(r"^(?:[\d\s.,:;/+×x~±%°()\-–·≤≥<>]|mm|cm|kg|kW|W|VAC|VDC|V|Hz|A|pcs/h|MPa|bar|°C|m|s|g|[A-Z]{1,4}-?\d[\w-]*)+$")
def neutral(k, v): return k in NEUTRAL or (isinstance(v, str) and v.strip() != "" and bool(UNIT.match(v.strip())) and bool(re.search(r"\d", v)))
ok = True
for l in sys.argv[1:]:
    d = {"__meta": dict(zip(["dir", "label", "short"], META[l]))}
    for ln in open(os.path.join(KIT, "landing-src/tr", l + ".txt"), encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip() or ln.startswith("#"): continue
        k, v = ln.split("|", 1)
        if k in d: print(l, "dup", k); ok = False
        d[k] = v.strip()
    for k, v in en.items():
        if k not in d and neutral(k, v): d[k] = v
    miss, extra = set(en) - set(d), set(d) - set(en)
    if miss or extra: print(l, "missing", sorted(miss), "extra", sorted(extra)); ok = False
    d = {k: d[k] for k in en if k in d}
    json.dump(d, open(os.path.join(KIT, "landing/i18n", l + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(l, len(d))
sys.exit(0 if ok else 1)
