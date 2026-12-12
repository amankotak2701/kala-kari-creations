"""Kala Kari "From the heart of Jaipur" reel (Jaipuri collection).

Follows the reference reel's structure and beat timing (30 fps, 17 s, 1080x1920), timed to a Rajasthani-style track:
  0.0-1.8 s   red India map on old paper, three zoom cuts into Rajasthan -> JAIPUR
  1.8-7.8 s   J A I P U R, one postage stamp per beat, then the whole word
  7.8-9.7 s   spinning record badge with Jaipur motifs; a "जयपुर" stamp lands on it
  9.7-14.9 s  3x3 maroon grid: Jaipuri suits and lotuses pop into tiles on the beat
  14.9-17 s   sunlit wall with the Kala Kari logo, website and welcome offer

Usage (from marketing/):
    python3 reels/jaipur_stamp_reel.py <unused> <fonts_dir> <out.mp4> [--preview dir frames_csv]
Music comes from reels/music/lakes-of-udaipur.mp3 (the first argument is kept for compatibility).
Map outline: @svg-maps/india by Victor Cazanave, CC BY 4.0 (reels/assets).
"""
import json
import math
import os
import subprocess
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from svg.path import parse_path

FPS, W, H = 30, 1080, 1920
N = 510
HERE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(HERE, "..", "product-photos", "jaipur-stamp")
MAPJS = os.path.join(HERE, "assets", "india-map-svg-maps.js")
LOGO = os.path.join(HERE, "..", "..", "brand", "logo", "kalakari-logo-stacked-maroon-flat.png")
RUPEE_FONT = "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf"

RED = (166, 20, 28)
DEEP = (58, 4, 8)            # grid maroon
MAROON = (110, 28, 36)
BROWN = (104, 52, 30)
CREAM = (247, 232, 200)
INK = (52, 22, 16)

# Music: "The Lakes of Udaipur" (reels/music), played from MUSIC_START seconds.
# Every change below lands on a dholak hit measured in that part of the track.
MUSIC = os.path.join(HERE, "music", "lakes-of-udaipur.mp3")
MUSIC_START = 4375 / 30
MAP_CUTS = [0, 15, 39]
LETTERS = [("J", 54), ("A", 78), ("I", 93), ("P", 117), ("U", 132), ("R", 156)]
WORD_T, WORD_2, WORD_TAG = 171, 195, 210
BADGE_T, LABEL_T = 234, 253
GRID_T = 292
TILES = [((1, 1), 292, "P"), ((0, 0), 302, "P"), ((2, 2), 312, "P"), ((2, 0), 327, "P"), ((0, 2), 341, "P"),
         ((1, 2), 351, "L"), ((1, 0), 366, "L"), ((2, 1), 380, "L"), ((0, 1), 389, "L")]
SWAPS = [409, 428]          # photo tiles switch product on these hits
END_T, END_FADE = 448, 12
COLS = [0, 327, 753, 1080]
ROWS = [0, 640, 1280, 1920]
GRID_PHOTOS = {(1, 1): ["maroonolive-red.jpg", "maroonolive-green.jpg"],
               (0, 0): ["black1.jpg", "black2.png"],
               (2, 2): ["yellow1.png", "yellow2.png"],
               (2, 0): ["ocean1.jpg", "ocean2.jpg"],
               (0, 2): ["red1.jpg", "maroonolive-green.jpg"]}

FONTS = None
A = None


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def back(t):
    """Ease-out with a small overshoot."""
    t = min(max(t, 0.0), 1.0)
    c = 1.7
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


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
        fixed = cv2.inpaint(cv2.cvtColor(roi, cv2.COLOR_RGB2BGR), keep, 9, cv2.INPAINT_TELEA)
        a[y0:, x0:] = cv2.cvtColor(fixed, cv2.COLOR_BGR2RGB)
    return Image.fromarray(a)


# ---------------------------------------------------------------- backgrounds
def noise(shape, sigma, seed):
    rng = np.random.default_rng(seed)
    return cv2.GaussianBlur(rng.normal(0, 1, shape).astype(np.float32), (0, 0), sigma)


