"""Lanyard launch reel: introduces Kala Kari's four handmade phone lanyards.

Inspired by cosy handmade-product posts: cream linen, rounded photo cards,
script names, a paper tag with a twine bow, hand-drawn feature icons.

Timeline (30 fps, 21 s):
  0.0-2.8   intro: "Introducing Phone Lanyards", four photo cards drop in
  2.8-17.2  one 3.6 s scene per lanyard (hero photo, two detail cards,
            script name, feature list, paper tag)
  17.2-21   finale: all four, "Which one's yours?", now available on the
            website + WELCOME10 offer

Music is an original cheerful acoustic loop (plucked strings, glockenspiel,
shaker) synthesised below, so there are no licensing issues.

Usage:
    python3 lanyard_launch_reel.py <lanyards_dir> <fonts_dir> <logo.png> <out.mp4> [--preview dir]
"""
import math
import os
import random
import subprocess
import sys
import tempfile
import wave

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
DUR = 21.0
N = int(DUR * FPS)
INTRO = (0, 84)
SCENES = [(84, 192), (192, 300), (300, 408), (408, 516)]
FINALE = (516, N)
TR = 6                                     # half-length of each slide transition

BROWN = (104, 66, 36)
INK = (78, 48, 26)
MAROON = (122, 32, 44)
GOLD = (184, 140, 60)
CARD = (252, 249, 243)

PRODUCTS = [
    dict(dir="01-ivory-braided-cotton-lanyard", name="Ivory Braid", no="No. 1",
         hero="3-worn-crossbody.png", a="2-hanging-hook.png", b="1-flatlay-phone.png",
         hero_box=(0.08, 0.02, 0.92, 0.98), a_box=(0.22, 0.05, 0.78, 0.75), b_box=(0.3, 0.3, 1.0, 0.95),
         tag=["Simply", "Classic"],
         feats=[("leaf", "Soft cotton braid"), ("hands", "Braided by hand"), ("phone", "Fits every phone")]),
    dict(dir="02-pearl-rainbow-flower-bead-lanyard", name="Rainbow Bloom", no="No. 2",
         hero="3-worn-crossbody.png", a="1-hanging-full.png", b="2-flatlay-phone-marble.png",
         hero_box=(0.08, 0.0, 0.92, 1.0), a_box=(0.24, 0.12, 0.76, 0.78), b_box=(0.1, 0.45, 0.8, 1.0),
         tag=["Happy &", "Colourful"],
         feats=[("flower", "Clay flower beads"), ("pearl", "Creamy faux pearls"), ("sparkle", "A pop of colour")]),
    dict(dir="03-jute-flower-taupe-white-braid-lanyard", name="Jute Flower", no="No. 3",
         hero="3-worn-cafe.png", a="1-hanging-full.png", b="2-worn-crossbody.png",
         hero_box=(0.12, 0.04, 0.88, 0.96), a_box=(0.2, 0.06, 0.8, 0.56), b_box=(0.2, 0.55, 0.62, 0.95),
         tag=["Earthy &", "Cute"],
         feats=[("leaf", "Natural jute flower"), ("braid", "Taupe & white braid"), ("heart", "Handmade with love")]),
    dict(dir="04-classic-pearl-lanyard", name="Classic Pearl", no="No. 4",
         hero="3-worn-courtyard.png", a="2-hanging-full.png", b="1-clasp-closeup.png",
         hero_box=(0.1, 0.02, 0.9, 0.98), a_box=(0.3, 0.03, 0.7, 0.5), b_box=(0.2, 0.25, 0.8, 0.85),
         tag=["Timeless", "Elegance"],
         feats=[("pearl", "Lustrous faux pearls"), ("link", "Silver clasp"), ("phone", "Crossbody or long")]),
]


# ------------------------------------------------------------------ utils
def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def ease_back(t, s=1.6):
    t = min(max(t, 0.0), 1.0) - 1
    return t * t * ((s + 1) * t + s) + 1


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def unmark(im):
    """Remove the small Gemini sparkle mark in the bottom-right corner."""
    a = np.asarray(im.convert("RGB")).copy()
    h, w = a.shape[:2]
    x0, y0 = int(w * 0.88), int(h * 0.88)
    roi = a[y0:, x0:]
    g = cv2.cvtColor(roi, cv2.COLOR_RGB2GRAY).astype(np.int16)
    med = cv2.medianBlur(g.astype(np.uint8), 31).astype(np.int16)
    m = (np.abs(g - med) > 10).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for i in range(1, n):
        x, y, ww, hh, area = stats[i]
        if 15 < ww < w * 0.08 and 15 < hh < h * 0.08 and x > roi.shape[1] * 0.35 and y > roi.shape[0] * 0.35:
            keep[lab == i] = 255
    if keep.any():
        roi_bgr = cv2.cvtColor(roi, cv2.COLOR_RGB2BGR)
        fixed = cv2.inpaint(roi_bgr, keep, 9, cv2.INPAINT_TELEA)
        a[y0:, x0:] = cv2.cvtColor(fixed, cv2.COLOR_BGR2RGB)
    return Image.fromarray(a)


