"""Launching-soon teaser reel (handmade jewellery & phone lanyards).

Typography-only teaser: "SOMETHING ___ IS COMING!" with the middle word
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
        draw_line(im, "LAUNCHING", "pf600", sz, 642.5 * S,
                  [alpha] * 9, tracking=track, scale=scale)
        draw_line(im, "SOON!", "pf600", sz, 715.5 * S,
                  [alpha] * 5, tracking=track, scale=scale)
        small = int(17 * S / 0.70)
        draw_line(im, "WE ARE", "mo700", small, 417.5 * S, [alpha] * 6,
                  tracking=0.02 + 0.5 * (1 - e), condense=1, scale=scale)
        draw_line(im, "STAY TUNED", "mo700", small, 996 * S, [alpha] * 10,
                  tracking=0.02 + 0.5 * (1 - e), condense=1, scale=scale)
        # the teaser line and website, a beat later
        a2 = min(max((n - FINAL_SETTLE + 2) / 8.0, 0), 1)
        if a2 > 0:
            tiny = int(12 * S / 0.70)
            line = "HANDMADE JEWELLERY  ·  PHONE LANYARDS  ·  & MORE"
            draw_line(im, line, "mo700", tiny, 852 * S, [a2] * len(line),
                      tracking=0.12, condense=1)
            web = "KALAKARICREATIONS.COM"
            draw_line(im, web, "mo700", tiny, 1036 * S, [a2] * len(web),
                      tracking=0.18, condense=1)
    return im


def main():
    global FONT_DIR
    ref, FONT_DIR, out = sys.argv[1:4]
    preview = sys.argv[4] if len(sys.argv) > 4 else None
    if preview:
        os.makedirs(preview, exist_ok=True)
        for n in [3, 30, 90, 97, 101, 108, 111, 122, 130, 160]:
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
