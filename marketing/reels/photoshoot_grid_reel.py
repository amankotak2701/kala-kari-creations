#!/usr/bin/env python3
"""12.5 s 9:16 "studio photoshoot" reel for the Baby Pink Floral Print Anarkali 3-Piece Suit, built on the reference
reel. The reference audio and timing are kept.

The reference:
1. Frames 1-147: a photographer's contact sheet. A 3 x 3 grid of shots fills in tile by tile on black, on the
   beat (frames 3, 12, 23, 31, 41, 50, 59, 65, 69), then holds.
2. Frames 148-374: 18 full-screen stills cut on the beat; mostly black-and-white first, colour later.

Its effects, copied exactly: grid tiles pop in black-and-white; during the hold they turn to colour one at a time
(a 3-frame seep, then a snap; one tile stays black-and-white); full-screen shots are hard cuts with a still camera,
mostly black-and-white first, then shots that bloom into colour or snap from colour to black-and-white mid-shot.

Ours: the same grid, cuts and colour changes with framings from the suit's four photos (full length, seated, yoke
close-up, back view), graded to one soft studio look. The welcome offer and website
fade in at the bottom over the colour stills at the end, as the reference has no text of its own.

Usage:
    python3 photoshoot_grid_reel.py <photo-dir> <ref.mp4> <out.mp4> [--preview dir f1,f2,...]
"""
import os
import shutil
import subprocess
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
TW, TH = W // 3, H // 3
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/-home-user-kala-kari-creations/"
                       "b594b16c-4df2-59b6-99e4-9ab0ec789fa6/scratchpad/fonts")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# framings: photo, centre x, centre y, height as a fraction of the photo (9:16 crops)
FRAMES = {"A": ("bp1", 0.50, 0.50, 1.00),     # full length
          "B": ("bp1", 0.50, 0.30, 0.55),     # waist up
          "C": ("bp2", 0.50, 0.50, 1.00),     # seated, full
          "D": ("bp2", 0.52, 0.40, 0.62),     # seated, closer
          "E": ("bp3", 0.50, 0.50, 1.00),     # yoke close-up
          "F": ("bp3", 0.50, 0.42, 0.62),     # yoke, tighter
          "G": ("bp4", 0.50, 0.50, 1.00),     # back view
          "H": ("bp4", 0.50, 0.33, 0.60),     # back, closer
          "I": ("bp1", 0.50, 0.70, 0.55)}     # anarkali flare and dupatta
# the grid tiles in reading order with the frame each pops in (always black-and-white) and the frame it turns to
# colour during the hold (None = stays black-and-white), as in the reference
GRID = [("A", 3, 74), ("C", 12, 133), ("E", 23, 96), ("A", 31, 105), ("H", 41, 114), ("G", 50, 143), ("B", 59, 124),
        ("D", 65, None), ("I", 69, 138)]
# the full-screen cuts: (first frame, framing, colour mode)
#   "bw" / "col": the whole shot; ("bw>col", f): black-and-white that blooms into colour at frame f;
#   ("col>bw", f): colour that snaps to black-and-white at frame f
CUTS = [(148, "B", "bw"), (162, "F", "bw"), (170, "C", "bw"), (180, "H", "bw"), (189, "A", "bw"), (199, "D", "bw"),
        (208, "G", "bw"), (212, "E", "bw"), (223, "I", "col"), (235, "B", "bw"), (244, "A", "col"),
        (254, "D", ("bw>col", 263)), (272, "C", ("col>bw", 282)), (290, "F", ("col>bw", 300)),
        (309, "G", ("col>bw", 319)), (327, "H", ("col>bw", 337)), (348, "E", ("col>bw", 355)),
        (364, "A", ("col>bw", 370))]
OFFER_FROM = 272


def font(fam, w, size):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-normal.woff2"), size)


def unmark(a):
    """Inpaint the generator's sparkle mark in the bottom-right corner."""
    h, w = a.shape[:2]
    m = np.zeros((h, w), np.uint8)
    r = int(w * 0.05)
    cx, cy = int(w * 0.935), int(h * 0.945)
    m[cy - r:cy + r, cx - r:cx + r] = 255
    return cv2.inpaint(a, m, 21, cv2.INPAINT_TELEA)


