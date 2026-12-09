# Product-specific landing-page extras (worked example: SM-500 / SM-506 jumper kit).
# Copy to landing-src/page_hooks.py to activate; build_page_ext.py loads PRE and POST from it.
#   PRE  runs inside build_page.py just before the page f-string. Defining CALC_HTML replaces the base calculator markup.
#   POST runs after the generic sections are inserted; edit `page` (helpers: el t ev card _img _fig _ul _kd _c _ltr _head).
# Keep numbers here language-neutral; every visible word must be an en key (translated in tr/<lang>.txt).

PRE = r'''
_cd = [str(x) for x in P.get("calc_defaults", ["", "", "7200", ""])]
def _pb(v, k): return f'<button type="button" onclick="var e=document.getElementById(&quot;cOut&quot;);e.value={v};e.dispatchEvent(new Event(&quot;input&quot;));" data-i18n="{k}">{t(k)}</button>'
CALC_HTML = (f'<div class="calc">\n    <div class="ch"><h3 data-i18n="calc_h">{t("calc_h")}</h3><p data-i18n="calc_sub">{t("calc_sub")}</p></div>\n'
         f'    <div class="cb">\n      <div>{fld("cBoards","c_boards",_cd[0],"c_hint_boards")}{fld("cJpb","c_jpb",_cd[1],"c_hint_jpb")}{fld("cOut","c_out",_cd[2],"c_hint_out")}'
         f'<div class="presets">{_pb(7200,"btn_500")}{_pb(3600,"btn_506")}</div>{fld("cHrs","c_hrs",_cd[3],"c_hint_hrs")}</div>\n'
         f'      <div class="cres">{rrow("r_jpd","rJpd")}{rrow("r_mh","rMh")}{rrow("r_cap","rCap")}\n'
         f'        <div class="big"><div class="k" data-i18n="r_mach">{t("r_mach")}</div><div class="v" id="rTotal">—</div><div class="u" id="rTotalU"></div></div></div>\n    </div>\n'
         f'    <div class="cf" data-i18n="calc_foot">{t("calc_foot")}</div>\n  </div>')
'''

POST = r'''
# ---- #drawing: jumper dimension drawing (L, H1, H2, W) before the specification ----
DRAW_HTML = f"""<section id="drawing"><div class="wrap">
{_head("dw")}
  <div class="grid g2 dwg"><div><div class="dwimg">{_img(6)}</div><div class="dwimg2">{_fig(7)}</div></div>
  <div class="card"><ul class="ul2 dwl">{_ul(["dw_l","dw_h1","dw_h2t","dw_w"])}</ul><p class="mnote" data-i18n="dw_note">{t("dw_note")}</p></div></div>
</div></section>
"""
page = page.replace('<section id="spec"', DRAW_HTML + '<section id="spec"', 1)
page = page.replace("</style>", """.dwimg{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px;text-align:center}
.dwimg img{width:100%;max-width:520px}
.dwimg2{margin-top:12px}.dwimg2 figure{margin:0;border-radius:12px;overflow:hidden;border:1px solid var(--line)}
.dwimg2 img{display:block;width:100%}.dwimg2 figcaption{font-size:12px;padding:6px 10px;color:var(--fg3)}
.dwl li{margin-bottom:12px;font-size:15px}
.presets{display:flex;gap:8px;flex-wrap:wrap;margin:-4px 0 12px}
.presets button{font:inherit;font-size:12.5px;font-weight:600;padding:7px 12px;border-radius:8px;border:1px solid var(--line2);background:var(--bg2);color:var(--brand);cursor:pointer}
.presets button:hover{background:var(--brand);color:#fff}
</style>""", 1)
# ---- jumper capacity calculator JS (markup came from PRE / CALC_HTML) ----
if P.get("calc_mode") == "jumpers":
    _js = """function calc(){
  var lang=document.documentElement.lang||"en";
  var b=num("cBoards"), j=num("cJpb"), o=num("cOut"), h=num("cHrs");
  var set=function(id,txt){ var e=document.getElementById(id); if(e) e.textContent=txt; };
  var r=document.getElementById("rTotal"), u=document.getElementById("rTotalU");
  ["rJpd","rMh","rCap"].forEach(function(i){set(i,"—");});
  if(r){ r.textContent="—"; u.textContent=T(lang,"calc_needinput"); }
  var jpd=b*j; if(!(jpd>0)) return;
  set("rJpd", fmt(Math.round(jpd),lang));
  if(!(o>0)) return;
  var mh=jpd/o; set("rMh", fmt(Math.round(mh*10)/10,lang));
  if(!(h>0)) return;
  set("rCap", fmt(Math.round(o*h),lang));
  if(!r) return;
  r.textContent=fmt(Math.max(1,Math.ceil(mh/h-1e-9)),lang); u.textContent=T(lang,"unit_mach");
}
"""
    page, _n = re.subn(r'function calc\(\)\{.*?\n\}\n', lambda m: _js, page, count=1, flags=re.S)
    assert _n == 1, "calc js not found"
    _old = '["cFeeders","cShare","cMin","cRate","cTech","cTechRate","cPrice"]'
    assert _old in page
    page = page.replace(_old, '["cBoards","cJpb","cOut","cHrs"]')
'''
