#!/usr/bin/env python3
"""12 s 9:16 "Winter is here" ice-cracking reveal reel (icy blue), in the style of the reference carousel: a frosted, pebbled glass pane with
ice-fern crystals over a hidden picture. The ice takes three hits, cracks spreading further each time, then
shatters; the shards fall away to reveal the Kala Kari website.

Timeline (30 fps):
  0-1.4 s    fully frosted, light glinting through
  1.4-6.8 s  three hits: a small shake and flash, cracks run out from the impact point, light seeps through them
  6.8-8.7 s  the pane shatters into shards that tumble and fall away, the picture sharpening behind them
  8.7-12 s   clear: the website in a browser window, a product page on a phone, two looks as stickers,
             "shopping handcrafted has never been easier", the welcome offer and the website
Snow falls throughout. The music is an original soft winter track (music-box arpeggios, a warm pad and sleigh
bells), with an ice-crack on each hit, a glassy shatter, and a sparkle on the reveal.

Usage:
    python3 defrost_reveal_reel.py <assets-dir> <product-photos-dir> <out.mp4> [--preview dir f1,f2,...]
<assets-dir> holds desktop.png and mobile.png (website screenshots).
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile
import wave

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import music as M  # noqa: E402

W, H, FPS = 1080, 1920, 30
N = 360
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/-home-user-kala-kari-creations/"
                       "b594b16c-4df2-59b6-99e4-9ab0ec789fa6/scratchpad/fonts")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BLUSH = (214, 229, 244)                 # icy blue (name kept for the background colour)
MAROON = (26, 52, 104)                  # deep winter navy for the type
HITS = [42, 96, 150]                    # frames where the ice takes a hit and the cracks grow
SHATTER = 204                           # the frost breaks into shards that fall away
IMPACT = (560, 880)                     # where the cracks start
OFFER_AT = 262
STEPS = [(f, 0) for f in HITS] + [(SHATTER, 0)]               # sound cues
STICKERS = ["welcome-grid/cutouts/11-denim-midi-dress.png", "everyday-favourite-2/cutouts/1-denim-balloon-sleeve-top.png"]
MOBILE = "mobile-denim.png"             # the Denim Button-Front Midi Dress page


def font(fam, w, size, style="normal"):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-{style}.woff2"), size)


def noise(h, w, seed, scale):
    rng = np.random.default_rng(seed)
    g = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)


# ---------------- the clear picture ----------------

def background():
    """Soft blush with snowy white drifts along the top and bottom, like the reference's last slide."""
    a = np.ones((H, W, 3), np.float32) * np.array(BLUSH, np.float32)
    y = np.linspace(0, 1, H)[:, None]
    n = noise(H, W, 3, 60) * 0.6 + noise(H, W, 4, 16) * 0.4
    drift = np.clip((0.16 - y) / 0.16 + (n - 0.5) * 0.9, 0, 1) + np.clip((y - 0.86) / 0.14 + (n - 0.5) * 0.9, 0, 1)
    drift = cv2.GaussianBlur(np.clip(drift, 0, 1).astype(np.float32), (0, 0), 10)[..., None]
    a = a * (1 - drift * 0.85) + 255 * drift * 0.85
    return a


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=r, fill=255)
    out = im.convert("RGBA")
    out.putalpha(m)
    return out


def shadow_of(im, blur=18, alpha=0.28, off=(10, 16)):
    sh = Image.new("RGBA", (im.width + 80, im.height + 80), (30, 50, 90, 0))
    a = Image.new("L", sh.size, 0)
    a.paste(im.getchannel("A"), (40, 40))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * alpha)))
    return sh, (off[0] - 40, off[1] - 40)


def unmark_site(path, box):
    """The live product photo still carries the generator's sparkle; inpaint it inside box (x0, y0, x1, y1)."""
    a = cv2.imread(path)
    m = np.zeros(a.shape[:2], np.uint8)
    x0, y0, x1, y1 = box
    m[y0:y1, x0:x1] = 255
    return Image.fromarray(cv2.cvtColor(cv2.inpaint(a, m, 15, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))


def sticker(path, h):
    fig = Image.open(path).convert("RGBA")
    fig = fig.resize((round(fig.width * h / fig.height), h), Image.LANCZOS)
    pad = 14
    big = Image.new("RGBA", (fig.width + 2 * pad, fig.height + 2 * pad), (0, 0, 0, 0))
    big.alpha_composite(fig, (pad, pad))
    a = big.getchannel("A").point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.MaxFilter(17))
    white = Image.new("RGBA", big.size, (255, 255, 255, 0))
    white.putalpha(a.filter(ImageFilter.GaussianBlur(1.2)))
    white.alpha_composite(big)
    return white


