#!/usr/bin/env python3
"""Read the kit's kit.yaml (one place for product name, file prefix, paths).
usage (python):  from kitcfg import cfg, KIT, prefix, repo_skill
usage (shell):   python3 tools/kitcfg.py product.slug      -> prints the value (empty if missing)
File names of every output use product.slug (e.g. SM-Jumper-Wire-Forming-Machine):
  out/copy/<slug>-Marketing-Copy-EN.{txt,pdf}   out/video/<slug>-{Promo,Shorts}-EN.mp4 ...
  out/<slug>-Landing-Page.zip                     out/posters/<slug>-Poster-<id>-<format>.png
  out/quote/Southern-Machinery-Price-List-<slug without SM->-USD.{xlsx,pdf}"""
import os, sys
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _load(p):
    try:
        import yaml
        return yaml.safe_load(open(p, encoding="utf-8")) or {}
    except ImportError:
        sys.exit("pip install pyyaml")

cfg = _load(os.path.join(KIT, "kit.yaml")) if os.path.exists(os.path.join(KIT, "kit.yaml")) else {}

def get(path, default=None):
    d = cfg
    for k in path.split("."):
        if not isinstance(d, dict) or k not in d: return default
        d = d[k]
    return d

def prefix():
    return get("product.slug") or "SM-Product"

def product_word():
    p = prefix(); return p[3:] if p.startswith("SM-") else p

def repo_root():
    """smthelp-skill clone: env SMTHELP_SKILL_REPO, kit.yaml paths.repo, or the default clone path."""
    for c in [os.environ.get("SMTHELP_SKILL_REPO"), get("paths.repo"), "/workspace/repos/smthelp-skill"]:
        if c and os.path.isdir(c): return c
    sys.exit("smthelp-skill clone not found: set SMTHELP_SKILL_REPO or paths.repo in kit.yaml")

def repo_skill(name):
    return os.path.join(repo_root(), name)

if __name__ == "__main__":
    k = sys.argv[1] if len(sys.argv) > 1 else "product.slug"
    v = {"prefix": prefix(), "product_word": product_word(), "repo": None}.get(k) if k in ("prefix", "product_word") else get(k, "")
    if k == "repo": v = repo_root()
    print("" if v is None else v)
