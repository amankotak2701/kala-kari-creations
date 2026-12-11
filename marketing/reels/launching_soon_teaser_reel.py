"""Launching-soon teaser reel (handmade jewellery & phone lanyards).

Typography teaser with hand-drawn icons: "SOMETHING ___ IS COMING!" with the middle word
swapping on every beat, then "NEW" fades in letter by letter, everything
wobbles away, and "WE ARE / LAUNCHING SOON! / STAY TUNED" tightens in.
Timing follows the reference reel frame for frame (24 fps, 160 frames).

Usage:
    python3 launching_soon_teaser_reel.py <reference.mp4> <fonts_dir> <out.mp4>

fonts_dir must hold pf600.ttf / pf700.ttf (Playfair Display) and
mo700.ttf (Montserrat Bold).
"""
import os
import random
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, N = 1080, 1920, 24, 160
S = 1.5                                   # reference was 720 wide
BG = (217, 216, 203)
INK = (61, 34, 7)
XSQ = 0.86                                # condense Playfair to match

WORDS = ["HANDMADE", "BEADED", "PEARLY", "DAINTY", "BRAIDED", "SPARKLY",
         "CHARMING", "PRETTY", "DELICATE", "TIMELESS", "ARTISTIC",
         "GORGEOUS", "CHIC"]
# frame (1-based) at which each new middle word appears, as in the reference
CHANGES = [1, 5, 8, 12, 15, 18, 22, 25, 28, 32, 35, 38, 42, 45, 49, 52, 55,
           59, 62, 65, 69, 72, 76, 79, 82, 86]
BLANK_FROM = 89          # middle line empty
NEW_FROM = 94            # N, E, W fade in
EXIT_FROM, EXIT_TO = 106, 113
FINAL_FROM, FINAL_SETTLE = 119, 136

fonts = {}


def font(name, size):
    key = (name, size)
    if key not in fonts:
        fonts[key] = ImageFont.truetype(os.path.join(FONT_DIR, name + ".ttf"), size)
    return fonts[key]


def glyph(ch, name, size, condense=XSQ):
    """Render one character as an RGBA tile (ink colour, alpha = coverage)."""
    f = font(name, size)
    l, t, r, b = f.getbbox(ch)
    adv = f.getlength(ch)
    pad = int(size * 0.3)
    w = int(max(adv, r) + 2 * pad)
    h = int(size * 1.6 + 2 * pad)
    im = Image.new("L", (w, h), 0)
    ImageDraw.Draw(im).text((pad, pad), ch, font=f, fill=255)
    if condense != 1:
        im = im.resize((max(1, int(w * condense)), h), Image.LANCZOS)
        pad_x, adv = pad * condense, adv * condense
    else:
        pad_x = pad
    return im, pad_x, pad, adv


def line_layout(text, name, size, tracking=0.0, condense=XSQ):
    """Return per-letter (tile, x offset from line start, pad_y) and width."""
    out, x = [], 0.0
    for ch in text:
        tile, px, py, adv = glyph(ch, name, size, condense)
        out.append((tile, x - px, py, ch))
        x += adv + tracking * size
    width = x - tracking * size
    return out, width


def draw_line(canvas, text, name, size, cy, alphas=None, tracking=0.0,
              condense=XSQ, rot=None, scale=1.0):
    """Draw a centred line; cy is the vertical centre of the capitals."""
    size_s = max(4, int(round(size * scale)))
    letters, width = line_layout(text, name, size_s, tracking, condense)
    f = font(name, size_s)
    cap_top, cap_bot = f.getbbox("H")[1], f.getbbox("H")[3]
    x0 = W / 2 - width / 2
    for i, (tile, dx, py, ch) in enumerate(letters):
        if ch == " ":
            continue
        a = 1.0 if alphas is None else alphas[i]
        if a <= 0.01:
            continue
        t = tile
        if rot is not None and abs(rot[i]) > 0.1:
            t = t.rotate(rot[i], resample=Image.BICUBIC, expand=False)
        mask = t.point(lambda v, a=a: int(v * a))
        x = int(round(x0 + dx))
        y = int(round(cy - (cap_top + cap_bot) / 2 - py))
        layer = Image.new("RGB", t.size, INK)
        canvas.paste(layer, (x, y), mask)


