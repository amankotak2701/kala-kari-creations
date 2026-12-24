"""'2027 is looking Chikan-perfect': 5-slide Instagram carousel (4:5) for the Lucknowi Chikankari
Cotton Short Kurti in its three colours: Coral Pink, Fuchsia Pink and Navy Blue.

Scrapbook style: a soft mint watercolour wash, gingham in each shade, scalloped awning bands,
white photo frames, washi tape and round embroidery close-ups.
  1  cover: the three shades side by side in one big frame, "2027 is looking / Chikan-perfect."
  2  Coral Pink    3  Fuchsia Pink    4  Navy Blue   (split: gingham + framed photo | full photo)
  5  "Which shade is yours?" with three polaroids, price, pants pairing and website

Usage: python3 three_shades_carousel.py OUT_DIR   (fonts from $KK_FONTS)
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PH = os.path.join(ROOT, "marketing", "product-photos", "chikankari-three-shades")
LOGO = os.path.join(ROOT, "brand", "logo")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "chikankari-three-shades")
os.makedirs(OUT, exist_ok=True)

W, H = 1080, 1350
INK = (38, 40, 62)
CREAM = (251, 247, 240)
MINT = (199, 226, 216)
MAROON = (117, 44, 57)
MUTED = (110, 104, 110)
SHADES = {
    "coral":   dict(name="Coral Pink",   main=(226, 112, 104), light=(250, 214, 204), sizes="S · M"),
    "fuchsia": dict(name="Fuchsia Pink", main=(206, 52, 112),  light=(247, 203, 221), sizes="S · M · L · 2XL"),
    "navy":    dict(name="Navy Blue",    main=(36, 50, 102),   light=(206, 214, 236), sizes="L · 3XL"),
}
PRICE = "1,499"

def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def photo(name): return Image.open(os.path.join(PH, name + ".jpg")).convert("RGB")

def cover_crop(im, w, h, fx=0.5, fy=0.5):
    sc = max(w / im.width, h / im.height)
    im = im.resize((math.ceil(im.width * sc), math.ceil(im.height * sc)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))

def shadow(img, box, radius=26, alpha=70, off=(0, 14)):
    x0, y0, x1, y1 = box
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rectangle((x0 + off[0], y0 + off[1], x1 + off[0], y1 + off[1]), fill=alpha)
    sh = Image.new("RGBA", img.size, (60, 40, 50, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(radius)))
    img.alpha_composite(sh)

def watercolour(w, h, base, seed=3):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (h // 8 + 2, w // 8 + 2)).astype(np.float32)
    n = np.array(Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(18)), np.float32) / 255
    n2 = rng.normal(0, 1, (h // 40 + 2, w // 40 + 2)).astype(np.float32)
    n2 = np.array(Image.fromarray(((n2 - n2.min()) / (n2.max() - n2.min()) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    t = (0.6 * n + 0.4 * n2)[..., None]
    b = np.array(base, np.float32)
    arr = b * (0.9 + 0.2 * t) + rng.normal(0, 2.2, (h, w, 3))
    # pale speckles like paint spatter
    for _ in range(140):
        x, y, r = rng.integers(5, w - 5), rng.integers(5, h - 5), rng.uniform(1, 3.5)
        yy, xx = np.ogrid[max(0, int(y - 4)):int(y + 4), max(0, int(x - 4)):int(x + 4)]
        mk = (xx - x) ** 2 + (yy - y) ** 2 <= r * r
        arr[max(0, int(y - 4)):int(y + 4), max(0, int(x - 4)):int(x + 4)][mk] = np.minimum(255, b + 30)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

def gingham(w, h, col, sq=46):
    c = np.array(col, np.float32); white = np.array((255, 255, 255), np.float32)
    y, x = np.mgrid[0:h, 0:w]
    a = ((x // sq) % 2 == 0).astype(np.float32); b = ((y // sq) % 2 == 0).astype(np.float32)
    k = (0.38 * a + 0.38 * b)[..., None]          # stripes cross: both -> darkest square
    k = np.where((a * b)[..., None] > 0, 0.95, k)
    arr = white * (1 - k) + c * k
    arr += np.random.default_rng(2).normal(0, 2.0, arr.shape)   # woven feel
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

def scallops(w, h, c1, c2, down=True, bg=(255, 255, 255)):
    s = 3; im = Image.new("RGBA", (w * s, h * s), bg + (255,)); d = ImageDraw.Draw(im)
    r = h * s * 0.62; n = int(w * s / (2 * r)) + 2
    for i in range(n):
        cx = r + i * 2 * r - r * 0.25
        col = c1 if i % 2 == 0 else c2
        if down:
            d.rectangle((cx - r, 0, cx + r, h * s * 0.38), fill=col)
            d.ellipse((cx - r, h * s * 0.38 - r, cx + r, h * s * 0.38 + r), fill=col)
        else:
            d.rectangle((cx - r, h * s * 0.62, cx + r, h * s), fill=col)
            d.ellipse((cx - r, h * s * 0.62 - r, cx + r, h * s * 0.62 + r), fill=col)
    return im.resize((w, h), Image.LANCZOS)

def tape(img, cx, cy, w, h, ang, col):
    t = Image.new("RGBA", (w, h), col + (150,))
    d = ImageDraw.Draw(t)
    for x in range(0, w, 6): d.line((x, 0, x, h), fill=(255, 255, 255, 25))
    # torn ends
    m = Image.new("L", (w, h), 255); md = ImageDraw.Draw(m); rng = np.random.default_rng(int(cx + cy))
    for y in range(0, h, 5):
        md.rectangle((0, y, int(rng.integers(0, 7)), y + 5), fill=0)
        md.rectangle((w - int(rng.integers(0, 7)), y, w, y + 5), fill=0)
    a = np.array(t); a[..., 3] = (a[..., 3].astype(np.float32) * np.array(m) / 255).astype(np.uint8)
    t = Image.fromarray(a).rotate(ang, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))

def circle_inset(img, src, cx, cy, r, ring=12):
    c = cover_crop(src, 2 * r, 2 * r, 0.5, 0.32)
    m = Image.new("L", (8 * r, 8 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 8 * r - 1, 8 * r - 1), fill=255)
    m = m.resize((2 * r, 2 * r), Image.LANCZOS)
    R = r + ring
    shadow(img, (cx - R + 10, cy - R + 10, cx + R - 10, cy + R - 10), 22, 80, (0, 10))
    ringim = Image.new("L", (8 * R, 8 * R), 0); ImageDraw.Draw(ringim).ellipse((0, 0, 8 * R - 1, 8 * R - 1), fill=255)
    ringim = ringim.resize((2 * R, 2 * R), Image.LANCZOS)
    img.paste((255, 255, 255, 255), (cx - R, cy - R), ringim)
    img.paste(c, (cx - r, cy - r), m)

def text_c(d, xy, s, f, fill, anchor="mm", spacing=0):
    if spacing:
        tw = sum(f.getlength(ch) for ch in s) + spacing * (len(s) - 1)
        x = xy[0] - tw / 2 if anchor[0] == "m" else xy[0]
        for ch in s:
            d.text((x, xy[1]), ch, font=f, fill=fill, anchor="l" + anchor[1]); x += f.getlength(ch) + spacing
    else:
        d.text(xy, s, font=f, fill=fill, anchor=anchor)

def price_pill(img, cx, cy, col, label=None, scale=1.0):
    fr = ImageFont.truetype(RUPEE, int(34 * scale)); fp = F("cg700.ttf", int(46 * scale))
    t = PRICE; tw = fr.getlength("₹") + 4 + fp.getlength(t)
    pw, ph = int(tw + 64 * scale), int(70 * scale)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2), radius=ph / 2, fill=col)
    x = cx - tw / 2
    d.text((x, cy + 2), "₹", font=fr, fill=(255, 255, 255), anchor="lm"); x += fr.getlength("₹") + 4
    d.text((x, cy), t, font=fp, fill=(255, 255, 255), anchor="lm")

def logo(img, name, cx, cy, w):
    lg = Image.open(os.path.join(LOGO, name)).convert("RGBA"); lg = lg.crop(lg.getbbox())
    lg = lg.resize((w, int(w * lg.height / lg.width)), Image.LANCZOS)
    img.alpha_composite(lg, (int(cx - lg.width / 2), int(cy - lg.height / 2)))

# ------------------------------------------------------------------ slide 1: cover
def slide_cover():
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    img.alpha_composite(watercolour(640, 820, MINT), (0, 0))
    img.alpha_composite(gingham(640, 560, SHADES["coral"]["light"], 44), (0, 820))
    # lattice tile block, a nod to Lucknow's jaali screens
    tile = Image.new("RGBA", (230, 420), (236, 222, 200, 255)); td = ImageDraw.Draw(tile)
    for k in range(-10, 20):
        td.line((k * 46, 0, k * 46 + 420, 420), fill=(214, 194, 166), width=5)
        td.line((k * 46 + 420, 0, k * 46, 420), fill=(214, 194, 166), width=5)
    img.alpha_composite(tile, (0, 610))
    # right column: the navy chikankari itself as the texture
    emb = cover_crop(photo("navy-embroidery"), 440, H, 0.5, 0.4).convert("RGBA")
    img.alpha_composite(emb, (640, 0))
    # big white frame with the three shades side by side
    fx0, fy0, fx1, fy1 = 120, 250, 900, 1180
    shadow(img, (fx0, fy0, fx1, fy1), 30, 95, (8, 18))
    d = ImageDraw.Draw(img); d.rectangle((fx0, fy0, fx1, fy1), fill=(255, 255, 255))
    px0, py0, px1, py1 = fx0 + 30, fy0 + 30, fx1 - 30, fy1 - 170
    sw = (px1 - px0 - 2 * 8) // 3
    for i, (k, fxp) in enumerate((("coral-front", 0.5), ("fuchsia-front", 0.5), ("navy-front", 0.5))):
        strip = cover_crop(photo(k), sw, py1 - py0, fxp, 0.15)
        img.paste(strip, (px0 + i * (sw + 8), py0))
    text_c(d, ((fx0 + fx1) / 2, fy1 - 100), "Chikan-perfect.", F("pf700i.ttf", 78), INK)
    text_c(d, ((fx0 + fx1) / 2, fy1 - 40), "CORAL  ·  FUCHSIA  ·  NAVY", F("in500.ttf", 24), MUTED, spacing=4)
    tape(img, fx0 + 40, fy0 + 6, 170, 46, 28, (240, 190, 170))
    tape(img, fx1 - 30, fy0 + 10, 170, 46, -32, (180, 214, 200))
    # headline
    f1 = F("pf700i.ttf", 104)
    d.text((70, 120), "2027", font=f1, fill=INK, anchor="ls")
    d.text((70, 214), "is looking", font=F("pf700i.ttf", 84), fill=INK, anchor="ls")
    # sparkle doodles next to the year
    for (sx, sy, sr) in ((330, 64, 16), (368, 104, 9)):
        pts = [(sx + (sr if j % 2 == 0 else sr * 0.3) * math.sin(j * math.pi / 4),
                sy - (sr if j % 2 == 0 else sr * 0.3) * math.cos(j * math.pi / 4)) for j in range(8)]
        d.polygon(pts, fill=(222, 120, 110))
    # small detail circle + badge
    circle_inset(img, photo("fuchsia-embroidery"), 905, 1040, 105)
    bd = ImageDraw.Draw(img)
    bd.rounded_rectangle((690, 1210, 1040, 1270), radius=30, fill=(255, 255, 255, 235))
    text_c(bd, (850, 1241), "SWIPE FOR ALL 3", F("in500.ttf", 24), INK, spacing=2)
    bd.line((975, 1241, 1010, 1241), fill=INK, width=3)
    bd.polygon([(1012, 1241), (1000, 1233), (1000, 1249)], fill=INK)
    logo(img, "kalakari-logo-horizontal-maroon-flat.png", 290, 1272, 300)
    return img

# ------------------------------------------------------------------ slides 2-4: one shade each
def slide_shade(key, no, full, framed, closeup, photo_right=True, fx=0.5):
    s = SHADES[key]
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    px = 540 if photo_right else 0; lx = 0 if photo_right else 540
    img.alpha_composite(cover_crop(photo(full), 540, H, fx, 0.5).convert("RGBA"), (px, 0))
    # left/right panel: scallops, white bands, gingham
    img.alpha_composite(scallops(540, 92, s["main"], s["light"], True), (lx, 0))
    img.alpha_composite(gingham(540, 930, s["light"], 40), (lx, 230))
    img.alpha_composite(scallops(540, 92, s["main"], s["light"], False), (lx, H - 92))
    d = ImageDraw.Draw(img)
    text_c(d, (lx + 270, 150), "SHADE %02d / 03" % no, F("cinzel600.ttf", 30), s["main"], spacing=4)
    text_c(d, (lx + 270, 196), s["name"], F("pf700i.ttf", 44), INK)
    # framed photo, slightly tilted, taped on
    fw, fh = 400, 520
    fr = Image.new("RGBA", (fw, fh + 70), (255, 255, 255, 255))
    fr.paste(cover_crop(photo(framed), fw - 36, fh - 36, 0.5, 0.35), (18, 18))
    fd = ImageDraw.Draw(fr)
    text_c(fd, (fw / 2, fh + 28), "chai & chikan", F("pf700i.ttf", 36), MUTED)
    ang = -3 if photo_right else 3
    fr = fr.rotate(ang, resample=Image.BICUBIC, expand=True)
    cx, cy = lx + 270, 640
    shadow(img, (cx - fw / 2, cy - fh / 2 - 35, cx + fw / 2, cy + fh / 2 + 35), 22, 90, (6, 14))
    img.alpha_composite(fr, (int(cx - fr.width / 2), int(cy - fr.height / 2)))
    tape(img, cx, cy - fh / 2 - 40, 150, 44, 4 if photo_right else -4, s["light"] if key == "navy" else (255, 236, 200))
    # embroidery close-up bubble overlapping the frame corner
    circle_inset(img, photo(closeup), int(lx + (452 if photo_right else 88)), 430, 86)
    # info card at the bottom of the gingham
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((lx + 50, 1020, lx + 490, 1150), radius=22, fill=(255, 255, 255, 245))
    text_c(d, (lx + 270, 1056), "HAND-EMBROIDERED · PURE COTTON", F("in500.ttf", 20), MUTED, spacing=2)
    text_c(d, (lx + 270, 1100), "Sizes  " + s["sizes"], F("cg700.ttf", 40), INK)
    price_pill(img, lx + 270, 1196, s["main"], scale=0.9)
    # small brand mark on the photo
    logo(img, "kalakari-logo-horizontal-inverse.png", px + 270, H - 70, 260)
    return img

# ------------------------------------------------------------------ slide 5: pick your shade
def slide_end():
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    img.alpha_composite(watercolour(W, 520, MINT, 9), (0, 0))
    img.alpha_composite(scallops(W, 70, (170, 206, 192), (214, 234, 226), False, CREAM), (0, 480))
    d = ImageDraw.Draw(img)
    text_c(d, (W / 2, 120), "Which shade", F("pf700i.ttf", 96), INK)
    text_c(d, (W / 2, 222), "is yours?", F("pf700i.ttf", 96), INK)
    text_c(d, (W / 2, 312), "LUCKNOWI CHIKANKARI SHORT KURTI · HAND-EMBROIDERED COTTON", F("in500.ttf", 21), MUTED, spacing=2)
    keys = [("coral", "coral-pose", -6, 190), ("fuchsia", "fuchsia-pose", 0, 540), ("navy", "navy-pose", 6, 890)]
    for k, ph, ang, cx in keys:
        s = SHADES[k]; pw, phh = 300, 400
        pol = Image.new("RGBA", (pw, phh + 110), (255, 255, 255, 255))
        pol.paste(cover_crop(photo(ph), pw - 28, phh - 14, 0.5, 0.25), (14, 14))
        pd = ImageDraw.Draw(pol)
        text_c(pd, (pw / 2, phh + 40), s["name"], F("pf700i.ttf", 38), INK)
        text_c(pd, (pw / 2, phh + 84), s["sizes"], F("in500.ttf", 22), s["main"], spacing=1)
        pol = pol.rotate(ang, resample=Image.BICUBIC, expand=True)
        cy = 690 + (24 if k == "fuchsia" else 0)
        shadow(img, (cx - pw / 2, cy - (phh + 110) / 2, cx + pw / 2, cy + (phh + 110) / 2), 20, 90, (4, 14))
        img.alpha_composite(pol, (int(cx - pol.width / 2), int(cy - pol.height / 2)))
        tape(img, cx, cy - (phh + 110) / 2 - 2, 120, 38, -ang * 1.5, s["light"])
    d = ImageDraw.Draw(img)
    price_pill(img, W / 2, 1012, MAROON)
    fa, fb = F("cg600i.ttf", 34), ImageFont.truetype(RUPEE, 24)
    t1, t2 = "Pair it with our White Mul Cotton Relaxed Pants  ·  ", "499"
    tw = fa.getlength(t1) + fb.getlength("₹") + 3 + fa.getlength(t2); x = W / 2 - tw / 2
    d.text((x, 1076), t1, font=fa, fill=MUTED, anchor="lm"); x += fa.getlength(t1)
    d.text((x, 1078), "₹", font=fb, fill=MUTED, anchor="lm"); x += fb.getlength("₹") + 3
    d.text((x, 1076), t2, font=fa, fill=MUTED, anchor="lm")
    d.rounded_rectangle((W / 2 - 330, 1124, W / 2 + 330, 1210), radius=43, fill=INK)
    text_c(d, (W / 2, 1167), "kalakaricreations.com", F("cg700.ttf", 48), (255, 255, 255))
    logo(img, "kalakari-logo-horizontal.png", W / 2, 1284, 330)
    return img

def main():
    slides = [
        slide_cover(),
        slide_shade("coral", 1, "coral-front", "coral-seated-chai", "coral-embroidery", True),
        slide_shade("fuchsia", 2, "fuchsia-pose", "fuchsia-seated-chai", "fuchsia-embroidery", False),
        slide_shade("navy", 3, "navy-front", "navy-seated-chai", "navy-embroidery", True),
        slide_end(),
    ]
    names = ["1-cover", "2-coral-pink", "3-fuchsia-pink", "4-navy-blue", "5-which-shade"]
    for im, n in zip(slides, names):
        im.convert("RGB").save(os.path.join(OUT, "slide-%s.jpg" % n), quality=94)
    print("wrote", len(slides), "slides to", OUT)

if __name__ == "__main__":
    main()
