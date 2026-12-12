"""Kala Kari Christmas wishes reel.

Inspired by the reference "gift box opens and Santa waves" reel (30 fps, ~14 s, 1080x1920),
with an original plush Santa drawn in code:
  0-1.5 s   a maroon gift box with a gold satin bow on snow, fairy-light bokeh, snowfall
  1.5-3.8 s the bow unties: loops pull in, tails drop, the satin ribbons slide off onto the snow
  3.7-4.7 s the box jiggles with golden light leaking from the lid seam
  4.7-5.7 s the lid pops off and spins away; light and sparkles burst out
  5.7-8.7 s Santa peeks over the rim, climbs out and hops onto the box,
            holding a Kala Kari shopping bag
  8.7-9.7 s two plush reindeer hop in from the sides
  10 s      "Merry Christmas" writes itself on the music's big hit and Santa waves
  11-14 s   wishes and the website settle in on the snow

Usage (from marketing/):
    python3 reels/christmas_gift_reel.py <ref.mp4> <fonts_dir> <out.mp4> [--preview dir frames_csv]
The reference video only supplies the music.
"""
import math
import os
import subprocess
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS, W, H = 30, 1080, 1920
N = 418
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO_DIR = os.path.join(HERE, "..", "..", "brand", "logo")

# timeline (frames)
LOOPS = (45, 70)        # bow loops pull in
TAILS = (60, 88)        # tails drop as the knot lets go
SLIDE = (75, 108)       # ribbons slide off the box
CURLS = (88, 118)       # ribbons settle on the snow
JIGGLE = (112, 142)
POP = (142, 168)
PEEK = (172, 196)
LOOK = (196, 218)
CLIMB = (218, 244)
HOP = (244, 262)
WAVE = 300
MERRY = (300, 334)
WISH = (340, 368)
SIGN = (368, 392)

MAROON_TXT = (110, 20, 32)

# box geometry (front face, plus a depth offset to the back-right)
BX0, BX1, BY0, BY1 = 350, 730, 1090, 1450
DX, DY = 120, -70
LID_H, LID_PAD = 92, 16
TOPC = ((BX0 + BX1) / 2 + DX / 2, BY0 + DY / 2)          # centre of the box top
CX0, CY0, CW, CH = 280, 860, 640, 660                      # local canvas that holds the box
SS = 2
SANTA_S = 0.85

FONTS = None
A = None


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def clamp(t):
    return min(max(t, 0.0), 1.0)


def ease(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in(t):
    t = clamp(t)
    return t ** 2.2


def back(t):
    t = clamp(t)
    c = 1.6
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def prog(n, span):
    return (n - span[0]) / (span[1] - span[0])


def comp(dst, src, pos):
    """alpha_composite that tolerates sources hanging off the edges."""
    x, y = int(round(pos[0])), int(round(pos[1]))
    sx0, sy0 = max(0, -x), max(0, -y)
    sx1, sy1 = min(src.width, dst.width - x), min(src.height, dst.height - y)
    if sx1 <= sx0 or sy1 <= sy0:
        return
    dst.alpha_composite(src.crop((sx0, sy0, sx1, sy1)), (x + sx0, y + sy0))


def fade(im, a):
    im = im.copy()
    im.putalpha(Image.fromarray((np.asarray(im)[..., 3] * a).astype(np.uint8)))
    return im


# ---------------------------------------------------------------- shading helpers
def mask_of(size, draw):
    im = Image.new("L", size, 0)
    draw(ImageDraw.Draw(im))
    return np.asarray(im)


def noise(shape, sigma, seed):
    rng = np.random.default_rng(seed)
    return cv2.GaussianBlur(rng.normal(0, 1, shape).astype(np.float32), (0, 0), sigma)


def plush(mask, color, soft=14, fur=False, seed=0):
    """Turn a 0-255 mask into a softly lit, rounded part (light from the top left)."""
    m = mask.astype(np.float32) / 255
    d = cv2.distanceTransform((mask > 127).astype(np.uint8), cv2.DIST_L2, 5)
    k = np.clip(d / soft, 0, 1)
    shade = 0.62 + 0.38 * np.sqrt(k)
    sh = max(1, int(soft * 0.45))
    shifted = np.roll(np.roll(m, sh, 0), sh, 1)
    hl = cv2.GaussianBlur(np.clip(m - shifted, 0, 1), (0, 0), soft * 0.35) * 0.5
    col = np.array(color, np.float32)
    rgb = col[None, None, :] * shade[..., None] + hl[..., None] * (255 - col) * 0.9
    if fur:
        rgb += noise(mask.shape, 1.2, seed)[..., None] * 14
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), (m * 255).astype(np.uint8)]), "RGBA")


def satin(mask, phase=None):
    """Gold satin: a bright sheen down the middle of each band, plus an optional travelling glint."""
    h, w = mask.shape
    m = mask.astype(np.float32) / 255
    d = cv2.distanceTransform((mask > 127).astype(np.uint8), cv2.DIST_L2, 5)
    k = np.clip(d / 18, 0, 1)
    base = np.array([190, 136, 54], np.float32)
    hi = np.array([255, 226, 150], np.float32)
    rgb = base * (1 - k[..., None]) + hi * k[..., None]
    if phase is not None:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        u = (xx + yy * 0.6) / (w + h * 0.6)
        rgb += np.exp(-((u - phase) / 0.035) ** 2)[..., None] * 95
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), (m * 255).astype(np.uint8)]), "RGBA")


def glint_phase(n):
    return clamp((n - 8) / 30) * 1.4 - 0.2 if n < 42 else None


