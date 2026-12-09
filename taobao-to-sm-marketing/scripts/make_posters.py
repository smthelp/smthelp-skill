#!/usr/bin/env python3
"""Southern Machinery product posters for a kit: PNG for social (1080x1350) and story (1080x1920), A4 print
(2480x3508 px = 300 dpi) as PNG + PDF. No prices, ever.

usage: make_posters.py <kit> [--spec posters.json] [--formats social,story,a4] [--only <poster id>] [--draft]
  --draft   write <kit>/posters.json from the copy pack + kit.yaml + assets (first guess) and stop; edit it, then render.
Output:   <kit>/out/posters/<slug>-Poster-<id>-<format>.png  (+ -a4.pdf)  and  <slug>-Poster-<id>.texts.json
          (every string drawn + SEO file name / alt text; scrub_check.py reads it because PNG text cannot be scanned).

posters.json (paths relative to the kit):
 {"copy": "out/copy/<slug>-Marketing-Copy-EN.txt",        approved English copy pack = the only text source
  "formats": ["social", "story", "a4"],
  "posters": [{
    "id": "sm500",                                         file-name part, lowercase
    "product_label": "Jumper Wire Forming Machines SM-500 / SM-506",   top-right label
    "kicker": "SM-500 Scrap-Free Jumper Forming Machine",
    "headline": "From one coil to thousands of jumpers - no offcuts.",  \\n allowed; auto-wrapped
    "sub": "one or two sentences",
    "images": ["assets/02-sm500-front.jpg"],              1 or 2 photos; "fit": "contain" (default, white card) | "cover"
    "focus": [0.5, 0.5],
    "chips": ["SM-500", "SM-506"],                          optional model codes (confirmed codes only)
    "metrics": [{"v": "0.5-0.8 mm", "l": "Wire diameter"}],  up to 4 (social shows 3)
    "benefits": ["..."],                                    story / a4 only, up to 4
    "cta": "Send us your jumper drawing for a recommendation.",
    "footnote": "Scrap-free, up to 100% wire utilisation (SM catalogue figure)."}]}

Gates (exit 1): every product string must appear in the copy pack (case / dash / x-sign / spacing normalised; brand
constants exempt; a metric label may be several copy fragments joined by ", " or "( )"); no price signs or words ($ ¥ USD CNY RMB price); no never-publish term (skill + kit lists, same
matching as scrub_check.py); text that cannot fit after shrinking; an image area that gets too small.
Low-resolution photos are upscaled (LANCZOS + light sharpen) and reported when the scale factor is > 2.5.
Look at every PNG before delivery."""
import argparse, glob, json, math, os, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); SKILL = os.path.dirname(HERE)
if not os.path.exists(os.path.join(SKILL, "SKILL.md")):      # running from a kit's tools/ copy
    SKILL = os.path.join(os.environ.get("SMTHELP_SKILL_REPO", "/workspace/repos/smthelp-skill"), "taobao-to-sm-marketing")
REPO = os.environ.get("SMTHELP_SKILL_REPO") or os.path.dirname(SKILL)
BD = os.path.join(REPO, "smt-brand-kit", "assets", "brand")
if not os.path.isdir(BD): sys.exit(f"brand assets not found: {BD} (set SMTHELP_SKILL_REPO)")
BRAND = json.load(open(os.path.join(BD, "brand.json"), encoding="utf-8"))
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
C = {k: rgb(v) for k, v in BRAND["colors"].items()}
SIZES = {"social": (1080, 1350), "story": (1080, 1920), "a4": (2480, 3508)}
CONTACT = f"www.smthelp.com   ·   {BRAND['email']}   ·   WhatsApp {BRAND['whatsapp']}"
PRICE = re.compile(r"[$¥￥]|\b(?:USD|CNY|RMB|price[sd]?|pricing|discount)\b", re.I)
errors, warns = [], []

def F(w, s): return ImageFont.truetype(os.path.join(BD, "fonts", f"Montserrat-{w}.ttf"), max(8, int(s)))

def norm(s):
    s = s.lower().replace("×", "x").replace("–", "-").replace("—", "-").replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()

