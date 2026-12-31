"""'Rare Threads, Rare Finds' Instagram post (1080x1350), inspired by the merchant's hang-tag reference.

Large close-up of the Denim Floral Embroidered Balloon Sleeve Top (cropped at the chin) on a soft studio
backdrop, two kraft-edged hang tags on strings holding full-length and back-view shots, serif headline,
product name and the Kala Kari logo. Garment colours are untouched (cut-outs of the product photos).
Usage: python3 rare_finds_denim_post.py OUT.jpg
"""
import math, os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A = os.path.join(HERE, "assets", "rare-finds-denim")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-post-rare-finds-denim.jpg")

W, H = 1080, 1350
INK = (42, 60, 104)          # deep denim navy for type
KRAFT = (152, 140, 122)
F = lambda n, s: ImageFont.truetype(os.path.join(FONTS, n), s)

def load(name):
    return Image.open(os.path.join(A, name)).convert("RGBA")

# ---------------------------------------------------------------- backdrop
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
bg = np.array((236, 235, 233), np.float32) * (1 - 0.035 * (yy / H))[..., None]
bg *= (1 - 0.06 * (((xx - W * 0.62) / W) ** 2 + ((yy - H * 0.45) / H) ** 2))[..., None]
bg += cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8)[..., None] * 1.4
canvas = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")

# ---------------------------------------------------------------- hero close-up
main = load("main-front.png")
main = main.crop((0, 392, main.width, main.height))                # chin down to upper thigh
k = 1395 / main.height
main = main.resize((int(main.width * k), int(main.height * k)), Image.LANCZOS)
mx, my = int(355 - main.width / 2), -10
al = np.zeros((H, W), np.float32)
sub = np.array(main)[..., 3] / 255.0
x0, y0 = max(0, mx), max(0, my); x1, y1 = min(W, mx + main.width), min(H, my + main.height)
al[y0:y1, x0:x1] = sub[y0 - my:y1 - my, x0 - mx:x1 - mx]
sh = cv2.GaussianBlur(np.roll(al, 22, 1), (0, 0), 26) * 0.22               # soft studio shadow to the right
shadow = Image.fromarray(np.dstack([np.full((H, W, 3), (70, 66, 62), np.uint8), (sh * 255).astype(np.uint8)]))
canvas.alpha_composite(shadow)
canvas.alpha_composite(main, (mx, my))

# ---------------------------------------------------------------- hang tags
def tag(photo, w, h, angle):
    ss = 2; Wt, Ht = w * ss, h * ss
    t = Image.new("RGBA", (Wt, Ht), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    ch = int(Ht * 0.16); cw = int(Wt * 0.24)
    outer = [(cw, 0), (Wt - cw, 0), (Wt - 1, ch), (Wt - 1, Ht - 1), (0, Ht - 1), (0, ch)]
    d.polygon(outer, fill=KRAFT + (255,))
    b = 13 * ss
    inner = [(cw + b * 0.45, b), (Wt - cw - b * 0.45, b), (Wt - 1 - b, ch + b * 0.55), (Wt - 1 - b, Ht - 1 - b), (b, Ht - 1 - b), (b, ch + b * 0.55)]
    d.polygon(inner, fill=(249, 249, 247, 255))
    # photo, fitted inside the white area below the hole
    ix0, iy0, ix1, iy1 = b + 14 * ss, ch + 52 * ss, Wt - b - 14 * ss, Ht - b - 18 * ss
    p = photo.copy(); s = min((ix1 - ix0) / p.width, (iy1 - iy0) / p.height)
    p = p.resize((int(p.width * s), int(p.height * s)), Image.LANCZOS)
    t.alpha_composite(p, (int((ix0 + ix1) / 2 - p.width / 2), int(iy1 - p.height)))
    # punched hole with a kraft ring
    hx, hy, r = Wt // 2, int(Ht * 0.085), 15 * ss
    d.ellipse((hx - r - 4 * ss, hy - r - 4 * ss, hx + r + 4 * ss, hy + r + 4 * ss), fill=(226, 220, 208, 255))
    hole = Image.new("L", (Wt, Ht), 255); ImageDraw.Draw(hole).ellipse((hx - r, hy - r, hx + r, hy + r), fill=0)
    t.putalpha(Image.fromarray(np.minimum(np.array(t.split()[3]), np.array(hole))))
    t = t.resize((w, h), Image.LANCZOS)
    t = t.rotate(angle, resample=Image.BICUBIC, expand=True)
    return t, (w / 2, h * 0.085)

def place_tag(photo, cx, top, w, h, angle, string_top_x):
    t, (hx, hy) = tag(photo, w, h, angle)
    # hole position after rotation (about the centre)
    a = math.radians(-angle); ox, oy = hx - w / 2, hy - h / 2
    rx = ox * math.cos(a) - oy * math.sin(a) + t.width / 2; ry = ox * math.sin(a) + oy * math.cos(a) + t.height / 2
    px, py = int(cx - t.width / 2), int(top)
    hole = (px + rx, py + ry)
    # string from the top of the frame to the hole (drawn first, then the tag over its lower end)
    d = ImageDraw.Draw(canvas)
    d.line((string_top_x + 2, 0, hole[0] + 2, hole[1] - 2), fill=(180, 178, 174, 120), width=3)
    d.line((string_top_x, 0, hole[0], hole[1] - 4), fill=(252, 252, 251, 255), width=3)
    # drop shadow
    sa = t.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 0.30)
    s_img = Image.new("RGBA", t.size, (40, 36, 30, 0)); s_img.putalpha(sa)
    canvas.alpha_composite(s_img, (px + 10, py + 14))
    canvas.alpha_composite(t, (px, py))
    # string loop over the tag's top edge into the hole
    d.line((hole[0] - 1, hole[1] - 30, hole[0], hole[1] + 4), fill=(252, 252, 251, 255), width=3)

place_tag(load("tag-walking.png"), 594, 168, 244, 466, 2.5, 600)
place_tag(load("tag-back.png"), 884, 318, 236, 466, -2.0, 884)

# ---------------------------------------------------------------- type
d = ImageDraw.Draw(canvas)
hx = 694
d.text((hx, 836), "Rare Threads,", font=F("pf600.ttf", 54), fill=INK)
d.text((hx, 898), "Rare Finds", font=F("pf600.ttf", 54), fill=INK)
small = F("inter-400-normal.woff", 24)
for i, ln in enumerate(["Hand-Embroidered Denim", "Balloon Sleeve Top"]):
    d.text((hx + 4, 990 + i * 33), ln, font=small, fill=(60, 72, 104))

L = Image.open(LOGO).convert("RGBA"); L = L.crop(L.getbbox())
L = L.resize((300, int(L.height * 300 / L.width)), Image.LANCZOS)
canvas.alpha_composite(L, (hx + 2, 1150))
d.text((hx + 6, 1150 + L.height + 18), "kalakaricreations.com", font=F("mo700.ttf", 19), fill=(117, 44, 57))

canvas.convert("RGB").save(OUT, quality=95, subsampling=0)
print("wrote", OUT)
