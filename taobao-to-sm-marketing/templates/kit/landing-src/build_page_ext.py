#!/usr/bin/env python3
"""Kit extension of smt-product-landing-page/scripts/build_page.py (generic, data-driven; taobao-to-sm-marketing v2).
Runs the skill builder unchanged and adds sections driven by landing/product.json + the en keys that exist:

  product.json key          section / effect                                    en keys it reads
  ------------------------  --------------------------------------------------  -------------------------------------------
  product_sections [..]     one block per model/variant (photos + bullets +     <p>_kick _h2 _lead _l1.._lN _kd, kd label keys
                            key data), before #fit                              ("@key" values are translated, others ltr)
  (fab<i>t keys exist)      #fab Feature-Advantage-Benefit table, before #fit   fab_kick fab_h2 fab_lead fh_f fh_a fh_b fab<i>t/f/a/b
  compare {cols:[..]}       #compare side-by-side table, before #fit            cmp_kick cmp_h2 cmp_lead cmp_item cp<i>k + cp<i>a/b/c..
  selection {headers,rows}  #models selection table (codes from models.py;      mod_kick mod_h2 mod_lead sel_ctbc + header keys;
                            "[待确认]" code -> "code to be confirmed"; NO prices)  optional box sz_h sz_p1.. sz_foot
  custom {rows,strip}       #custom made-to-order table + photo strip           cu_kick cu_h2 cu_lead ch_c ch_v ch_s cu_foot cu<i> cu<i>s
  (ap<i>t keys exist)       #apps application cards                             ap_kick ap_h2 ap_lead ap<i>t ap<i>d
  own_videos [..]           #pvideo own promo + Shorts (<video data-own src=     pv_kick pv_h2 pv_lead + t/d keys per video
                            "videos/<mp4>">; embed_videos.py inlines them)
  show_open_points          default false: the base builder's "Open points"
                            (#disclosure) section and its nav link are REMOVED
                            for publishing; true keeps them (internal review)
  nav [[href,key],..]       rebuilds the top navigation                         the keys named
  (always)                  alternating section backgrounds; metric values made translatable (data-i18n m<i>v)

Product-specific extras (a drawing section, a custom calculator ...) go in landing-src/page_hooks.py:
  PRE  = r'''python run before the page f-string; may define CALC_HTML to replace the base calculator markup'''
  POST = r'''python run after the page is assembled; edit the variable `page` (helpers _img _fig _ul _kd el t ev card)'''
usage: build_page_ext.py <product_dir> --out <dir>
"""
import sys, os, re, json, importlib.util
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT); sys.path.insert(0, os.path.join(KIT, "tools"))
from kitcfg import repo_skill
import models as _M
SKILL = os.path.join(repo_skill("smt-product-landing-page"), "scripts", "build_page.py")
PD = [a for a in sys.argv[1:] if not a.startswith("--")][0]
P0 = json.load(open(os.path.join(PD, "product.json"), encoding="utf-8"))

CODES = {r["code"].replace("[待确认]", "").strip(): "[待确认]" in r["code"] for r in _M.ROWS}
def C(code):
    code = code.replace("[待确认]", "").strip()
    assert code in CODES, f"selection/custom code {code} not in models.py"
    return code, CODES[code]
SEL = [C(r[0]) + tuple(r[1:]) for r in P0.get("selection", {}).get("rows", [])]
CUS = [C(r[0]) + tuple(r[1:]) for r in P0.get("custom", {}).get("rows", [])]

HOOK_PRE = HOOK_POST = ""
hp = os.path.join(KIT, "landing-src", "page_hooks.py")
if os.path.exists(hp):
    spec = importlib.util.spec_from_file_location("page_hooks", hp); hk = importlib.util.module_from_spec(spec); spec.loader.exec_module(hk)
    HOOK_PRE, HOOK_POST = getattr(hk, "PRE", ""), getattr(hk, "POST", "")