def draw_line_at(canvas, text, name, size, cx, cy, a):
    letters, width = line_layout(text, name, size, 0.1, 1)
    f = font(name, size)
    ct, cb = f.getbbox("H")[1], f.getbbox("H")[3]
    x0 = cx - width / 2
    for tile, dx, py, ch in letters:
        if ch == " ":
            continue
        mask = tile.point(lambda v: int(v * a))
        canvas.paste(Image.new("RGB", tile.size, INK),
                     (int(round(x0 + dx)), int(round(cy - (ct + cb) / 2 - py))), mask)


def ease_out(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


rng = random.Random(7)
EXIT_ORDER = {}


def exit_alphas(text, n, key):
    """Letters drop out one by one in a random order between EXIT_FROM and EXIT_TO."""
    if key not in EXIT_ORDER:
        EXIT_ORDER[key] = [rng.uniform(0, 1) for _ in text]
    span = EXIT_TO - EXIT_FROM
    out = []
    for r in EXIT_ORDER[key]:
        start = EXIT_FROM + r * span * 0.7
        out.append(1 - min(max((n - start) / 2.5, 0), 1))
    return out


GOLD = (184, 140, 60)
ROSE = (200, 122, 128)
SAGE = (128, 150, 108)
MAROON = (122, 32, 44)
PEARL = (247, 240, 225)
SS = 2                                    # supersampling for the art layer


def C(c, a):
    return tuple(c) + (int(255 * max(0, min(1, a))),)


def rot_pts(pts, cx, cy, ang):
    ca, sa = np.cos(ang), np.sin(ang)
    return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca)
            for x, y in pts]


def pearl(d, x, y, r, a=1.0):
    d.ellipse([x - r, y - r, x + r, y + r], fill=C(PEARL, a), outline=C(INK, 0.55 * a),
              width=max(1, int(r * 0.12)))
    h = r * 0.32
    d.ellipse([x - r * 0.45 - h, y - r * 0.45 - h, x - r * 0.45 + h, y - r * 0.45 + h],
              fill=C((255, 255, 255), a))


def flower_bead(d, x, y, r, col, a=1.0):
    for k in range(5):
        t = k * 2 * np.pi / 5 - np.pi / 2
        px, py = x + np.cos(t) * r * 0.55, y + np.sin(t) * r * 0.55
        d.ellipse([px - r * 0.5, py - r * 0.5, px + r * 0.5, py + r * 0.5], fill=C(col, a))
    d.ellipse([x - r * 0.3, y - r * 0.3, x + r * 0.3, y + r * 0.3], fill=C(GOLD, a))


def star(d, x, y, r, col, a=1.0, thin=0.22):
    pts = []
    for k in range(8):
        t = k * np.pi / 4 - np.pi / 2
        rr = r if k % 2 == 0 else r * thin
        pts.append((x + np.cos(t) * rr, y + np.sin(t) * rr))
    d.polygon(pts, fill=C(col, a))


def heart(d, x, y, r, col, a=1.0):
    t = np.linspace(0, 2 * np.pi, 80)
    hx = 16 * np.sin(t) ** 3
    hy = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
    d.polygon([(x + u * r / 17, y + v * r / 17) for u, v in zip(hx, hy)], fill=C(col, a))