def parchment(seed=1, light=False):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    if light:
        c0, c1 = np.array([226, 196, 150]), np.array([196, 150, 100])
    else:
        c0, c1 = np.array([240, 214, 164]), np.array([176, 112, 58])
    v = np.clip(r ** 2.2, 0, 1)[..., None]
    img = c0 * (1 - v) + c1 * v
    blot = noise((H, W), 60, seed) * 260 + noise((H, W), 14, seed + 1) * 50 + noise((H, W), 1.2, seed + 2) * 5
    img = img + blot[..., None] * np.array([1.0, 0.85, 0.6])
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def sunlit_wall():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.ones((H, W, 3), np.float32) * np.array([236, 231, 222])
    u = (xx * 0.8 + yy * 0.6) / 100.0
    beam = np.zeros((H, W), np.float32)
    for c, w in ((10.5, 1.8), (13.6, 0.9), (16.2, 2.2)):
        beam += np.exp(-((u - c) / w) ** 2)
    beam = cv2.GaussianBlur(beam, (0, 0), 25)
    img += beam[..., None] * np.array([16, 13, 6])
    shade = np.clip((yy - H * 0.55) / H, 0, 1) * 18 + np.clip(1 - xx / W, 0, 1) * 6
    img -= shade[..., None]
    img += noise((H, W), 1.0, 9)[..., None] * 3
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- map
def load_map():
    t = open(MAPJS).read()
    d = json.loads(t[t.index("{"):t.rindex("}") + 1])
    states = []
    for loc in d["locations"]:
        polys, cur = [], []
        for seg in parse_path(loc["path"]):
            if type(seg).__name__ == "Move":
                if len(cur) > 2:
                    polys.append(np.array(cur))
                cur = []
                continue
            for k in range(8):
                z = seg.point(k / 8)
                cur.append((z.real, z.imag))
        if len(cur) > 2:
            polys.append(np.array(cur))
        states.append((loc["id"], polys))
    rj = np.concatenate([p for i, ps in states if i == "rj" for p in ps])
    x0, y0 = rj.min(0)
    x1, y1 = rj.max(0)
    jaipur = (x0 + 0.72 * (x1 - x0), y0 + 0.46 * (y1 - y0))
    return states, jaipur


def map_frame(shot, p):
    states, (jx, jy) = A["map"]
    zooms = [(1.62, 306, 360), (3.4, jx - 10, jy - 40), (6.2, jx, jy - 8)]
    z, cx, cy = zooms[shot]
    z *= 1 + 0.04 * p
    S = 2                                                     # supersample
    img = np.asarray(A["paper"]).copy()
    big = cv2.resize(img, (W * S, H * S))
    lay = np.zeros((H * S, W * S), np.uint8)
    edges = []
    for sid, polys in states:
        pts = [((q - [cx, cy]) * z * S + [W * S / 2, H * S * 0.46]).astype(np.int32) for q in polys]
        cv2.fillPoly(lay, pts, 255)
        edges += pts
    edge = np.zeros_like(lay)
    cv2.polylines(edge, edges, True, 255, max(2, int(z * 0.55)), cv2.LINE_AA)
    tex = (noise((H * S, W * S), 3, 4) * 30)[..., None]
    red = np.array(RED, np.float32) + tex * np.array([1, 0.3, 0.3])
    m = (lay.astype(np.float32) / 255)[..., None]
    big = big * (1 - m) + red * m
    e = (edge.astype(np.float32) / 255)[..., None] * m
    big = big * (1 - e * 0.85) + np.array([245, 222, 190]) * e * 0.85
    im = Image.fromarray(np.clip(cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA), 0, 255).astype(np.uint8))
    # JAIPUR pin label
    px = (jx - cx) * z + W / 2
    py = (jy - cy) * z + H * 0.46
    d = ImageDraw.Draw(im)
    fs = [30, 40, 54][shot]
    f = font("pf700.ttf", fs)
    tw = d.textlength("JAIPUR", font=f)
    bw, bh = tw + fs * 1.1, fs * 1.55
    d.ellipse((px - fs * 0.28, py - fs * 0.28, px + fs * 0.28, py + fs * 0.28), fill=CREAM)
    bx, by = px - bw / 2, py + fs * 0.5
    d.rounded_rectangle((bx + 3, by + 4, bx + bw + 3, by + bh + 4), bh / 2, fill=(90, 20, 20))
    d.rounded_rectangle((bx, by, bx + bw, by + bh), bh / 2, fill=CREAM, outline=(120, 60, 40), width=2)
    d.text((px - tw / 2, by + bh * 0.16), "JAIPUR", font=f, fill=(120, 18, 24))
    return im