def clear_picture(assets, photos):
    im = Image.fromarray(background().clip(0, 255).astype(np.uint8)).convert("RGBA")
    # browser window with the website
    bw = 900
    desk = Image.open(os.path.join(assets, "desktop.png")).convert("RGB")
    desk = desk.resize((bw, round(desk.height * bw / desk.width)), Image.LANCZOS)
    bar = 46
    win = Image.new("RGB", (bw, desk.height + bar), (236, 243, 250))
    d = ImageDraw.Draw(win)
    for k, c in enumerate(((236, 120, 120), (240, 196, 110), (130, 200, 130))):
        d.ellipse((18 + 22 * k, 17, 30 + 22 * k, 29), fill=c)
    d.rounded_rectangle((bw / 2 - 200, 10, bw / 2 + 200, 36), radius=13, fill=(255, 255, 255))
    d.text((bw / 2, 23), "kalakaricreations.com", font=font("jost", 400, 18), fill=(120, 96, 100), anchor="mm")
    win.paste(desk, (0, bar))
    win = rounded(win, 16)
    sh, o = shadow_of(win)
    wx, wy = (W - bw) // 2, 420
    im.alpha_composite(sh, (wx + o[0], wy + o[1]))
    im.alpha_composite(win, (wx, wy))
    # phone with the product page, overlapping the window's bottom-left
    mob = unmark_site(os.path.join(assets, MOBILE), (690, 1270, 775, 1360))
    pw = 250
    scr = mob.resize((pw, round(mob.height * pw / mob.width)), Image.LANCZOS).crop((0, 0, pw, 470))
    phone = Image.new("RGB", (pw + 16, 486), (40, 30, 34))
    phone.paste(scr, (8, 8))
    phone = rounded(phone, 30)
    sh, o = shadow_of(phone)
    px, py = 40, wy + win.height - 250
    im.alpha_composite(sh, (px + o[0], py + o[1]))
    im.alpha_composite(phone, (px, py))
    # two looks as stickers, bottom-right
    for k, (p, h, x, y, rot) in enumerate(((STICKERS[0], 400, 790, wy + win.height - 280, -5),
                                           (STICKERS[1], 380, 965, wy + win.height - 250, 6))):
        st = sticker(os.path.join(photos, p), h).rotate(rot, resample=Image.BICUBIC, expand=True)
        sh, o = shadow_of(st, 10, 0.25, (6, 10))
        im.alpha_composite(sh, (x - st.width // 2 + o[0], y + o[1]))
        im.alpha_composite(st, (x - st.width // 2, y))
    # the heading above, and the line under it
    d = ImageDraw.Draw(im)
    fh = font("cinzel", 600, 64)
    t = "WINTER IS HERE"
    tw = sum(d.textlength(c, font=fh) + 10 for c in t) - 10
    x = W / 2 - tw / 2
    for c in t:
        d.text((x, 300), c, font=fh, fill=MAROON + (255,), anchor="lm")
        x += d.textlength(c, font=fh) + 10
    fe = font("cormorant-garamond", 500, 42, "italic")
    d.text((W / 2, 364), "the denim edit", font=fe, fill=(70, 100, 150, 255), anchor="mm")
    fs_ = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)       # Cormorant has no \u2744
    half = d.textlength("the denim edit", font=fe) / 2 + 34
    for sx in (-1, 1):
        d.text((W / 2 + sx * half, 366), "\u2744", font=fs_, fill=(110, 140, 190, 255), anchor="mm")
    f = font("cormorant-garamond", 600, 66, "italic")
    d.text((W / 2, 1372), "layer up in handcrafted", font=f, fill=MAROON + (255,), anchor="mm")
    d.text((W / 2, 1444), "denim this season", font=f, fill=MAROON + (255,), anchor="mm")
    return im


def offer_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((150, 1500, W - 150, 1642), radius=26, fill=(248, 252, 255, 235),
                        outline=MAROON + (255,), width=2)
    d.text((W / 2, 1546), "NEW HERE?  FLAT 10% OFF", font=font("cinzel", 600, 40), fill=MAROON + (255,), anchor="mm")
    fj = font("jost", 500, 32)
    fr = ImageFont.truetype(RUPEE, 26)
    parts = [("code WELCOME10  ·  first order above ", fj), ("₹", fr), ("999", fj)]
    tw = sum(d.textlength(t, font=f) for t, f in parts)
    x = W / 2 - tw / 2
    for t, f in parts:
        d.text((x, 1604), t, font=f, fill=(60, 84, 130, 255), anchor="lm")
        x += d.textlength(t, font=f)
    d.text((W / 2, 1700), "www.kalakaricreations.com", font=font("jost", 500, 38), fill=MAROON + (255,), anchor="mm")
    d.text((W / 2, 1758), "now live …", font=font("jost", 400, 30), fill=(90, 116, 160, 255), anchor="mm")
    return lay


# ---------------- frost ----------------

def fern(d, x, y, ang, L, depth, rng, w):
    if depth == 0 or L < 6:
        return
    x2, y2 = x + L * math.cos(ang), y + L * math.sin(ang)
    d.line([(x, y), (x2, y2)], fill=255, width=max(1, w))
    n = int(L / 9)
    for k in range(1, n):
        t = k / n
        bx, by = x + (x2 - x) * t, y + (y2 - y) * t
        for s in (-1, 1):
            a2 = ang + s * rng.uniform(0.7, 1.0)
            l2 = L * 0.33 * (1 - t) * rng.uniform(0.7, 1.1)
            ex, ey = bx + l2 * math.cos(a2), by + l2 * math.sin(a2)
            d.line([(bx, by), (ex, ey)], fill=200, width=1)
            if depth > 1 and rng.random() < 0.25:
                fern(d, bx, by, a2, l2 * 1.1, depth - 1, rng, max(1, w - 1))


def frost_ferns():
    """Ice-fern crystals, denser towards the edges, as an alpha mask."""
    rng = np.random.default_rng(12)
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for _ in range(34):
        side = rng.integers(4)
        x = [rng.uniform(0, W), W, rng.uniform(0, W), 0][side]
        y = [0, rng.uniform(0, H), H, rng.uniform(0, H)][side]
        x += rng.normal(0, 120)
        y += rng.normal(0, 120)
        ang = math.atan2(H / 2 - y, W / 2 - x) + rng.normal(0, 0.7)
        fern(d, x, y, ang, rng.uniform(260, 620), 3, rng, 2)
    for _ in range(12):                                         # a few in the middle
        x, y = rng.uniform(150, W - 150), rng.uniform(300, H - 300)
        fern(d, x, y, rng.uniform(0, 2 * math.pi), rng.uniform(160, 340), 2, rng, 1)
    glow = m.filter(ImageFilter.GaussianBlur(4))
    a = np.maximum(np.asarray(m, np.float32), np.asarray(glow, np.float32) * 1.6) / 255
    return np.clip(a, 0, 1)


def pebbled():
    """The glass's pebbled texture as a light/dark shading map."""
    n = noise(H, W, 7, 6) * 0.6 + noise(H, W, 8, 3) * 0.4
    gx = cv2.Sobel(n, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(n, cv2.CV_32F, 0, 1, ksize=3)
    return np.clip((gx + gy) * 6, -1, 1)


def frosted(clear, level, fernm, peb):
    """The clear picture behind frost at defrost level 0..1."""
    r = 70 * (1 - level) ** 1.2
    small = cv2.resize(clear, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    if r > 0.5:
        small = cv2.GaussianBlur(small, (0, 0), r / 4)
    b = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR) if r > 0.5 else clear.copy()
    fog = 0.62 * (1 - level) ** 1.1
    b = b * (1 - fog) + np.array([226, 238, 250], np.float32) * fog
    tex = 22 * (1 - level)
    b = b + peb[..., None] * tex
    fa = fernm[..., None] * (0.95 * (1 - level) ** 0.8)
    b = b * (1 - fa) + 255 * fa
    return b


def droplets(level, n, seed=5):
    """Melt-water droplets, more as the frost melts; a few slide down."""
    rng = np.random.default_rng(seed)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    count = int(10 + 70 * level * (1 - level) * 4) if level < 1 else 0
    for k in range(count):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        r = rng.uniform(4, 11)
        if k % 7 == 0:
            y += (n % 120) * 1.4
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 50), outline=(255, 255, 255, 140), width=2)
        d.ellipse((x - r * 0.4, y - r * 0.5, x - r * 0.05, y - r * 0.15), fill=(255, 255, 255, 200))
    return lay


def flake(r):
    """A six-armed snowflake with small side branches."""
    S = int(r * 4) + 4
    im = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(im)
    c = S / 2
    for k in range(6):
        a = math.pi / 3 * k
        ex, ey = c + r * 1.8 * math.cos(a), c + r * 1.8 * math.sin(a)
        d.line([(c, c), (ex, ey)], fill=255, width=max(1, int(r / 4)))
        for t in (0.5, 0.75):
            bx, by = c + r * 1.8 * t * math.cos(a), c + r * 1.8 * t * math.sin(a)
            for s_ in (-1, 1):
                b = a + s_ * 0.8
                d.line([(bx, by), (bx + r * 0.5 * math.cos(b), by + r * 0.5 * math.sin(b))], fill=255,
                       width=max(1, int(r / 6)))
    return im.filter(ImageFilter.GaussianBlur(0.6))


_rng = np.random.default_rng(31)
SNOW = [(_rng.uniform(0, W), _rng.uniform(0, H), _rng.uniform(2, 6), _rng.uniform(1.2, 3.2)) for _ in range(80)]
FLAKES = [(_rng.uniform(0, W), _rng.uniform(0, H), r, _rng.uniform(1.0, 2.4), _rng.uniform(0, 360), _rng.normal(0, 1.5),
           flake(r)) for r in _rng.uniform(7, 20, 26)]


def snow_layer(n):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for x, y, r, v in SNOW:
        yy = (y + n * v * 2) % H
        xx = x + 18 * math.sin(n / 24 + x)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 255, 255, 210))
    for x, y, r, v, a0, spin, fm in FLAKES:
        yy = (y + n * v * 2) % (H + 80) - 40
        xx = x + 26 * math.sin(n / 30 + y)
        f = fm.rotate(a0 + spin * n, resample=Image.BILINEAR)
        white = Image.new("RGBA", f.size, (255, 255, 255, 0))
        white.putalpha(f.point(lambda v: int(v * 0.9)))
        lay.alpha_composite(white, (int(xx - f.width / 2), int(yy - f.height / 2)))
    return lay.filter(ImageFilter.GaussianBlur(0.5))


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