# ---------------------------------------------------------------- background
def background():
    rng = np.random.default_rng(4)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32) + np.array([14, 30, 22])
    needles = np.zeros((H, W), np.float32)
    for _ in range(900):
        x, y = rng.uniform(-50, W + 50), rng.uniform(-80, H * 0.62)
        ang = rng.uniform(0.5, 2.6)
        ln = rng.uniform(30, 90)
        cv2.line(needles, (int(x), int(y)), (int(x + math.cos(ang) * ln), int(y + math.sin(ang) * ln)),
                 rng.uniform(0.3, 1.0), 3, cv2.LINE_AA)
    needles = cv2.GaussianBlur(needles, (0, 0), 7)
    img += needles[..., None] * np.array([24, 52, 30])
    warm = np.exp(-((xx - W / 2) ** 2 / (W * 0.55) ** 2 + (yy - H * 0.55) ** 2 / (H * 0.35) ** 2))
    img += warm[..., None] * np.array([50, 34, 12])
    horizon = H * 0.64
    t = np.clip((yy - horizon) / 90, 0, 1)
    t = t * t * (3 - 2 * t)
    snow = np.array([236, 236, 242]) - ((yy - horizon) / H * 30)[..., None] * np.array([1, 1, 0.4])
    snow = snow + (noise((H, W), 6, 5) * 26)[..., None] + (noise((H, W), 1.0, 6) * 6)[..., None]
    snow = snow + warm[..., None] * np.array([18, 10, 0])
    img = img * (1 - t[..., None]) + snow * t[..., None]
    return np.clip(img, 0, 255)


def bokeh_set():
    rng = np.random.default_rng(8)
    out = []
    for _ in range(30):
        r = int(rng.uniform(12, 48))
        spr = np.zeros((r * 2 + 30, r * 2 + 30), np.float32)
        cv2.circle(spr, (r + 15, r + 15), r, 1.0, -1, cv2.LINE_AA)
        spr = cv2.GaussianBlur(spr, (0, 0), 5)
        out.append(dict(x=int(rng.uniform(0, W)), y=int(rng.uniform(20, H * 0.6)), spr=spr,
                        c=np.array([255, rng.uniform(190, 225), rng.uniform(110, 150)], np.float32),
                        ph=rng.uniform(0, 6.28), sp=rng.uniform(0.05, 0.12), a=rng.uniform(0.25, 0.6)))
    return out


def add_sprite(img, spr, x, y, col, a):
    h, w = spr.shape
    x0, y0 = x - w // 2, y - h // 2
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb:
        return
    img[ya:yb, xa:xb] += spr[ya - y0:yb - y0, xa - x0:xb - x0][..., None] * col * a


# ---------------------------------------------------------------- the box
def L(x, y):
    """Frame coords -> local 2x box canvas coords."""
    return ((x - CX0) * SS, (y - CY0) * SS)


def box_faces():
    size = (CW * SS, CH * SS)
    front = mask_of(size, lambda d: d.polygon([L(BX0, BY0), L(BX1, BY0), L(BX1, BY1), L(BX0, BY1)], fill=255))
    side = mask_of(size, lambda d: d.polygon([L(BX1, BY0), L(BX1 + DX, BY0 + DY), L(BX1 + DX, BY1 + DY), L(BX1, BY1)], fill=255))
    yy = np.mgrid[0:size[1], 0:size[0]][0].astype(np.float32)
    tex = noise((size[1], size[0]), 1.2, 30) * 5 + noise((size[1], size[0]), 20, 31) * 10
    fy = (yy / SS + CY0 - BY0) / (BY1 - BY0)
    fcol = np.array([150, 20, 36]) * (1.08 - 0.3 * fy)[..., None] + tex[..., None]
    scol = np.array([92, 10, 22]) * (1.0 - 0.25 * fy)[..., None] + tex[..., None]
    rgb = fcol * (front[..., None] / 255.0) + scol * (side[..., None] / 255.0)
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.maximum(front, side)]), "RGBA")
    d = ImageDraw.Draw(im)
    d.line([L(BX1, BY0), L(BX1, BY1)], fill=(196, 60, 74, 200), width=3 * SS)
    d.line([L(BX0, BY1), L(BX1, BY1)], fill=(60, 4, 12, 200), width=2 * SS)
    return im.resize((CW, CH), Image.LANCZOS)


def interior(glow):
    size = (CW * SS, CH * SS)
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon([L(BX0, BY0), L(BX1, BY0), L(BX1 + DX, BY0 + DY), L(BX0 + DX, BY0 + DY)], fill=(52, 6, 12, 255))
    if glow > 0:
        g = Image.new("RGBA", size, (0, 0, 0, 0))
        ImageDraw.Draw(g).polygon([L(BX0 + 30, BY0 - 8), L(BX1 - 10, BY0 - 8), L(BX1 + DX - 30, BY0 + DY + 8),
                                   L(BX0 + DX + 10, BY0 + DY + 8)], fill=(255, 214, 130, int(235 * glow)))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))
    return im.resize((CW, CH), Image.LANCZOS)


def body_ribbons(n):
    """Ribbon bands on the box body; they slide down and drop away during SLIDE."""
    s = ease_in(prog(n, SLIDE))
    if s >= 1:
        return None
    size = (CW * SS, CH * SS)
    cx = (BX0 + BX1) / 2
    top = BY0 + (BY1 - BY0) * s
    st = max(top, BY0 + 150)

    def draw(d):
        d.polygon([L(cx - 30, top), L(cx + 30, top), L(cx + 30, BY1), L(cx - 30, BY1)], fill=255)
        if st < BY1 - 60:
            d.polygon([L(BX1, st), L(BX1 + DX, st + DY), L(BX1 + DX, st + DY + 56), L(BX1, st + 56)], fill=255)
    im = satin(mask_of(size, draw), glint_phase(n))
    if s > 0:
        im = fade(im, 1 - s ** 3)
    return im.resize((CW, CH), Image.LANCZOS)