src = open(SKILL, encoding="utf-8").read()
EXT = r'''
def _c(v): return f'<span data-i18n="{v[1:]}">{t(v[1:])}</span>' if v.startswith("@") else H.escape(v)
def _ltr(v): return '' if v.startswith("@") else ' dir="ltr"'
def _cd(c, f): return f'<th dir="ltr">{H.escape(c)}' + (f'<br><small class="tbc" data-i18n="sel_ctbc">{t("sel_ctbc")}</small>' if f else '') + '</th>'
def _img(i, cls=""): g = GAL[i]; return f'<img{(" class=" + chr(34) + cls + chr(34)) if cls else ""} src="{g["md"]}" alt="{t(g["key"])}" data-i18n-alt="{g["key"]}" loading="lazy" decoding="async">'
def _fig(i): g = GAL[i]; return f'<figure>{_img(i)}<figcaption data-i18n="{g["key"]}">{t(g["key"])}</figcaption></figure>'
def _kd(pairs): return "".join(f'<dt data-i18n="{k}">{t(k)}</dt><dd{_ltr(v)}>{_c(v)}</dd>' for k, v in pairs)
def _ul(keys): return "".join(f'<li data-i18n="{k}">{t(k)}</li>' for k in keys)
def _has(k): return k in EN
def _head(p): return f"""  {el("span", p + "_kick", 'class="kick"')}
  {el("h2", p + "_h2", 'class="sec"')}
  {el("p", p + "_lead", 'class="lead"')}"""
def _prod(s):
    p = s["prefix"]; nb = len([k for k in EN if re.fullmatch(p + r"_l\d+", k)])
    return f"""<section id="{s['id']}"><div class="wrap">
{_head(p)}
  <div class="prod"><div class="pimgs"><div class="pmain">{_fig(s['main'])}</div><div class="pthumbs">{"".join(_fig(i) for i in s.get('thumbs', []))}</div></div>
  <div class="pinfo"><ul class="ul2 pul">{_ul([f"{p}_l{j}" for j in range(1, nb + 1)])}</ul>
  <div class="codebox"><h3 data-i18n="{p}_kd">{t(p + "_kd")}</h3><dl class="kd">{_kd(s.get('kd', []))}</dl></div></div></div>
</div></section>
"""
_BEFORE_FIT = "".join(_prod(s) for s in P.get("product_sections", []))
_N_FAB = len([k for k in EN if re.fullmatch(r"fab\d+t", k)])
if _N_FAB:
    _frows = "".join(f'<tr><th><b data-i18n="fab{i}t">{t(f"fab{i}t")}</b><br><span class="fsub" data-i18n="fab{i}f">{t(f"fab{i}f")}</span></th>'
                     f'<td data-i18n="fab{i}a">{t(f"fab{i}a")}</td><td data-i18n="fab{i}b">{t(f"fab{i}b")}</td></tr>' for i in range(1, _N_FAB + 1))
    _BEFORE_FIT += f"""<section id="fab"><div class="wrap">
{_head("fab")}
  <div class="evline">{ev("v")}</div>
  <div class="tw"><table class="t-wide ftab"><thead><tr><th data-i18n="fh_f">{t("fh_f")}</th><th data-i18n="fh_a">{t("fh_a")}</th><th data-i18n="fh_b">{t("fh_b")}</th></tr></thead><tbody>{_frows}</tbody></table></div>
</div></section>
"""
if P.get("compare"):
    _cols = P["compare"]["cols"]; _L = "abcdefgh"[:len(_cols)]
    _N_CP = len([k for k in EN if re.fullmatch(r"cp\d+k", k)])
    _crows2 = "".join(f'<tr><th data-i18n="cp{i}k">{t(f"cp{i}k")}</th>' + "".join(f'<td data-i18n="cp{i}{x}">{t(f"cp{i}{x}")}</td>' for x in _L) + '</tr>' for i in range(1, _N_CP + 1))
    _BEFORE_FIT += f"""<section id="compare"><div class="wrap">
{_head("cmp")}
  <div class="tw"><table class="t-wide ctab"><thead><tr><th data-i18n="cmp_item">{t("cmp_item")}</th>{"".join(f'<th dir="ltr">{H.escape(c)}</th>' for c in _cols)}</tr></thead><tbody>{_crows2}</tbody></table></div>
</div></section>
"""
_BEFORE_DISC = ""
if _SEL:
    _sh = P["selection"]["headers"]
    _hdr = "".join(f'<th data-i18n="{k}">{t(k)}</th>' for k in _sh)
    _rows = "".join('<tr>' + _cd(r[0], r[1]) + "".join(f'<td{_ltr(v)}>{_c(v)}</td>' for v in r[2:]) + '</tr>' for r in _SEL)
    _box = ""
    if _has("sz_h"):
        _ps = sorted([k for k in EN if re.fullmatch(r"sz_p\d+", k)], key=lambda k: int(k[4:]))
        _box = f'<div class="codebox"><h3 data-i18n="sz_h">{t("sz_h")}</h3>' + "".join(f'<p data-i18n="{k}">{t(k)}</p>' for k in _ps) + (f'<p class="mnote" data-i18n="sz_foot">{t("sz_foot")}</p>' if _has("sz_foot") else "") + '</div>'
    _BEFORE_DISC += f"""<section id="models"><div class="wrap">
{_head("mod")}
  <div class="tw"><table class="t-wide btab"><thead><tr>{_hdr}</tr></thead><tbody>{_rows}</tbody></table></div>
  {_box}
</div></section>
"""
if _CUS:
    _chdr = "".join(f'<th data-i18n="{k}">{t(k)}</th>' for k in ["ch_c", "ch_v", "ch_s"])
    _crows = "".join('<tr>' + _cd(c, f) + f'<td data-i18n="{n}"><b>{t(n)}</b></td><td data-i18n="{n}s">{t(n + "s")}</td></tr>' for c, f, n in _CUS)
    _strip = P["custom"].get("strip", [])
    _BEFORE_DISC += f"""<section id="custom"><div class="wrap">
{_head("cu")}
  <div class="tw"><table class="t-wide btab cutab"><thead><tr>{_chdr}</tr></thead><tbody>{_crows}</tbody></table></div>
  {f'<p class="mnote" data-i18n="cu_foot">{t("cu_foot")}</p>' if _has("cu_foot") else ""}
  {f'<div class="cstrip">{"".join(_fig(i) for i in _strip)}</div>' if _strip else ""}
</div></section>
"""
_N_AP = len([k for k in EN if re.fullmatch(r"ap\d+t", k)])
if _N_AP:
    _BEFORE_DISC += f"""<section id="apps"><div class="wrap">
{_head("ap")}
  <div class="grid g3 apg">{"".join(card(f"{i:02d}", f"ap{i}t", f"ap{i}d") for i in range(1, _N_AP + 1))}</div>
</div></section>
"""
if _BEFORE_FIT:
    assert '<section id="fit"' in page, "base page has no #fit section"
    page = page.replace('<section id="fit"', _BEFORE_FIT + '<section id="fit"', 1)
if _BEFORE_DISC:
    assert '<section id="disclosure"' in page
    page = page.replace('<section id="disclosure"', _BEFORE_DISC + '<section id="disclosure"', 1)
# ---- own product videos (promo + Shorts) ----
if P.get("own_videos"):
    _pv = "".join(f"""<figure class="pvf{' pvv' if v.get('vertical') else ''}"><video controls playsinline preload="metadata" data-own="{H.escape(v['file'])}" src="videos/{H.escape(v['file'])}"></video>
    <figcaption><b data-i18n="{v['t']}">{t(v['t'])}</b><span data-i18n="{v['d']}">{t(v['d'])}</span></figcaption></figure>""" for v in P["own_videos"])
    _PV = f"""<section id="pvideo"><div class="wrap">
{_head("pv")}
  <div class="pvgrid">{_pv}</div>
</div></section>
"""
    assert '<section id="videos"' in page
    page = page.replace('<section id="videos"', _PV + '<section id="videos"', 1)
# ---- "Open points" (#disclosure): off by default for publishing ----
if not P.get("show_open_points", False):
    page, _n = re.subn(r'<section id="disclosure".*?</section>\n?', '', page, count=1, flags=re.S)
    assert _n == 1, "disclosure section not found"
    page = re.sub(r'\s*<a href="#disclosure"[^>]*>.*?</a>', '', page)
# ---- product-specific hook (page_hooks.POST) ----
exec(_HOOK_POST)
# ---- alternate section backgrounds in page order ----
_k = [0]
def _alt(m):
    _k[0] += 1
    return f'<section id="{m.group(1)}"' + (' class="alt"' if _k[0] % 2 == 0 else '')
page = re.sub(r'<section id="([a-z0-9_-]+)"(?: class="alt")?', _alt, page)
# ---- metric values translatable (base builder renders them static) ----
for _i in range(1, N_M + 1):
    page = page.replace(f'<div class="v" dir="ltr">{t(f"m{_i}v")}</div>', f'<div class="v" dir="ltr" data-i18n="m{_i}v">{t(f"m{_i}v")}</div>', 1)
# ---- nav ----
if P.get("nav"):
    _nav = "\n".join(f'      <a href="{h}" data-i18n="{k}">{t(k)}</a>' for h, k in P["nav"]) + f'\n      <a href="#contact" class="cta" data-i18n="nav_contact">{t("nav_contact")}</a>\n    '
    page, _n = re.subn(r'(<nav class="mn" id="nav">\n).*?(</nav>)', lambda m: m.group(1) + _nav + m.group(2), page, count=1, flags=re.S)
    assert _n == 1
for _h in sorted(set(re.findall(r'<a href="#([a-z0-9_-]+)"', page))):
    if f'id="{_h}"' not in page: print(f"WARNING: link target #{_h} not on the page")
page = page.replace("</style>", """.codebox{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:20px 22px;margin-top:22px;box-shadow:var(--shadow)}
.codebox h3{font-size:14px;text-transform:uppercase;letter-spacing:.06em;color:var(--gold2);margin-bottom:12px}
.codebox p{font-size:14px;color:var(--fg2)}
.btab td[dir=ltr]{font-variant-numeric:tabular-nums;white-space:nowrap}
.btab tbody th{color:var(--brand);white-space:nowrap}
.btab small.tbc{font-weight:600;color:var(--gold2);font-size:11.5px}
.btab,.ftab,.ctab{font-size:13.5px}
.cutab td{white-space:normal!important}
.ftab tbody th{min-width:220px;text-transform:none;letter-spacing:0;font-size:13.5px}.ftab tbody th b{color:var(--brand)}.ftab .fsub{font-weight:400;color:var(--fg2);font-size:13px}
.ctab tbody th{color:var(--brand)}.ctab thead th[dir=ltr]{font-size:15px}
.mnote{font-size:13px;color:var(--fg3);margin-top:12px}
.prod{display:grid;grid-template-columns:1.1fr 1fr;gap:28px;align-items:start}
.prod figure{margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.prod figure img{display:block;width:100%;height:100%;object-fit:contain;background:#fff}
.prod figcaption{font-size:12px;color:#445;padding:6px 10px;background:#f6f7f8}
.pmain figure img{max-height:420px}
.pthumbs{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px}
.pthumbs figure img{height:96px}
.pthumbs figcaption{font-size:11px;line-height:1.3}
.pul li{margin-bottom:9px}
dl.kd{margin:0;display:grid;grid-template-columns:auto 1fr;gap:7px 16px;font-size:14px}
dl.kd dt{color:var(--fg3);font-weight:600}dl.kd dd{margin:0;color:var(--fg);font-weight:600}
.cstrip{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:20px}
.cstrip figure{margin:0;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.cstrip img{display:block;width:100%;height:130px;object-fit:contain;background:#fff}
.cstrip figcaption{font-size:11.5px;color:#445;padding:6px 8px;background:#f6f7f8;line-height:1.3}
.apg .card .num{font-size:13px}
.pvgrid{display:grid;grid-template-columns:2.2fr 1fr;gap:22px;align-items:start}
.pvf{margin:0;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow)}
.pvf video{display:block;width:100%;background:#000;aspect-ratio:16/9}
.pvf.pvv video{aspect-ratio:9/16;max-height:640px}
.pvf figcaption{padding:12px 16px;font-size:13.5px;color:var(--fg2);display:flex;flex-direction:column;gap:3px}
.pvf figcaption b{color:var(--fg);font-size:14.5px}
@media(max-width:900px){.prod{grid-template-columns:1fr}.cstrip{grid-template-columns:repeat(2,1fr)}}
@media(max-width:760px){.pvgrid{grid-template-columns:1fr}.pthumbs{grid-template-columns:repeat(2,1fr)}}
</style>""", 1)
'''
marker = "os.makedirs(OUTDIR, exist_ok=True)"
assert marker in src, "build_page.py changed: marker not found"
src = src.replace(marker, EXT + "\n" + marker, 1)
if "CALC_HTML" in HOOK_PRE:   # swap the base calculator markup for the hook's CALC_HTML
    _A = '  <div class="calc">\n    <div class="ch"><h3 data-i18n="calc_h">'
    _B = '<div class="cf" data-i18n="calc_foot">{t("calc_foot")}</div>\n  </div>'
    _a = src.index(_A); _b = src.index(_B, _a) + len(_B)
    src = src[:_a] + "  {CALC_HTML}" + src[_b:]
if HOOK_PRE:
    src = src.replace('page = f"""', HOOK_PRE + '\npage = f"""', 1)
g = {"__file__": SKILL, "__name__": "__main__", "_SEL": SEL, "_CUS": CUS, "_HOOK_POST": HOOK_POST}
sys.argv = [SKILL] + sys.argv[1:]
exec(compile(src, SKILL, "exec"), g)