# ---------------- cracks and shards ----------------

def crack_paths(seed=21):
    """Cracks as polylines tagged with the hit (0, 1, 2) they appear on: jagged radial cracks from the impact,
    branches off them, and jagged rings joining them."""
    rng = np.random.default_rng(seed)
    cx, cy = IMPACT
    paths = []
    rays = []
    for k in range(11):
        ang = 2 * math.pi * k / 11 + rng.normal(0, 0.12)
        L = rng.uniform(900, 1500)
        pts = [(cx, cy)]
        a = ang
        for j in range(1, 40):
            a += rng.normal(0, 0.10)
            r = L * j / 39
            pts.append((cx + r * math.cos(a) + rng.normal(0, 3), cy + r * math.sin(a) + rng.normal(0, 3)))
        rays.append(pts)
        # hit 0: first 22% of each ray; hit 1: to 55%; hit 2: all
        for hit, (a0, a1) in enumerate(((0, 0.22), (0.22, 0.55), (0.55, 1.0))):
            i0, i1 = int(a0 * 39), int(a1 * 39) + 1
            paths.append((hit, pts[i0:i1]))
        for b in range(rng.integers(2, 4)):                                  # branches
            j = int(rng.uniform(6, 34))
            bx, by = pts[j]
            ba = a + rng.choice([-1, 1]) * rng.uniform(0.4, 0.9)
            bl = rng.uniform(80, 260)
            bp = [(bx, by)]
            for q in range(1, 10):
                ba += rng.normal(0, 0.15)
                bp.append((bx + bl * q / 9 * math.cos(ba), by + bl * q / 9 * math.sin(ba)))
            paths.append((0 if j < 9 else (1 if j < 22 else 2), bp))
    for hit, rad in ((0, 0.10), (1, 0.24), (2, 0.42)):                       # rings
        idx = int(rad * 39)
        for k in range(len(rays)):
            if rng.random() < 0.25:
                continue
            p0, p1 = rays[k][idx], rays[(k + 1) % len(rays)][idx]
            mid = ((p0[0] + p1[0]) / 2 + rng.normal(0, 14), (p0[1] + p1[1]) / 2 + rng.normal(0, 14))
            paths.append((hit, [p0, mid, p1]))
    return paths


