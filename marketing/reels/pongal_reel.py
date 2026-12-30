"""Pongal reel (9:16, 30 s) for 15 January.

Opener: a white rice-flour kolam draws itself on a red-oxide floor under a swinging mango-leaf
thoranam, then "Pongal, is a feeling." Then festive pieces in harvest colours, each with a two-line
caption, marigold strings and drifting petals; a family-pictures polaroid moment; and a finale with
a pongal pot boiling over, "Happy Pongal" in English and Tamil, and the Kala Kari logo.
Cuts sit on the violin's phrase grid (1.198 s, from 0.40 s).

Music: music/pongal-violin.wav (merchant's Carnatic violin track, first 30 s, faded out).
Photos: assets/pongal/*.jpg (website product photos, sparkle removed).
Usage: python3 pongal_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves stills instead.
"""
import glob, math, os, subprocess, sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A = os.path.join(HERE, "assets", "pongal")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
MUSIC = os.path.join(HERE, "music", "pongal-violin.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-pongal.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 30.0
MAROON = (128, 28, 40); TURMERIC = (232, 168, 36); CREAM = (252, 245, 230); RUST = (176, 70, 46)
LEAF = (70, 124, 44); OXIDE = (142, 52, 38); WHITE = (255, 255, 255)
def b(k): return 0.40 + 1.198 * k

def clamp(x, a=0.0, c=1.0): return max(a, min(c, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_back(x, s=1.6): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1

@lru_cache(None)
def F(n, s, wght=None):
    f = ImageFont.truetype(n if "/" in n else os.path.join(FONTS, n), s, layout_engine=ImageFont.Layout.RAQM)
    if wght: f.set_variation_by_axes([wght, 100])
    return f

@lru_cache(None)
def text_img(s, font, size, fill, track=0, wght=None, shadow=0):
    f = F(font, size, wght)
    if track == 0 or wght:
        bb = f.getbbox(s); im = Image.new("RGBA", (bb[2] - bb[0] + 80, bb[3] - bb[1] + 80), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((40 - bb[0], 40 - bb[1]), s, font=f, fill=fill + (255,))
    else:
        asc, desc = f.getmetrics(); w = int(sum(f.getlength(c) + track for c in s)) + 80
        im = Image.new("RGBA", (w, asc + desc + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 40
        for c in s: d.text((x, 40 + asc), c, font=f, fill=fill + (255,), anchor="ls"); x += f.getlength(c) + track
    im = im.crop(im.getbbox())
    if shadow:
        pad = shadow * 3; out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
        a = np.array(im)[..., 3]; sh = np.zeros((im.height, im.width, 4), np.uint8); sh[..., 3] = (a * 0.55).astype(np.uint8)
        out.alpha_composite(Image.fromarray(sh), (pad, pad + shadow // 2)); out = out.filter(ImageFilter.GaussianBlur(shadow))
        out.alpha_composite(im, (pad, pad)); im = out
    return im

def put(img, sp, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.003 or scale <= 0.01: return
    if abs(scale - 1) > 1e-3: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BICUBIC)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

# ------------------------------------------------------------------ decor sprites
@lru_cache(None)
def mango_leaf(L=130, Wd=36, shade=0):
    s = 3; im = Image.new("RGBA", (int(Wd * s * 1.4), int(L * s * 1.1)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = im.width / 2; pts_l, pts_r = [], []
    for u in np.linspace(0, 1, 40):
        y = 8 + u * L * s; w = Wd * s / 2 * math.sin(math.pi * u) ** 0.8 * (1 - 0.25 * u)
        pts_l.append((cx - w, y)); pts_r.append((cx + w, y))
    base = tuple(int(c * (1 - 0.12 * shade)) for c in LEAF)
    d.polygon(pts_l + pts_r[::-1], fill=base + (255,))
    d.polygon(pts_l + [(cx, y) for _, y in pts_l[::-1]], fill=tuple(int(c * 0.82) for c in base) + (255,))
    d.line([(cx, 8), (cx, 8 + L * s * 0.97)], fill=(150, 190, 90, 255), width=s * 2)
    return im.resize((im.width // s, im.height // s), Image.LANCZOS)

@lru_cache(None)
def marigold(r=24, hue=0):
    s = 3; R = r * s; im = Image.new("RGBA", (2 * R + 8, 2 * R + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    base = [(236, 128, 20), (246, 178, 30)][hue]; rng = np.random.default_rng(r + hue * 7)
    c = R + 4
    d.ellipse((c - R, c - R, c + R, c + R), fill=tuple(int(x * 0.78) for x in base) + (255,))
    for k in range(70):    # ruffled petals
        a = rng.uniform(0, 6.283); rr = R * math.sqrt(rng.uniform(0.05, 1)); pr = R * rng.uniform(0.16, 0.26)
        x, y = c + math.cos(a) * rr * 0.9, c + math.sin(a) * rr * 0.9
        lum = 0.85 + 0.3 * (1 - rr / R) * (0.6 + 0.4 * math.cos(a + 2.3))
        d.ellipse((x - pr, y - pr, x + pr, y + pr), fill=tuple(min(255, int(v * lum)) for v in base) + (255,))
    return im.resize((im.width // s, im.height // s), Image.LANCZOS)

def thoranam(img, t, y0=40, drop=1.0):
    """mango-leaf garland across the top, swinging gently; drop 0..1 slides it in."""
    d = ImageDraw.Draw(img); off = -260 * (1 - ease_out(drop))
    sag = 46; pts = [(x, y0 + off + sag * 4 * (x / W) * (1 - x / W)) for x in np.linspace(-20, W + 20, 60)]
    d.line(pts, fill=(196, 150, 70, 255), width=5)
    n = 15
    for i in range(n):
        x = (i + 0.5) * W / n; y = y0 + off + sag * 4 * (x / W) * (1 - x / W)
        sw = 4 * math.sin(t * 1.7 + i * 0.8)
        put(img, mango_leaf(128 + 10 * (i % 3), 36, i % 2), x, y + 62, rot=sw)
    for i in range(n + 1):
        x = i * W / n; y = y0 + off + sag * 4 * (x / W) * (1 - x / W)
        put(img, marigold(24, i % 2), x, y + 6)

def marigold_strings(img, t, side_alpha=1.0, lengths=(9, 12, 7)):
    """vertical marigold strands hanging at both edges (door-garland style)."""
    for side, xs in ((-1, (26, 74)), (1, (W - 26, W - 74))):
        for j, x0 in enumerate(xs):
            n = lengths[(j + (side > 0)) % len(lengths)]
            for k in range(n):
                sway = 5 * math.sin(t * 1.3 + j + side) * (k / n)
                put(img, marigold(21, (k + j) % 2), x0 + sway, 70 + k * 38, alpha=side_alpha)

class Petals:
    def __init__(self, n=26, seed=3):
        r = np.random.default_rng(seed)
        self.p = [(r.uniform(0, W), r.uniform(0, H), r.uniform(40, 110), r.uniform(0, 6.28), r.uniform(9, 17), int(r.integers(0, 2))) for _ in range(n)]
    def draw(self, img, t, alpha=1.0):
        d = ImageDraw.Draw(img)
        for x, y, v, ph, s, hue in self.p:
            yy = (y + v * t) % (H + 80) - 40; xx = x + 40 * math.sin(t * 0.8 + ph)
            a = t * 2 + ph; c = [(238, 132, 24), (248, 186, 40)][hue]
            dx, dy = math.cos(a) * s, math.sin(a) * s * 0.45
            d.ellipse((xx - abs(dx) - 3, yy - abs(dy) - 3, xx + abs(dx) + 3, yy + abs(dy) + 3), fill=c + (int(220 * alpha),))
PETALS = Petals()

# ------------------------------------------------------------------ kolam
def kolam_paths(cx, cy, s=1.0):
    P = []
    def circle(r, n=120): return [(cx + r * s * math.cos(a), cy + r * s * math.sin(a)) for a in np.linspace(0, 6.283, n)]
    for k in range(8):                         # 8 lotus petals
        a0 = k * math.pi / 4
        pts = []
        for u in np.linspace(0, 1, 40):
            r = 40 + 170 * u; w = 0.34 * math.sin(math.pi * u)
            pts.append((cx + r * s * math.cos(a0 + w), cy + r * s * math.sin(a0 + w)))
        for u in np.linspace(1, 0, 40):
            r = 40 + 170 * u; w = -0.34 * math.sin(math.pi * u)
            pts.append((cx + r * s * math.cos(a0 + w), cy + r * s * math.sin(a0 + w)))
        P.append(pts)
    P.append(circle(40, 60)); P.append(circle(232))
    for k in range(16):                        # teardrop loops
        a0 = k * math.pi / 8 + math.pi / 16
        pts = [(cx + (250 + 70 * math.sin(math.pi * u)) * s * math.cos(a0 + 0.16 * math.sin(2 * math.pi * u)),
                cy + (250 + 70 * math.sin(math.pi * u)) * s * math.sin(a0 + 0.16 * math.sin(2 * math.pi * u))) for u in np.linspace(0, 1, 30)]
        P.append(pts)
    P.append([(cx + (360 + 18 * math.sin(a * 24)) * s * math.cos(a), cy + (360 + 18 * math.sin(a * 24)) * s * math.sin(a)) for a in np.linspace(0, 6.283, 400)])
    dots = [(cx + 300 * s * math.cos(k * math.pi / 8), cy + 300 * s * math.sin(k * math.pi / 8)) for k in range(16)]
    dots += [(cx + 410 * s * math.cos(k * math.pi / 12), cy + 410 * s * math.sin(k * math.pi / 12)) for k in range(24)]
    dots += [(cx + 125 * s * math.cos(k * math.pi / 4 + math.pi / 8), cy + 125 * s * math.sin(k * math.pi / 4 + math.pi / 8)) for k in range(8)]
    return P, dots
KOLAM = kolam_paths(540, 1330, 0.95)

def draw_kolam(img, prog, col=(250, 246, 236), width=7):
    paths, dots = KOLAM
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (x, y) in enumerate(dots):
        if prog * len(dots) * 1.6 > i: d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=col + (255,))
    n = len(paths)
    for i, p in enumerate(paths):
        f = clamp(prog * 1.25 * n - i * 0.9)   # staggered drawing
        if f <= 0: continue
        k = max(2, int(len(p) * f)); d.line(p[:k], fill=col + (255,), width=width, joint="curve")
    glow = lay.filter(ImageFilter.GaussianBlur(4)); a = np.array(glow); a[..., 3] = (a[..., 3] * 0.6).astype(np.uint8)
    img.alpha_composite(Image.fromarray(a)); img.alpha_composite(lay)

@lru_cache(None)
def oxide_floor():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rgb = np.array(OXIDE, np.float32)[None, None] * (0.78 + 0.30 * np.exp(-(((xx - 540) / 700) ** 2 + ((yy - 1150) / 900) ** 2)))[..., None]
    rgb += np.random.default_rng(4).normal(0, 4, (H, W, 1))
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")

@lru_cache(None)
def cream_wall():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.array((246, 230, 206), np.float32); hi = np.array((253, 244, 228), np.float32)
    l = np.exp(-(((xx - 540) / 800) ** 2 + ((yy - 700) / 1000) ** 2))[..., None]
    rgb = base * (1 - l) + hi * l + np.random.default_rng(2).normal(0, 2.0, (H, W, 1))
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")

# ------------------------------------------------------------------ photos
PHOTOS = sorted(glob.glob(os.path.join(A, "*.jpg")))
@lru_cache(None)
def photo(i):
    return Image.open(PHOTOS[i]).convert("RGB")

def photo_scene(t, t0, t1, i, fy=0.40, pan=(0, -1)):
    """slow push-in with a gentle drift; crop keeps 9:16 for portrait and landscape photos."""
    im = photo(i); u = (t - t0) / (t1 - t0)
    k = max(W / im.width, H / im.height) * (1.05 + 0.06 * u)
    cw, ch = W / k, H / k
    cx = im.width / 2 + pan[0] * 0.02 * im.width * (u - 0.5)
    cy = im.height * fy + pan[1] * 0.02 * im.height * (u - 0.5)
    cx = clamp(cx, cw / 2, im.width - cw / 2); cy = clamp(cy, ch / 2, im.height - ch / 2)
    return im.resize((W, H), Image.BICUBIC, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)).convert("RGBA")

@lru_cache(None)
def bottom_shade():
    a = np.zeros((H, W, 4), np.uint8); y = np.arange(H)[:, None]
    a[..., 3] = (np.clip((y - H * 0.55) / (H * 0.45), 0, 1) ** 1.4 * 200).astype(np.uint8)
    a[..., 0] = 40; a[..., 1] = 16; a[..., 2] = 10
    top = np.clip(1 - y / 260, 0, 1) ** 2 * 90; a[..., 3] = np.maximum(a[..., 3], top.astype(np.uint8))
    return Image.fromarray(a)

@lru_cache(None)
def band(text):
    t = text_img(text, "mo700.ttf", 40, CREAM)
    w, h = t.width + 64, t.height + 30
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    g = np.zeros((h, w, 4), np.uint8); x = np.linspace(0, 1, w)[None, :]
    for c, (a0, a1) in enumerate(zip((150, 58, 40), (196, 92, 58))): g[..., c] = (a0 + (a1 - a0) * (0.5 + 0.5 * np.sin(x * 3.14))).astype(np.uint8)
    g[..., 3] = 240; im = Image.fromarray(g); im.alpha_composite(t, (32, 15))
    return im

def caption(img, t, t0, line1, line2, y=1560):
    u = t - t0
    put(img, text_img(line1, "pf700.ttf", 70, WHITE, shadow=10), W / 2, y - 18 * (1 - ease_out(u / 0.5)), alpha=clamp(u / 0.4))
    if line2:
        bd = band(line2); p = ease_out((u - 0.35) / 0.5)
        if p > 0:
            crop = bd.crop((0, 0, max(1, int(bd.width * p)), bd.height))
            img.alpha_composite(crop, (int(W / 2 - bd.width / 2), int(y + 70)))

def flash(img, t, tc, dur=0.35):
    k = 1 - abs(t - tc) / dur
    if k > 0:
        lay = Image.new("RGBA", img.size, (255, 236, 200, int(170 * k ** 2))); img.alpha_composite(lay)

# ------------------------------------------------------------------ scenes
def scene_open(t):
    img = oxide_floor().copy()
    draw_kolam(img, ease_io((t - 0.25) / 2.6))
    thoranam(img, t, drop=(t - 0.2) / 0.9)
    u1 = t - b(1)
    put(img, text_img("Pongal", "pf700.ttf", 230, CREAM, shadow=12), W / 2, 520 - 30 * (1 - ease_out(u1 / 0.8)), alpha=clamp(u1 / 0.5))
    put(img, text_img("is a feeling.", "ds700.ttf", 104, TURMERIC, shadow=8), W / 2 + 120, 690, ease_back((t - b(2)) / 0.5), alpha=clamp((t - b(2)) / 0.25))
    put(img, text_img("A little tradition, a little celebration", "cg600i.ttf", 46, CREAM), W / 2, 805, alpha=clamp((t - b(2) - 0.5) / 0.5))
    put(img, text_img("and a lot of dressing up.", "cg600i.ttf", 46, CREAM), W / 2, 862, alpha=clamp((t - b(2) - 0.8) / 0.5))
    PETALS.draw(img, t, alpha=clamp((t - b(2)) / 1.0) * 0.8)
    return img

def scene_photo(t, t0, t1, i, l1, l2, fy=0.40, pan=(0, -1), cap_t=None):
    garland = i not in (0, 3)   # faces sit near the top of these two landscape photos
    img = photo_scene(t, t0, t1, i, fy, pan)
    img.alpha_composite(bottom_shade())
    PETALS.draw(img, t, 0.75)
    if garland: thoranam(img, t, y0=30)
    caption(img, t, cap_t if cap_t is not None else t0 + 0.35, l1, l2)
    return img

@lru_cache(None)
def polaroid(i, w=470, rot=0):
    im = Image.open(PHOTOS[i]).convert("RGB"); h = int(w * 1.25)
    k = max(w / im.width, h / im.height); im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    x0 = (im.width - w) // 2; y0 = int((im.height - h) * 0.25); im = im.crop((x0, y0, x0 + w, y0 + h))
    pad = 22; card = Image.new("RGBA", (w + 2 * pad + 60, h + pad + 90 + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((40, 44, 30 + w + 2 * pad, 34 + h + pad + 90), fill=(40, 20, 10, 120))
    card.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(card).rectangle((30, 30, 30 + w + 2 * pad, 30 + h + pad + 90), fill=(255, 252, 246, 255))
    card.paste(im, (30 + pad, 30 + pad))
    return card

def scene_family(t):
    t0 = b(16); img = cream_wall().copy()
    marigold_strings(img, t)
    thoranam(img, t, y0=30)
    cards = [(6, 330, 760, -8, 0.0), (7, 760, 820, 7, 1.0), (8, 540, 1130, -2, 2.0)]
    for i, x, y, r, k in cards:
        u = t - b(16 + k)
        if u < 0: continue
        p = ease_out(u / 0.6)
        put(img, polaroid(i), x + (1 - p) * (220 if x > 540 else -220), y - (1 - p) * 500, 1.15 - 0.15 * p, clamp(u / 0.2), r * p + (1 - p) * r * 2.5)
    PETALS.draw(img, t, 0.7)
    u = t - (b(18) + 0.5)
    put(img, text_img("Family pictures, all day long.", "pf700.ttf", 64, MAROON), W / 2, 1640 - 18 * (1 - ease_out(u / 0.5)), alpha=clamp(u / 0.4))
    if u > 0.35:
        bd = band("Every outfit deserves its own photoshoot."); p = ease_out((u - 0.35) / 0.5)
        img.alpha_composite(bd.crop((0, 0, max(1, int(bd.width * p)), bd.height)), (int(W / 2 - bd.width / 2), 1700))
    return img

# pongal pot
@lru_cache(None)
def pot_base():
    s = 2; Wp, Hp = 620 * s, 760 * s; im = Image.new("RGBA", (Wp, Hp), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:Hp, 0:Wp].astype(np.float32); cx = Wp / 2
    cy = Hp * 0.62; R = 250 * s
    body = ((xx - cx) / (R * 1.02)) ** 2 + ((yy - cy) / (R * 0.92)) ** 2 <= 1
    neck = (np.abs(xx - cx) < 150 * s) & (yy > cy - R * 1.12) & (yy < cy - R * 0.6)
    rim = (((xx - cx) / (175 * s)) ** 2 + ((yy - (cy - R * 1.12)) / (26 * s)) ** 2) <= 1
    m = body | neck | rim
    nx = (xx - cx) / R
    light = 0.70 + 0.38 * np.clip(1 - ((xx - cx + 90 * s) / R) ** 2 - ((yy - cy + 80 * s) / R) ** 2, 0, 1)
    rgb = np.array((176, 84, 50), np.float32)[None, None] * light[..., None]
    rgb[rim] = rgb[rim] * 1.08
    out = np.zeros((Hp, Wp, 4), np.uint8); out[..., :3] = np.clip(rgb, 0, 255); out[..., 3] = m * 255
    im = Image.fromarray(out); d = ImageDraw.Draw(im)
    # white kolam band on the belly + turmeric leaves at the neck
    by = cy - 40 * s
    for k in range(-5, 6):
        x = cx + k * 44 * s; yb = by + 0.0
        d.arc((x - 22 * s, yb - 22 * s, x + 22 * s, yb + 22 * s), 0, 180, fill=(250, 244, 232, 255), width=4 * s)
        d.ellipse((x - 5 * s, yb - 28 * s, x + 5 * s, yb - 18 * s), fill=(250, 244, 232, 255))
    for yl in (by - 40 * s, by + 46 * s):
        d.line([(cx - R * 0.93, yl), (cx + R * 0.93, yl)], fill=(250, 244, 232, 255), width=4 * s)
    for k in range(-2, 3):   # kumkum and turmeric dots
        d.ellipse((cx + k * 70 * s - 9 * s, by + 90 * s - 9 * s, cx + k * 70 * s + 9 * s, by + 90 * s + 9 * s), fill=(200, 30, 40, 255) if k % 2 else (236, 176, 30, 255))
    a = np.array(im); a[..., 3] = np.where(m, a[..., 3], 0); im = Image.fromarray(a)
    return im.resize((Wp // s, Hp // s), Image.LANCZOS), (cx / s, (cy - R * 1.12) / s)

def draw_pot(img, t, t0, cx=540, base_y=1500):
    pot, (mx, my) = pot_base()
    ox, oy = cx - pot.width / 2, base_y - pot.height
    d = ImageDraw.Draw(img)
    # sugarcane stalks crossed behind
    for sgn in (-1, 1):
        x0, y0, x1, y1 = cx + sgn * 330, base_y + 40, cx + sgn * 120, 700
        for k in range(14):
            u0, u1 = k / 14, (k + 1) / 14
            p0 = (x0 + (x1 - x0) * u0, y0 + (y1 - y0) * u0); p1 = (x0 + (x1 - x0) * u1, y0 + (y1 - y0) * u1)
            d.line([p0, p1], fill=(96, 60, 70, 255) if k % 2 else (110, 72, 80, 255), width=30)
            d.ellipse((p1[0] - 17, p1[1] - 6, p1[0] + 17, p1[1] + 6), fill=(150, 130, 90, 255))
        for k in range(5):
            a = math.radians(-90 + sgn * (20 + k * 18)); L = 260 + 30 * k
            pts = [(x1 + math.cos(a + sgn * 0.6 * u * u) * L * u, y1 + math.sin(a + sgn * 0.6 * u * u) * L * u) for u in np.linspace(0, 1, 20)]
            d.line(pts, fill=(84, 140, 50, 255), width=12, joint="curve")
    # fire glow + bricks
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    fl = 0.8 + 0.2 * math.sin(t * 13) * math.sin(t * 7.3)
    gd.ellipse((cx - 260, base_y - 60, cx + 260, base_y + 120), fill=(255, 150, 40, int(140 * fl)))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(40)))
    for sgn in (-1, 1):
        d.rectangle((cx + sgn * 200 - 70, base_y - 20, cx + sgn * 200 + 70, base_y + 70), fill=(150, 70, 50, 255))
    for k in range(4):
        x = cx - 60 + k * 40; hh = 60 + 30 * math.sin(t * 11 + k * 2)
        d.polygon([(x - 22, base_y + 50), (x, base_y + 50 - hh), (x + 22, base_y + 50)], fill=(255, 170 + 20 * (k % 2), 40, 230))
    img.alpha_composite(pot, (int(ox), int(oy)))
    # rice boiling over: foam rises and spills down the sides
    u = clamp((t - t0) / 1.6)
    rng = np.random.default_rng(11); mxg, myg = ox + mx, oy + my
    for k in range(46):
        a = rng.uniform(math.pi, 2 * math.pi); r = rng.uniform(0.2, 1.0)
        x = mxg + math.cos(a) * 170 * r; y = myg - math.sin(a) * -1 * 0 - 8 - (60 * u) * rng.uniform(0.4, 1) * (1 - abs(math.cos(a)) * 0.5)
        rr = rng.uniform(22, 44) * (0.4 + 0.6 * u)
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 252, 244, 255))
    sp = clamp((t - t0 - 1.0) / 1.4)
    for sgn in (-1, 1):
        for j in range(3):
            x = mxg + sgn * (110 + j * 34); L = (70 + 50 * j) * sp
            if L > 2:
                d.rounded_rectangle((x - 16, myg, x + 16, myg + L), radius=16, fill=(255, 252, 244, 255))
                d.ellipse((x - 20, myg + L - 20, x + 20, myg + L + 18), fill=(255, 252, 244, 255))
    # steam
    for k in range(5):
        ph = (t * 0.6 + k / 5) % 1
        x = mxg + (k - 2) * 50 + 20 * math.sin(t * 2 + k); y = myg - 80 - ph * 360
        rr = 30 + 50 * ph
        st = Image.new("RGBA", (int(rr * 2 + 40), int(rr * 2 + 40)), (0, 0, 0, 0))
        ImageDraw.Draw(st).ellipse((20, 20, 20 + rr * 2, 20 + rr * 2), fill=(255, 255, 255, int(70 * (1 - ph) * u)))
        img.alpha_composite(st.filter(ImageFilter.GaussianBlur(12)), (int(x - rr - 20), int(y - rr - 20)))

_L = Image.open(LOGO).convert("RGBA"); _L = _L.crop(_L.getbbox())
LOGO_IM = _L.resize((560, int(_L.height * 560 / _L.width)), Image.LANCZOS)

@lru_cache(None)
def end_bg():
    im = Image.open(PHOTOS[5]).convert("RGB"); k = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    x0 = (im.width - W) // 2; im = im.crop((x0, 0, x0 + W, H)).filter(ImageFilter.GaussianBlur(26))
    a = np.array(im).astype(np.float32)
    warm = np.array((120, 40, 30), np.float32)
    yy = np.arange(H)[:, None, None] / H
    a = a * 0.55 + warm * 0.45 * (0.7 + 0.5 * yy)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

@lru_cache(None)
def logo_card():
    w, h = LOGO_IM.width + 90, LOGO_IM.height + 60
    c = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 38, 30 + w, 38 + h), 28, fill=(30, 10, 5, 110))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(c).rounded_rectangle((30, 30, 30 + w, 30 + h), 28, fill=CREAM + (255,))
    c.alpha_composite(LOGO_IM, (75, 60)); return c

def scene_end(t):
    t0 = b(20); img = end_bg().copy()
    draw_kolam(img, ease_io((t - t0) / 2.2), col=(255, 236, 200), width=5) if False else None
    marigold_strings(img, t, lengths=(8, 11, 6))
    thoranam(img, t, y0=30)
    u = t - t0
    put(img, text_img("Happy", "ds700.ttf", 120, TURMERIC, shadow=8), W / 2 - 150, 560, ease_back(u / 0.6), clamp(u / 0.3), -6)
    put(img, text_img("Pongal", "pf700.ttf", 250, CREAM, shadow=14), W / 2, 740 - 26 * (1 - ease_out((u - 0.3) / 0.7)), alpha=clamp((u - 0.3) / 0.5))
    u2 = t - b(21)
    TF = os.path.join(FONTS, "NotoSerifTamil.ttf")
    put(img, text_img("இனிய பொங்கல்", TF, 64, TURMERIC, wght=700, shadow=6), W / 2, 905, alpha=clamp(u2 / 0.6))
    put(img, text_img("நல்வாழ்த்துக்கள்", TF, 64, TURMERIC, wght=700, shadow=6), W / 2, 990, alpha=clamp((u2 - 0.15) / 0.6))
    put(img, text_img("May your home overflow with joy,", "cg600i.ttf", 52, CREAM, shadow=6), W / 2, 1110, alpha=clamp((u2 - 0.4) / 0.6))
    put(img, text_img("just like the pongal pot!", "cg600i.ttf", 52, CREAM, shadow=6), W / 2, 1176, alpha=clamp((u2 - 0.6) / 0.6))
    u3 = t - b(22)
    put(img, logo_card(), W / 2, 1440, 0.9 + 0.1 * ease_back(u3 / 0.6), clamp(u3 / 0.4))
    put(img, text_img("kalakaricreations.com", "mo700.ttf", 36, CREAM, 4, shadow=6), W / 2, 1610, alpha=clamp((u3 - 0.4) / 0.5))
    put(img, text_img("Celebrate in handcrafted Jaipuri & festive suits", "cg600i.ttf", 42, (255, 226, 180), shadow=6), W / 2, 1680, alpha=clamp((u3 - 0.7) / 0.5))
    PETALS.draw(img, t, 0.9)
    return img

# ------------------------------------------------------------------ timeline
# photo indices (pieces not used in earlier reels/posts): 0 maroon chikankari kurti (flower rangoli), 1 mustard paisley suit,
# 2 yellow jaipuri suit, 3 lime-green chikankari kurti, 4 rust mirror-work sleeveless suit, 5 cream jamdani paisley suit,
# 6 patchwork-yoke handblock suit, 7 teal-blue angrakha suit, 8 beige mul-chanderi zari suit
def frame(t):
    if t < b(4): img = scene_open(t)
    elif t < b(7): img = scene_photo(t, b(4), b(7), 0, "Mornings drawn in kolam.", "Wardrobes dressed in tradition.", fy=0.5)
    elif t < b(8.5): img = scene_photo(t, b(7), b(10), 1, "Sweet pongal on the plate.", "Sweeter picks in the cart.", fy=0.40, cap_t=b(7) + 0.35)
    elif t < b(10): img = scene_photo(t, b(7), b(10), 2, "Sweet pongal on the plate.", "Sweeter picks in the cart.", fy=0.40, pan=(0, 1), cap_t=b(7) + 0.35 - 10)
    elif t < b(11.5): img = scene_photo(t, b(10), b(13), 3, "Sugarcane, sunshine & smiles.", "Dressed in the colours of harvest.", fy=0.5)
    elif t < b(13): img = scene_photo(t, b(10), b(13), 4, "Sugarcane, sunshine & smiles.", "Dressed in the colours of harvest.", fy=0.42, pan=(0, 1), cap_t=b(10) + 0.35 - 10)
    elif t < b(16): img = scene_photo(t, b(13), b(16), 5, "Malli poo in my hair.", "A little extra tradition in my heart.", fy=0.36)
    elif t < b(20): img = scene_family(t)
    else: img = scene_end(t)
    for tc in (b(4), b(7), b(8.5), b(10), b(11.5), b(13), b(16), b(20)): flash(img, t, tc)
    if t > DUR - 0.8:
        k = (t - (DUR - 0.8)) / 0.8; img.alpha_composite(Image.new("RGBA", img.size, (252, 245, 230, int(255 * k * 0.0))))
    return np.array(img.convert("RGB"))

def main():
    if os.environ.get("KK_PREVIEW"):
        for ts in os.environ["KK_PREVIEW"].split(","):
            Image.fromarray(frame(float(ts))).save(os.path.join(os.path.dirname(os.path.abspath(OUT)), "prev_%s.jpg" % ts), quality=88)
        return
    n = int(round(DUR * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-i", MUSIC, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", OUT)

if __name__ == "__main__":
    main()