def icon(d, name, cx, cy, s, a=1.0, ang=0.0):
    """Hand-drawn style icons; s = overall size (2x pixels)."""
    w = max(3, int(s * 0.05))
    if name == "needle":
        p1, p2 = (cx - 0.38 * s, cy + 0.38 * s), (cx + 0.32 * s, cy - 0.32 * s)
        d.line([p1, p2], fill=C(INK, a), width=int(w * 1.6))
        ex, ey = cx + 0.25 * s, cy - 0.25 * s
        d.ellipse([ex - 0.05 * s, ey - 0.05 * s, ex + 0.05 * s, ey + 0.05 * s], fill=C(BG, a),
                  outline=C(INK, a), width=w)
        t = np.linspace(0, 1, 60)
        xs = ex + 0.05 * s - t * 0.75 * s
        ys = ey - 0.02 * s + np.sin(t * 9) * 0.12 * s + t * 0.55 * s
        d.line(list(zip(xs, ys)), fill=C(ROSE, a), width=w, joint="curve")
    elif name == "beads":
        cols = [ROSE, PEARL, GOLD, PEARL, SAGE, PEARL, MAROON]
        for k in range(7):
            t = np.pi * (0.1 + 0.8 * k / 6)
            x, y = cx - np.cos(t) * 0.42 * s, cy - 0.1 * s + np.sin(t) * 0.36 * s
            if cols[k] == PEARL:
                pearl(d, x, y, 0.075 * s, a)
            else:
                flower_bead(d, x, y, 0.1 * s, cols[k], a)
    elif name == "pearls":
        for dx, dy, r in [(-0.2, 0.1, 0.17), (0.18, 0.12, 0.15), (0.0, -0.15, 0.19)]:
            pearl(d, cx + dx * s, cy + dy * s, r * s, a)
    elif name == "flower":
        flower_bead(d, cx, cy - 0.05 * s, 0.42 * s, ROSE, a)
        d.line([(cx, cy + 0.2 * s), (cx + 0.05 * s, cy + 0.48 * s)], fill=C(SAGE, a), width=w * 2)
    elif name == "braid":
        for k in range(7):
            y = cy - 0.42 * s + k * 0.14 * s
            sgn = 1 if k % 2 == 0 else -1
            pts = [(cx - 0.16 * s * sgn, y - 0.06 * s), (cx + 0.16 * s * sgn, y + 0.12 * s)]
            d.line(pts, fill=C(GOLD if k % 3 else INK, a), width=int(w * 3.2))
        d.line([(cx, cy + 0.45 * s), (cx, cy + 0.56 * s)], fill=C(INK, a), width=w * 2)
    elif name == "sparkle":
        star(d, cx - 0.08 * s, cy + 0.04 * s, 0.4 * s, GOLD, a)
        star(d, cx + 0.3 * s, cy - 0.28 * s, 0.16 * s, ROSE, a)
        star(d, cx + 0.28 * s, cy + 0.3 * s, 0.1 * s, GOLD, a)
    elif name == "heart":
        d.ellipse([cx - 0.09 * s, cy - 0.48 * s, cx + 0.09 * s, cy - 0.3 * s],
                  outline=C(GOLD, a), width=w * 2)
        heart(d, cx, cy + 0.05 * s, 0.36 * s, ROSE, a)
    elif name == "gem":
        pts = [(cx - 0.4 * s, cy - 0.12 * s), (cx - 0.22 * s, cy - 0.34 * s),
               (cx + 0.22 * s, cy - 0.34 * s), (cx + 0.4 * s, cy - 0.12 * s), (cx, cy + 0.4 * s)]
        d.polygon(pts, fill=C(PEARL, a), outline=C(INK, a), width=w)
        d.line([(cx - 0.4 * s, cy - 0.12 * s), (cx + 0.4 * s, cy - 0.12 * s)], fill=C(INK, a), width=w)
        for x0, x1 in [(-0.22, -0.12), (0.22, 0.12), (0.0, -0.12), (0.0, 0.12)]:
            d.line([(cx + x0 * s, cy - 0.34 * s if abs(x0) > 0 else cy - 0.34 * s),
                    (cx + x1 * s, cy - 0.12 * s)], fill=C(INK, a), width=w)
        d.line([(cx - 0.12 * s, cy - 0.12 * s), (cx, cy + 0.4 * s), (cx + 0.12 * s, cy - 0.12 * s)],
               fill=C(INK, a), width=w)
        star(d, cx + 0.38 * s, cy - 0.38 * s, 0.12 * s, GOLD, a)
    elif name == "leaf":
        t = np.linspace(0, 1, 40)
        xs, ys = cx - 0.3 * s + t * 0.6 * s, cy + 0.35 * s - t * 0.75 * s + np.sin(t * 3) * 0.05 * s
        d.line(list(zip(xs, ys)), fill=C(SAGE, a), width=w * 2)
        for k, side in [(0.25, 1), (0.45, -1), (0.65, 1), (0.85, -1)]:
            i = int(k * 39)
            lx, ly = xs[i], ys[i]
            ang2 = -0.9 + side * 0.9
            L = 0.22 * s
            tip = (lx + np.cos(ang2) * L, ly + np.sin(ang2) * L - 0.05 * s)
            mid = ((lx + tip[0]) / 2, (ly + tip[1]) / 2)
            nx, ny = -(tip[1] - ly), tip[0] - lx
            nn = np.hypot(nx, ny) or 1
            q = 0.08 * s
            d.polygon([(lx, ly), (mid[0] + nx / nn * q, mid[1] + ny / nn * q), tip,
                       (mid[0] - nx / nn * q, mid[1] - ny / nn * q)], fill=C(SAGE, a))
    elif name == "bow":
        d.polygon([(cx, cy), (cx - 0.42 * s, cy - 0.26 * s), (cx - 0.42 * s, cy + 0.22 * s)], fill=C(ROSE, a))
        d.polygon([(cx, cy), (cx + 0.42 * s, cy - 0.26 * s), (cx + 0.42 * s, cy + 0.22 * s)], fill=C(ROSE, a))
        d.line([(cx - 0.05 * s, cy + 0.05 * s), (cx - 0.2 * s, cy + 0.45 * s)], fill=C(ROSE, a), width=w * 3)
        d.line([(cx + 0.05 * s, cy + 0.05 * s), (cx + 0.2 * s, cy + 0.45 * s)], fill=C(ROSE, a), width=w * 3)
        d.ellipse([cx - 0.09 * s, cy - 0.09 * s, cx + 0.09 * s, cy + 0.09 * s], fill=C(MAROON, a))
    elif name == "phone":
        d.rounded_rectangle([cx - 0.2 * s, cy - 0.38 * s, cx + 0.2 * s, cy + 0.38 * s],
                            radius=0.07 * s, fill=C(PEARL, a), outline=C(INK, a), width=w * 2)
        d.ellipse([cx - 0.12 * s, cy - 0.3 * s, cx - 0.04 * s, cy - 0.22 * s], outline=C(INK, a), width=w)
        for k in range(6):                                   # beaded strap
            t = k / 5
            x, y = cx + 0.2 * s + t * 0.22 * s, cy + 0.38 * s - np.sin(t * np.pi) * 0.1 * s - t * 0.7 * s
            pearl(d, x, y, 0.045 * s, a) if k % 2 else flower_bead(d, x, y, 0.06 * s, ROSE, a)