def wrap(d, text, f, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw or not cur: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out

def fit_block(d, text, weight, size, maxw, max_lines, min_size, what):
    """largest font (down to min_size) whose wrapped lines fit maxw and max_lines"""
    s = size
    while True:
        f = F(weight, s); ls = wrap(d, text, f, maxw)
        if len(ls) <= max_lines and all(d.textlength(l, font=f) <= maxw for l in ls): return ls, f
        if s <= min_size: errors.append(f"{what}: does not fit ({len(ls)} lines > {max_lines}): {text[:50]}"); return ls[:max_lines], f
        s -= 2

def load_img(path, bw, bh, fit, focus, what):
    src = Image.open(path).convert("RGB")
    if fit == "cover":
        s = max(bw / src.width, bh / src.height)
    else:
        s = min(bw / src.width, bh / src.height)
    if s > 2.5: warns.append(f"{what}: {os.path.basename(path)} upscaled x{s:.1f} ({src.width}x{src.height}) - use a sharper source if possible")
    im = src.resize((max(1, math.ceil(src.width * s)), max(1, math.ceil(src.height * s))), Image.LANCZOS)
    if s > 1.3: im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    if fit == "cover":
        fx, fy = focus; l = int((im.width - bw) * fx); t = int((im.height - bh) * fy)
        return im.crop((l, t, l + bw, t + bh))
    card = Image.new("RGB", (bw, bh), (255, 255, 255)); card.paste(im, ((bw - im.width) // 2, (bh - im.height) // 2)); return card

LEVELS = ["full", "benefits:2", "benefits:0", "sub:2", "sub:0"]   # tried in order until the photo gets >= 28 % of the height

def render(p, kit, fmt):
    global errors
    keep = errors
    for lv, name in enumerate(LEVELS):
        errors = []
        im = _render(p, kit, fmt, lv)
        small = [e for e in errors if "image area" in e]
        if not small or lv == len(LEVELS) - 1:
            if lv: warns.append(f"{p['id']}/{fmt}: shortened to fit ({name})")
            keep += errors; errors = keep; return im

def _render(p, kit, fmt, lv=0):
    W, H = SIZES[fmt]; u = W / (1240.0 if fmt == "a4" else 1080.0); social = fmt == "social"   # A4 = finer type scale, more room
    im = Image.new("RGB", (W, H), C["navy_deep"])
    g = Image.linear_gradient("L").rotate(-35, expand=True).resize((W, H))
    im = Image.composite(Image.new("RGB", (W, H), C["navy_mid"]), im, g)
    cir = Image.open(os.path.join(BD, "circuit.png")).convert("RGBA")
    cir = cir.resize((int(cir.width * 2.6 * u), int(cir.height * 2.6 * u)))
    cir.putalpha(cir.split()[3].point(lambda v: int(v * 0.14)))
    im.paste(cir, (W - cir.width + int(40 * u), int(250 * u)), cir)
    d = ImageDraw.Draw(im); M = int(64 * u); TW = W - 2 * M
    # header: logo card + product label
    d.rounded_rectangle((M, M, M + int(330 * u), M + int(96 * u)), int(14 * u), fill=C["white"])
    lg = Image.open(os.path.join(BD, "sm-logo.png")).convert("RGBA"); lw = int(296 * u)
    lg = lg.resize((lw, int(lw * lg.height / lg.width)), Image.LANCZOS)
    im.paste(lg, (M + int(17 * u), M + (int(96 * u) - lg.height) // 2), lg)
    pl = p.get("product_label", "")
    if pl:
        avail = TW - int(370 * u); ls, f = fit_block(d, pl, "SemiBold", 22 * u, avail, 2, 15 * u, f"{fmt} product_label")
        yy = M + int(48 * u) - len(ls) * f.size * 0.62
        for l in ls:
            d.text((W - M - d.textlength(l, font=f), yy), l, font=f, fill=C["muted"]); yy += f.size * 1.25
        d.rectangle((W - M - int(120 * u), yy + 6 * u, W - M, yy + 10 * u), fill=C["green"])
    y = M + int(140 * u)
    # text block
    if p.get("kicker"):
        ls, f = fit_block(d, p["kicker"].upper(), "Bold", 30 * u, TW, 2, 20 * u, f"{fmt} kicker")
        for l in ls: d.text((M, y), l, font=f, fill=C["green"]); y += int(f.size * 1.3)
        y += int(14 * u)
    hs = {"social": 64, "story": 80, "a4": 72}[fmt]
    ls, fh = fit_block(d, p["headline"], "ExtraBold", hs * u, TW, 3, 44 * u, f"{fmt} headline")
    for l in ls: d.text((M, y), l, font=fh, fill=C["white"]); y += int(fh.size * 1.13)
    sub_lines = (3 if social else 4) if lv < 3 else (2 if lv == 3 else 0)
    if p.get("sub") and sub_lines and lv == 3 and len(wrap(d, p["sub"], F("SemiBold", 21 * u), TW)) > 2: sub_lines = 0   # drop, never cut
    if p.get("sub") and sub_lines:
        y += int(16 * u)
        ls, fs = fit_block(d, p["sub"], "SemiBold", (27 if social else 30) * u, TW, sub_lines, 21 * u, f"{fmt} sub")
        for l in ls: d.text((M, y), l, font=fs, fill=C["muted"]); y += int(fs.size * 1.36)
    y += int(34 * u)
    # reserve: chips, metrics, benefits, footer
    foot_h = int((215 if p.get("footnote") else 180) * u)
    chips = p.get("chips", [])
    chip_h = int(64 * u) if chips else 0
    met = p.get("metrics", [])[:3 if social else 4]
    fl0 = F("SemiBold", 21 * u); _tw1 = (TW - int(18 * u) * (max(1, len(met)) - 1)) // max(1, len(met))
    grid = len(met) == 4 and any(len(wrap(d, m["l"], fl0, _tw1 - 44 * u)) > 2 or d.textlength(m["v"], font=F("ExtraBold", 34 * u)) > _tw1 - 44 * u for m in met)
    card_h = int(150 * u) if (grid or len(met) == 4) else int(170 * u)   # 4 short metrics in one row, else 2 x 2
    met_h = (2 * card_h if grid else card_h) if met else 0
    ben = [] if social else p.get("benefits", [])[:[4, 2, 0, 0, 0][lv]]
    fb = F("SemiBold", 27 * u)
    ben_lines = [wrap(d, b, fb, TW - int(50 * u)) for b in ben]
    ben_h = sum(len(x) * int(fb.size * 1.32) + int(16 * u) for x in ben_lines) + (int(14 * u) if ben else 0)
    img_h = H - foot_h - y - chip_h - met_h - ben_h - int(60 * u)
    if img_h < 0.28 * H: errors.append(f"{fmt}: too much text, image area only {img_h}px")
    imgs = p.get("images") or ([p["image"]] if p.get("image") else [])
    if imgs and img_h > 100:
        bx, by, bw, bh = M, y, TW, img_h
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((bx + 10 * u, by + 18 * u, bx + bw + 10 * u, by + bh + 18 * u), int(30 * u), fill=(0, 0, 0, 130))
        sh = sh.filter(ImageFilter.GaussianBlur(18 * u)); im.paste(sh, (0, 0), sh)
        d.rounded_rectangle((bx - 7 * u, by - 7 * u, bx + bw + 7 * u, by + bh + 7 * u), int(32 * u), fill=C["green"])
        panel = Image.new("RGB", (bw, bh), (255, 255, 255))
        n = min(2, len(imgs)); gap = int(14 * u); cw = (bw - gap * (n - 1) - (int(24 * u) if p.get("fit", "contain") == "contain" else 0) * 2) // n
        pad = int(24 * u) if p.get("fit", "contain") == "contain" else 0
        for i, rel in enumerate(imgs[:2]):
            ph = load_img(os.path.join(kit, rel), cw, bh - 2 * pad, p.get("fit", "contain"), p.get("focus", [0.5, 0.5]), f"{p['id']}/{fmt}")
            panel.paste(ph, (pad + i * (cw + gap), pad))
        m = Image.new("L", (bw, bh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bw - 1, bh - 1), int(26 * u), fill=255)
        im.paste(panel, (bx, by), m)
        y = by + bh + int(34 * u)
    if chips:
        fc = F("Bold", 26 * u); x = M
        for c in chips:
            w = int(d.textlength(c, font=fc) + 44 * u)
            if x + w > W - M: errors.append(f"{fmt}: chips too wide"); break
            d.rounded_rectangle((x, y, x + w, y + int(48 * u)), int(24 * u), fill=C["teal"])
            d.text((x + 22 * u, y + 9 * u), c, font=fc, fill=C["white"]); x += w + int(14 * u)
        y += chip_h
    if met:
        cols = 2 if grid else len(met); gap = int(18 * u); tw = (TW - gap * (cols - 1)) // cols
        for i, it in enumerate(met):
            x = M + (i % cols) * (tw + gap); yc = y + (i // cols) * card_h
            d.rounded_rectangle((x, yc, x + tw, yc + card_h - int(18 * u)), int(18 * u), fill=C["white"])
            d.rectangle((x, yc + 22 * u, x + 7 * u, yc + card_h - 40 * u), fill=C["green"] if i % 2 == 0 else C["teal"])
            fv = F("ExtraBold", (44 if len(met) == 4 else 50) * u)
            while d.textlength(it["v"], font=fv) > tw - 44 * u and fv.size > 18 * u: fv = F("ExtraBold", fv.size - 2)
            if d.textlength(it["v"], font=fv) > tw - 44 * u: errors.append(f"{fmt}: metric value too long: {it['v']}")
            d.text((x + 26 * u, yc + 20 * u), it["v"], font=fv, fill=C["navy"])
            fl = F("SemiBold", 21 * u); ll = wrap(d, it["l"], fl, tw - 44 * u)
            if len(ll) > 2: errors.append(f"{fmt}: metric label too long: {it['l']}")
            yy = yc + 24 * u + fv.size * 1.22
            for l in ll[:2]: d.text((x + 26 * u, yy), l, font=fl, fill=C["grey"]); yy += fl.size * 1.2
        y += met_h + int(4 * u)
    for lines in ben_lines:
        d.ellipse((M, y + 9 * u, M + 24 * u, y + 33 * u), fill=C["green"])
        for l in lines: d.text((M + 46 * u, y), l, font=fb, fill=(230, 240, 244)); y += int(fb.size * 1.32)
        y += int(16 * u)
    if y > H - foot_h: errors.append(f"{fmt}: content runs into the footer by {int(y - (H - foot_h))}px")
    # footer band
    fy0 = H - foot_h
    d.rectangle((0, fy0, W, H), fill=C["white"]); d.rectangle((0, fy0, W, fy0 + 8 * u), fill=C["green"])
    cta = p.get("cta", BRAND["closing_line"])
    ls, fc = fit_block(d, cta, "ExtraBold", 34 * u, TW, 2, 22 * u, f"{fmt} cta")
    yy = fy0 + int(28 * u)
    for l in ls: d.text((M, yy), l, font=fc, fill=C["navy"]); yy += int(fc.size * 1.2)
    fcn = F("SemiBold", 25 * u)
    while d.textlength(CONTACT, font=fcn) > TW and fcn.size > 12: fcn = F("SemiBold", fcn.size - 1)
    yy += int(10 * u); d.text((M, yy), CONTACT, font=fcn, fill=C["teal"]); yy += int(fcn.size * 1.5)
    if p.get("footnote"):
        ls, fn = fit_block(d, p["footnote"], "Regular", 18 * u, TW, 2, 13 * u, f"{fmt} footnote")
        for l in ls: d.text((M, yy), l, font=fn, fill=C["grey"]); yy += int(fn.size * 1.3)
    if yy > H - 10 * u: errors.append(f"{fmt}: footer text overflows the page")
    return im

def strings(p):
    out = [p.get(k, "") for k in ("product_label", "kicker", "headline", "sub", "cta", "footnote")]
    out += [m["v"] for m in p.get("metrics", [])] + [m["l"] for m in p.get("metrics", [])] + p.get("benefits", []) + p.get("chips", [])
    return [s for s in out if s]

def terms_for(kit):
    tf = [os.path.join(SKILL, "config", "never_publish.txt"), os.path.join(kit, "config", "never_publish.txt")]
    T = {l.strip() for f in tf if os.path.exists(f) for l in open(f, encoding="utf-8") if l.strip() and not l.startswith("#")}
    def pat(t):
        e = re.escape(t)
        if t[:1].isascii() and t[:1].isalpha(): e = r"(?<![A-Za-z])" + e
        if t[-1:].isascii() and t[-1:].isalpha(): e += r"(?![A-Za-z])"
        return re.compile(e, re.I)
    return [(t, pat(t)) for t in T]

def kit_slug(kit):
    try:
        import yaml
        return (yaml.safe_load(open(os.path.join(kit, "kit.yaml"), encoding="utf-8")) or {}).get("product", {}).get("slug") or "SM-Product"
    except Exception:
        return "SM-Product"

def draft(kit, spec_path):
    slug = kit_slug(kit); cp = f"out/copy/{slug}-Marketing-Copy-EN.txt"
    txt = open(os.path.join(kit, cp), encoding="utf-8").read() if os.path.exists(os.path.join(kit, cp)) else ""
    def after(label):
        m = re.search(label + r":\s*\n(.+)", txt); return m.group(1).strip() if m else ""
    imgs = sorted(os.path.relpath(x, kit) for x in glob.glob(os.path.join(kit, "assets", "*")) if x.lower().endswith((".jpg", ".jpeg", ".png")))
    lines = txt.splitlines()
    P = {"copy": cp, "formats": ["social", "story", "a4"], "posters": [{
        "id": "main", "product_label": lines[0].title()[:60] if lines else "", "kicker": "",
        "headline": after("Tagline"), "sub": after("Headline"), "images": imgs[:1], "metrics": [], "benefits": [],
        "cta": "", "footnote": ""}]}
    json.dump(P, open(spec_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("draft written:", spec_path, "- fill kicker / metrics / benefits / cta with strings copied from", cp)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("kit"); ap.add_argument("--spec"); ap.add_argument("--formats"); ap.add_argument("--only"); ap.add_argument("--draft", action="store_true")
    a = ap.parse_args(); kit = os.path.abspath(a.kit); sp = a.spec or os.path.join(kit, "posters.json")
    if a.draft: draft(kit, sp); return
    S = json.load(open(sp, encoding="utf-8")); slug = kit_slug(kit)
    copy_txt = norm(open(os.path.join(kit, S["copy"]), encoding="utf-8").read())
    exempt = {norm(x) for x in [BRAND["closing_line"], CONTACT]}
    TERMS = terms_for(kit)
    od = os.path.join(kit, "out", "posters"); os.makedirs(od, exist_ok=True)
    fmts = (a.formats.split(",") if a.formats else S.get("formats", ["social", "story", "a4"]))
    for p in S["posters"]:
        if a.only and p["id"] != a.only: continue
        n0 = len(errors)
        labels = {m["l"] for m in p.get("metrics", [])}
        for s in strings(p):
            ns = norm(s).strip(" .;:")
            parts = [x.strip(" .;:") for x in re.split(r",\s*|;\s*|\s*\(|\)\s*", norm(s)) if x.strip(" .;:")] if s in labels else [ns]
            sent = [x.strip(" .;:") for x in re.split(r"(?<=[.!?])\s+", norm(s)) if x.strip(" .;:")]
            if ns not in exempt and ns not in copy_txt and not all(x in copy_txt for x in parts) and not all(x in copy_txt for x in sent):
                errors.append(f"{p['id']}: not in the copy pack: \"{s}\"")
            if PRICE.search(s): errors.append(f"{p['id']}: price word/sign: \"{s}\"")
            for t, rx in TERMS:
                if rx.search(s): errors.append(f"{p['id']}: never-publish term '{t}' in \"{s}\"")
        files = []
        for fmt in fmts:
            im = render(p, kit, fmt); base = os.path.join(od, f"{slug}-Poster-{p['id']}-{fmt}")
            im.save(base + ".png", optimize=True); files.append(os.path.basename(base) + ".png")
            if fmt == "a4": im.save(base + ".pdf", resolution=300); files.append(os.path.basename(base) + ".pdf")
            print("wrote", base + ".png", im.size)
        meta = {"poster": p["id"], "files": files, "texts": strings(p) + [CONTACT],
                "alt": f"{p.get('product_label') or p.get('kicker')} - {p['headline'].replace(chr(10), ' ')} - Southern Machinery",
                "source_copy": S["copy"], "errors": errors[n0:]}
        json.dump(meta, open(os.path.join(od, f"{slug}-Poster-{p['id']}.texts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for w in warns: print("  WARN", w)
    for e in errors: print("  ERROR", e)
    print("OK: posters passed text, price and never-publish gates - now look at every PNG" if not errors else f"{len(errors)} error(s)")
    sys.exit(1 if errors else 0)

if __name__ == "__main__":
    main()