# ---------------------------------------------------------------- stamps
def stamp(w, h, draw_inner, perf=22):
    """A postage stamp with perforated edges; draw_inner(img, box) paints the centre."""
    S = 2
    w2, h2 = w * S, h * S
    im = Image.new("RGBA", (w2, h2), (0, 0, 0, 0))
    m = Image.new("L", (w2, h2), 0)
    md = ImageDraw.Draw(m)
    md.rectangle((0, 0, w2, h2), fill=255)
    r = perf * S / 2
    nx = max(4, round(w2 / (perf * S * 1.55)))
    ny = max(4, round(h2 / (perf * S * 1.55)))
    for i in range(nx + 1):
        x = i * w2 / nx
        md.ellipse((x - r, -r, x + r, r), fill=0)
        md.ellipse((x - r, h2 - r, x + r, h2 + r), fill=0)
    for j in range(ny + 1):
        y = j * h2 / ny
        md.ellipse((-r, y - r, r, y + r), fill=0)
        md.ellipse((w2 - r, y - r, w2 + r, y + r), fill=0)
    base = np.zeros((h2, w2, 3), np.float32) + np.array(BROWN, np.float32)
    yy, xx = np.mgrid[0:h2, 0:w2].astype(np.float32)
    base += (np.sin(xx / 9) * 6 + noise((h2, w2), 2, 6) * 30)[..., None]       # wood-ish grain
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    im.putalpha(m)
    d = ImageDraw.Draw(im)
    pad = perf * S * 1.4
    d.rectangle((pad - 6, pad - 6, w2 - pad + 6, h2 - pad + 6), outline=(60, 26, 12), width=4)
    inner = (pad + 10, pad + 10, w2 - pad - 10, h2 - pad - 10)
    d.rectangle(inner, fill=(212, 160, 110))
    i2 = (inner[0] + 14, inner[1] + 14, inner[2] - 14, inner[3] - 14)
    cream = np.zeros((int(i2[3] - i2[1]), int(i2[2] - i2[0]), 3), np.float32) + np.array([248, 234, 205])
    cream += noise(cream.shape[:2], 6, 8)[..., None] * 25
    im.paste(Image.fromarray(np.clip(cream, 0, 255).astype(np.uint8)), (int(i2[0]), int(i2[1])))
    d.rectangle(i2, outline=(150, 90, 60), width=3)
    draw_inner(im, i2, S)
    im = im.resize((w, h), Image.LANCZOS)
    sh = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    sh.paste((40, 15, 5, 110), (30, 36), im)
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    sh.alpha_composite(im, (30, 30))
    return sh


def letter_stamp(ch):
    def inner(im, box, S):
        d = ImageDraw.Draw(im)
        f = font("pf600.ttf", 500 * S)
        bb = d.textbbox((0, 0), ch, font=f)
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), ch, font=f, fill=(170, 26, 34))
    return stamp(650, 900, inner, perf=26)


def small_stamp(ch):
    def inner(im, box, S):
        d = ImageDraw.Draw(im)
        f = font("pf600.ttf", 120 * S)
        bb = d.textbbox((0, 0), ch, font=f)
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), ch, font=f, fill=(170, 26, 34))
    return stamp(158, 216, inner, perf=10)


