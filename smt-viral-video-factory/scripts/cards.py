"""Brand cards: logo_corner.png + card_end_<ID>.png (English-only CTA card with the video's own slogan).
Usage (inside batch dir): python3 <skill>/scripts/cards.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
from PIL import Image, ImageDraw, ImageFont
cfg = common.load("."); S = common.specs("."); B = cfg["brand"]
F = os.path.join(common.SKILL, "..", "smt-product-video-rebrand", "assets", "fonts")
if not os.path.isdir(F): F = cfg["fonts_dir"]
def font(n, sz): return ImageFont.truetype(os.path.join(F, n), sz)
TEAL, OLIVE, GRAY, WHITE = common.hex2rgb(B["teal"]), common.hex2rgb(B["olive"]), common.hex2rgb(B["gray"]), (255, 255, 255)
logo = Image.open(B["logo"]).convert("RGBA")
def ctext(d, y, t, f, fill): w = d.textlength(t, font=f); d.text(((1080 - w) / 2, y), t, font=f, fill=fill)
# corner logo on white rounded plate
s = Image.new("RGBA", (330, 110), (255, 255, 255, 235)); L = logo.resize((290, int(290 * logo.height / logo.width)))
s.alpha_composite(L, (20, (110 - L.height) // 2))
m = Image.new("L", s.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 329, 109], radius=22, fill=255)
s.putalpha(Image.composite(s.getchannel("A"), m, m)); s.save("logo_corner.png")
for v in S.V:
    im = Image.new("RGB", (1080, 1920), TEAL); d = ImageDraw.Draw(im)
    plate = Image.new("RGBA", (760, 240), (255, 255, 255, 255)); L = logo.resize((660, int(660 * logo.height / logo.width)))
    plate.alpha_composite(L, ((760 - L.width) // 2, (240 - L.height) // 2)); im.paste(plate, (160, 380), plate)
    d.rectangle([140, 680, 940, 688], fill=OLIVE)
    f = font("Inter-ExtraBold.ttf", 84); lines = []
    for sent in re.findall(r"[^.]+\.?", v["slogan"]):
        cur = ""
        for w in sent.strip().split():
            if cur and d.textlength(cur + " " + w, font=f) > 900: lines.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        if cur: lines.append(cur)
    y = 760
    for ln in lines: ctext(d, y, ln, f, WHITE); y += 104
    ctext(d, y + 30, v["title"][1], font("Inter-SemiBold.ttf", 42), (225, 245, 247))
    d.rounded_rectangle([110, 1250, 970, 1410], radius=40, fill=WHITE)
    ctext(d, 1265, "WhatsApp", font("Inter-SemiBold.ttf", 40), GRAY)
    ctext(d, 1315, B["whatsapp"], font("Inter-ExtraBold.ttf", 64), TEAL)
    ctext(d, 1470, B["web"], font("Inter-Bold.ttf", 64), WHITE)
    d.rectangle([140, 1590, 940, 1598], fill=OLIVE)
    ctext(d, 1630, B["footer"], font("Inter-Medium.ttf", 34), (220, 240, 242))
    im.save(f"card_end_{v['id']}.png")
print("cards:", len(S.V))
