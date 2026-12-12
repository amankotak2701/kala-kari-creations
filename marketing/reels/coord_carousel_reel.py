"""Kala Kari "Our Most-Loved Co-Ord Sets" carousel reel.

Inspired by a reference reel (30 fps, 19.5 s, 1080x1920): a cream paper page with a heart
ornament, the "Our Most-Loved / CO-ORD SETS" header, and a card carousel. Every 2 s the
cards glide one slot to the left (the centre card shrinks to the side as the next one grows
into the middle) and a short italic line types itself under the photo. The last card ends
with the shop line, the website and the welcome offer.

Usage (from marketing/):
    python3 reels/coord_carousel_reel.py <ref.mp4> <fonts_dir> <out.mp4> [--preview dir frames_csv]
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
N = 585
HERE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(HERE, "..", "product-photos", "coord-carousel")

BG = (243, 236, 231)
INK = (52, 40, 38)

# card slots (measured from the reference, scaled to 1080 wide)
CARD_W, CARD_H = 654, 1053
CARD_CY = 1044
SIDE_S = 558 / 702
SLOT_X = {-2: -810, -1: -112, 0: 540, 1: 1192, 2: 1890}
RADIUS = 18

FIRST_MOVE, STEP, MOVE = 48, 60, 12   # cards glide at 48, 108, ... for 12 frames
TYPE_RATE = 0.75                       # characters per frame

# photo, crop centre x, crop centre y, zoom, caption
CARDS = [
    ("denim1.png", 0.50, 0.50, 1.00, "Love at first glance"),
    ("mustard1.png", 0.52, 0.52, 1.00, "Oh, but there's more…"),
    ("deer1.png", 0.49, 0.50, 1.00, "Another favourite?"),
    ("blackcol2.png", 0.62, 0.50, 1.00, "Now, look at this!"),
    ("indigo2.png", 0.50, 0.46, 1.00, "So hard to resist"),
    ("blacksl2.png", 0.51, 0.50, 1.00, "Okay… this one's a vibe"),
    ("denim3.png", 0.50, 0.50, 1.00, "Those details though!"),
    ("mustard3.png", 0.58, 0.50, 1.00, "Can't pick just one?"),
    ("indigo1.jpg", 0.50, 0.46, 1.00, "We totally get it!"),
    ("denim5.png", 0.50, 0.50, 1.00, None),          # final card: shop line
]

FONTS = None
A = None


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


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


def card_image(path, cx, cy, zoom):
    im = unmark(Image.open(os.path.join(PHOTOS, path)))
    w, h = im.size
    r = CARD_W / CARD_H
    if w / h > r:
        ch = h / zoom
        cw = ch * r
    else:
        cw = w / zoom
        ch = cw / r
    x0 = min(max(cx * w - cw / 2, 0), w - cw)
    y0 = min(max(cy * h - ch / 2, 0), h - ch)
    im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((CARD_W, CARD_H), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (CARD_W * 2, CARD_H * 2), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, CARD_W * 2 - 1, CARD_H * 2 - 1), RADIUS * 2, fill=255)
    im.putalpha(mask.resize((CARD_W, CARD_H), Image.LANCZOS))
    return im


def paper():
    rng = np.random.default_rng(3)
    img = np.zeros((H, W, 3), np.float32) + np.array(BG, np.float32)
    n1 = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.0) * 2.2
    n2 = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 40) * 9
    img += (n1 + n2)[..., None]
    yy = np.arange(H, dtype=np.float32)[:, None]
    for y, s in ((592, 1.0), (1240, 0.6)):        # faint folds in the paper
        img += (np.exp(-((yy - y) / 2.5) ** 2) * 9 * s - np.exp(-((yy - y - 5) / 5) ** 2) * 5 * s)[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def ornament(d, y):
    cx = W / 2
    d.line([(342, y), (cx - 22, y)], fill=INK, width=3)
    d.line([(cx + 22, y), (738, y)], fill=INK, width=3)
    for x0, x1 in ((342, 380), (700, 738)):            # tapered ends
        d.line([(x0, y), (x1, y)], fill=BG, width=1)
    r = 11
    d.ellipse((cx - r - 1, y - r - 2, cx + 1, y + 2), fill=INK)
    d.ellipse((cx - 1, y - r - 2, cx + r + 1, y + 2), fill=INK)
    d.polygon([(cx - r - 1, y - 3), (cx + r + 1, y - 3), (cx, y + r + 3)], fill=INK)


def header():
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for text, f, y in (("Our Most-Loved", font("nr400.ttf", 66), 262), ("CO-ORD SETS", font("nr400.ttf", 100), 366)):
        bb = d.textbbox((0, 0), text, font=f)
        d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y - (bb[1] + bb[3]) / 2), text, font=f, fill=INK)
    return im


def build():
    global A
    A = {"paper": paper(), "header": header(), "cards": [card_image(*c[:4]) for c in CARDS]}
    sh = Image.new("L", (CARD_W + 80, CARD_H + 80), 0)
    ImageDraw.Draw(sh).rounded_rectangle((40, 48, CARD_W + 40, CARD_H + 44), RADIUS, fill=70)
    A["shadow"] = sh.filter(ImageFilter.GaussianBlur(16))
    A["cap"] = font("nr400i.ttf", 54)
    A["shop"] = font("nr400i.ttf", 48)
    A["url"] = font("nr400i.ttf", 40)
    A["offer"] = font("in500.ttf", 26)


def shift(n):
    """How many slots the carousel has moved by frame n (fractional during a glide)."""
    k = 0.0
    for i in range(len(CARDS) - 1):
        t0 = FIRST_MOVE + i * STEP
        k += ease((n - t0) / MOVE)
    return k


def slot_pos(s):
    s = max(-2.0, min(2.0, s))
    lo = math.floor(s)
    hi = min(lo + 1, 2)
    f = s - lo
    x = SLOT_X[lo] + (SLOT_X[hi] - SLOT_X[lo]) * f
    d = abs(s)
    sc = 1 - (1 - SIDE_S) * min(d, 1.0)
    return x, sc


def draw_text(d, text, f, y, fill):
    bb = d.textbbox((0, 0), text, font=f)
    d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y - (bb[1] + bb[3]) / 2), text, font=f, fill=fill)


def frame(n):
    im = A["paper"].copy()
    d = ImageDraw.Draw(im)
    ornament(d, 180)
    ornament(d, 1822)
    ha = ease((n - 2) / 12)
    if ha > 0:
        hdr = A["header"].copy()
        hdr.putalpha(Image.fromarray((np.asarray(hdr)[..., 3] * ha).astype(np.uint8)))
        im.alpha_composite(hdr, (0, 0))

    k = shift(n)
    order = []
    for i, card in enumerate(A["cards"]):
        s = i - k
        if s < -2 or s > 2:
            continue
        order.append((-abs(s), i, s))
    for _, i, s in sorted(order):                     # the card nearest the centre goes on top
        x, sc = slot_pos(s)
        cw, ch = int(CARD_W * sc), int(CARD_H * sc)
        c = A["cards"][i].resize((cw, ch), Image.LANCZOS)
        if abs(s) < 0.6:
            shd = A["shadow"].resize((cw + int(80 * sc), ch + int(80 * sc)))
            sa = int(255 * (1 - abs(s) / 0.6))
            layer = Image.new("RGBA", shd.size, (60, 40, 30, 0))
            layer.putalpha(Image.fromarray((np.asarray(shd).astype(np.float32) * sa / 255).astype(np.uint8)))
            im.alpha_composite(layer, (int(x - shd.width / 2), int(CARD_CY - shd.height / 2)))
        px, py = int(x - cw / 2), int(CARD_CY - ch / 2)
        if px + cw > 0 and px < W:
            sx0 = max(0, -px)
            sx1 = min(cw, W - px)
            im.alpha_composite(c.crop((sx0, 0, sx1, ch)), (px + sx0, py))

    # caption: types in after a glide, fades out as the next glide starts
    cur = min(int(math.floor(k + 0.5)), len(CARDS) - 1)
    t_in = 4 if cur == 0 else FIRST_MOVE + (cur - 1) * STEP + MOVE + 2
    t_out = FIRST_MOVE + cur * STEP if cur < len(CARDS) - 1 else N + 10
    text = CARDS[cur][4]
    d = ImageDraw.Draw(im)
    if text is not None:
        nch = int((n - t_in) * TYPE_RATE)
        a = 1 - ease((n - t_out + 2) / 6)
        if nch > 0 and a > 0:
            col = tuple(int(BG[j] + (INK[j] - BG[j]) * a) for j in range(3))
            draw_text(d, text[:nch], A["cap"], 1672, col)
    else:
        lines = (("SHOP YOUR FAVOURITES", A["shop"], 1650, 0),
                 ("kalakaricreations.com", A["url"], 1708, 16),
                 ("NEW HERE?  FLAT 10% OFF  ·  CODE WELCOME10", A["offer"], 1764, 34))
        for (text, f, y, delay), rate in zip(lines, (2.0, 2.0, 3.0)):
            nch = int((n - t_in - (delay * 8 // 16 if delay < 30 else 18)) * rate)
            if nch > 0:
                draw_text(d, text[:nch], f, y, INK if f is not A["offer"] else (128, 28, 42))
    return im.convert("RGB")


def main():
    global FONTS
    ref, FONTS, out = sys.argv[1:4]
    build()
    if len(sys.argv) > 5 and sys.argv[4] == "--preview":
        d = sys.argv[5]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in sys.argv[6].split(",")]:
            frame(n).save(os.path.join(d, "cc_%03d.png" % n))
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