def crop_to(im, box, w, h):
    """Crop the relative box (expanded to the w:h ratio) and resize."""
    iw, ih = im.size
    x0, y0, x1, y1 = box[0] * iw, box[1] * ih, box[2] * iw, box[3] * ih
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    bw, bh = x1 - x0, y1 - y0
    r = w / h
    if bw / bh > r:
        bh = bw / r
    else:
        bw = bh * r
    bw, bh = min(bw, iw), min(bh, ih)
    if bw / bh > r:
        bw = bh * r
    else:
        bh = bw / r
    cx = min(max(cx, bw / 2), iw - bw / 2)
    cy = min(max(cy, bh / 2), ih - bh / 2)
    return im.crop((int(cx - bw / 2), int(cy - bh / 2), int(cx + bw / 2), int(cy + bh / 2))).resize((w, h), Image.LANCZOS)


def rounded_card(photo, radius=34, border=10, polaroid_bottom=0):
    w, h = photo.size
    cw, ch = w + 2 * border, h + 2 * border + polaroid_bottom
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    m = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=radius + border, fill=255)
    card.paste(Image.new("RGBA", (cw, ch), CARD + (255,)), (0, 0), m)
    pm = Image.new("L", (w, h), 0)
    ImageDraw.Draw(pm).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    card.paste(photo.convert("RGBA"), (border, border), pm)
    return card


def shadowed(layer, blur=16, dy=14, alpha=0.32):
    pad = blur * 3
    out = Image.new("RGBA", (layer.width + 2 * pad, layer.height + 2 * pad), (0, 0, 0, 0))
    sh = layer.getchannel("A").point(lambda v: int(v * alpha))
    s = Image.new("RGBA", layer.size, (70, 44, 22, 0))
    s.putalpha(sh)
    tmp = Image.new("RGBA", out.size, (0, 0, 0, 0))
    tmp.paste(s, (pad, pad + dy))
    tmp = tmp.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(tmp)
    out.alpha_composite(layer, (pad, pad))
    return out, pad


def place(base, layer, cx, cy, rot=0.0, scale=1.0, alpha=1.0):
    if alpha <= 0.01 or scale <= 0.01:
        return
    l = layer
    if scale != 1.0:
        l = l.resize((max(1, int(l.width * scale)), max(1, int(l.height * scale))), Image.BICUBIC)
    if rot:
        l = l.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = l.getchannel("A").point(lambda v: int(v * alpha))
        l = l.copy()
        l.putalpha(a)
    base.alpha_composite(l, (int(cx - l.width / 2), int(cy - l.height / 2)))


