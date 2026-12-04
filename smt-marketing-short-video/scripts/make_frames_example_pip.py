"""Branded 1080x1920 story frames for the PIP jumper wire marketing short (MoneyPrinterTurbo local materials)."""
import os, io, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = "/workspace/projects/7c69b11d-81d3-4f54-8779-4ac548544408"
B = P + "/work/brand"; PH = P + "/work/landing-pip/photos"; OUT = P + "/work/video-pip/frames"
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
NAVY, TEAL, WHITE, LIME = (10, 27, 51), (0, 168, 181), (255, 255, 255), (170, 214, 60)
F = lambda w, s: ImageFont.truetype(f"{B}/fonts/Mulish-{w}.ttf", s)
logo = Image.open(B + "/logo.png").convert("RGBA")

def web(u):
    return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())).convert("RGB")

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def frame(name, kicker, title, img, bullets=(), white_bg=False):
    c = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(c)
    try:
        circ = Image.open(B + "/circuit.png").convert("RGBA").resize((W, int(W * 0.6)))
        circ.putalpha(circ.getchannel("A").point(lambda a: a * 0.18)); c.paste(circ, (0, H - circ.size[1]), circ)
    except Exception: pass
    # header band with logo
    d.rectangle([0, 0, W, 170], fill=WHITE)
    lg = logo.copy(); lg.thumbnail((380, 110)); c.paste(lg, (60, (170 - lg.size[1]) // 2), lg)
    d.text((W - 60, 85), "smthelp.com", font=F("SemiBold", 34), fill=NAVY, anchor="rm")
    y = 240
    d.text((70, y), kicker.upper(), font=F("ExtraBold", 40), fill=TEAL); y += 70
    for ln in wrap(d, title, F("ExtraBold", 78), W - 140):
        d.text((70, y), ln, font=F("ExtraBold", 78), fill=WHITE); y += 92
    y += 30
    for b in bullets:
        d.ellipse([74, y + 22, 94, y + 42], fill=LIME)
        for i, ln in enumerate(wrap(d, b, F("SemiBold", 48), W - 200)):
            d.text((120, y), ln, font=F("SemiBold", 48), fill=WHITE); y += 60
        y += 16
    y += 24
    if img is not None:
        box_w, box_h = W - 120, min(640, 1480 - y)
        card = Image.new("RGB", (box_w, box_h), WHITE if white_bg else (18, 40, 70))
        im = img.copy(); im.thumbnail((box_w - 40, box_h - 40), Image.LANCZOS)
        card.paste(im, ((box_w - im.size[0]) // 2, (box_h - im.size[1]) // 2))
        m = Image.new("L", (box_w, box_h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, box_w, box_h], 28, fill=255)
        c.paste(card, (60, y), m)
    d.rectangle([0, H - 110, W, H], fill=TEAL)
    d.text((W // 2, H - 55), "info@smthelp.com  |  WhatsApp +86 136 0256 2576", font=F("Bold", 38), fill=WHITE, anchor="mm")
    c.save(f"{OUT}/{name}.jpg", quality=92)

ph = lambda f: Image.open(f"{PH}/{f}").convert("RGB")
nozzle = web("https://ph.smthelp.com/images/2026/11/08/southern-machinery-custom-smt-nozzle-gripper-jumper-wire-nozzle-20261107.webp")
frame("01", "THT jumper wires", "Still inserting jumper wires by hand after reflow?", ph("sjf1001-jumper-wire-feeder-on-smt-feeder-bank.jpg"), ["One extra station, one extra operator"])
frame("02", "Pin-in-paste (PIP)", "Place the jumper into printed paste on the SMT line", nozzle, ["Reflow it with every SMD in one pass"], white_bg=True)
frame("03", "SJF1001 Jumper Wire Feeder", "Straighten, cut and form - right at the pick-up point", ph("sjf1001-jumper-wire-feeder-render.jpg"), ["Tinned copper wire Ø0.5-1.2 mm", "Span 6-40 mm, lead 3-5 mm"])
frame("04", "Inside the feeder", "From coil to formed jumper", ph("sjf1001-jumper-wire-feeder-3d-structure.jpg"), ["No compressed air, one feeder slot"], white_bg=True)
frame("05", "Design rule 1", "Size the hole from the wire", None, ["IPC-7525 desirable PIP hole 0.75-1.25 mm", "IPC-2222 Level B: max lead + 0.20 mm", "Start window for Ø0.6 mm wire: 0.80-1.00 mm"])
frame("06", "Design rule 2", "Paste volume is arithmetic", None, ["Barrel solder from hole, wire and board thickness", "Stencil 0.15 / 0.20 mm, overprint under 4.0 mm"])
frame("07", "Design rule 3", "Lead length decides Class 3", None, ["Protrusion max 2.5 mm (Class 2), 1.5 mm (Class 3)", "On a 1.6 mm board: about 4.1 / 3.1 mm lead"])
frame("08", "Every value sourced", "Open points marked for samples", ph("sjf1001-jumper-wire-feeder-infographic.jpg"), ["Validate on samples before production"], white_bg=True)
frame("09", "THT Jumper Wire PIP Design Guideline", "Request the white paper", ph("sjf1001-jumper-wire-feeder-outline-dimensions.jpg"), ["Chinese, English and Japanese editions", "Email info@smthelp.com or WhatsApp us"], white_bg=True)
print(sorted(os.listdir(OUT)))

# Safe area: MoneyPrinterTurbo "zoom" motion crops ~5 % of each edge, so shrink every frame to 88 %
# and centre it on a navy canvas, keeping logo and contact bar visible throughout the zoom.
for f in sorted(os.listdir(OUT)):
    im = Image.open(f"{OUT}/{f}").convert("RGB"); s = 0.88
    small = im.resize((int(W * s), int(H * s)), Image.LANCZOS)
    bg = Image.new("RGB", (W, H), NAVY); bg.paste(small, ((W - small.size[0]) // 2, (H - small.size[1]) // 2))
    bg.save(f"{OUT}/{f}", quality=92)