# ---------------------------------------------------------------- badge
def sunburst(r_out=500, r_in=300, n=30):
    S = 2
    im = Image.new("RGBA", (r_out * 2 * S, r_out * 2 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = r_out * S
    for i in range(n):
        a0 = 2 * math.pi * i / n
        a1 = a0 + math.pi / n
        am = a0 - math.pi / n
        ro = r_out * S * (1 if i % 2 == 0 else 0.86)
        d.polygon([(c + math.cos(am) * r_in * S, c + math.sin(am) * r_in * S),
                   (c + math.cos(a0) * ro, c + math.sin(a0) * ro),
                   (c + math.cos(a1) * r_in * S, c + math.sin(a1) * r_in * S)], fill=(124, 32, 44))
    d.ellipse((c - r_in * S * 1.02, c - r_in * S * 1.02, c + r_in * S * 1.02, c + r_in * S * 1.02), fill=(124, 32, 44))
    return im.resize((r_out * 2, r_out * 2), Image.LANCZOS)


def hawa_mahal(w=420, h=470):
    """A simple pink Hawa Mahal facade: stepped tiers of arched windows."""
    S = 2
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pink, dark, win = (226, 128, 118), (168, 74, 70), (120, 46, 48)
    tiers = 6
    th = h * S / (tiers + 0.6)
    for t in range(tiers):
        tw = w * S * (0.42 + 0.58 * t / (tiers - 1))
        x0 = (w * S - tw) / 2
        y0 = h * S - (tiers - t) * th
        d.rectangle((x0, y0, x0 + tw, y0 + th), fill=pink, outline=dark, width=3)
        nwin = max(3, int(tw / (th * 0.55)))
        for k in range(nwin):
            cx = x0 + (k + 0.5) * tw / nwin
            ww, wh = th * 0.26, th * 0.55
            d.rectangle((cx - ww / 2, y0 + th * 0.35, cx + ww / 2, y0 + th * 0.35 + wh), fill=win)
            d.ellipse((cx - ww / 2, y0 + th * 0.22, cx + ww / 2, y0 + th * 0.48), fill=win)
        # little domes on top of each tier
        for k in range(nwin // 2 + 1):
            cx = x0 + (k + 0.5) * tw / (nwin // 2 + 1)
            d.ellipse((cx - th * 0.22, y0 - th * 0.22, cx + th * 0.22, y0 + th * 0.18), fill=pink, outline=dark, width=3)
    return im.resize((w, h), Image.LANCZOS)


def kite(w=230):
    S = 2
    im = Image.new("RGBA", (w * S, int(w * 1.7) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = w * S / 2
    top, mid, bot = 0, w * S * 0.55, w * S * 1.2
    d.polygon([(c, top), (w * S, mid), (c, bot), (0, mid)], fill=(212, 40, 110), outline=(120, 20, 60))
    d.polygon([(c, top), (w * S, mid), (c, mid)], fill=(250, 196, 60))
    d.line([(c, top), (c, bot)], fill=(90, 30, 20), width=5)
    d.line([(0, mid), (w * S, mid)], fill=(90, 30, 20), width=5)
    d.polygon([(c, bot - 10), (c - 30, bot + 70), (c + 30, bot + 70)], fill=(250, 196, 60))
    d.line([(c, bot + 60), (c + 60, w * S * 1.68)], fill=(240, 230, 210), width=4)
    return im.resize((w, int(w * 1.7)), Image.LANCZOS)


def block_print(w=250, h=190):
    """A carved wooden printing block with a buta motif, and a printed swatch."""
    S = 2
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, h * S * 0.28, w * S, h * S), 18, fill=(150, 92, 52), outline=(80, 44, 20), width=4)
    d.rounded_rectangle((w * S * 0.34, 0, w * S * 0.66, h * S * 0.32), 14, fill=(120, 70, 36), outline=(80, 44, 20), width=4)
    cx, cy = w * S / 2, h * S * 0.64
    for k in range(8):
        a = k * math.pi / 4
        d.ellipse((cx + math.cos(a) * 60 - 22, cy + math.sin(a) * 50 - 22, cx + math.cos(a) * 60 + 22,
                   cy + math.sin(a) * 50 + 22), outline=(90, 50, 22), width=5)
    d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(100, 56, 26))
    return im.resize((w, h), Image.LANCZOS)


def swatch(w=300, h=230):
    S = 2
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(10, 40), (w * S - 30, 0), (w * S, h * S - 50), (30, h * S)], fill=(248, 232, 200), outline=(180, 140, 100))
    for i in range(5):
        for j in range(4):
            x, y = 70 + i * 100 + (j % 2) * 50, 70 + j * 100
            d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=(190, 40, 60))
            d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(40, 90, 70))
    return im.resize((w, h), Image.LANCZOS)