# ------------------------------------------------------------------ backgrounds & doodles
def linen(seed=1):
    rng = np.random.default_rng(seed)
    base = np.zeros((H, W, 3), np.float32)
    base[:] = (239, 230, 214)
    rows = rng.normal(0, 1, (H, 1)) * 2.0
    cols = rng.normal(0, 1, (1, W)) * 2.0
    rows = cv2.GaussianBlur(rows, (1, 3), 0)
    grain = rng.normal(0, 1, (H, W)) * 2.6
    tex = rows + cols + grain
    base += tex[..., None]
    # soft diagonal window-light shadows
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    band = np.sin((xx * 0.7 + yy) / 160.0) * 0.5 + 0.5
    band = cv2.GaussianBlur(band, (0, 0), 30)
    light = 1.0 - 0.06 * band - 0.05 * (yy / H)
    base *= light[..., None]
    vig = 1 - 0.18 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
    base *= vig[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")


def heart_pts(cx, cy, r, n=80):
    t = np.linspace(0, 2 * np.pi, n)
    x = 16 * np.sin(t) ** 3
    y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
    return [(cx + a * r / 17, cy + b * r / 17) for a, b in zip(x, y)]


def dashed(d, pts, col, width=3, dash=14, gap=10):
    acc, on = 0.0, True
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        pos = 0.0
        while pos < L:
            step = min((dash if on else gap) - acc, L - pos)
            if on:
                t0, t1 = pos / L, (pos + step) / L
                d.line([(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0), (x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1)],
                       fill=col, width=width)
            pos += step
            acc += step
            if acc >= (dash if on else gap) - 1e-6:
                acc, on = 0.0, not on


def doodle_heart_trail(size=(520, 170)):
    """A dashed looping line ending in a little outlined heart (2x, downsampled)."""
    s = 2
    im = Image.new("RGBA", (size[0] * s, size[1] * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    t = np.linspace(0, 1, 120)
    xs = 20 + t * (size[0] - 140)
    ys = size[1] * 0.62 + np.sin(t * 5.2) * 26 - t * 30
    pts = [(x * s, y * s) for x, y in zip(xs, ys)]
    col = BROWN + (210,)
    dashed(d, pts, col, width=3 * s, dash=14 * s, gap=10 * s)
    hp = heart_pts((size[0] - 70) * s, size[1] * 0.42 * s, 36 * s)
    d.line(hp + [hp[0]], fill=col, width=3 * s, joint="curve")
    return im.resize(size, Image.LANCZOS)


def sprig(size=(200, 260), seed=3):
    """Baby's-breath style sprig: thin stems and clusters of tiny white florets."""
    s = 2
    rng = random.Random(seed)
    im = Image.new("RGBA", (size[0] * s, size[1] * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    root = (size[0] * 0.15 * s, size[1] * 0.98 * s)
    for k in range(6):
        ex = (size[0] * (0.3 + 0.12 * k) + rng.uniform(-15, 15)) * s
        ey = (size[1] * (0.12 + 0.07 * (k % 3)) + rng.uniform(-10, 10)) * s
        mx, my = (root[0] + ex) / 2 + rng.uniform(-20, 20) * s, (root[1] + ey) / 2
        pts = [(root[0] + (mx - root[0]) * t * 2 if t < 0.5 else mx + (ex - mx) * (t - 0.5) * 2,
                root[1] + (my - root[1]) * t * 2 if t < 0.5 else my + (ey - my) * (t - 0.5) * 2)
               for t in np.linspace(0, 1, 20)]
        d.line(pts, fill=(150, 160, 120, 230), width=2 * s)
        for _ in range(9):
            fx, fy = ex + rng.uniform(-22, 22) * s, ey + rng.uniform(-18, 18) * s
            r = rng.uniform(3.5, 6.5) * s
            d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=(252, 250, 244, 255), outline=(214, 206, 190, 255), width=s)
            d.ellipse([fx - r * 0.3, fy - r * 0.3, fx + r * 0.3, fy + r * 0.3], fill=(226, 214, 170, 255))
    return im.resize(size, Image.LANCZOS)


# ------------------------------------------------------------------ icons (line art)
def icon(name, size=64, col=BROWN):
    s = 4
    S = size * s
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = col + (255,)
    w = int(S * 0.055)
    if name == "leaf":
        pts = [(S * 0.2, S * 0.85)]
        for t in np.linspace(0, 1, 30):
            pts.append((S * (0.2 + 0.62 * t), S * (0.85 - 0.7 * t) - math.sin(t * math.pi) * S * 0.22))
        for t in np.linspace(1, 0, 30):
            pts.append((S * (0.2 + 0.62 * t), S * (0.85 - 0.7 * t) + math.sin(t * math.pi) * S * 0.22))
        d.line(pts, fill=c, width=w, joint="curve")
        d.line([(S * 0.14, S * 0.92), (S * 0.72, S * 0.3)], fill=c, width=w)
        for t in (0.35, 0.55, 0.75):
            bx, by = S * (0.14 + 0.58 * t), S * (0.92 - 0.62 * t)
            d.line([(bx, by), (bx + S * 0.1, by + S * 0.08)], fill=c, width=int(w * 0.8))
            d.line([(bx, by), (bx - S * 0.06, by - S * 0.1)], fill=c, width=int(w * 0.8))
    elif name == "heart":
        hp = heart_pts(S / 2, S * 0.52, S * 0.38)
        d.line(hp + [hp[0]], fill=c, width=w, joint="curve")
    elif name == "phone":
        d.rounded_rectangle([S * 0.3, S * 0.1, S * 0.7, S * 0.9], radius=S * 0.08, outline=c, width=w)
        d.line([(S * 0.44, S * 0.18), (S * 0.56, S * 0.18)], fill=c, width=w)
        d.ellipse([S * 0.46, S * 0.76, S * 0.54, S * 0.84], outline=c, width=int(w * 0.7))
    elif name == "flower":
        for i in range(5):
            t = i * 2 * math.pi / 5 - math.pi / 2
            px, py = S / 2 + math.cos(t) * S * 0.2, S / 2 + math.sin(t) * S * 0.2
            d.ellipse([px - S * 0.16, py - S * 0.16, px + S * 0.16, py + S * 0.16], outline=c, width=w)
        d.ellipse([S * 0.42, S * 0.42, S * 0.58, S * 0.58], fill=c)
    elif name == "pearl":
        for cx, cy, r in [(0.32, 0.6, 0.2), (0.66, 0.62, 0.18), (0.5, 0.3, 0.2)]:
            d.ellipse([S * (cx - r), S * (cy - r), S * (cx + r), S * (cy + r)], outline=c, width=w)
            d.arc([S * (cx - r * 0.6), S * (cy - r * 0.6), S * (cx + r * 0.6), S * (cy + r * 0.6)], 200, 260,
                  fill=c, width=int(w * 0.8))
    elif name == "sparkle":
        for cx, cy, r in [(0.42, 0.55, 0.32), (0.78, 0.22, 0.13)]:
            pts = []
            for k in range(8):
                t = k * math.pi / 4 - math.pi / 2
                rr = S * r if k % 2 == 0 else S * r * 0.25
                pts.append((S * cx + math.cos(t) * rr, S * cy + math.sin(t) * rr))
            d.line(pts + [pts[0]], fill=c, width=w, joint="curve")
    elif name == "hands":                                  # needle & thread
        d.line([(S * 0.18, S * 0.86), (S * 0.78, S * 0.2)], fill=c, width=int(w * 1.1))
        d.ellipse([S * 0.66, S * 0.2, S * 0.8, S * 0.34], outline=c, width=int(w * 0.8))
        t = np.linspace(0, 1, 40)
        d.line(list(zip(S * (0.73 - 0.55 * t), S * (0.27 + 0.5 * t) + np.sin(t * 10) * S * 0.07)),
               fill=c, width=int(w * 0.7), joint="curve")
    elif name == "braid":
        for k in range(4):
            y = S * (0.16 + 0.2 * k)
            d.line([(S * 0.32, y), (S * 0.5, y + S * 0.12), (S * 0.68, y)], fill=c, width=w, joint="curve")
    elif name == "link":
        d.rounded_rectangle([S * 0.36, S * 0.08, S * 0.64, S * 0.62], radius=S * 0.14, outline=c, width=w)
        d.line([(S * 0.58, S * 0.2), (S * 0.58, S * 0.5)], fill=c, width=int(w * 0.7))
        d.ellipse([S * 0.38, S * 0.62, S * 0.62, S * 0.86], outline=c, width=w)
    return im.resize((size, size), Image.LANCZOS)


# ------------------------------------------------------------------ text helpers
def text_layer(lines, pad=20):
    """lines: list of (text, fontname, size, colour). Returns centred RGBA block."""
    rendered = []
    for txt, fn, sz, col in lines:
        f = font(fn, sz)
        l, t, r, b = f.getbbox(txt)
        im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((pad - l, pad - t), txt, font=f, fill=col + (255,))
        rendered.append(im)
    return rendered


def wipe(layer, t):
    """Reveal left to right (handwriting feel)."""
    if t >= 1:
        return layer
    w = layer.width
    m = np.zeros((layer.height, w), np.float32)
    edge = int(w * ease(t) * 1.15)
    ramp = 60
    xs = np.arange(w)
    m[:] = np.clip((edge - xs) / ramp, 0, 1)
    a = np.asarray(layer.getchannel("A")).astype(np.float32) * m
    out = layer.copy()
    out.putalpha(Image.fromarray(a.astype(np.uint8)))
    return out


def brush_underline(w=420, h=40, col=(214, 186, 150)):
    s = 2
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rng = random.Random(4)
    for k in range(10):
        y = h * s * (0.35 + 0.03 * k) + rng.uniform(-2, 2) * s
        d.line([(10 * s + k * 3 * s, y), (w * s - 20 * s - k * 6 * s, y - 8 * s)], fill=col + (60,), width=6 * s)
    return im.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1))


def paper_tag(lines, w=330, h=250, seed=2):
    """Torn-edge kraft-cream tag with a dashed border, punched hole and twine bow."""
    rng = random.Random(seed)
    s = 2
    pad = 60
    im = Image.new("RGBA", ((w + 2 * pad) * s, (h + 2 * pad) * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = []
    for x in np.linspace(0, w, 26):
        pts.append((pad + x, pad + rng.uniform(-3, 3)))
    for y in np.linspace(0, h, 20):
        pts.append((pad + w + rng.uniform(-3, 3), pad + y))
    for x in np.linspace(w, 0, 40):                       # torn bottom
        pts.append((pad + x, pad + h + rng.uniform(-9, 6)))
    for y in np.linspace(h, 0, 20):
        pts.append((pad + rng.uniform(-3, 3), pad + y))
    d.polygon([(x * s, y * s) for x, y in pts], fill=(247, 239, 223, 255))
    box = [(pad + 16) * s, (pad + 16) * s, (pad + w - 16) * s, (pad + h - 22) * s]
    edge = [(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3]), (box[0], box[1])]
    dashed(d, edge, (176, 146, 110, 200), width=2 * s, dash=10 * s, gap=7 * s)
    hx, hy = (pad + w / 2) * s, (pad + 30) * s
    d.ellipse([hx - 9 * s, hy - 9 * s, hx + 9 * s, hy + 9 * s], fill=(214, 200, 176, 255), outline=(176, 146, 110, 255), width=2 * s)
    # twine bow
    tw = (168, 128, 82, 255)
    for side in (-1, 1):
        loop = [(hx + side * t * 70 * s, hy - 20 * s - math.sin(t * math.pi) * 34 * s + t * 10 * s) for t in np.linspace(0, 1, 30)]
        loop += [(hx + side * (1 - t) * 70 * s, hy - 20 * s + math.sin(t * math.pi) * 6 * s + (1 - t) * 10 * s) for t in np.linspace(0, 1, 30)]
        d.line(loop, fill=tw, width=4 * s, joint="curve")
        tail = [(hx + side * t * 46 * s, hy - 14 * s + t * 44 * s + math.sin(t * 6) * 4 * s) for t in np.linspace(0, 1, 20)]
        d.line(tail, fill=tw, width=4 * s, joint="curve")
    d.ellipse([hx - 8 * s, hy - 28 * s, hx + 8 * s, hy - 12 * s], fill=tw)
    im = im.resize((w + 2 * pad, h + 2 * pad), Image.LANCZOS)
    # text
    d2 = ImageDraw.Draw(im)
    f = font("ds700.ttf", 66)
    y = pad + 58
    for line in lines:
        tw_ = d2.textlength(line, font=f)
        d2.text((pad + (w - tw_) / 2, y), line, font=f, fill=INK + (255,))
        y += 74
    hp = heart_pts(pad + w / 2, y + 6, 18)
    d2.line(hp + [hp[0]], fill=INK + (255,), width=3, joint="curve")
    return im


def feature_row(icon_name, label):
    ic = icon(icon_name, 62)
    f = font("cv700.ttf", 54)
    tw = int(ImageDraw.Draw(Image.new("L", (1, 1))).textlength(label, font=f))
    im = Image.new("RGBA", (90 + tw + 20, 90), (0, 0, 0, 0))
    im.alpha_composite(ic, (6, 14))
    ImageDraw.Draw(im).text((90, 10), label, font=f, fill=INK + (255,))
    return im


# ------------------------------------------------------------------ scene assets
def build_assets():
    A = {}
    A["bg"] = linen()
    A["sprig"] = sprig()
    A["sprig2"] = sprig(seed=9).transpose(Image.FLIP_LEFT_RIGHT)
    A["trail"] = doodle_heart_trail()
    A["under"] = brush_underline()
    for p in PRODUCTS:
        d = os.path.join(LAN, p["dir"], "photos")
        hero = unmark(Image.open(os.path.join(d, p["hero"])))
        a = unmark(Image.open(os.path.join(d, p["a"])))
        b = unmark(Image.open(os.path.join(d, p["b"])))
        p["hero_src"] = hero
        p["card_a"] = shadowed(rounded_card(crop_to(a, p["a_box"], 300, 372), 26, 8))[0]
        p["card_b"] = shadowed(rounded_card(crop_to(b, p["b_box"], 300, 372), 26, 8))[0]
        p["tag_im"] = shadowed(paper_tag(p["tag"]), blur=12, dy=10, alpha=0.25)[0]
        p["rows"] = [feature_row(i, t) for i, t in p["feats"]]
        p["title"] = text_layer([(p["name"], "ds700.ttf", 118, INK)])[0]
        p["sub"] = text_layer([("handmade phone lanyard", "cv700.ttf", 50, BROWN)])[0]
        # polaroid thumbnail for intro / finale
        thumb = crop_to(hero, p["hero_box"], 360, 430)
        pol = rounded_card(thumb, 14, 14, polaroid_bottom=64)
        ImageDraw.Draw(pol).text((pol.width / 2, pol.height - 46), p["name"], font=font("cv700.ttf", 48),
                                 fill=INK + (255,), anchor="mm")
        p["polaroid"] = shadowed(pol, blur=14, dy=12, alpha=0.3)[0]
    logo = Image.open(LOGO).convert("RGBA")
    A["logo"] = logo.resize((560, int(560 * logo.height / logo.width)), Image.LANCZOS)
    return A


# ------------------------------------------------------------------ scenes
def decorate(base, f):
    base.alpha_composite(A["sprig"], (W - 215, -10))
    base.alpha_composite(A["sprig2"], (-20, H - 330))


def scene_product(p, f):
    """f = local frame (0 at scene start)."""
    im = A["bg"].copy()
    decorate(im, f)
    # title block
    tt = wipe(p["title"], (f - 2) / 16)
    place(im, tt, W / 2, 205)
    place(im, A["under"], W / 2 + 10, 278, alpha=ease((f - 10) / 10))
    place(im, p["sub"], W / 2, 312, alpha=ease((f - 12) / 10))
    # hero card with slow Ken Burns zoom
    k = ease((f - 0) / 12)
    hw, hh = 640, 800
    z = 1.0 + 0.06 * min(1, max(0, f / 108))
    bx = p["hero_box"]
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    zb = (cx - (cx - bx[0]) / z, cy - (cy - bx[1]) / z, cx + (bx[2] - cx) / z, cy + (bx[3] - cy) / z)
    hero = shadowed(rounded_card(crop_to(p["hero_src"], zb, hw, hh), 34, 10))[0]
    place(im, hero, 50 + 330, 380 + 410 + (1 - k) * 120, alpha=k)
    # right column cards
    for i, key in enumerate(("card_a", "card_b")):
        kk = ease_back((f - 6 - 6 * i) / 12)
        place(im, p[key], 873 + (1 - kk) * 260, 380 + 196 + i * 404, rot=(2.5 if i == 0 else -2.5) * kk,
              alpha=min(1, max(0, (f - 6 - 6 * i) / 6)))
    # feature rows
    for i, row in enumerate(p["rows"]):
        kk = ease((f - 16 - 6 * i) / 10)
        if kk > 0:
            place(im, row, 70 + row.width / 2 - (1 - kk) * 80, 1290 + i * 100, alpha=kk)
            if i < 2:
                ImageDraw.Draw(im).line([(80, 1338 + i * 100), (80 + 470 * kk, 1338 + i * 100)],
                                        fill=(196, 170, 136, 200), width=2)
    # paper tag swings in
    kk = ease_back((f - 14) / 14, 2.0)
    swing = 6 * math.exp(-max(0, f - 28) / 14) * math.cos(max(0, f - 28) / 3.2)
    place(im, p["tag_im"], 830, 1385 - (1 - kk) * 300, rot=-4 + swing + (1 - kk) * 14, alpha=min(1, max(0, (f - 14) / 6)))
    # doodle
    t = ease((f - 30) / 16)
    if t > 0:
        tr = A["trail"].crop((0, 0, max(1, int(A["trail"].width * t)), A["trail"].height))
        im.alpha_composite(tr, (300, 1560))
    return im


POL_POS = [(-8, 300, 610), (6, 780, 640), (5, 300, 1130), (-6, 780, 1160)]


def scene_intro(f):
    im = A["bg"].copy()
    decorate(im, f)
    place(im, text_layer([("Introducing", "cv700.ttf", 74, BROWN)])[0], W / 2, 150, alpha=ease(f / 10))
    place(im, wipe(text_layer([("Phone Lanyards", "ds700.ttf", 132, INK)])[0], (f - 4) / 18), W / 2, 270)
    place(im, A["under"], W / 2 + 20, 345, alpha=ease((f - 16) / 10))
    for i, p in enumerate(PRODUCTS):
        rot, x, y = POL_POS[i]
        t0 = 10 + i * 7
        kk = ease_back((f - t0) / 12, 1.8)
        if f >= t0:
            place(im, p["polaroid"], x, y - (1 - kk) * 500, rot=rot + (1 - kk) * 20 * (-1) ** i, scale=0.86,
                  alpha=min(1, (f - t0) / 5))
    a = ease((f - 44) / 12)
    place(im, text_layer([("handmade with love by", "cv700.ttf", 56, BROWN)])[0], W / 2, 1480, alpha=a)
    place(im, A["logo"], W / 2, 1580, alpha=a)
    return im


def scene_finale(f):
    im = A["bg"].copy()
    decorate(im, f)
    place(im, wipe(text_layer([("Which one's yours?", "ds700.ttf", 104, INK)])[0], (f - 2) / 16), W / 2, 190)
    hp = heart_pts(0, 0, 1)
    for i, p in enumerate(PRODUCTS):
        rot, x, y = POL_POS[i]
        kk = ease_back((f - 3 * i) / 12, 1.6)
        bob = math.sin((f + i * 9) / 11) * 4
        place(im, p["polaroid"], x, y - 50 + bob, rot=rot, scale=0.72 + 0.14 * kk, alpha=min(1, (f + 1 - 3 * i) / 5))
    a1 = ease((f - 18) / 10)
    place(im, text_layer([("now available on", "cv700.ttf", 62, BROWN)])[0], W / 2, 1385, alpha=a1)
    # website pill
    a2 = ease((f - 24) / 10)
    if a2 > 0:
        pill = Image.new("RGBA", (700, 104), (0, 0, 0, 0))
        dd = ImageDraw.Draw(pill)
        dd.rounded_rectangle([0, 0, 699, 103], radius=52, fill=MAROON + (255,))
        dd.text((350, 52), "kalakaricreations.com", font=font("mo700.ttf", 44), fill=(250, 240, 222, 255), anchor="mm")
        place(im, pill, W / 2, 1480, scale=0.9 + 0.1 * a2, alpha=a2)
    a3 = ease((f - 34) / 10)
    if a3 > 0:
        place(im, text_layer([("New here? FLAT 10% OFF your first order", "cv700.ttf", 52, INK)])[0], W / 2, 1585, alpha=a3)
        l = text_layer([("code WELCOME10  ·  on orders above ₹999", OFFER_FONT, 36, BROWN)])[0]
        place(im, l, W / 2, 1645, alpha=a3)
    return im


def render_scene(idx, f):
    if idx == 0:
        return scene_intro(f)
    if idx == 5:
        return scene_finale(f)
    return scene_product(PRODUCTS[idx - 1], f)


BOUNDS = [INTRO] + SCENES + [FINALE]


def frame(n):
    # which scene, and are we in a transition window?
    for i in range(len(BOUNDS) - 1):
        b = BOUNDS[i][1]
        if b - TR <= n < b + TR:
            t = (n - (b - TR)) / (2 * TR)
            e = ease(t) if t < 1 else 1
            e = 0.5 - 0.5 * math.cos(math.pi * t)
            out = render_scene(i, n - BOUNDS[i][0]).convert("RGB")
            inn = render_scene(i + 1, n - BOUNDS[i + 1][0]).convert("RGB")
            off = int(e * W)
            canvas = Image.new("RGB", (W, H))
            canvas.paste(out, (-off, 0))
            canvas.paste(inn, (W - off, 0))
            k = int(60 * math.sin(math.pi * t)) * 2 + 1
            a = cv2.blur(np.asarray(canvas), (k, 1))
            return Image.fromarray(a)
    for i, (s, e) in enumerate(BOUNDS):
        if s <= n < e:
            return render_scene(i, n - s).convert("RGB")
    return render_scene(5, n - FINALE[0]).convert("RGB")


# ------------------------------------------------------------------ music
SR = 44100


def ks_pluck(freq, dur, bright=0.5, seed=0):
    n = int(SR * dur)
    p = max(2, int(SR / freq))
    rng = np.random.default_rng(seed)
    buf = rng.uniform(-1, 1, p)
    buf = np.convolve(buf, [bright, 1 - bright], "same")
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.996 * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out


def glock(freq, dur=1.2):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 5)
    return (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2.76 * t) * np.exp(-t * 9)) * env


def music(path):
    bpm = 104
    beat = 60 / bpm
    total = int(SR * (DUR + 1))
    mix = np.zeros(total)

    def add(x, start, gain):
        s = int(start * SR)
        e = min(total, s + len(x))
        if s < total:
            mix[s:e] += x[:e - s] * gain

    def hz(m):
        return 440 * 2 ** ((m - 69) / 12)

    chords = [[60, 64, 67, 72], [55, 62, 67, 71], [57, 60, 64, 69], [53, 60, 65, 69]]   # C G Am F
    bass = [48, 43, 45, 41]
    cache = {}

    def pl(m, d, b=0.5):
        key = (m, round(d, 2), b)
        if key not in cache:
            cache[key] = ks_pluck(hz(m), d, b, seed=m)
        return cache[key]

    bar = 4 * beat
    nbars = int(DUR / bar) + 1
    strum = [0, 1, 1.5, 2.5, 3, 3.5]                       # ukulele-ish pattern (in beats)
    for bi in range(nbars):
        ch = chords[bi % 4]
        t0 = bi * bar
        add(pl(bass[bi % 4], bar * 1.1, 0.3), t0, 0.5)
        for k, sb in enumerate(strum):
            down = k % 2 == 0
            notes = ch if down else ch[::-1]
            for j, m in enumerate(notes):
                add(pl(m, beat * 1.6, 0.55), t0 + sb * beat + j * 0.012, 0.16 if down else 0.11)
    # glockenspiel melody (C major pentatonic, gentle)
    mel = [(0, 76), (1, 79), (1.5, 81), (2.5, 79), (3, 76),
           (4, 74), (5, 79), (6, 74), (7, 71),
           (8, 72), (9, 76), (9.5, 79), (10.5, 76), (11, 72),
           (12, 69), (13, 72), (14, 77), (15, 76)]
    for bi in range(0, nbars, 4):
        for b, m in mel:
            add(glock(hz(m)), bi * bar + b * beat, 0.14)
    # shaker on offbeats + soft kick
    rng = np.random.default_rng(5)
    shk = rng.normal(0, 1, int(SR * 0.06)) * np.exp(-np.linspace(0, 8, int(SR * 0.06)))
    shk = np.diff(np.concatenate([[0], shk]))
    t = np.arange(int(SR * 0.25)) / SR
    kick = np.sin(2 * np.pi * (52 + 60 * np.exp(-t * 30)) * t) * np.exp(-t * 14)
    nb = int(DUR / (beat / 2)) + 2
    for i in range(nb):
        add(shk, i * beat / 2, 0.05 if i % 2 else 0.025)
    for i in range(int(DUR / beat) + 1):
        if i % 2 == 0:
            add(kick, i * beat, 0.22)
    # sparkle chimes on scene changes
    for s in [b[0] / FPS for b in BOUNDS[1:]]:
        for j, m in enumerate([84, 88, 91]):
            add(glock(hz(m), 0.8), s - 0.15 + j * 0.05, 0.07)
    # simple room reverb
    ir = np.random.default_rng(2).normal(0, 1, int(SR * 1.2)) * np.exp(-np.linspace(0, 7, int(SR * 1.2)))
    wet = np.convolve(mix, ir[: int(SR * 1.2)] * 0.02)[:total]
    out = mix + wet
    out = out[: int(SR * DUR)]
    fade = int(SR * 1.5)
    out[-fade:] *= np.linspace(1, 0, fade)
    out[: int(SR * 0.05)] *= np.linspace(0, 1, int(SR * 0.05))
    out = out / (np.abs(out).max() + 1e-9) * 0.82
    st = np.stack([out, out], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


# ------------------------------------------------------------------ main
def main():
    global LAN, FONTS, LOGO, A, OFFER_FONT
    LAN, FONTS, LOGO, out = sys.argv[1:5]
    OFFER_FONT = "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"
    A = build_assets()
    if len(sys.argv) > 6 and sys.argv[5] == "--preview":
        d = sys.argv[6]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in (sys.argv[7].split(",") if len(sys.argv) > 7 else
                                   ["70", "140", "190", "250", "355", "470", "600"])]:
            frame(n).save(os.path.join(d, "lr_%03d.png" % n))
        return
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "music.wav")
        track = os.path.join(os.path.dirname(os.path.abspath(__file__)), "music", "fashion-upbeat.mp3")
        dur = N / FPS
        if os.path.exists(track):                      # the user's chosen track, softened and faded
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", track, "-t", str(dur),
                            "-af", "volume=0.6,afade=t=in:d=0.3,afade=t=out:st=%.2f:d=2" % (dur - 2),
                            "-ar", "44100", "-ac", "2", wav], check=True)
        else:
            music(wav)
        for n in range(N):
            frame(n).save(os.path.join(tmp, "%04d.png" % n))
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS),
            "-i", os.path.join(tmp, "%04d.png"), "-i", wav,
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
            "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    main()
