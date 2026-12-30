"""Instagram post (4:5): the Bow Bag Charm collection, ₹199 each.

All 8 charms (cut out from the product photo) hang from two satin ribbons on a sunlit blush wall,
with soft palm-leaf shadows and their own drop shadows. Left column: logo, "The Accessories Edit",
a big stacked BOW, "Bag Charms", tagline and a shop button. A kraft price tag hangs bottom right.
No offers on purpose.
Usage: python3 bow_charms_post.py [OUT.jpg]
"""
import math, os, sys, glob
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CH = os.path.join(ROOT, "marketing", "product-photos", "accessories-launch", "bow-charm-cutouts")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "bow-charms", "kalakari-bow-charms-post.jpg")

W, H = 1080, 1350
MAROON = (110, 38, 50); ROSE = (205, 92, 120); COCOA = (96, 58, 48); CREAM = (255, 250, 244)
S = 2   # supersample

@lru_cache(None)
def F(n, s): return ImageFont.truetype(n if "/" in n else os.path.join(FONTS, n), s)

def text_img(s, font, size, fill, track=0, rupee_scale=0.84):
    f = F(font, size); fr = F(RUPEE, int(size * rupee_scale)); asc, desc = f.getmetrics()
    w = int(sum((fr if c == "₹" else f).getlength(c) + track for c in s)) + 80
    im = Image.new("RGBA", (w, asc + desc + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 40
    for c in s:
        ff = fr if c == "₹" else f
        d.text((x, 40 + asc), c, font=ff, fill=fill + (255,), anchor="ls"); x += ff.getlength(c) + track
    return im.crop(im.getbbox())

def paste(img, sp, x, y, anchor="mm", rot=0):
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    ox = {"l": 0, "m": sp.width / 2, "r": sp.width}[anchor[0]]; oy = {"t": 0, "m": sp.height / 2, "b": sp.height}[anchor[1]]
    img.alpha_composite(sp, (int(x - ox), int(y - oy)))

def shadow_of(sp, blur, alpha, col=(90, 50, 40)):
    a = np.array(sp)[..., 3].astype(np.float32) * alpha
    sh = np.zeros((sp.height, sp.width, 4), np.uint8); sh[..., :3] = col; sh[..., 3] = a.astype(np.uint8)
    pad = int(blur * 3); big = Image.new("RGBA", (sp.width + 2 * pad, sp.height + 2 * pad), (0, 0, 0, 0))
    big.alpha_composite(Image.fromarray(sh), (pad, pad))
    return big.filter(ImageFilter.GaussianBlur(blur)), pad

# ------------------------------------------------------------------ wall
def wall():
    Wd, Hd = W * S, H * S
    yy, xx = np.mgrid[0:Hd, 0:Wd].astype(np.float32)
    base = np.array((243, 226, 216), np.float32); warm = np.array((252, 240, 230), np.float32); deep = np.array((226, 200, 188), np.float32)
    light = np.exp(-(((xx - Wd * 0.18) / (Wd * 0.75)) ** 2 + ((yy - Hd * 0.12) / (Hd * 0.7)) ** 2))
    rgb = base * (1 - light[..., None]) + warm * light[..., None]
    v = np.clip(((yy / Hd) - 0.55) / 0.45, 0, 1) * 0.5
    rgb = rgb * (1 - v[..., None]) + deep * v[..., None]
    # palm-leaf shadows falling from the top-right
    sh = Image.new("L", (Wd, Hd), 0); d = ImageDraw.Draw(sh); rng = np.random.default_rng(7)
    for (sx, sy, ang0, length) in ((Wd * 1.04, -Hd * 0.04, 205, Hd * 0.62), (Wd * 0.80, -Hd * 0.08, 245, Hd * 0.55), (Wd * 1.08, Hd * 0.30, 190, Hd * 0.50), (Wd * 1.06, Hd * 0.62, 175, Hd * 0.40)):
        for i in range(30):    # leaflets along a curved midrib
            u = i / 30; a = math.radians(ang0 + 18 * u)
            px, py = sx + math.cos(a) * length * u, sy - math.sin(a) * length * u * -1
            for side in (-1, 1):
                la = a + side * math.radians(55 + 10 * rng.random())
                ll = length * (0.30 - 0.18 * u) * (0.8 + 0.4 * rng.random())
                ex, ey = px + math.cos(la) * ll, py + math.sin(la) * ll
                wdt = ll * 0.09
                nx, ny = -(ey - py) / ll * wdt, (ex - px) / ll * wdt
                d.polygon([(px, py), ((px + ex) / 2 + nx, (py + ey) / 2 + ny), (ex, ey), ((px + ex) / 2 - nx, (py + ey) / 2 - ny)], fill=255)
    sh = np.array(sh.filter(ImageFilter.GaussianBlur(8 * S))).astype(np.float32) / 255
    rgb *= (1 - 0.20 * sh)[..., None]
    rgb += np.random.default_rng(1).normal(0, 1.6, rgb.shape[:2] + (1,))
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")

# ------------------------------------------------------------------ ribbon
def ribbon_y(x, x0, y0, x1, y1, sag):
    u = (x - x0) / (x1 - x0); return y0 + (y1 - y0) * u + sag * 4 * u * (1 - u)

def draw_ribbon(img, x0, y0, x1, y1, sag, width=34 * 2):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    pts = [(x, ribbon_y(x, x0, y0, x1, y1, sag)) for x in np.linspace(x0, x1, 140)]
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).line([(x + 10 * S, y + 16 * S) for x, y in pts], fill=(110, 60, 50, 70), width=width)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9 * S)))
    n = 18   # satin: dark edges, bright band just above centre
    for i in range(n):
        o = (i + 0.5) / n - 0.5
        lum = 0.80 + 0.30 * math.exp(-((o + 0.12) / 0.16) ** 2) - 0.22 * (abs(o) / 0.5) ** 3
        col = tuple(int(min(255, c * lum)) for c in (214, 140, 152))
        d.line([(x, y + o * width) for x, y in pts], fill=col + (255,), width=int(width / n) + 2, joint="curve")
    img.alpha_composite(lay)
    # brass push-pin holding the left end
    px, py = x0 + 6 * S, y0
    pin = Image.new("RGBA", (60 * S, 60 * S), (0, 0, 0, 0)); pd = ImageDraw.Draw(pin)
    pd.ellipse((10 * S, 10 * S, 50 * S, 50 * S), fill=(176, 132, 58, 255))
    pd.ellipse((16 * S, 14 * S, 40 * S, 38 * S), fill=(222, 186, 108, 255))
    pd.ellipse((20 * S, 17 * S, 29 * S, 26 * S), fill=(255, 240, 200, 255))
    s2, pad = shadow_of(pin, 4 * S, 0.5); img.alpha_composite(s2, (int(px - 30 * S - pad + 6 * S), int(py - 30 * S - pad + 9 * S)))
    img.alpha_composite(pin, (int(px - 30 * S), int(py - 30 * S)))

