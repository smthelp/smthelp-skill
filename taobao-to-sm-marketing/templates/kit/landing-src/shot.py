#!/usr/bin/env python3
"""Screenshot the built page (layout QA). usage: shot.py <html> <outdir> [lang ...]   e.g. en ar
Desktop 1366 + mobile 390 full-page PNGs per language; prints broken embedded images, document dir (ar must be rtl),
horizontal scroll (must be False) and JS errors. Look at every PNG before delivery. Storage key comes from product.json."""
import sys, os, asyncio, json
from playwright.async_api import async_playwright
html, out = os.path.abspath(sys.argv[1]), sys.argv[2]; langs = sys.argv[3:] or ["en"]
os.makedirs(out, exist_ok=True)
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = json.load(open(os.path.join(KIT, 'landing', 'product.json'), encoding='utf-8'))
STORE = P.get('storage_prefix', 'smlp_')
CALC = os.environ.get('SHOT_CALC', '')  # optional: 'id=value,id=value' to fill calculator inputs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for l in langs:
            for w, tag in [(1366, "d"), (390, "m")]:
                pg = await b.new_page(viewport={"width": w, "height": 900})
                await pg.route("**/*", lambda r: r.abort() if r.request.url.startswith("http") else r.continue_())
                errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
                await pg.goto("file://" + html + "?lang=" + l, wait_until="load")
                await pg.evaluate(f"localStorage.setItem('{STORE}lang','{l}')")
                await pg.reload(wait_until="load"); await pg.wait_for_timeout(600)
                if tag == "d" and CALC:
                    for kv in CALC.split(","):
                        i_, v_ = kv.split("="); await pg.fill("#" + i_, v_); await pg.dispatch_event("#" + i_, "input")
                    await pg.evaluate("window.scrollTo(0,0)")
                H = await pg.evaluate("document.body.scrollHeight")
                for y in range(0, H, 500):
                    await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(50)
                await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(1200)
                bad = await pg.evaluate("[...document.images].filter(i=>i.src.startsWith('data:')&&!(i.complete&&i.naturalWidth>0)).length")
                print("  broken embedded images:", bad)
                f = f"{out}/{l}-{tag}.png"
                await pg.screenshot(path=f, full_page=True)
                h = await pg.evaluate("document.body.scrollHeight")
                dirr = await pg.evaluate("document.documentElement.dir")
                calc = await pg.evaluate("(()=>{var e=document.getElementById('rTotal');return e?e.textContent:'-'})()")
                ovf = await pg.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
                print(l, tag, "height", h, "dir", dirr, "hscroll", ovf, "calc:", calc, "errors:", errs)
                await pg.close()
        await b.close()
asyncio.run(main())