def record(r=230):
    S = 2
    R = r * S
    im = Image.new("RGBA", (R * 2, R * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, R * 2, R * 2), fill=(18, 16, 16))
    for k in range(18):
        rr = R * (0.36 + 0.6 * k / 18)
        d.ellipse((R - rr, R - rr, R + rr, R + rr), outline=(42, 40, 40), width=2)
    rl = R * 0.3
    d.ellipse((R - rl, R - rl, R + rl, R + rl), fill=(150, 28, 34))
    d.ellipse((R - 10, R - 10, R + 10, R + 10), fill=(20, 16, 16))
    return im.resize((r * 2, r * 2), Image.LANCZOS)


def record_shine(r=230):
    """Two soft highlight wedges that are rotated to make the record spin."""
    S = 2
    R = r * S
    im = Image.new("L", (R * 2, R * 2), 0)
    d = ImageDraw.Draw(im)
    d.pieslice((0, 0, R * 2, R * 2), -60, -35, fill=70)
    d.pieslice((0, 0, R * 2, R * 2), 120, 145, fill=70)
    d.ellipse((R - R * 0.3, R - R * 0.3, R + R * 0.3, R + R * 0.3), fill=0)
    im = im.filter(ImageFilter.GaussianBlur(14)).resize((r * 2, r * 2), Image.LANCZOS)
    rgba = Image.new("RGBA", im.size, (255, 255, 255, 0))
    rgba.putalpha(im)
    return rgba


def diamond_label(size=250):
    def inner(im, box, S):
        d = ImageDraw.Draw(im)
        f = font("tiro-dev.ttf", 64 * S)
        s = "जयपुर"
        bb = d.textbbox((0, 0), s, font=f)
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), s, font=f, fill=(176, 22, 30))
    st = stamp(size, size, inner, perf=12)
    return st.rotate(0, expand=True)


# ---------------------------------------------------------------- grid
def lotus(size=230):
    S = 3
    R = size * S
    im = Image.new("RGBA", (R, R), (0, 0, 0, 0))
    cx, cy = R / 2, R * 0.6

    def petal(angle, length, width, c0, c1):
        p = Image.new("RGBA", (R, R), (0, 0, 0, 0))
        pd = ImageDraw.Draw(p)
        pd.ellipse((cx - width / 2, cy - length, cx + width / 2, cy), fill=c0)
        pd.ellipse((cx - width * 0.28, cy - length * 0.95, cx + width * 0.28, cy - length * 0.15), fill=c1)
        return p.rotate(angle, center=(cx, cy), resample=Image.BICUBIC)

    for ang, ln, wd in ((-78, .40, .17), (78, .40, .17), (-52, .45, .2), (52, .45, .2)):
        im.alpha_composite(petal(ang, R * ln, R * wd, (236, 120, 160, 255), (250, 190, 210, 255)))
    for ang, ln, wd in ((-26, .5, .22), (26, .5, .22), (0, .55, .24)):
        im.alpha_composite(petal(ang, R * ln, R * wd, (244, 140, 176, 255), (255, 214, 228, 255)))
    d = ImageDraw.Draw(im)
    d.ellipse((cx - R * .09, cy - R * .2, cx + R * .09, cy - R * .06), fill=(250, 210, 70))
    im = im.resize((size, size), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 90), (0, 6), im)
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    sh.alpha_composite(im)
    return sh


def fit_tile(path, w, h):
    im = unmark(Image.open(os.path.join(PHOTOS, path)).convert("RGB"))
    iw, ih = im.size
    r = w / h
    if iw / ih > r:
        cw = ih * r
        box = ((iw - cw) / 2, 0, (iw + cw) / 2, ih)
    else:
        ch = iw / r
        top = min(ih - ch, ih * 0.02)
        box = (0, top, iw, top + ch)
    return np.asarray(im.crop(box).resize((w, h), Image.LANCZOS)).astype(np.float32)