def crack_layers(paths):
    """For each hit, the cracks drawn so far: a bright white line with a darker edge (an ice crack), and a mask of
    where light seeps through."""
    out = []
    for hit in range(3):
        lines = Image.new("L", (W, H), 0)
        dark = Image.new("L", (W, H), 0)
        dl, dd = ImageDraw.Draw(lines), ImageDraw.Draw(dark)
        for h, pts in paths:
            if h <= hit:
                dd.line([(x + 2, y + 2) for x, y in pts], fill=255, width=4)
                dl.line(pts, fill=255, width=4 if h == 0 else 3)
        glow = lines.filter(ImageFilter.GaussianBlur(14))
        out.append((np.asarray(lines, np.float32) / 255, np.asarray(dark.filter(ImageFilter.GaussianBlur(1.2)),
                                                                     np.float32) / 255,
                    np.clip(np.asarray(glow, np.float32) / 255 * 3, 0, 1)))
    return out


def with_cracks(frost, clear, layer, grow=1.0, flash=0.0):
    lines, dark, glow = layer
    a = frost.copy()
    seep = glow[..., None] * 0.55 * grow                                   # the picture shows through the cracks
    a = a * (1 - seep) + clear * seep
    a = a * (1 - dark[..., None] * 0.22 * grow)
    a = a * (1 - lines[..., None] * grow) + 255 * lines[..., None] * grow
    if flash:
        a = a + glow[..., None] * 120 * flash
    return a