def lid_sprite(n):
    """Lid with its ribbon and bow; returns (image, frame position of its top-left)."""
    ox, oy = BX0 - LID_PAD - 20, BY0 - LID_H * 0.55 + DY - 300
    w, h = (BX1 - BX0 + 2 * LID_PAD + DX + 60) * SS, int((LID_H - DY + 340) * SS)

    def P(x, y):
        return ((x - ox) * SS, (y - oy) * SS)

    lx0, lx1 = BX0 - LID_PAD, BX1 + LID_PAD
    ly0 = BY0 - LID_H * 0.55
    ly1 = ly0 + LID_H
    size = (int(w), int(h))
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    fm = mask_of(size, lambda d: d.polygon([P(lx0, ly0), P(lx1, ly0), P(lx1, ly1), P(lx0, ly1)], fill=255))
    sm = mask_of(size, lambda d: d.polygon([P(lx1, ly0), P(lx1 + DX, ly0 + DY), P(lx1 + DX, ly1 + DY), P(lx1, ly1)], fill=255))
    tm = mask_of(size, lambda d: d.polygon([P(lx0, ly0), P(lx1, ly0), P(lx1 + DX, ly0 + DY), P(lx0 + DX, ly0 + DY)], fill=255))
    im.alpha_composite(plush(tm, (176, 34, 50), soft=10))
    im.alpha_composite(plush(fm, (152, 22, 38), soft=10))
    im.alpha_composite(plush(sm, (98, 12, 24), soft=8))
    ImageDraw.Draw(im).line([P(lx0, ly0), P(lx1, ly0)], fill=(214, 84, 96, 220), width=2 * SS)
    lidm = np.maximum(np.maximum(fm, sm), tm).astype(np.float32) / 255
    # the lid's ribbons slide off to the right
    s = ease_in(prog(n, SLIDE))
    if s < 1:
        off = s * 260
        cx = (BX0 + BX1) / 2 + off

        def draw(d):
            d.polygon([P(cx - 30, ly0), P(cx + 30, ly0), P(cx + 30, ly1), P(cx - 30, ly1)], fill=255)
            d.polygon([P(cx - 30, ly0), P(cx + 30, ly0), P(cx + 30 + DX, ly0 + DY), P(cx - 30 + DX, ly0 + DY)], fill=255)
            d.polygon([P(lx0 + off, ly0 + DY / 2 - 20), P(lx1 + off, ly0 + DY / 2 - 20),
                       P(lx1 + DX + off, ly0 + DY / 2 - 20), P(lx1 + DX + off, ly0 + DY / 2 + 20),
                       P(lx0 + off, ly0 + DY / 2 + 20)], fill=255)
        bm = (mask_of(size, draw).astype(np.float32) * lidm).astype(np.uint8)
        im.alpha_composite(fade(satin(bm, glint_phase(n)), 1 - s ** 2))
    # the bow: loops pull in, tails droop and fall, then it all slips away
    lp, tp = ease(prog(n, LOOPS)), ease(prog(n, TAILS))
    bfade = 1 - ease(prog(n, (TAILS[1] - 8, SLIDE[1] - 6)))
    if bfade > 0:
        bx, by = (lx0 + lx1) / 2 + DX / 2, ly0 + DY / 2 - 10
        drop = 40 * ease(prog(n, (TAILS[1] - 10, SLIDE[1])))
        by += drop
        bow = Image.new("RGBA", size, (0, 0, 0, 0))
        for sgn in (-1, 1):
            ang = math.radians(58 + 28 * tp)
            ln = 70 + 130 * tp
            ex, ey = bx + sgn * math.cos(ang) * ln * 0.75, by + math.sin(ang) * ln
            bow.alpha_composite(satin(mask_of(size, lambda d: d.polygon(
                [P(bx - 14, by), P(bx + 14, by), P(ex + sgn * 20, ey), P(ex - sgn * 4, ey + 26), P(ex - sgn * 26, ey)], fill=255))))
        k = 1 - lp
        if k > 0.03:
            for sgn in (-1, 1):
                cx2, cy2 = bx + sgn * 78 * k, by - 40 * k
                rx, ry = 82 * k + 10, 50 * (0.6 + 0.4 * k)
                lm = mask_of(size, lambda d: d.ellipse(P(cx2 - rx, cy2 - ry) + P(cx2 + rx, cy2 + ry), fill=255))
                hole = mask_of(size, lambda d: d.ellipse(P(cx2 - rx * 0.55, cy2 - ry * 0.4) + P(cx2 + rx * 0.45, cy2 + ry * 0.35), fill=255))
                bow.alpha_composite(satin(np.clip(lm.astype(np.int16) - hole, 0, 255).astype(np.uint8)))
        bow.alpha_composite(satin(mask_of(size, lambda d: d.ellipse(P(bx - 30, by - 26) + P(bx + 30, by + 24), fill=255))))
        im.alpha_composite(fade(bow, bfade))
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS), (ox, oy)


def snow_curls(n):
    """The fallen ribbons, curling out across the snow either side of the box."""
    p = ease_out(prog(n, CURLS))
    if p <= 0:
        return None
    m = np.zeros((220, W), np.uint8)
    for (x0, x1, y0, amp, ph) in ((140, 370, 110, 22, 0.0), (800, 1020, 130, 26, 1.3)):
        pts = [(int(x0 + (x1 - x0) * t), int(y0 + math.sin(t * 8 + ph) * amp + t * 18))
               for t in np.linspace(0, 1, 60)]
        nvis = max(2, int(len(pts) * p))
        cv2.polylines(m, [np.array(pts[:nvis], np.int32)], False, 255, 22, cv2.LINE_AA)
    return satin(m)


def seam_glow(n):
    j = prog(n, JIGGLE)
    return 0.0 if j <= 0 else min(1.0, 0.25 + 0.75 * j)


# ---------------------------------------------------------------- Santa (original plush design)
SW, SH = 460, 660