WORD_ICON = {"HANDMADE": "needle", "BEADED": "beads", "PEARLY": "pearls", "DAINTY": "bow",
             "BRAIDED": "braid", "SPARKLY": "sparkle", "CHARMING": "heart", "PRETTY": "flower",
             "DELICATE": "leaf", "TIMELESS": "gem", "ARTISTIC": "flower", "GORGEOUS": "gem",
             "CHIC": "bow"}

prng = random.Random(11)
PARTICLES = [dict(x=prng.uniform(40, W - 40), y=prng.uniform(0, H), r=prng.uniform(7, 15),
                  v=prng.uniform(1.2, 3.0), ph=prng.uniform(0, 6.3),
                  kind=prng.choice(["pearl", "pearl", "bead", "star"]),
                  col=prng.choice([ROSE, GOLD, SAGE]), a=prng.uniform(0.35, 0.6))
             for _ in range(26)]


def particles(d, n, a=1.0):
    for p in PARTICLES:
        y = (p["y"] - n * p["v"]) % (H + 80) - 40
        x = p["x"] + np.sin(n / 14 + p["ph"]) * 14
        # keep the reading area calm
        fade = 1.0
        if 760 < y < 1560 and 120 < x < W - 120:
            fade = 0.25
        al = p["a"] * a * fade
        X, Y, R = x * SS, y * SS, p["r"] * SS
        if p["kind"] == "pearl":
            pearl(d, X, Y, R, al)
        elif p["kind"] == "bead":
            flower_bead(d, X, Y, R * 1.2, p["col"], al)
        else:
            star(d, X, Y, R * 1.3 * (0.75 + 0.25 * np.sin(n / 3 + p["ph"])), GOLD, al)


