#!/usr/bin/env python3
"""12.5 s 9:16 "studio photoshoot" reel for the Baby Pink Floral Print Anarkali 3-Piece Suit, built on the reference
reel. The reference audio and timing are kept.

The reference:
1. Frames 1-147: a photographer's contact sheet. A 3 x 3 grid of shots fills in tile by tile on black, on the
   beat (frames 3, 12, 23, 31, 41, 50, 59, 65, 69), then holds.
2. Frames 148-374: 18 full-screen stills cut on the beat; mostly black-and-white first, colour later.

Ours: the same grid and cuts with framings from the suit's four photos (full length, seated, yoke close-up, back
view), each as a colour or black-and-white still, graded to one soft studio look. The welcome offer and website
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
# the grid tiles in reading order with the frame each appears on; "~" = black-and-white
GRID = [("A~", 3), ("C~", 12), ("E~", 23), ("A", 31), ("H~", 41), ("G~", 50), ("B", 59), ("D~", 65), ("I", 69)]
# the full-screen cuts
CUTS = [(148, "B~"), (162, "F~"), (170, "C~"), (180, "H~"), (189, "A~"), (199, "D~"), (208, "G~"), (212, "E~"),
        (223, "I"), (235, "B~"), (244, "A"), (254, "D~"), (272, "C"), (290, "F"), (309, "G"), (327, "H"),
        (348, "E"), (364, "A")]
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


def grade(a, bw):
    """One soft studio look for every shot: lifted blacks and a gentle matte; black-and-white with a little punch."""
    a = a.astype(np.float32)
    if bw:
        g = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
        g = np.clip((g - 128) * 1.12 + 128, 0, 255)
        a = np.repeat(g[..., None], 3, 2)
    else:
        hsv = cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[..., 1] *= 0.88
        a = cv2.cvtColor(hsv.clip(0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    a = 14 + a * (236 / 255)
    return a.clip(0, 255).astype(np.uint8)


def framing(photos, key, w, h):
    bw = key.endswith("~")
    name, cx, cy, hf = FRAMES[key.rstrip("~")]
    a = photos[name]
    ph, pw = a.shape[:2]
    ch = min(ph, int(ph * hf))
    cw = int(ch * 9 / 16)
    if cw > pw:
        cw, ch = pw, int(pw * 16 / 9)
    x = int(np.clip(pw * cx - cw / 2, 0, pw - cw))
    y = int(np.clip(ph * cy - ch / 2, 0, ph - ch))
    crop = cv2.resize(a[y:y + ch, x:x + cw], (w, h), interpolation=cv2.INTER_AREA)
    return grade(crop, bw)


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
    tiles = [framing(photos, key, TW - 4, TH - 4) for key, _ in GRID]
    full = {key: framing(photos, key, W, H) for _, key in CUTS}
    offer = offer_layer()
    cache = {}

    def frame(n):
        if n < CUTS[0][0]:
            on = sum(1 for _, at in GRID if n >= at)
            key = ("grid", on)
            if key not in cache:
                a = np.zeros((H, W, 3), np.uint8)
                for i in range(on):
                    r, c = divmod(i, 3)
                    a[r * TH + 2:r * TH + TH - 2, c * TW + 2:c * TW + TW - 2] = tiles[i]
                cache[key] = a
            return cache[key]
        key = [k for at, k in CUTS if n >= at][-1]
        a = full[key]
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