def santa_parts():
    S = 2
    size = (SW * S, SH * S)

    def Q(x, y):
        return (int(x * S), int(y * S))

    def E(d, cx, cy, rx, ry):
        d.ellipse(Q(cx - rx, cy - ry) + Q(cx + rx, cy + ry), fill=255)

    def RR(d, x0, y0, x1, y1, r):
        d.rounded_rectangle(Q(x0, y0) + Q(x1, y1), r * S, fill=255)

    RED, FUR, BLACK, SKIN = (196, 22, 34), (250, 247, 244), (34, 26, 28), (250, 206, 178)
    body = Image.new("RGBA", size, (0, 0, 0, 0))
    body.alpha_composite(plush(mask_of(size, lambda d: (RR(d, 150, 500, 218, 610, 30), RR(d, 242, 500, 310, 610, 30))), RED, soft=20))
    body.alpha_composite(plush(mask_of(size, lambda d: (E(d, 176, 624, 50, 30), E(d, 286, 624, 50, 30),
                                                         d.rectangle(Q(146, 592) + Q(216, 624), fill=255),
                                                         d.rectangle(Q(244, 592) + Q(314, 624), fill=255))), BLACK, soft=14))
    coat = mask_of(size, lambda d: E(d, 230, 400, 160, 160))
    body.alpha_composite(plush(coat, RED, soft=40))

    def clip(m):
        return (m.astype(np.float32) * coat / 255).astype(np.uint8)

    body.alpha_composite(plush(clip(mask_of(size, lambda d: d.rectangle(Q(208, 240) + Q(252, 560), fill=255))), FUR, soft=14, fur=True, seed=1))
    hem = mask_of(size, lambda d: RR(d, 80, 490, 380, 540, 24))
    hem = (hem.astype(np.float32) * (cv2.dilate(coat, np.ones((31, 31), np.uint8)) > 0)).astype(np.uint8)
    body.alpha_composite(plush(hem, FUR, soft=16, fur=True, seed=2))
    body.alpha_composite(plush(clip(mask_of(size, lambda d: d.rectangle(Q(60, 412) + Q(400, 452), fill=255))), BLACK, soft=10))
    body.alpha_composite(plush(mask_of(size, lambda d: RR(d, 200, 404, 260, 460, 6)), (232, 184, 80), soft=8))
    body.alpha_composite(plush(mask_of(size, lambda d: d.rectangle(Q(215, 419) + Q(245, 445), fill=255)), (40, 26, 26), soft=4))
    # arm on the viewer's left, holding a Kala Kari shopping bag
    body.alpha_composite(plush(mask_of(size, lambda d: (d.line([Q(112, 300), Q(72, 432)], fill=255, width=74 * S),
                                                         E(d, 112, 300, 37, 37), E(d, 72, 432, 37, 37))), RED, soft=22))
    body.alpha_composite(plush(mask_of(size, lambda d: E(d, 70, 456, 42, 22)), FUR, soft=12, fur=True, seed=3))
    body.alpha_composite(plush(mask_of(size, lambda d: d.arc(Q(30, 476) + Q(112, 560), 180, 360, fill=255, width=7 * S)),
                               (226, 180, 86), soft=4))
    bag = Image.open(os.path.join(LOGO_DIR, "kalakari-favicon.png")).convert("RGBA").resize((124 * S, 124 * S), Image.LANCZOS)
    shadow = Image.new("RGBA", bag.size, (30, 6, 10, 0))
    shadow.putalpha(Image.fromarray((np.asarray(bag)[..., 3] * 0.5).astype(np.uint8)))
    body.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(8)), Q(12, 524))
    body.alpha_composite(bag, Q(9, 516))
    body.alpha_composite(plush(mask_of(size, lambda d: E(d, 72, 484, 28, 26)), FUR, soft=12, fur=True, seed=4))

    # head
    head = Image.new("RGBA", size, (0, 0, 0, 0))
    hx, hy = 230, 170
    head.alpha_composite(plush(mask_of(size, lambda d: d.polygon([Q(hx - 88, hy - 62), Q(hx + 86, hy - 62), Q(hx + 60, hy - 120),
                                                                   Q(hx + 10, hy - 158), Q(hx - 40, hy - 140), Q(hx - 76, hy - 98)], fill=255)),
                               RED, soft=24))
    head.alpha_composite(plush(mask_of(size, lambda d: d.polygon([Q(hx + 4, hy - 156), Q(hx + 60, hy - 122), Q(hx + 118, hy - 82),
                                                                   Q(hx + 128, hy - 60), Q(hx + 92, hy - 74), Q(hx + 40, hy - 112)], fill=255)),
                               (180, 18, 30), soft=14))
    head.alpha_composite(plush(mask_of(size, lambda d: E(d, hx, hy + 6, 74, 70)), SKIN, soft=30))
    for sx in (-1, 1):
        head.alpha_composite(plush(mask_of(size, lambda d: E(d, hx + sx * 44, hy + 30, 22, 16)), (246, 150, 150), soft=16)
                             .filter(ImageFilter.GaussianBlur(6)))
    beard = mask_of(size, lambda d: [E(d, x, y, r, r) for x, y, r in ((hx - 64, hy + 44, 40), (hx - 42, hy + 92, 48), (hx, hy + 112, 54),
                                                                       (hx + 42, hy + 92, 48), (hx + 64, hy + 44, 40), (hx, hy + 70, 50))])
    head.alpha_composite(plush(beard, FUR, soft=26, fur=True, seed=5))
    head.alpha_composite(plush(mask_of(size, lambda d: RR(d, hx - 96, hy - 80, hx + 96, hy - 38, 22)), FUR, soft=18, fur=True, seed=6))
    for sx in (-1, 1):
        head.alpha_composite(plush(mask_of(size, lambda d: E(d, hx + sx * 28, hy + 40, 30, 17)), FUR, soft=12, fur=True, seed=7))
        head.alpha_composite(plush(mask_of(size, lambda d: E(d, hx + sx * 30, hy - 18, 20, 8)), FUR, soft=6, fur=True, seed=8))
    head.alpha_composite(plush(mask_of(size, lambda d: E(d, hx, hy + 22, 17, 15)), (236, 150, 138), soft=14))
    head.alpha_composite(plush(mask_of(size, lambda d: E(d, hx + 128, hy - 56, 28, 28)), FUR, soft=20, fur=True, seed=9))
    eyes = head.copy()
    d = ImageDraw.Draw(eyes)
    for sx in (-1, 1):
        ex, ey = hx + sx * 30, hy + 2
        d.ellipse(Q(ex - 9, ey - 11) + Q(ex + 9, ey + 11), fill=(42, 26, 22))
        d.ellipse(Q(ex - 1, ey - 7) + Q(ex + 4, ey - 2), fill=(255, 255, 255))
    blink = head.copy()
    d = ImageDraw.Draw(blink)
    for sx in (-1, 1):
        ex, ey = hx + sx * 30, hy + 2
        d.arc(Q(ex - 11, ey - 8) + Q(ex + 11, ey + 8), 200, 340, fill=(42, 26, 22), width=4 * S)

    # waving arm (viewer's right): hangs down from a pivot at the centre of its canvas
    asz = (480 * S, 480 * S)
    arm = Image.new("RGBA", asz, (0, 0, 0, 0))
    arm.alpha_composite(plush(mask_of(asz, lambda d: (d.line([Q(240, 240), Q(244, 350)], fill=255, width=72 * S),
                                                     E(d, 240, 240, 37, 37), E(d, 244, 350, 37, 37))), RED, soft=22))
    arm.alpha_composite(plush(mask_of(asz, lambda d: E(d, 244, 380, 44, 20)), FUR, soft=12, fur=True, seed=10))
    arm.alpha_composite(plush(mask_of(asz, lambda d: (E(d, 244, 408, 30, 26), E(d, 274, 400, 13, 15))), FUR, soft=14, fur=True, seed=11))
    ds = lambda im: im.resize((im.width // S, im.height // S), Image.LANCZOS)
    return dict(body=ds(body), head=ds(eyes), blink=ds(blink), arm=ds(arm))


REIN = (262, 292)       # reindeer hop in from the sides


def reindeer():
    """An original plush reindeer facing right (brown nose, maroon collar with a gold bell)."""
    S = 2
    size = (400 * S, 400 * S)

    def Q(x, y):
        return (int(x * S), int(y * S))

    def E(d, cx, cy, rx, ry):
        d.ellipse(Q(cx - rx, cy - ry) + Q(cx + rx, cy + ry), fill=255)

    FUR, BELLY, DARK, ANT = (150, 96, 60), (226, 192, 148), (58, 34, 26), (206, 168, 118)
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    ant = mask_of(size, lambda d: [d.line([Q(*a), Q(*b)], fill=255, width=13 * S) for a, b in (
        ((272, 118), (244, 44)), ((256, 80), (222, 62)), ((250, 58), (268, 30)),
        ((322, 116), (350, 40)), ((338, 76), (374, 60)), ((346, 54), (330, 26)))])
    im.alpha_composite(plush(ant, ANT, soft=6))
    im.alpha_composite(plush(mask_of(size, lambda d: [d.rounded_rectangle(Q(x, 300) + Q(x + 34, 386), 14 * S, fill=255)
                                                      for x in (104, 146, 236, 276)]), FUR, soft=12))
    im.alpha_composite(plush(mask_of(size, lambda d: [E(d, x + 17, 384, 21, 13) for x in (104, 146, 236, 276)]), DARK, soft=8))
    im.alpha_composite(plush(mask_of(size, lambda d: E(d, 86, 236, 22, 20)), (246, 238, 228), soft=10, fur=True, seed=20))
    im.alpha_composite(plush(mask_of(size, lambda d: (E(d, 200, 272, 122, 80),
                                                     d.polygon([Q(250, 230), Q(286, 170), Q(330, 196), Q(306, 270)], fill=255))),
                             FUR, soft=34, fur=True, seed=21))
    im.alpha_composite(plush(mask_of(size, lambda d: E(d, 206, 300, 84, 40)), BELLY, soft=22, fur=True, seed=22))
    im.alpha_composite(plush(mask_of(size, lambda d: (E(d, 254, 128, 26, 13), E(d, 342, 124, 26, 13))), FUR, soft=8))
    im.alpha_composite(plush(mask_of(size, lambda d: E(d, 300, 168, 62, 58)), FUR, soft=26, fur=True, seed=23))
    im.alpha_composite(plush(mask_of(size, lambda d: E(d, 334, 196, 42, 31)), BELLY, soft=18, fur=True, seed=24))
    im.alpha_composite(plush(mask_of(size, lambda d: E(d, 364, 186, 14, 11)), DARK, soft=8))
    im.alpha_composite(plush(mask_of(size, lambda d: d.polygon([Q(262, 220), Q(326, 236), Q(322, 256), Q(256, 240)], fill=255)),
                             (128, 18, 34), soft=6))
    im.alpha_composite(plush(mask_of(size, lambda d: E(d, 292, 258, 15, 15)), (232, 184, 80), soft=8))
    d = ImageDraw.Draw(im)
    d.ellipse(Q(298, 146) + Q(314, 166), fill=(36, 22, 18))
    d.ellipse(Q(305, 149) + Q(310, 154), fill=(255, 255, 255))
    d.arc(Q(320, 200) + Q(346, 218), 20, 160, fill=(90, 50, 36), width=3 * S)
    ck = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(ck).ellipse(Q(276, 176) + Q(300, 192), fill=(240, 140, 130, 150))
    im.alpha_composite(ck.filter(ImageFilter.GaussianBlur(5)))
    return im.resize((400, 400), Image.LANCZOS)


def reindeer_draw(im, n):
    if n < REIN[0]:
        return
    base = A["reindeer"]
    for k, (x1, feet, sc, side, delay) in enumerate(((175, 1452, 0.72, -1, 0), (968, 1432, 0.6, 1, 7))):
        t = prog(n, (REIN[0] + delay, REIN[1] + delay))
        if t <= 0:
            continue
        x0 = -260 if side < 0 else W + 260
        x = x0 + (x1 - x0) * ease_out(t)
        hop = abs(math.sin(clamp(t) * math.pi * 3)) * 70 * (1 - clamp(t) * 0.6)
        bob = math.sin((n - REIN[1]) / 7 + k * 2) * 4 if t >= 1 else 0
        spr = base if side < 0 else base.transpose(Image.FLIP_LEFT_RIGHT)
        tilt = math.sin((n - REIN[1]) / 9 + k) * 3 if t >= 1 else -side * 6 * math.sin(clamp(t) * math.pi * 3)
        spr = spr.resize((int(400 * sc), int(400 * sc)), Image.LANCZOS).rotate(tilt, center=(200 * sc, 386 * sc), resample=Image.BICUBIC)
        sh = Image.new("L", (W, H), 0)
        ImageDraw.Draw(sh).ellipse((x - 120 * sc, feet - 12, x + 120 * sc, feet + 14), fill=int(100 * (1 - hop / 90)))
        im.paste((40, 30, 40), (0, 0), sh.filter(ImageFilter.GaussianBlur(10)))
        comp(im, spr, (x - 200 * sc, feet - 386 * sc - hop + bob))


def mitten():
    S = 2
    m = mask_of((90 * S, 70 * S), lambda d: d.ellipse((6 * S, 10 * S, 84 * S, 66 * S), fill=255))
    return plush(m, (250, 247, 244), soft=14, fur=True, seed=12).resize((int(90 * SANTA_S), int(70 * SANTA_S)), Image.LANCZOS)


def santa_image(n):
    P = A["santa"]
    ox, oy = 120, 110
    im = Image.new("RGBA", (SW + 300, SH + 160), (0, 0, 0, 0))
    wave = clamp((n - WAVE) / 10)
    rest = 18
    up = 150 + math.sin((n - WAVE) / 3.0) * 18 if n >= WAVE else rest
    ang = rest + (up - rest) * ease(wave)
    arm = P["arm"].rotate(ang, center=(240, 240), resample=Image.BICUBIC)
    arm_pos = (ox + 350 - 240, oy + 300 - 240)
    if wave < 0.5:
        im.alpha_composite(arm, arm_pos)
    im.alpha_composite(P["body"], (ox, oy))
    head = P["blink"] if (n > PEEK[1] and n % 70 in (0, 1, 2, 3)) else P["head"]
    tilt = 0.0
    if LOOK[0] <= n < LOOK[1]:
        tilt = math.sin(prog(n, LOOK) * math.pi * 2) * 10          # looks left, then right
    elif n >= HOP[1]:
        tilt = math.sin((n - HOP[1]) / 10) * 4
    im.alpha_composite(head.rotate(tilt, center=(230, 300), resample=Image.BICUBIC), (ox, oy - 8))
    if wave >= 0.5:
        im.alpha_composite(arm, arm_pos)
    return im, (ox + 230, oy + SH - 8)


def santa_pose(n):
    """Feet position, x/y scale and whether Santa is still inside the box."""
    fx = TOPC[0] - 10
    stand = TOPC[1] + 6
    hidden, peek, climb = stand + 620, stand + 390, stand + 210
    if n < PEEK[0]:
        return None
    if n < PEEK[1]:
        return fx, hidden + (peek - hidden) * back(prog(n, PEEK)), 1, 1, True
    if n < CLIMB[0]:
        return fx, peek + math.sin((n - PEEK[1]) / 4) * 3, 1, 1, True
    if n < HOP[0]:
        k = ease(prog(n, CLIMB))
        wob = math.sin(prog(n, CLIMB) * math.pi * 3) * 6
        return fx + wob, peek + (climb - peek) * k, 1, 1, True
    if n < HOP[1]:
        t = prog(n, HOP)
        y = climb + (stand - climb) * t - math.sin(t * math.pi) * 170
        return fx, y, 1 - 0.05 * math.sin(t * math.pi), 1 + 0.06 * math.sin(t * math.pi), t < 0.45
    t = n - HOP[1]
    sq = math.exp(-t / 4) * math.cos(t / 1.6) * 0.09
    bob = math.sin((n - HOP[1]) / 9) * 3
    return fx, stand + bob, 1 + sq, 1 - sq, False


# ---------------------------------------------------------------- light & sparkle
def glow_map(n):
    if n < JIGGLE[0]:
        return None
    yy, xx = A["grid"]
    cx, cy = TOPC
    m = np.zeros((H, W), np.float32)
    if n < POP[0]:
        s = seam_glow(n)
        m += np.exp(-(((xx - cx) / 380) ** 2 + ((yy - (BY0 - 10)) / 120) ** 2)) * 0.5 * s
        return m
    o = ease_out((n - POP[0]) / 8)
    pulse = 1 + 0.08 * math.sin(n / 5)
    g = np.exp(-(((xx - cx) / 360) ** 2 + ((yy - cy) / 240) ** 2)) * 0.8
    upd = np.clip((cy - yy) / 900, 0, 1)
    width = 140 + (cy - yy).clip(0) * 0.45
    cone = np.exp(-((xx - cx) / width) ** 2) * upd * np.exp(-upd * 1.4) * 1.5
    rays = (0.6 + 0.4 * np.cos(np.arctan2(xx - cx, cy - yy + 1) * 26 + n * 0.05)) * cone
    settle = 1 - 0.4 * ease(prog(n, (POP[1], HOP[1])))
    m += (g + rays * 0.8) * o * pulse * settle
    flash = max(0.0, 1 - (n - POP[0]) / 14)
    m += np.exp(-(((xx - cx) / 600) ** 2 + ((yy - cy) / 600) ** 2)) * flash * 0.9
    return m


def sparkles(n):
    out = []
    if n < POP[0]:
        return out
    rng = np.random.default_rng(21)
    cx, cy = TOPC
    for i in range(220):
        burst = i < 70
        t0 = POP[0] + (rng.uniform(0, 14) if burst else rng.uniform(0, 260))
        life = rng.uniform(35, 90)
        vx = rng.normal(0, 1) * (7 if burst else 2.5)
        vy = -rng.uniform(9, 20) if burst else -rng.uniform(5, 12)
        x0 = cx + rng.normal(0, 70)
        r = rng.uniform(2, 6)
        age = n - t0
        if not 0 <= age <= life:
            continue
        p = age / life
        tw = 0.5 + 0.5 * math.sin(n * 0.6 + i)
        out.append((x0 + vx * age, cy + vy * age + 0.06 * age * age, r, (1 - p) * tw))
    return out


def star(d, x, y, r, a, col=(255, 236, 180)):
    a = int(255 * a)
    d.line([(x - r * 3, y), (x + r * 3, y)], fill=col + (a,), width=2)
    d.line([(x, y - r * 3), (x, y + r * 3)], fill=col + (a,), width=2)
    d.ellipse((x - r, y - r, x + r, y + r), fill=col + (a,))


# ---------------------------------------------------------------- text
def merry_layer():
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = "Merry Christmas"
    size = 190
    while True:
        f = font("gv400.ttf", size)
        bb = d.textbbox((0, 0), s, font=f)
        if bb[2] - bb[0] <= 860:
            break
        size -= 4
    x = (W - (bb[2] - bb[0])) / 2 - bb[0]
    y = 120 - bb[1]
    glow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).text((x, y), s, font=f, fill=(255, 200, 90, 200))
    glow = glow.filter(ImageFilter.GaussianBlur(14))
    txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(txt).text((x, y), s, font=f, fill=(255, 255, 255, 255))
    gy = np.linspace(0, 1, im.height)[:, None, None]
    col = (np.array([255, 230, 160]) * (1 - gy) + np.array([206, 146, 56]) * gy) * np.ones((1, W, 1))
    a = np.asarray(txt)[..., 3:4].astype(np.float32)
    fill = Image.fromarray(np.concatenate([col, a], 2).astype(np.uint8), "RGBA")
    return Image.alpha_composite(glow, fill), (x + bb[0], x + bb[2])


def text_block(lines):
    im = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y, s, f, fill in lines:
        d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=fill)
    return im


