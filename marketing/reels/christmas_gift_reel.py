"""Kala Kari Christmas wishes reel.

Inspired by the reference "gift box opens and Santa waves" reel, redrawn in code with
Kala Kari's own twist (30 fps, ~14 s, 1080x1920):
  0-2 s    a maroon gift box with a gold satin bow on snow, golden fairy-light bokeh, snowfall
  2-3.3 s  the bow unties and lifts away; the ribbon slides off onto the snow
  3.5-4.7 s the lid pops open and warm golden light and sparkles burst out
  5-9 s    the gold Kala Kari emblem rises out of the box and floats, glowing
  10 s     "Merry Christmas" writes itself in gold script on the music's big hit
  11-14 s  wishes and the website settle in on the snow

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
LOGO = os.path.join(HERE, "..", "..", "brand", "logo", "kalakari-logo-stacked-gold-flat.png")

UNTIE = (60, 100)
LID = (105, 140)
RISE = (150, 250)
MERRY = (288, 322)
WISH = (330, 360)
SIGN = (360, 385)

GOLD = (236, 190, 100)
MAROON_TXT = (110, 20, 32)

FONTS = None
A = None


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def back(t):
    t = min(max(t, 0.0), 1.0)
    c = 1.6
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def prog(n, span):
    return (n - span[0]) / (span[1] - span[0])


# ---------------------------------------------------------------- background
def background():
    rng = np.random.default_rng(4)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32)
    # dark pine backdrop
    img += np.array([14, 30, 22])
    needles = np.zeros((H, W), np.float32)
    for _ in range(900):
        x, y = rng.uniform(-50, W + 50), rng.uniform(-80, H * 0.62)
        ang = rng.uniform(0.5, 2.6)
        L = rng.uniform(30, 90)
        cv2.line(needles, (int(x), int(y)), (int(x + math.cos(ang) * L), int(y + math.sin(ang) * L)),
                 rng.uniform(0.3, 1.0), 3, cv2.LINE_AA)
    needles = cv2.GaussianBlur(needles, (0, 0), 7)
    img += needles[..., None] * np.array([24, 52, 30])
    warm = np.exp(-((xx - W / 2) ** 2 / (W * 0.55) ** 2 + (yy - H * 0.55) ** 2 / (H * 0.35) ** 2))
    img += warm[..., None] * np.array([60, 40, 14])
    # snow ground
    horizon = H * 0.64
    t = np.clip((yy - horizon) / 90, 0, 1)
    t = t * t * (3 - 2 * t)
    snow = np.array([236, 236, 242]) - ((yy - horizon) / H * 30)[..., None] * np.array([1, 1, 0.4])
    snow = snow + (cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 6) * 26)[..., None]
    snow = snow + (cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.0) * 6)[..., None]
    snow = snow + warm[..., None] * np.array([18, 10, 0])
    img = img * (1 - t[..., None]) + snow * t[..., None]
    return np.clip(img, 0, 255)


def bokeh_set():
    rng = np.random.default_rng(8)
    out = []
    for _ in range(30):
        r = rng.uniform(12, 48)
        out.append(dict(x=rng.uniform(0, W), y=rng.uniform(20, H * 0.6), r=r,
                        c=np.array([255, rng.uniform(190, 225), rng.uniform(110, 150)]),
                        ph=rng.uniform(0, 6.28), sp=rng.uniform(0.05, 0.12), a=rng.uniform(0.25, 0.6)))
    return out


def glints():
    rng = np.random.default_rng(9)
    return [(rng.uniform(0, W), rng.uniform(H * 0.66, H), rng.uniform(0, 6.28), rng.uniform(0.1, 0.3))
            for _ in range(140)]


def flakes():
    rng = np.random.default_rng(10)
    return [dict(x=rng.uniform(0, W), y=rng.uniform(-H, H), r=rng.uniform(2, 6.5), vy=rng.uniform(2, 5),
                 ph=rng.uniform(0, 6.28)) for _ in range(150)]


# ---------------------------------------------------------------- the box
BX0, BX1, BY0, BY1 = 350, 730, 1090, 1450          # front face
DX, DY = 120, -70                                     # depth offset (right / up)
LID_H = 95
LID_PAD = 16


def shade_poly(d, pts, c, edge=None):
    d.polygon(pts, fill=c, outline=edge)


def box_layer(n):
    """Draw the box, ribbon, bow and lid for frame n (RGBA, 2x supersampled)."""
    S = 2
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def P(x, y):
        return (x * S, y * S)

    front, side, top = (132, 16, 32), (86, 8, 20), (168, 32, 46)
    # body
    shade_poly(d, [P(BX0, BY0), P(BX1, BY0), P(BX1, BY1), P(BX0, BY1)], front)
    shade_poly(d, [P(BX1, BY0), P(BX1 + DX, BY0 + DY), P(BX1 + DX, BY1 + DY), P(BX1, BY1)], side)
    lp = ease(prog(n, LID))
    if lp > 0:          # open top: dark inside with a warm glow
        shade_poly(d, [P(BX0, BY0), P(BX1, BY0), P(BX1 + DX, BY0 + DY), P(BX0 + DX, BY0 + DY)], (60, 6, 14))
        g = int(200 * lp)
        shade_poly(d, [P(BX0 + 30, BY0 - 6), P(BX1 - 10, BY0 - 6), P(BX1 + DX - 30, BY0 + DY + 6),
                       P(BX0 + DX + 10, BY0 + DY + 6)], (255, 210, 120, g))
    # ribbon on the body (slides off while untying)
    up = ease(prog(n, UNTIE))
    ra = int(255 * (1 - up))
    if ra > 0:
        off = up * 60
        cx = (BX0 + BX1) / 2 + off
        shade_poly(d, [P(cx - 30, BY0), P(cx + 30, BY0), P(cx + 30, BY1), P(cx - 30, BY1)], (222, 172, 82, ra))
        shade_poly(d, [P(cx - 30, BY0), P(cx - 18, BY0), P(cx - 18, BY1), P(cx - 30, BY1)], (250, 214, 130, ra))
        sy = (BY0 + DY / 2)
        shade_poly(d, [P(BX1, sy + 80 + off), P(BX1 + DX, sy + 80 + DY + off), P(BX1 + DX, sy + 130 + DY + off),
                       P(BX1, sy + 130 + off)], (170, 120, 52, ra))
    # lid
    lift = lp * 230
    rot = -lp * 24
    lx0, lx1 = BX0 - LID_PAD, BX1 + LID_PAD
    ly0 = BY0 - LID_H * 0.55 - lift
    ly1 = ly0 + LID_H
    lid = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lid)
    shade_poly(ld, [P(lx0, ly0), P(lx1, ly0), P(lx1, ly1), P(lx0, ly1)], (146, 20, 36))
    shade_poly(ld, [P(lx1, ly0), P(lx1 + DX, ly0 + DY), P(lx1 + DX, ly1 + DY), P(lx1, ly1)], (96, 10, 22))
    shade_poly(ld, [P(lx0, ly0), P(lx1, ly0), P(lx1 + DX, ly0 + DY), P(lx0 + DX, ly0 + DY)], top)
    if ra > 0:
        cx = (BX0 + BX1) / 2 + up * 60
        shade_poly(ld, [P(cx - 30, ly0), P(cx + 30, ly0), P(cx + 30, ly1), P(cx - 30, ly1)], (222, 172, 82, ra))
        shade_poly(ld, [P(cx - 30 + 0, ly0), P(cx + 30, ly0), P(cx + 30 + DX, ly0 + DY), P(cx - 30 + DX, ly0 + DY)],
                   (240, 196, 108, ra))
        ty = ly0 + DY / 2
        shade_poly(ld, [P(lx0 + DX / 2, ty - 18), P(lx1 + DX / 2, ty - 18), P(lx1 + DX / 2, ty + 18),
                        P(lx0 + DX / 2, ty + 18)], (232, 184, 96, ra))
    if rot:
        piv = P(lx1 + DX, ly0 + DY + LID_H)
        lid = lid.rotate(-rot, center=piv, resample=Image.BICUBIC)
    im.alpha_composite(lid)
    # bow: loops loosen, lift off and fade
    if up < 1:
        bc = ((lx0 + lx1) / 2 + DX / 2, ly0 + DY / 2 - 20 - up * 220)
        a = int(255 * (1 - up) ** 1.5)
        spread = 1 + up * 0.8
        for sgn in (-1, 1):
            cx = bc[0] + sgn * 70 * spread
            d.ellipse((P(cx - 80, bc[1] - 55)[0], P(cx - 80, bc[1] - 55)[1], P(cx + 80, bc[1] + 45)[0],
                       P(cx + 80, bc[1] + 45)[1]), outline=(226, 176, 86, a), width=36 * S)
            d.line([P(bc[0], bc[1] + 20), P(bc[0] + sgn * 70 * spread, bc[1] + 130)], fill=(214, 164, 76, a),
                   width=30 * S)
        d.ellipse((P(bc[0] - 30, bc[1] - 24)[0], P(bc[0] - 30, bc[1] - 24)[1], P(bc[0] + 30, bc[1] + 28)[0],
                   P(bc[0] + 30, bc[1] + 28)[1]), fill=(240, 196, 108, a))
    im = im.resize((W, H), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    yy = np.arange(H, dtype=np.float32)[:, None, None]
    shade = np.clip(1.12 - (yy - (BY0 - 260)) / 1500, 0.8, 1.15)
    a[..., :3] *= shade
    xx = np.arange(W, dtype=np.float32)[None, :, None]
    a[..., :3] *= np.clip(1.08 - np.abs(xx - (BX0 + BX1) / 2) / 1800, 0.9, 1.1)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def loose_ribbon(n):
    """A curl of gold ribbon that settles on the snow beside the box."""
    up = ease(prog(n, (UNTIE[0] + 15, UNTIE[1] + 10)))
    if up <= 0:
        return None
    S = 2
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = []
    for k in range(60):
        t = k / 59
        x = 760 + t * 220
        y = 1470 + math.sin(t * 7) * 22 + t * 30
        pts.append((x * S, y * S))
    n_vis = max(2, int(len(pts) * up))
    d.line(pts[:n_vis], fill=(222, 172, 82, 235), width=26 * S, joint="curve")
    d.line([(x, y - 8 * S) for x, y in pts[:n_vis]], fill=(250, 214, 132, 200), width=6 * S, joint="curve")
    return im.resize((W, H), Image.LANCZOS)


# ---------------------------------------------------------------- light & sparkle
def glow_layer(n, rng_sparks):
    lp = ease(prog(n, LID))
    if lp <= 0:
        return None, []
    yy, xx = A["grid"]
    cx, cy = (BX0 + BX1) / 2 + DX / 2, BY0 + DY / 2
    pulse = 1 + 0.08 * math.sin(n / 5)
    # soft round glow + an upward cone of rays
    g = np.exp(-(((xx - cx) / 360) ** 2 + ((yy - cy) / 260) ** 2)) * 0.9
    up = np.clip((cy - yy) / 900, 0, 1)
    width = 140 + (cy - yy).clip(0) * 0.45
    cone = np.exp(-((xx - cx) / width) ** 2) * up * np.exp(-up * 1.4) * 1.6
    rays = (0.6 + 0.4 * np.cos((np.arctan2(xx - cx, cy - yy + 1)) * 26 + n * 0.05)) * cone
    m = (g * 0.8 + rays * 0.7) * lp * pulse
    burst = max(0.0, 1 - (n - LID[0] - 10) / 25) if n > LID[0] + 10 else ease((n - LID[0]) / 10)
    m += np.exp(-(((xx - cx) / 520) ** 2 + ((yy - cy) / 520) ** 2)) * burst * 0.6
    return m, []


def sparkles(n):
    """Rising golden sparkles once the lid opens."""
    out = []
    if n < LID[0] + 5:
        return out
    rng = np.random.default_rng(21)
    cx, cy = (BX0 + BX1) / 2 + DX / 2, BY0 + DY / 2
    for i in range(160):
        t0 = LID[0] + 5 + rng.uniform(0, 260)
        life = rng.uniform(40, 90)
        age = n - t0
        if not 0 <= age <= life:
            continue
        p = age / life
        x = cx + rng.normal(0, 90) + rng.uniform(-1, 1) * p * 260
        y = cy - p * rng.uniform(500, 1100)
        tw = 0.5 + 0.5 * math.sin(n * 0.6 + i)
        out.append((x, y, rng.uniform(2, 5.5), (1 - p) * tw))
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
    # gold gradient fill
    gy = np.linspace(0, 1, im.height)[:, None, None]
    grad = np.concatenate([np.ones((im.height, W, 1)) * 0, np.zeros((im.height, W, 3))], 2)
    top, bot = np.array([255, 230, 160]), np.array([206, 146, 56])
    col = (top * (1 - gy) + bot * gy) * np.ones((1, W, 1))
    a = np.asarray(txt)[..., 3:4].astype(np.float32)
    fill = Image.fromarray(np.concatenate([col, a], 2).astype(np.uint8), "RGBA")
    out = Image.alpha_composite(glow, fill)
    return out, (x + bb[0], x + bb[2])


def wish_layer():
    im = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def center(y, s, f, fill):
        d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=fill)

    center(0, "Wishing you warmth, joy", font("nr400i.ttf", 58), MAROON_TXT)
    center(74, "& handcrafted happiness", font("nr400i.ttf", 58), MAROON_TXT)
    return im


def sign_layer():
    im = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def center(y, s, f, fill):
        d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=fill)

    center(0, "with love,  Kala Kari Creations", font("pf600.ttf", 40), (150, 104, 40))
    center(66, "kalakaricreations.com", font("in500.ttf", 32), MAROON_TXT)
    return im


def build():
    global A
    A = {}
    A["bg"] = background()
    A["bokeh"] = bokeh_set()
    A["glints"] = glints()
    A["flakes"] = flakes()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    A["grid"] = (yy, xx)
    logo = Image.open(LOGO).convert("RGBA")
    lw = 470
    A["logo"] = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    lg = Image.new("RGBA", (A["logo"].width + 240, A["logo"].height + 240), (0, 0, 0, 0))
    ImageDraw.Draw(lg).ellipse((60, 60, lg.width - 60, lg.height - 60), fill=(40, 8, 12, 150))
    A["logo_glow"] = lg.filter(ImageFilter.GaussianBlur(50))
    A["merry"], A["merry_x"] = merry_layer()
    A["wish"] = wish_layer()
    A["sign"] = sign_layer()
    # soft shadow under the box
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).ellipse((BX0 - 60, BY1 - 40, BX1 + DX + 80, BY1 + 50), fill=150)
    A["shadow"] = np.asarray(sh.filter(ImageFilter.GaussianBlur(30))).astype(np.float32)[..., None] / 255


def frame(n):
    img = A["bg"].copy()
    # twinkling bokeh
    bl = np.zeros((H, W), np.float32)
    bc = np.zeros((H, W, 3), np.float32)
    for b in A["bokeh"]:
        a = b["a"] * (0.65 + 0.35 * math.sin(n * b["sp"] + b["ph"]))
        tmp = np.zeros((H, W), np.uint8)
        cv2.circle(tmp, (int(b["x"]), int(b["y"])), int(b["r"]), 255, -1, cv2.LINE_AA)
        m = tmp.astype(np.float32) / 255 * a
        bl = np.maximum(bl, m)
        bc += m[..., None] * b["c"]
    bc = cv2.GaussianBlur(bc, (0, 0), 6)
    img = img + bc * 0.8
    # box shadow
    img = img * (1 - A["shadow"] * 0.45)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    lr = loose_ribbon(n)
    if lr is not None:
        im.alpha_composite(lr)
    # lid opened: glow behind
    m, _ = glow_layer(n, None)
    # logo rising out of the box (drawn before the box so the box front hides its lower part)
    rp = prog(n, RISE)
    if rp > 0:
        k = ease(rp)
        cx = (BX0 + BX1) / 2 + DX / 2
        cy = (BY0 + DY / 2 + 120) * (1 - k) + 555 * k + math.sin(n / 14) * 10 * k
        s = 0.55 + 0.45 * k
        lg = A["logo_glow"].resize((int(A["logo_glow"].width * s), int(A["logo_glow"].height * s)))
        lo = A["logo"].resize((int(A["logo"].width * s), int(A["logo"].height * s)), Image.LANCZOS)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        layer.alpha_composite(lg, (int(cx - lg.width / 2), int(cy - lg.height / 2)))
        layer.alpha_composite(lo, (int(cx - lo.width / 2), int(cy - lo.height / 2)))
        # hide anything below the box opening until it clears the rim
        cut = Image.new("L", (W, H), 255)
        ImageDraw.Draw(cut).rectangle((0, BY0 + DY / 2 + 10, W, H), fill=0)
        a = np.minimum(np.asarray(layer)[..., 3], np.asarray(cut)).astype(np.uint8)
        layer.putalpha(Image.fromarray(a))
        im.alpha_composite(layer)
    box = box_layer(n)
    ba = np.asarray(box)[..., 3:4].astype(np.float32) / 255
    out = np.asarray(im.convert("RGB")).astype(np.float32)
    if m is not None:                  # light only spills over the box rim a little
        out = out + m[..., None] * np.array([255, 196, 110]) * 0.55 * (1 - ba)
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    im.alpha_composite(box)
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
    # Merry Christmas: a left-to-right writing reveal
    mp = prog(n, MERRY)
    if mp > 0:
        x0, x1 = A["merry_x"]
        edge = x0 - 40 + (x1 - x0 + 80) * ease(mp)
        L = A["merry"].copy()
        a = np.asarray(L)[..., 3].astype(np.float32)
        xs = np.arange(W)[None, :]
        a *= np.clip((edge - xs) / 40, 0, 1)
        L.putalpha(Image.fromarray(a.astype(np.uint8)))
        im.alpha_composite(L, (0, 40))
    for span, layer, y in ((WISH, A["wish"], 1560), (SIGN, A["sign"], 1752)):
        p = ease(prog(n, span))
        if p > 0:
            L = layer.copy()
            L.putalpha(Image.fromarray((np.asarray(L)[..., 3] * p).astype(np.uint8)))
            im.alpha_composite(L, (0, int(y + 24 * (1 - p))))
    # slow camera push-in
    s = 1 + 0.06 * ease(n / N)
    out = im.convert("RGB")
    if s > 1.001:
        w2, h2 = int(W / s), int(H / s)
        x0, y0 = (W - w2) // 2, int((H - h2) * 0.55)
        out = out.crop((x0, y0, x0 + w2, y0 + h2)).resize((W, H), Image.LANCZOS)
    return out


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