def shards(img, seed=4):
    """Voronoi shards (smaller near the impact) cut from the cracked pane, each with its own fall."""
    rng = np.random.default_rng(seed)
    sub = cv2.Subdiv2D((0, 0, W, H))
    cx, cy = IMPACT
    pts = []
    for _ in range(46):
        r = abs(rng.normal(0, 520))
        a = rng.uniform(0, 2 * math.pi)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 1.4
        if 2 < x < W - 2 and 2 < y < H - 2:
            pts.append((float(x), float(y)))
    for x in (2, W / 3, 2 * W / 3, W - 3):                                  # make sure the edges are covered
        for y in (2, H / 4, H / 2, 3 * H / 4, H - 3):
            pts.append((float(x) + rng.normal(0, 8) if 2 < x < W - 3 else float(x), float(y)))
    for p in pts:
        sub.insert(p)
    facets, centres = sub.getVoronoiFacetList([])
    rgb = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    out = []
    for poly, c in zip(facets, centres):
        poly = [(float(np.clip(x, 0, W)), float(np.clip(y, 0, H))) for x, y in poly]
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        x0, y0, x1, y1 = int(min(xs)), int(min(ys)), int(math.ceil(max(xs))), int(math.ceil(max(ys)))
        if x1 - x0 < 3 or y1 - y0 < 3:
            continue
        m = Image.new("L", (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(m).polygon([(x - x0, y - y0) for x, y in poly], fill=255)
        piece = rgb.crop((x0, y0, x1, y1)).convert("RGBA")
        edge = m.filter(ImageFilter.MinFilter(3))
        piece.putalpha(m)
        # a bright bevel along each shard's edge
        rim = Image.new("RGBA", piece.size, (255, 255, 255, 0))
        rim.putalpha(Image.fromarray(np.clip(np.asarray(m, np.int16) - np.asarray(edge, np.int16), 0, 255)
                                     .astype(np.uint8)).point(lambda v: int(v * 0.8)))
        piece.alpha_composite(rim)
        d = math.hypot(c[0] - cx, c[1] - cy)
        out.append(dict(img=piece, x=x0, y=y0, delay=d / 95, vx=(c[0] - cx) / 60 + rng.normal(0, 2),
                        vy=rng.uniform(-6, 1), spin=rng.normal(0, 4), cxy=(c[0] - x0, c[1] - y0)))
    return out


def draw_shards(base, pieces, t):
    """t = frames since the shatter."""
    im = base.copy()
    for p in pieces:
        tt = t - p["delay"]
        if tt <= 0:
            im.alpha_composite(p["img"], (p["x"], p["y"]))
            continue
        dx = p["vx"] * tt
        dy = p["vy"] * tt + 1.6 * tt * tt
        if p["y"] + dy > H + 50:
            continue
        a = max(0.0, 1 - tt / 34)
        if a <= 0:
            continue
        rot = p["img"].rotate(p["spin"] * tt, resample=Image.BILINEAR, expand=True)
        if a < 1:
            rot.putalpha(rot.getchannel("A").point(lambda v: int(v * a)))
        ox = p["x"] + dx - (rot.width - p["img"].width) / 2
        oy = p["y"] + dy - (rot.height - p["img"].height) / 2
        im.alpha_composite(rot, (int(ox), int(oy)))
    return im


# ---------------- music ----------------

def music(path, seconds):
    SR, beat = M.SR, 60 / 84
    n = int((seconds + 3) * SR)
    box, pad, bells, fx = np.zeros(n), np.zeros(n), np.zeros(n), np.zeros(n)
    C4 = 261.63
    hz = lambda s: C4 * 2 ** (s / 12)
    chords = [[0, 4, 7, 12], [-3, 4, 9, 12], [-7, 5, 9, 12], [-5, 2, 7, 11]]   # C Am F G
    t, k = 0.0, 0
    while t < seconds + 1:
        ch = chords[k % 4]
        for j, st in enumerate([0, 1, 2, 3, 2, 1, 2, 3]):                   # music-box arpeggio
            M.add(box, M.bell(hz(ch[st] + 12), 1.8) * (0.8 if j == 0 else 0.55), t + j * beat / 2)
        for s in ch[:3]:
            M.add(pad, M.pad_note(hz(s - 12), beat * 4 + 1.5), t)
        t += beat * 4
        k += 1
    rng = np.random.default_rng(3)
    t = beat * 4                                                            # soft sleigh bells on the off-beats
    while t < seconds:
        m = int(0.12 * SR)
        tt = np.arange(m) / SR
        jingle = sum(np.sin(2 * np.pi * f * tt) for f in (5200, 6300, 7400, 8800)) * np.exp(-tt / 0.03)
        jingle += rng.normal(0, 0.4, m) * np.exp(-tt / 0.02)
        M.add(bells, jingle * 0.05, t + beat / 2)
        t += beat
    def crack(level):
        m = int(0.45 * SR)
        tt = np.arange(m) / SR
        x = rng.normal(0, 1, m) * np.exp(-tt / 0.012)                    # the snap
        for f in (1900, 3100, 4700):                                     # the ice's ring
            x += np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.09) * 0.35
        x += np.sin(2 * np.pi * 90 * tt) * np.exp(-tt / 0.08) * 0.8      # a low thud
        for _ in range(5):                                               # small creaks after
            st = rng.uniform(0.04, 0.3)
            i = int(st * SR)
            k = int(0.01 * SR)
            x[i:i + k] += rng.normal(0, 0.5, k) * np.exp(-np.arange(k) / SR / 0.003)
        return x * level

    for j, f0 in enumerate(HITS):
        M.add(fx, crack(0.35 + 0.12 * j), f0 / FPS)
    t0 = SHATTER / FPS                                                      # the shatter: a crack, then tinkles
    M.add(fx, crack(0.7), t0)
    for _ in range(26):
        f = rng.uniform(2600, 7200)
        M.add(fx, M.bell(f, 0.6) * rng.uniform(0.03, 0.07), t0 + rng.uniform(0.05, 1.0))
    t1 = OFFER_AT / FPS - 0.3                                               # sparkle on the reveal
    for j, f in enumerate((2093, 2637, 3136, 4186, 5274)):
        M.add(fx, M.bell(f, 1.2) * 0.12, t1 + 0.06 * j)
    mix = 0.42 * box + 0.35 * M.lowpass(pad, 1500) + bells + 0.9 * fx
    mix = M.reverb(mix, seconds=2.6, mix=0.32, seed=2)[: int(seconds * SR)]
    mix *= M.env(len(mix), 0.4, 2.0)
    mix *= 10 ** (-3 / 20) / (np.max(np.abs(mix)) + 1e-9)
    dly = int(0.012 * SR)
    right = np.concatenate([np.zeros(dly), mix[:-dly]]) * 0.95 + mix * 0.05
    pcm = (np.stack([mix, right], 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    args = sys.argv[1:]
    preview = None
    if "--preview" in args:
        k = args.index("--preview")
        preview, args = args[k + 1:k + 3], args[:k]
    assets, photos, out = args
    clear_im = clear_picture(assets, photos)
    clear = np.asarray(clear_im.convert("RGB"), np.float32)
    fernm, peb = frost_ferns(), pebbled()
    frost = frosted(clear, 0.0, fernm, peb)
    layers = crack_layers(crack_paths())
    cracked = with_cracks(frost, clear, layers[2])
    pieces = shards(cracked)
    offer = offer_layer()
    blur_cache = {}

    def behind(k):
        """The picture behind the falling shards: soft and bright at first, sharpening over 20 frames."""
        k = min(20, k)
        if k not in blur_cache:
            p = ease(k / 20)
            r = 18 * (1 - p)
            a = cv2.GaussianBlur(clear, (0, 0), r) if r > 0.4 else clear
            a = a + (1 - p) * 40
            blur_cache[k] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
        return blur_cache[k]

    def shake(img, n):
        """A small jolt for a few frames after each hit."""
        for f0 in HITS + [SHATTER]:
            if 0 <= n - f0 < 7:
                k = n - f0
                amp = 10 * (1 - k / 7)
                dx, dy = amp * math.sin(k * 2.7), amp * math.cos(k * 3.3)
                M_ = np.float32([[1.02, 0, -W * 0.01 + dx], [0, 1.02, -H * 0.01 + dy]])
                return cv2.warpAffine(img, M_, (W, H), borderMode=cv2.BORDER_REPLICATE)
        return img

    title = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(title)
    ft = font("cormorant-garamond", 600, 118, "italic")
    for dx, dy, col in ((0, 6, (40, 70, 120, 150)), (3, 4, (40, 70, 120, 150)), (0, 0, (255, 255, 255, 255))):
        td.text((W / 2 + dx, 900 + dy), "Winter is here", font=ft, fill=col, anchor="mm")
    td.text((W / 2, 1010), "\u2744", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 60),
            fill=(255, 255, 255, 230), anchor="mm")

    def frame(n):
        if n < SHATTER:
            hit = max([-1] + [i for i, f0 in enumerate(HITS) if n >= f0])
            if hit < 0:
                g = 0.04 * (0.5 + 0.5 * math.sin(n / 6))                   # light glinting through the frost
                a = frost * (1 - g) + 255 * g
            else:
                k = n - HITS[hit]
                grow = ease(k / 6)
                flash = max(0.0, 1 - k / 8)
                base = frost if hit == 0 else with_cracks(frost, clear, layers[hit - 1])
                a = base * (1 - grow) + with_cracks(frost, clear, layers[hit], 1.0, flash) * grow
            pil = Image.fromarray(np.clip(shake(a.astype(np.float32), n), 0, 255).astype(np.uint8)).convert("RGBA")
            ta = min(1.0, n / 12) * (1.0 if n < HITS[1] else max(0.0, 1 - (n - HITS[1]) / 10))
            if ta > 0:
                pil.alpha_composite(title if ta >= 1 else Image.fromarray(
                    (np.asarray(title, np.float32) * [1, 1, 1, ta]).astype(np.uint8)))
        else:
            pil = draw_shards(behind(n - SHATTER), pieces, n - SHATTER)
            if n - SHATTER < 7:
                pil = Image.fromarray(shake(np.asarray(pil.convert("RGB"), np.float32), n).clip(0, 255)
                                      .astype(np.uint8)).convert("RGBA")
        if n >= OFFER_AT:
            a = ease((n - OFFER_AT) / 12)
            lay = offer if a >= 1 else Image.fromarray((np.asarray(offer, np.float32) * [1, 1, 1, a]).astype(np.uint8))
            pil.alpha_composite(lay, (0, int(18 * (1 - a))))
        pil.alpha_composite(snow_layer(n))
        return pil.convert("RGB")

    if preview:
        d, fs = preview
        for n in map(int, fs.split(",")):
            frame(n).resize((360, 640), Image.LANCZOS).save(os.path.join(d, f"df_{n:03d}.png"))
        return
    tmp = tempfile.mkdtemp()
    try:
        for n in range(N):
            frame(n).save(os.path.join(tmp, f"{n:04d}.png"), compress_level=1)
        wav = os.path.join(tmp, "music.wav")
        music(wav, N / FPS)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i",
                        os.path.join(tmp, "%04d.png"), "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                        "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", out], check=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(out)


if __name__ == "__main__":
    main()