def build():
    global A
    A = {}
    A["bg"] = background()
    A["bokeh"] = bokeh_set()
    rng = np.random.default_rng(9)
    A["glints"] = [(rng.uniform(0, W), rng.uniform(H * 0.66, H), rng.uniform(0, 6.28), rng.uniform(0.1, 0.3)) for _ in range(140)]
    rng = np.random.default_rng(10)
    A["flakes"] = [dict(x=rng.uniform(0, W), y=rng.uniform(-H, H), r=rng.uniform(2, 6.5), vy=rng.uniform(2, 5),
                        ph=rng.uniform(0, 6.28)) for _ in range(150)]
    A["grid"] = tuple(np.mgrid[0:H, 0:W].astype(np.float32))
    A["faces"] = box_faces()
    A["santa"] = santa_parts()
    A["mitten"] = mitten()
    A["reindeer"] = reindeer()
    A["lid_pop"] = lid_sprite(POP[0])
    A["merry"], A["merry_x"] = merry_layer()
    A["wish"] = text_block([(0, "Wishing you warmth, joy", font("nr400i.ttf", 58), MAROON_TXT),
                            (74, "& handcrafted happiness", font("nr400i.ttf", 58), MAROON_TXT)])
    A["sign"] = text_block([(0, "with love,  Kala Kari Creations", font("pf600.ttf", 40), (150, 104, 40)),
                            (62, "kalakaricreations.com", font("in500.ttf", 32), MAROON_TXT)])
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).ellipse((BX0 - 60, BY1 - 40, BX1 + DX + 80, BY1 + 50), fill=150)
    A["shadow"] = np.asarray(sh.filter(ImageFilter.GaussianBlur(30))).astype(np.float32)[..., None] / 255
    yy, xx = A["grid"]
    A["rim"] = (np.exp(-(((yy - BY0) / 50) ** 2)) * ((xx > BX0) & (xx < BX1 + DX))).astype(np.float32)