def lanyard_phone(d, n):
    """Beaded lanyard hanging from a gold hook, phone at the bottom, swinging."""
    t = (n - FINAL_FROM) / FPS
    drop = 1 - ease_out(min(1, t / 0.45))
    a = min(1, t / 0.25)
    ang = np.radians(9) * np.exp(-t / 1.1) * np.cos(2 * np.pi * t / 1.05)
    hx, hy = W / 2, 110 - drop * 500
    # hook
    d.ellipse([(hx - 16) * SS, (hy - 22) * SS, (hx + 16) * SS, (hy + 10) * SS],
              outline=C(GOLD, a), width=6 * SS)
    clasp_y = hy + 350
    # teardrop loop of beads
    pts = []
    for side in (-1, 1):
        for k in range(17):
            u = k / 16
            x = hx + side * np.sin(u * np.pi) ** 0.9 * 135 * (1 - 0.35 * u)
            y = hy + 8 + u * (clasp_y - hy - 8)
            pts.append((x, y, k))
    cols = [ROSE, GOLD, SAGE, MAROON]
    for i, (x, y, k) in enumerate(pts):
        X, Y = rot_pts([(x, y)], hx, hy, ang)[0]
        if k % 3 == 1:
            flower_bead(d, X * SS, Y * SS, 18 * SS, cols[(i // 3) % 4], a)
        else:
            pearl(d, X * SS, Y * SS, 12 * SS, a)
    # clasp + phone
    cx, cy = rot_pts([(hx, clasp_y + 14)], hx, hy, ang)[0]
    d.ellipse([(cx - 10) * SS, (cy - 14) * SS, (cx + 10) * SS, (cy + 14) * SS],
              outline=C((150, 150, 150), a), width=4 * SS)
    pw, ph = 165, 285
    body = [(hx - pw / 2, clasp_y + 28), (hx + pw / 2, clasp_y + 28),
            (hx + pw / 2, clasp_y + 28 + ph), (hx - pw / 2, clasp_y + 28 + ph)]
    body = [(x * SS, y * SS) for x, y in rot_pts(body, hx, hy, ang)]
    d.polygon(body, fill=C(MAROON, a))
    inner = [(hx - pw / 2 + 9, clasp_y + 37), (hx + pw / 2 - 9, clasp_y + 37),
             (hx + pw / 2 - 9, clasp_y + 19 + ph), (hx - pw / 2 + 9, clasp_y + 19 + ph)]
    d.polygon([(x * SS, y * SS) for x, y in rot_pts(inner, hx, hy, ang)], outline=C(GOLD, a), width=3 * SS)
    camx, camy = rot_pts([(hx - pw / 2 + 32, clasp_y + 62)], hx, hy, ang)[0]
    for rr in (16, 9):
        d.ellipse([(camx - rr) * SS, (camy - rr) * SS, (camx + rr) * SS, (camy + rr) * SS],
                  outline=C(GOLD, a), width=3 * SS)
    kx, ky = rot_pts([(hx, clasp_y + 28 + ph * 0.6)], hx, hy, ang)[0]
    star(d, kx * SS, ky * SS, 40 * SS, GOLD, a)
    return a


def art_layer(n):
    lay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    particles(d, n)
    if n < BLANK_FROM:                                       # word icons
        idx = max(i for i, c in enumerate(CHANGES) if c <= n)
        k = (n - CHANGES[idx]) / 2.0
        sc = 0.7 + 0.3 * ease_out(min(1, k + 0.35))
        word = WORDS[idx % len(WORDS)]
        icon(d, WORD_ICON[word], W / 2 * SS, 600 * SS, 270 * SS * sc)
    elif NEW_FROM <= n <= EXIT_TO:                           # sparkle burst around NEW
        for k in range(9):
            t0 = NEW_FROM + 1 + k * 0.6
            g = ease_out((n - t0) / 3.0) if n >= t0 else 0
            if n >= EXIT_FROM:
                g *= max(0, 1 - (n - EXIT_FROM) / 5.0)
            th = k * 2 * np.pi / 9 + 0.3
            x = W / 2 + np.cos(th) * (430 + 40 * (k % 2))
            y = 1016 + np.sin(th) * 290
            r = (34 if k % 3 == 0 else 20) * g * (0.8 + 0.2 * np.sin(n * 1.3 + k))
            star(d, x * SS, y * SS, r * SS, GOLD if k % 2 else ROSE, g)
    if n >= FINAL_FROM:
        lanyard_phone(d, n)
        labels = [("pearls", "JEWELLERY"), ("phone", "PHONE LANYARDS"), ("sparkle", "& MORE")]
        for i, (ic, _) in enumerate(labels):
            t0 = FINAL_SETTLE - 4 + i * 3
            g = ease_out((n - t0) / 4.0) if n >= t0 else 0
            if g > 0:
                icon(d, ic, (W / 2 + (i - 1) * 300) * SS, 1300 * SS, 140 * SS * (0.6 + 0.4 * g), g)
    return lay.resize((W, H), Image.LANCZOS)


def frame(n):
    im = Image.new("RGB", (W, H), BG)
    cap = 55 * S
    size = int(cap / 0.72)                      # Playfair caps are ~0.72 em
    y1, y2, y3 = 581.5 * S, 678.5 * S, 781.5 * S

    if n < FINAL_FROM - 1:
        if n >= EXIT_FROM:
            a1 = exit_alphas("SOMETHING", n, 1)
            a3 = exit_alphas("IS COMING!", n, 3)
        else:
            a1 = a3 = None
        if n < EXIT_TO + 1:
            draw_line(im, "SOMETHING", "pf600", size, y1, a1)
            draw_line(im, "IS COMING!", "pf600", size, y3, a3)

        if n < BLANK_FROM:
            idx = max(i for i, c in enumerate(CHANGES) if c <= n)
            draw_line(im, WORDS[idx % len(WORDS)], "pf600", size, y2)
        elif n >= NEW_FROM and n <= EXIT_TO:
            big = int(86 * S / 0.72)
            alphas = []
            for i in range(3):
                alphas.append(min(max((n - (NEW_FROM + 2 * i)) / 3.0, 0), 1))
            rot = None
            if n >= EXIT_FROM:
                ex = exit_alphas("NEW", n, 2)
                alphas = [a * e for a, e in zip(alphas, ex)]
                k = (n - EXIT_FROM) / (EXIT_TO - EXIT_FROM)
                rot = [(-1) ** i * 14 * k * (1 + 0.4 * i) for i in range(3)]
            draw_line(im, "NEW", "pf700", big, 677 * S, alphas, rot=rot)
    else:
        t = (n - FINAL_FROM) / (FINAL_SETTLE - FINAL_FROM)
        e = ease_out(t)
        alpha = min(max((n - FINAL_FROM + 1) / 7.0, 0), 1)
        scale = 0.74 + 0.26 * e
        track = 0.55 * (1 - e) + 0.02
        cap_f = 53 * S
        sz = int(cap_f / 0.72)
        al = None
        draw_line(im, "LAUNCHING", "pf600", sz, 1015,
                  [alpha] * 9, tracking=track, scale=scale)
        draw_line(im, "SOON!", "pf600", sz, 1125,
                  [alpha] * 5, tracking=track, scale=scale)
        small = int(17 * S / 0.70)
        draw_line(im, "WE ARE", "mo700", small, 900, [alpha] * 6,
                  tracking=0.02 + 0.5 * (1 - e), condense=1, scale=scale)
        tiny = int(12 * S / 0.70)
        labels = ["JEWELLERY", "PHONE LANYARDS", "& MORE"]
        for i, lab in enumerate(labels):
            t0 = FINAL_SETTLE - 4 + i * 3
            g = min(max((n - t0) / 4.0, 0), 1)
            if g > 0:
                draw_line_at(im, lab, "mo700", tiny, W / 2 + (i - 1) * 300, 1405, g)
        a2 = min(max((n - FINAL_SETTLE - 4) / 6.0, 0), 1)
        draw_line(im, "STAY TUNED", "mo700", small, 1565, [alpha] * 10,
                  tracking=0.02 + 0.5 * (1 - e), condense=1, scale=scale)
        if a2 > 0:
            web = "KALAKARICREATIONS.COM"
            draw_line(im, web, "mo700", tiny, 1625, [a2] * len(web),
                      tracking=0.18, condense=1)
    art = art_layer(n)
    im.paste(art, (0, 0), art)
    return im


def main():
    global FONT_DIR
    ref, FONT_DIR, out = sys.argv[1:4]
    preview = sys.argv[4] if len(sys.argv) > 4 else None
    if preview:
        os.makedirs(preview, exist_ok=True)
        for n in [3, 30, 90, 99, 104, 109, 121, 126, 140, 160]:
            frame(n).save(os.path.join(preview, "lt_%03d.png" % n))
        return
    with tempfile.TemporaryDirectory() as tmp:
        for n in range(1, N + 1):
            frame(n).save(os.path.join(tmp, "%04d.png" % n))
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS),
            "-i", os.path.join(tmp, "%04d.png"), "-i", ref,
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
            "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
            "-shortest", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    main()