# ---------------------------------------------------------------- end card
def end_card():
    im = sunlit_wall()
    logo = Image.open(LOGO).convert("RGBA")
    lw = 520
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(logo, ((W - lw) // 2, 600), logo)
    d = ImageDraw.Draw(im)

    def center(y, s, f, fill):
        d.text(((W - d.textlength(s, font=f)) / 2, y), s, font=f, fill=fill)

    center(1110, "Handcrafted in the heart of Jaipur", font("pf600.ttf", 44), INK)
    d.line([(W / 2 - 130, 1196), (W / 2 + 130, 1196)], fill=(170, 120, 70), width=2)
    center(1230, "kalakaricreations.com", font("pf700.ttf", 54), MAROON)
    f = font("in500.ttf", 32)
    s1, s2 = "New here? FLAT 10% OFF  ·  code WELCOME10  ·  above ", "999"
    fr = ImageFont.truetype(RUPEE_FONT, 34)
    w = d.textlength(s1, font=f) + d.textlength("₹", font=fr) + d.textlength(s2, font=f)
    x = (W - w) / 2
    d.text((x, 1330), s1, font=f, fill=INK)
    x += d.textlength(s1, font=f)
    d.text((x, 1328), "₹", font=fr, fill=INK)
    x += d.textlength("₹", font=fr)
    d.text((x, 1330), s2, font=f, fill=INK)
    return im


def build():
    global A
    A = {}
    A["paper"] = parchment(1)
    A["kraft"] = parchment(3, light=True)
    A["map"] = load_map()
    A["letters"] = {ch: letter_stamp(ch) for ch, _ in LETTERS}
    A["small"] = [small_stamp(ch) for ch in "JAIPUR"]
    A["sun"] = sunburst()
    A["hawa"] = hawa_mahal()
    A["kite"] = kite()
    A["block"] = block_print()
    A["swatch"] = swatch()
    A["record"] = record()
    A["shine"] = record_shine()
    A["label"] = diamond_label()
    A["lotus"] = lotus()
    A["tiles"] = {}
    for rc, files in GRID_PHOTOS.items():
        r, c = rc
        w, h = COLS[c + 1] - COLS[c], ROWS[r + 1] - ROWS[r]
        A["tiles"][rc] = [fit_tile(f, w, h) for f in files]
    A["end"] = np.asarray(end_card()).astype(np.float32)


# ---------------------------------------------------------------- frames
def paste_center(im, layer, cx, cy, scale=1.0, angle=0.0, alpha=1.0):
    if scale != 1.0:
        layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.LANCZOS)
    if angle:
        layer = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    if alpha < 1:
        a = layer.split()[3].point(lambda v: int(v * alpha))
        layer = layer.copy()
        layer.putalpha(a)
    im.alpha_composite(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2)))


def letters_frame(n):
    im = A["paper"].convert("RGBA")
    if n >= WORD_T:
        t = n - WORD_T
        gap = 168
        for i, st in enumerate(A["small"]):
            k = ease((t - (0 if i < 3 else WORD_2 - WORD_T)) / 4)          # JAI on one hit, PUR on the next
            if k <= 0:
                continue
            cx = W / 2 + (i - 2.5) * gap
            paste_center(im, st, cx, 900 - 40 * (1 - k), scale=0.9 + 0.1 * k, angle=(i % 2 * 2 - 1) * 3, alpha=k)
        d = ImageDraw.Draw(im)
        k = ease((t - (WORD_TAG - WORD_T)) / 8)
        if k > 0:
            f = font("pf600.ttf", 52)
            s = "THE  PINK  CITY"
            col = tuple(int(v) for v in np.array(INK) * k + np.array([226, 196, 150]) * (1 - k))
            d.text(((W - d.textlength(s, font=f)) / 2, 1080), s, font=f, fill=col)
        return im
    cur = [ch for ch, t in LETTERS if t <= n][-1]
    t0 = [t for ch, t in LETTERS if ch == cur][0]
    k = back((n - t0) / 4)
    paste_center(im, A["letters"][cur], W / 2, H * 0.47, scale=0.92 + 0.08 * k)
    return im