def santa_sprite(n, pose):
    fx, fy, sx, sy, inside = pose
    simg, (ax, ay) = santa_image(n)
    sx, sy = sx * SANTA_S, sy * SANTA_S
    simg = simg.resize((int(simg.width * sx), int(simg.height * sy)), Image.LANCZOS)
    return simg, (fx - ax * sx, fy - ay * sy)


def frame(n):
    img = A["bg"].copy()
    for b in A["bokeh"]:
        a = b["a"] * (0.65 + 0.35 * math.sin(n * b["sp"] + b["ph"]))
        add_sprite(img, b["spr"], b["x"], b["y"], b["c"], a * 0.8)
    img = img * (1 - A["shadow"] * 0.45)
    gm = glow_map(n)
    if gm is not None:
        img = img + gm[..., None] * np.array([255, 196, 110]) * 0.55
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    curls = snow_curls(n)
    if curls is not None:
        im.alpha_composite(curls, (0, 1370))

    open_ = n >= POP[0]
    pose = santa_pose(n)
    box = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    if open_:
        box.alpha_composite(interior(min(1.0, (n - POP[0]) / 6)))
    santa_out = None
    if pose is not None:
        simg, pos = santa_sprite(n, pose)
        if pose[4]:                                  # still inside: hide everything below the rim
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            comp(layer, simg, pos)
            a = np.asarray(layer)[..., 3].copy()
            a[BY0 + 2:, :] = 0
            layer.putalpha(Image.fromarray(a))
            im.alpha_composite(layer.crop((0, 0, W, CY0)), (0, 0))
            box.alpha_composite(layer.crop((CX0, CY0, CX0 + CW, CY0 + CH)))
        else:
            santa_out = (simg, pos)
    box.alpha_composite(A["faces"])
    rib = body_ribbons(n)
    if rib is not None:
        box.alpha_composite(rib)
    if pose is not None and PEEK[1] - 8 <= n < CLIMB[1]:     # mittens gripping the rim
        a = 1 - ease(prog(n, (CLIMB[1] - 10, CLIMB[1])))
        for mx in (pose[0] - 112, pose[0] + 92):
            mt = fade(A["mitten"], a)
            comp(box, mt, (mx - mt.width / 2 - CX0, BY0 - 30 - CY0))
    if not open_:
        lid, (lox, loy) = lid_sprite(n)
        s = seam_glow(n)
        lift = 0.0
        if s > 0:
            t = n - JIGGLE[0]
            lift = max(0.0, math.sin(t / 10 * math.pi * 2)) * (4 + 10 * s)
            g = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
            y = BY0 + LID_H * 0.45 - CY0
            ImageDraw.Draw(g).line([(BX0 - LID_PAD - CX0, y), (BX1 + LID_PAD - CX0, y), (BX1 + LID_PAD + DX - CX0, y + DY)],
                                   fill=(255, 232, 160, int(255 * s)), width=int(6 + 10 * s + lift))
            for r in (22, 9, 2):                          # wide halo, then a hot core
                box.alpha_composite(g.filter(ImageFilter.GaussianBlur(r)))
        comp(box, lid, (lox - CX0, loy - CY0 - lift))
    if JIGGLE[0] <= n < POP[0]:                       # the box wobbles harder and harder
        t = n - JIGGLE[0]
        ang = math.sin(t / 10 * math.pi * 2) * (1.5 + 3.0 * t / (POP[0] - JIGGLE[0]))
        hop = max(0.0, math.sin(t / 10 * math.pi * 2)) * 8 * t / (POP[0] - JIGGLE[0])
        box = box.rotate(ang, center=((BX0 + BX1) / 2 - CX0 + 40, BY1 - CY0), resample=Image.BICUBIC)
        comp(im, box, (CX0, CY0 - hop))
    else:
        im.alpha_composite(box, (CX0, CY0))
    if gm is not None and open_:                      # light spilling over the rim
        out = np.asarray(im).astype(np.float32)
        out[..., :3] += (A["rim"] * 0.3 * np.minimum(gm, 1.2))[..., None] * np.array([255, 196, 110])
        im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")
    if POP[0] <= n < POP[1]:                          # the lid pops off and spins away
        lid, (lox, loy) = A["lid_pop"]
        t = prog(n, POP)
        k = ease_out(t)
        sc = 1 - 0.35 * k
        lr = lid.resize((int(lid.width * sc), int(lid.height * sc)), Image.LANCZOS).rotate(-300 * k, expand=True, resample=Image.BICUBIC)
        cx = lox + lid.width / 2 + 480 * k
        cy = loy + lid.height / 2 - 1500 * k + 260 * t * t
        comp(im, lr, (cx - lr.width / 2, cy - lr.height / 2))
    if santa_out is not None:
        simg, pos = santa_out
        sh = Image.new("L", (W, H), 0)
        ImageDraw.Draw(sh).ellipse((pose[0] - 130, TOPC[1] - 12, pose[0] + 140, TOPC[1] + 26), fill=120)
        im.paste((30, 4, 10), (0, 0), sh.filter(ImageFilter.GaussianBlur(12)))
        comp(im, simg, pos)
    reindeer_draw(im, n)

    d = ImageDraw.Draw(im)
    for x, y, r, a in sparkles(n):
        star(d, x, y, r, a)
    for x, y, ph, sp in A["glints"]:
        a = max(0.0, math.sin(n * sp + ph)) ** 8
        if a > 0.05:
            star(d, x, y, 1.6, a, (255, 255, 255))
    for f in A["flakes"]:
        y = (f["y"] + n * f["vy"]) % (H + 40) - 20
        x = f["x"] + math.sin(n / 30 + f["ph"]) * 18
        d.ellipse((x - f["r"], y - f["r"], x + f["r"], y + f["r"]), fill=(255, 255, 255, 210))
    mp = prog(n, MERRY)
    if mp > 0:
        x0, x1 = A["merry_x"]
        edge = x0 - 40 + (x1 - x0 + 80) * ease(mp)
        lr = A["merry"].copy()
        a = np.asarray(lr)[..., 3].astype(np.float32) * np.clip((edge - np.arange(W)[None, :]) / 40, 0, 1)
        lr.putalpha(Image.fromarray(a.astype(np.uint8)))
        im.alpha_composite(lr, (0, 60))
    for span, layer, y in ((WISH, A["wish"], 1570), (SIGN, A["sign"], 1745)):
        p = ease(prog(n, span))
        if p > 0:
            comp(im, fade(layer, p), (0, y + 24 * (1 - p)))
    s = 1 + 0.04 * ease(n / N)
    out = im.convert("RGB")
    w2, h2 = int(W / s), int(H / s)
    x0, y0 = (W - w2) // 2, (H - h2) // 2
    return out.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, H), Image.LANCZOS)


def main():
    global FONTS
    ref, FONTS, out = sys.argv[1:4]
    build()
    if len(sys.argv) > 5 and sys.argv[4] == "--preview":
        d = sys.argv[5]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in sys.argv[6].split(",")]:
            frame(n).save(os.path.join(d, "xm_%03d.png" % n))
        return
    with tempfile.TemporaryDirectory() as tmp:
        for n in range(N):
            frame(n).save(os.path.join(tmp, "%04d.png" % n))
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS),
            "-i", os.path.join(tmp, "%04d.png"), "-i", ref,
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
            "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    main()
