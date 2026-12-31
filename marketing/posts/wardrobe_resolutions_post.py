"""'A few wardrobe resolutions' 6-slide carousel (1080x1440 each), from the merchant's chosen reference images.

The reference illustrations had their text and app overlays removed (LaMa inpainting) and their
backdrop recoloured to Kala Kari maroon (assets/wardrobe-resolutions/1-6.png). This script adds
new lines in Kala Kari's type (Cinzel / script / Cormorant capitals) in champagne gold, plus the logo.
Usage: python3 wardrobe_resolutions_post.py OUT_DIR
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A = os.path.join(HERE, "assets", "wardrobe-resolutions")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "wardrobe-resolutions")
os.makedirs(OUT, exist_ok=True)

W, H = 1080, 1440
GOLD = (238, 210, 156)
F = lambda n, s: ImageFont.truetype(os.path.join(FONTS, n), s)

def gold_logo(width, emblem_only=False):
    L = Image.open(LOGO).convert("RGBA"); L = L.crop(L.getbbox())
    if emblem_only:
        L = L.crop((0, 0, int(L.width * 0.215), L.height)); L = L.crop(L.getbbox())
    L = L.resize((width, int(L.height * width / L.width)), Image.LANCZOS)
    g = Image.new("RGBA", L.size, GOLD + (0,)); g.putalpha(L.split()[3]); return g

def tracked(d, xy, s, font, fill, track, anchor="l"):
    """draw letter-spaced text; anchor l / r / m on x."""
    ws = [font.getlength(c) for c in s]; tw = sum(ws) + track * (len(s) - 1)
    x, y = xy
    if anchor == "r": x -= tw
    elif anchor == "m": x -= tw / 2
    for c, w in zip(s, ws):
        d.text((x, y), c, font=font, fill=fill); x += w + track
    return tw

def shadowed(base, draw_fn):
    """draw text on its own layer, add a soft dark shadow for legibility, composite."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(layer))
    sh = Image.new("RGBA", base.size, (30, 6, 12, 0)); sh.putalpha(layer.split()[3].filter(ImageFilter.GaussianBlur(6)).point(lambda v: v * 0.55))
    base.alpha_composite(sh, (2, 3)); base.alpha_composite(layer)

BODY = F("cg700.ttf", 34)
LH = 40

def block(lines, x, y, anchor):
    def fn(d):
        for k, ln in enumerate(lines):
            tracked(d, (x, y + k * LH), ln, BODY, GOLD + (255,), 1.2, anchor)
    return fn

SLIDES = {
    2: [(["SKIP THE TRENDS THAT", "DON'T FEEL LIKE YOU."], 104, 112, "l"),
        (["WEAR WHAT MAKES YOUR HEART HAPPY", "AND LET THE TRENDS WAIT!"], 978, 1296, "r")],
    3: [(["ONE OUTFIT, ONE OUTING?", "NOT THIS YEAR."], 333, 190, "m"),
        (["STYLE IT A NEW WAY", "EVERY SINGLE TIME!"], 842, 1180, "m")],
    4: [(["THIS YEAR, WE'RE TRYING", "BRAND-NEW SILHOUETTES."], 70, 104, "l"),
        (["A LITTLE STYLE ADVENTURE", "NEVER HURT ANYONE!"], 980, 226, "r")],
    5: [(["SAVE ALL THE INSPIRATION YOU LIKE,", "THEN MAKE IT YOURS."], 104, 104, "l"),
        (["NO COPY-PASTE LOOKS", "THIS YEAR, PROMISE!"], 982, 212, "r")],
    6: [(["YOUR WARDROBE SHOULD FEEL LIKE YOU,", "NOT LIKE ANYONE ELSE."], 74, 100, "l"),
        (["PICK PIECES THAT LET YOUR", "OWN STYLE DO THE TALKING."], 982, 218, "r")],
}

for i in range(1, 7):
    img = Image.open(os.path.join(A, "%d.png" % i)).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    if i == 1:
        lg = gold_logo(250); img.alpha_composite(lg, (W // 2 - lg.width // 2, 58))
        def cover(d):
            tracked(d, (300, 178), "A FEW", F("cinzel600.ttf", 46), GOLD + (255,), 14)
            tracked(d, (W / 2, 318), "RESOLUTIONS", F("cinzel600.ttf", 92), GOLD + (255,), 3, "m")
            tracked(d, (W / 2, 448), "WE'RE ACTUALLY KEEPING IN 2027.", F("cg700.ttf", 36), GOLD + (255,), 2.5, "m")
        shadowed(img, cover)
        def script(d):
            d.text((W / 2 + 40, 300), "wardrobe", font=F("gv400.ttf", 150), fill=(246, 226, 178, 255), anchor="ms")
        shadowed(img, script)
    else:
        em = gold_logo(58, emblem_only=True); img.alpha_composite(em, (W - 40 - em.width, 34))
        for lines, x, y, anc in SLIDES[i]:
            shadowed(img, block(lines, x, y, anc))
        if i == 6:
            shadowed(img, lambda d: tracked(d, (982, 318), "SHOP AT KALAKARICREATIONS.COM", F("cinzel600.ttf", 24), (250, 236, 206, 255), 2, "r"))
    img.convert("RGB").save(os.path.join(OUT, "kalakari-wardrobe-resolutions-%d.jpg" % i), quality=95, subsampling=0)
print("wrote", OUT)
