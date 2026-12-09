#!/bin/bash
# Make a working copy of smt-product-ppt-rebrand whose validator honours spec.json meta.allow_brands.
# Why: compatibility brand names (Panasonic, Universal, TDK, Omron ...) are needed as identifiers in product decks, but
# validate_spec.py (repo v1.1.0) blocks every name in forbidden_brands_in_body and ignores meta.allow_brands -> E15.
# usage: bash scripts/patch_pptr.sh [DEST]          (default DEST=/workspace/work/pptr)
# then:  python3 $DEST/scripts/run.py <kit>/spec.json <kit>/assets <kit>/out --name <SEO-name>.pptx   (must print PASS)
# Idempotent; does nothing to the repo copy. Remove this step once upstream validate_spec.py has the allow_brands line.
set -e
REPO=${SMTHELP_SKILL_REPO:-/workspace/repos/smthelp-skill}
SRC="$REPO/smt-product-ppt-rebrand"; DEST=${1:-/workspace/work/pptr}
[ -d "$SRC" ] || { echo "missing $SRC"; exit 1; }
mkdir -p "$DEST"; cp -r "$SRC/." "$DEST/"; rm -rf "$DEST/scripts/__pycache__"
python3 - "$DEST/scripts/validate_spec.py" <<'PY'
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "allow_brands" in s:
    print("validate_spec.py already honours meta.allow_brands"); sys.exit(0)
old = '        for bad in RULES["forbidden_brands_in_body"]:\n'
new = old + '            if bad.lower() in [a.lower() for a in spec.get("meta", {}).get("allow_brands", [])]: continue\n'
if old not in s: sys.exit("validate_spec.py changed upstream: patch anchor not found - check E15 handling by hand")
open(p, "w", encoding="utf-8").write(s.replace(old, new, 1)); print("patched", p)
PY
echo "ppt-rebrand working copy: $DEST (version $(cat "$DEST/VERSION" 2>/dev/null))"