def badge_frame(n):
    im = A["kraft"].convert("RGBA")
    t = n - BADGE_T
    cx, cy = W / 2, H * 0.48
    pop = back(t / 6)
    s = 0.6 + 0.4 * pop
    paste_center(im, A["sun"], cx, cy, scale=s, angle=-t * 0.6)
    paste_center(im, A["hawa"], cx + 10 * s, cy - 300 * s, scale=s)
    paste_center(im, A["kite"], cx - 330 * s, cy - 120 * s, scale=s, angle=12)
    paste_center(im, A["block"], cx + 330 * s, cy + 40 * s, scale=s, angle=-10)
    paste_center(im, A["swatch"], cx - 290 * s, cy + 230 * s, scale=s, angle=8)
    rec = A["record"].copy()
    rec.alpha_composite(A["shine"].rotate(-t * 18, resample=Image.BICUBIC))
    paste_center(im, rec, cx, cy + 20 * s, scale=s)
    if n >= LABEL_T:
        k = back((n - LABEL_T) / 6)
        paste_center(im, A["label"], cx, cy + 20 * s, scale=1.6 - 0.6 * k, angle=45 * k - 20 * (1 - k),
                     alpha=min(1, (n - LABEL_T + 1) / 3))
    return im


def grid_frame(n):
    canvas = np.zeros((H, W, 3), np.float32) + np.array(DEEP, np.float32)
    canvas += noise((H, W), 2, 12)[..., None] * 3
    for (r, c), t0, kind in TILES:
        if n < t0:
            continue
        x0, x1, y0, y1 = COLS[c], COLS[c + 1], ROWS[r], ROWS[r + 1]
        if kind == "P":
            imgs = A["tiles"][(r, c)]
            idx = sum(1 for t in SWAPS if n >= t) % len(imgs)
            canvas[y0:y1, x0:x1] = imgs[idx]
    im = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8)).convert("RGBA")
    for (r, c), t0, kind in TILES:
        if kind != "L" or n < t0:
            continue
        x0, x1, y0, y1 = COLS[c], COLS[c + 1], ROWS[r], ROWS[r + 1]
        k = back((n - t0) / 5)
        bob = math.sin((n - t0) / 6) * 8
        paste_center(im, A["lotus"], (x0 + x1) / 2, (y0 + y1) / 2 + bob, scale=0.5 + 0.5 * k)
    d = ImageDraw.Draw(im)
    for x in COLS[1:-1]:
        d.rectangle((x - 4, 0, x + 4, H), fill=(250, 246, 240))
    for y in ROWS[1:-1]:
        d.rectangle((0, y - 4, W, y + 4), fill=(250, 246, 240))
    return im


def frame(n):
    if n < LETTERS[0][1]:
        shot = max(i for i, t in enumerate(MAP_CUTS) if t <= n)
        nxt = MAP_CUTS[shot + 1] if shot + 1 < len(MAP_CUTS) else LETTERS[0][1]
        return map_frame(shot, (n - MAP_CUTS[shot]) / (nxt - MAP_CUTS[shot]))
    if n < BADGE_T:
        return letters_frame(n).convert("RGB")
    if n < GRID_T:
        return badge_frame(n).convert("RGB")
    if n < END_T:
        return grid_frame(n).convert("RGB")
    k = ease((n - END_T) / END_FADE)
    g = np.asarray(grid_frame(END_T - 1).convert("RGB")).astype(np.float32)
    end = A["end"]
    # the logo card arrives like the sunlight filling the room
    out = g * (1 - k) + end * k
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def main():
    global FONTS
    ref, FONTS, out = sys.argv[1:4]
    build()
    if len(sys.argv) > 5 and sys.argv[4] == "--preview":
        d = sys.argv[5]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in sys.argv[6].split(",")]:
            frame(n).save(os.path.join(d, "js_%03d.png" % n))
        return
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "music.wav")
        dur = N / FPS
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "%.3f" % MUSIC_START, "-i", MUSIC,
                        "-t", "%.3f" % dur, "-af",
                        "volume=0.85,afade=t=in:d=0.15,afade=t=out:st=%.2f:d=2" % (dur - 2),
                        "-ar", "44100", "-ac", "2", wav], check=True)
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