def grade(a, sat):
    """One soft studio look: lifted blacks and a gentle matte. sat = 0 is black-and-white (with a little punch),
    1 is full colour; in between, colour seeps in, slightly cool, as in the reference's turn-on."""
    a = a.astype(np.float32)
    g = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = np.clip((g - 128) * 1.12 + 128, 0, 255)
    bw = np.repeat(g[..., None], 3, 2)
    hsv = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] *= 0.88
    col = cv2.cvtColor(hsv.clip(0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    a = bw * (1 - sat) + col * sat
    if 0 < sat < 1:                                        # the faint greenish-cool cast mid-change
        a = a + np.array([4, 6, -4], np.float32) * (1 - abs(2 * sat - 1))
    a = 14 + a * (236 / 255)
    return a.clip(0, 255).astype(np.uint8)


def turn_on(n, f):
    """Saturation for a black-and-white image turning colour at frame f: a 3-frame seep, then a snap."""
    if f is None or n < f - 3:
        return 0.0
    return {f - 3: 0.08, f - 2: 0.18, f - 1: 0.32}.get(n, 1.0)


def shot_sat(mode, n):
    if mode == "bw":
        return 0.0
    if mode == "col":
        return 1.0
    kind, f = mode
    if kind == "bw>col":
        return turn_on(n, f)
    return 1.0 if n < f - 1 else (0.92 if n == f - 1 else 0.0)        # colour snaps off


def framing(photos, key, w, h):
    name, cx, cy, hf = FRAMES[key]
    a = photos[name]
    ph, pw = a.shape[:2]
    ch = min(ph, int(ph * hf))
    cw = int(ch * 9 / 16)
    if cw > pw:
        cw, ch = pw, int(pw * 16 / 9)
    x = int(np.clip(pw * cx - cw / 2, 0, pw - cw))
    y = int(np.clip(ph * cy - ch / 2, 0, ph - ch))
    return cv2.resize(a[y:y + ch, x:x + cw], (w, h), interpolation=cv2.INTER_AREA)


def offer_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = np.zeros((H, W), np.float32)
    g[:] = np.clip((np.arange(H)[:, None] - 1450) / 420, 0, 1) * 0.62
    shade = Image.new("RGBA", (W, H), (20, 12, 12, 0))
    shade.putalpha(Image.fromarray((g * 255).astype(np.uint8)))
    lay.alpha_composite(shade)
    d = ImageDraw.Draw(lay)
    f1, f2, f3 = font("cinzel", 600, 46), font("jost", 500, 40), font("jost", 400, 36)
    d.text((W / 2, 1662), "NEW HERE?  FLAT 10% OFF", font=f1, fill=(255, 248, 240, 255), anchor="mm")
    fr = ImageFont.truetype(RUPEE, 32)
    parts = [("Code WELCOME10  ·  first order above ", f2), ("₹", fr), ("999", f2)]
    tw = sum(d.textlength(t, font=f) for t, f in parts)
    x = W / 2 - tw / 2
    for t, f in parts:
        d.text((x, 1734), t, font=f, fill=(244, 230, 222, 255), anchor="lm")
        x += d.textlength(t, font=f)
    d.text((W / 2, 1800), "www.kalakaricreations.com", font=f3, fill=(236, 214, 200, 255), anchor="mm")
    return lay


def main():
    args = sys.argv[1:]
    preview = None
    if "--preview" in args:
        k = args.index("--preview")
        preview, args = args[k + 1:k + 3], args[:k]
    src, ref, out = args
    nframes = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                                  "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", ref],
                                 capture_output=True, text=True).stdout.strip())
    photos = {n: unmark(cv2.imread(os.path.join(src, n + ".jpg"))) for n in ("bp1", "bp2", "bp3", "bp4")}
    tiles = [framing(photos, key, TW - 4, TH - 4) for key, _, _ in GRID]
    full = {key: framing(photos, key, W, H) for _, key, _ in CUTS}
    offer = offer_layer()
    cache = {}

    def graded(img, sat, tag):
        k = (tag, round(sat, 3))
        if k not in cache:
            cache[k] = grade(img, sat)
        return cache[k]

    def frame(n):
        if n < CUTS[0][0]:
            a = np.zeros((H, W, 3), np.uint8)
            for i, (key, at, col_at) in enumerate(GRID):
                if n >= at:                                     # pops in black-and-white, turns colour later
                    r, c = divmod(i, 3)
                    a[r * TH + 2:r * TH + TH - 2, c * TW + 2:c * TW + TW - 2] = graded(tiles[i], turn_on(n, col_at),
                                                                                    ("t", i))
            return a
        at, key, mode = [c for c in CUTS if n >= c[0]][-1]
        a = graded(full[key], shot_sat(mode, n), ("f", key))
        if n >= OFFER_FROM:
            t = min(1.0, (n - OFFER_FROM) / 9)
            img = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)).convert("RGBA")
            lay = offer if t >= 1 else Image.fromarray((np.asarray(offer, np.float32) * [1, 1, 1, t]).astype(np.uint8))
            img.alpha_composite(lay)
            return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)
        return a

    if preview:
        d, fs = preview
        for n in map(int, fs.split(",")):
            cv2.imwrite(os.path.join(d, f"pg_{n:03d}.png"), cv2.resize(frame(n), (360, 640)))
        return
    tmp = tempfile.mkdtemp()
    try:
        for n in range(1, nframes + 1):
            cv2.imwrite(os.path.join(tmp, f"{n:04d}.png"), frame(n))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", "30", "-i", os.path.join(tmp, "%04d.png"),
                        "-i", ref, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "19",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                        out], check=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(out)


if __name__ == "__main__":
    main()
