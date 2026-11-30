"""Shared config loader. Every script runs inside a batch folder that holds project.json + specs.py."""
import json, os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
DEFAULTS = {
    "languages": ["zh", "en"],
    "voices": {"en": ["en-US-AndrewNeural", "+5%"], "zh": ["zh-CN-YunxiNeural", "+8%"]},
    "pronunciations": {"en": [], "zh": []},
    "exclude_files": [], "exclude_issue_keywords": [], "exclude_orig_substrings": [],
    "min_quality": 2, "fallback_tags": ["overview"], "avoid_plans": [], "seed": 21,
    "bgm": None, "bgm_volume": 0.32, "loudness": -14,
    "fonts_dir": "/workspace/work/fonts_ass",
    "brand": {"logo": os.path.join(SKILL, "assets/logo.png"), "teal": "#00A3B4", "olive": "#90A93D", "gray": "#808080",
              "whatsapp": "+86 136 0256 2576", "web": "smthelp.com", "footer": "Southern Machinery · Shenzhen, since 2011"},
    "end_card": {"english_only": True, "seconds": 4.5},
}
def load(batch_dir="."):
    cfg = json.loads(json.dumps(DEFAULTS))
    user = json.load(open(os.path.join(batch_dir, "project.json"), encoding="utf-8"))
    for k, v in user.items():
        if isinstance(v, dict) and isinstance(cfg.get(k), dict): cfg[k].update(v)
        else: cfg[k] = v
    for k in ("footage_dir", "catalog", "bgm"):
        if cfg.get(k) and not os.path.isabs(cfg[k]): cfg[k] = os.path.abspath(os.path.join(batch_dir, cfg[k]))
    if not os.path.isabs(cfg["brand"]["logo"]): cfg["brand"]["logo"] = os.path.join(SKILL, cfg["brand"]["logo"])
    cfg["footage_dir"] = cfg["footage_dir"].rstrip("/") + "/"
    return cfg
def specs(batch_dir="."):
    sp = importlib.util.spec_from_file_location("specs", os.path.join(batch_dir, "specs.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def hex2rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def hex2ass(h): r, g, b = hex2rgb(h); return f"&H00{b:02X}{g:02X}{r:02X}"