def hang(img, path, x, ribbon, h_px, rot):
    sp = Image.open(path).convert("RGBA")
    a = np.array(sp)[..., 3]; ys, xs = np.nonzero(a > 100)
    top_x = xs[ys < ys.min() + 6].mean()            # where the cord loop crosses the ribbon
    k = h_px * S / sp.height
    sp = sp.resize((int(sp.width * k), int(sp.height * k)), Image.LANCZOS)
    tx, ty = top_x * k, ys.min() * k
    # rotate about the hanging point
    big = Image.new("RGBA", (sp.width * 3, sp.height * 3), (0, 0, 0, 0)); big.alpha_composite(sp, (int(sp.width * 1.5 - tx), int(sp.height * 1.5 - ty)))
    big = big.rotate(rot, resample=Image.BICUBIC, center=(sp.width * 1.5, sp.height * 1.5))
    hx, hy = x * S, ribbon(x * S) - 9 * S
    s2, pad = shadow_of(big, 9 * S, 0.40)
    img.alpha_composite(s2, (int(hx - sp.width * 1.5 - pad + 16 * S), int(hy - sp.height * 1.5 - pad + 24 * S)))
    img.alpha_composite(big, (int(hx - sp.width * 1.5), int(hy - sp.height * 1.5)))

# ------------------------------------------------------------------ price tag
def price_tag():
    tw, th = 300 * S, 380 * S
    t = Image.new("RGBA", (tw + 40 * S, th + 40 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(t); o = 20 * S
    poly = [(o + 60 * S, o), (o + tw - 60 * S, o), (o + tw, o + 70 * S), (o + tw, o + th), (o, o + th), (o, o + 70 * S)]
    d.polygon(poly, fill=(212, 178, 136, 255))
    arr = np.array(t).astype(np.float32)   # kraft fibre texture
    noise = np.random.default_rng(5).normal(0, 7, arr.shape[:2])
    arr[..., :3] += noise[..., None] * (arr[..., 3:4] > 0); t = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(t)
    inner = [(x + (12 * S if x < tw / 2 + o else -12 * S), y + (12 * S if y < th / 2 + o else -12 * S)) for x, y in poly]
    d.line(inner + [inner[0]], fill=(255, 248, 236, 200), width=2 * S)
    d.ellipse((o + tw / 2 - 18 * S, o + 34 * S, o + tw / 2 + 18 * S, o + 70 * S), fill=(245, 236, 222, 255), outline=(170, 136, 96, 255), width=3 * S)
    paste(t, text_img("only", "cv700.ttf", 58 * S, ROSE), o + tw / 2, o + 128 * S)
    paste(t, text_img("₹199", "pf700.ttf", 128 * S, MAROON), o + tw / 2, o + 225 * S)
    paste(t, text_img("EACH", "mo700.ttf", 26 * S, COCOA, 9 * S), o + tw / 2, o + 312 * S)
    return t, (o + tw / 2, o + 52 * S)

def main():
    img = wall()
    R1 = (500 * S, 112 * S, 1110 * S, 142 * S, 44 * S)
    R2 = (500 * S, 545 * S, 1110 * S, 572 * S, 38 * S)
    draw_ribbon(img, *R1); draw_ribbon(img, *R2)
    files = sorted(glob.glob(os.path.join(CH, "ch_*.png")))
    r1 = lambda x: ribbon_y(x, *R1); r2 = lambda x: ribbon_y(x, *R2)
    xs = [570, 700, 830, 950]; rots = [3, -2.5, 2, -3]; hs = [345, 330, 338, 330]
    for i in range(4): hang(img, files[i], xs[i], r1, hs[i], rots[i])
    # price tag hangs on its twine from the lower ribbon, behind the charms
    tag, (ex, ey) = price_tag()
    tag = tag.resize((int(tag.width * 0.82), int(tag.height * 0.82)), Image.LANCZOS); ex *= 0.82; ey *= 0.82
    tx, ty, trot = 905 * S, 1090 * S, -6
    a = math.radians(trot)
    eye = (tx + (ex - tag.width / 2) * math.cos(a) + (ey - tag.height / 2) * math.sin(a),
           ty - (ex - tag.width / 2) * math.sin(a) + (ey - tag.height / 2) * math.cos(a))
    knot = (eye[0] + 18 * S, r2(eye[0] + 18 * S))
    d = ImageDraw.Draw(img)
    d.line([knot, eye], fill=(150, 112, 70, 255), width=3 * S)
    tr = tag.rotate(trot, resample=Image.BICUBIC, expand=True)
    s2, pad = shadow_of(tr, 10 * S, 0.40); img.alpha_composite(s2, (int(tx - tr.width / 2 - pad + 16 * S), int(ty - tr.height / 2 - pad + 24 * S)))
    paste(img, tr, tx, ty)
    for i, x in enumerate([552, 676, 800, 900]): hang(img, files[4 + i], x, r2, 325, -rots[i])
    # ---------------- left column
    lg = Image.open(LOGO).convert("RGBA"); lg = lg.crop(lg.getbbox()); lg = lg.resize((330 * S, int(lg.height * 330 * S / lg.width)), Image.LANCZOS)
    paste(img, lg, 60 * S, 70 * S, "lt")
    chip = text_img("The Accessories Edit", "cg600i.ttf", 44 * S, COCOA)
    cb = Image.new("RGBA", (chip.width + 48 * S, chip.height + 26 * S), (0, 0, 0, 0))
    ImageDraw.Draw(cb).rounded_rectangle((0, 0, cb.width - 1, cb.height - 1), radius=8 * S, fill=(232, 212, 200, 255)); cb.alpha_composite(chip, (24 * S, 13 * S))
    paste(img, cb, 60 * S, 205 * S, "lt")
    for k, ch in enumerate("BOW"):
        paste(img, text_img(ch, "pf700.ttf", 222 * S, MAROON), 62 * S, (290 + k * 190) * S, "lt")
    paste(img, text_img("Bag Charms", "ds700.ttf", 112 * S, ROSE), 58 * S, 860 * S, "lt", rot=4)
    paste(img, text_img("Tie a little sparkle", "cv700.ttf", 52 * S, COCOA), 66 * S, 995 * S, "lt")
    paste(img, text_img("on everything!", "cv700.ttf", 52 * S, COCOA), 66 * S, 1052 * S, "lt")
    d = ImageDraw.Draw(img)   # hand-drawn heart after the tagline
    hx, hy, r = 385 * S, 1075 * S, 19 * S
    pts = [(hx + r * 16 * math.sin(t) ** 3 / 17, hy - r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17) for t in np.linspace(0, 2 * math.pi, 50)]
    d.line(pts, fill=ROSE + (255,), width=4 * S, joint="curve")
    d.line([(66 * S, 1132 * S), (150 * S, 1132 * S)], fill=COCOA + (255,), width=3 * S)
    btn = text_img("SHOP BOW CHARMS", "mo700.ttf", 28 * S, CREAM, 3 * S)
    bb = Image.new("RGBA", (btn.width + 110 * S, btn.height + 36 * S), MAROON + (255,)); bb.alpha_composite(btn, (28 * S, 18 * S))
    bd = ImageDraw.Draw(bb); ax0, ay = btn.width + 46 * S, bb.height / 2
    bd.line([(ax0, ay), (ax0 + 36 * S, ay)], fill=CREAM + (255,), width=3 * S)
    bd.line([(ax0 + 24 * S, ay - 10 * S), (ax0 + 37 * S, ay), (ax0 + 24 * S, ay + 10 * S)], fill=CREAM + (255,), width=3 * S)
    paste(img, bb, 62 * S, 1160 * S, "lt")
    # colour dots under the price tag
    cols = [(60, 160, 220), (214, 40, 40), (120, 74, 40), (186, 160, 220), (244, 170, 190), (30, 120, 70), (232, 30, 110), (246, 214, 40)]
    paste(img, text_img("PICK YOUR COLOUR", "mo700.ttf", 19 * S, COCOA, 5 * S), 66 * S, 1268 * S, "lm")
    for i, c in enumerate(cols):
        x = (78 + i * 34) * S; d.ellipse((x - 12 * S, 1303 * S - 12 * S, x + 12 * S, 1303 * S + 12 * S), fill=c + (255,), outline=(255, 255, 255, 255), width=3 * S)
    paste(img, text_img("kalakaricreations.com", "mo700.ttf", 20 * S, COCOA, 3 * S), 905 * S, 1318 * S)
    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
    out.save(OUT, quality=95); print("wrote", OUT)

if __name__ == "__main__":
    main()
