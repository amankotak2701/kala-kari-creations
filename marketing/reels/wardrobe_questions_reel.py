"""'Your kurta needs a better half' reel: pants, shrug and tunics.

A cream striped page with a maroon header; product photos drop onto a stack
one by one on the beat (each card slightly tilted, the earlier cards peeking
out behind), then the stack slides away to an end card with the welcome offer.

Usage:
    python3 wardrobe_questions_reel.py PHOTOS_DIR FONTS_DIR MUSIC OUT.mp4
    python3 wardrobe_questions_reel.py PHOTOS_DIR FONTS_DIR MUSIC x --preview DIR 10,60
"""
import math
import os
import subprocess
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gifts_for_her_reel import clamp, comp, ease, ease_out, fade, unmark  # noqa: E402

W, H, FPS = 1080, 1920, 30
N = 345
MAROON = (128, 22, 34)
CREAM = (237, 233, 223)
INK = (96, 26, 30)

# photo, crop centre (fx, fy) as fraction, zoom (1 = widest 2:3 window), label, tilt
CARDS = [
    ("1-white-pants.jpg", (0.5, 0.64), 1.0, "White Mul Cotton Relaxed Pants", -4.0),
    ("4-maroon-pants-walk.jpg", (0.5, 0.55), 1.0, "Maroon Mul Cotton Relaxed Pants", 3.5),
    ("5-black-pants.jpg", (0.5, 0.62), 1.0, "Black Mul Cotton Relaxed Pants", -2.5),
    ("6-black-pants-walk.jpg", (0.5, 0.62), 1.0, "Black Mul Cotton Relaxed Pants", 4.0),
    ("7-shrug.png", (0.5, 0.5), 1.0, "Kutchi Patchwork Long Shrug", -3.5),
    ("8-shrug-2.png", (0.52, 0.5), 1.0, "Kutchi Patchwork Long Shrug", 2.5),
    ("9-offwhite-brown-tunic.png", (0.5, 0.5), 1.0, "Off-White & Brown Cotton Tunic", -3.0),
    ("10-olive-tunic.png", (0.5, 0.5), 1.0, "Olive Green Cotton Tunic", 3.0),
]
LAND = [0, 59, 78, 107, 136, 156, 185, 204]    # on the track's hits
TO_END = (233, 250)
CARD_W, CARD_H = 640, 960
CY = 1010

PHOTOS = FONTS = None
A = {}


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def page():
    a = np.empty((H, W, 3), np.float32)
    a[:] = CREAM
    x = np.arange(W)
    stripe = ((x % 24) < 2).astype(np.float32) * -9
    a += stripe[None, :, None]
    rng = np.random.default_rng(3)
    a += cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2)[..., None] * 2.2
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def spaced(d, cx, y, words, f, fill, gap):
    ws = [d.textlength(w, font=f) for w in words]
    total = sum(ws) + gap * (len(words) - 1)
    x = cx - total / 2
    for w, tw in zip(words, ws):
        d.text((x, y), w, font=f, fill=fill)
        x += tw + gap


def header():
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font("mo700.ttf", 66)
    for i, line in enumerate(["WHEN YOUR KURTA ASKS", "“WHAT DO I WEAR WITH THIS?”"]):
        size = 66 if i == 0 else 54
        ff = font("mo700.ttf", size)
        d.text((W / 2, 150 + i * 82), line, font=ff, fill=MAROON, anchor="mm")
    spaced(d, W / 2, 300, ["WE", "HAVE", "THE", "ANSWERS!"], font("in300.ttf", 30), MAROON, 42)
    return im


def footer():
    im = Image.new("RGBA", (W, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((W / 2, 60), "(pants, shrugs & a few tunics, at your service)",
           font=font("nr400i.ttf", 44), fill=INK, anchor="mm")
    return im


def label(text):
    im = Image.new("RGBA", (W, 80), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    spaced(d, W / 2, 20, text.upper().split(), font("in500.ttf", 28), MAROON, 18)
    return im


# Gemini's sparkle sits higher on some of these photos than unmark() expects
MARKS = {"7-shrug.png": (0.846, 0.882), "9-offwhite-brown-tunic.png": (0.872, 0.896),
         "10-olive-tunic.png": (0.872, 0.896)}


def card(path, c, zoom):
    im = unmark(Image.open(os.path.join(PHOTOS, path)))
    if path in MARKS:                                # clone texture from just left of the mark
        a = np.asarray(im.convert("RGB")).astype(np.float32)
        h, w = a.shape[:2]
        r = int(w * (0.04 if path.startswith("7-") else 0.03))
        cx, cy = int(w * MARKS[path][0]), int(h * MARKS[path][1])
        y0, y1, x0, x1 = cy - 2 * r, cy + 2 * r, cx - 2 * r, cx + 2 * r
        src = a[y0:y1, x0 - 3 * r:x1 - 3 * r]
        m = np.zeros((4 * r, 4 * r), np.float32)
        cv2.circle(m, (2 * r, 2 * r), int(r * 1.25), 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), r * 0.35)[..., None]
        a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - m) + src * m
        if not path.startswith("7-"):                # smooth backgrounds: plain inpaint is cleaner
            a = np.asarray(im.convert("RGB")).copy()
            mm = np.zeros((h, w), np.uint8)
            cv2.circle(mm, (cx, cy), r, 255, -1)
            a = cv2.cvtColor(cv2.inpaint(cv2.cvtColor(a, cv2.COLOR_RGB2BGR), mm, 15, cv2.INPAINT_TELEA),
                             cv2.COLOR_BGR2RGB).astype(np.float32)
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    w, h = im.size
    r = CARD_W / CARD_H
    if w / h > r:
        ch = h / zoom
        cw = ch * r
    else:
        cw = w / zoom
        ch = cw / r
    x0 = min(max(c[0] * w - cw / 2, 0), w - cw)
    y0 = min(max(c[1] * h - ch / 2, 0), h - ch)
    ph = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((CARD_W, CARD_H), Image.LANCZOS)
    b = 16                                           # white photo border
    out = Image.new("RGBA", (CARD_W + 2 * b, CARD_H + 2 * b), (250, 248, 243, 255))
    out.paste(ph, (b, b))
    return out


def shadow(c):
    pad = 60
    s = Image.new("RGBA", (c.width + 2 * pad, c.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(s).rectangle((pad, pad + 14, pad + c.width, pad + c.height + 14), fill=(60, 40, 30, 120))
    return s.filter(ImageFilter.GaussianBlur(20)), pad


def build():
    A["page"] = page()
    A["header"] = header()
    A["footer"] = footer()
    A["cards"] = []
    for path, c, z, lab, tilt in CARDS:
        cd = card(path, c, z)
        sh, pad = shadow(cd)
        A["cards"].append((cd, sh, pad, label(lab), tilt))
    A["logo"] = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                        "../../brand/logo/kalakari-logo-horizontal-maroon-flat.png")).convert("RGBA")


def place(im, cd, sh, pad, tilt, scale, dy, alpha=1.0):
    c = cd if scale == 1 else cd.resize((int(cd.width * scale), int(cd.height * scale)), Image.LANCZOS)
    s = sh if scale == 1 else sh.resize((int(sh.width * scale), int(sh.height * scale)), Image.LANCZOS)
    c = c.rotate(tilt, resample=Image.BICUBIC, expand=True)
    s = s.rotate(tilt, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        c, s = fade(c, alpha), fade(s, alpha)
    comp(im, s, (W / 2 - s.width / 2, CY + dy - s.height / 2))
    comp(im, c, (W / 2 - c.width / 2, CY + dy - c.height / 2))


def stack_frame(n, slide=0.0):
    im = A["page"].copy()
    comp(im, A["header"], (0, 40))
    shown = [i for i, t in enumerate(LAND) if n >= t]
    # keep the three most recent cards: two peek out behind the top one
    for i in shown[-3:]:
        cd, sh, pad, lab, tilt = A["cards"][i]
        k = (n - LAND[i])
        pop = ease_out(k / 6)
        scale = 1.06 - 0.06 * pop
        dy = -40 * (1 - pop) + slide * 160
        place(im, cd, sh, pad, tilt, scale, dy, alpha=clamp(k / 2 + 0.3) * (1 - slide))
    if shown:
        i = shown[-1]
        a = clamp((n - LAND[i]) / 4) * (1 - slide)
        comp(im, fade(A["cards"][i][3], a), (0, 1588))
    comp(im, fade(A["footer"], 1 - slide), (0, 1660))
    return im


def end_frame(n):
    im = A["page"].copy()
    d = ImageDraw.Draw(im)
    t = n - TO_END[1]
    a = ease(t / 10)
    lg = A["logo"]
    lw = 700
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    comp(im, fade(lg, a), (W / 2 - lw / 2, 470 - 20 * (1 - a)))
    lines = [
        (12, "Every kurta deserves", "nr400i.ttf", 64, INK, 760),
        (16, "its better half.", "nr400i.ttf", 64, INK, 845),
        (28, "NEW HERE?  FLAT 10% OFF", "mo700.ttf", 58, MAROON, 1030),
        (34, "on your first order · code WELCOME10", "in500.ttf", 38, INK, 1110),
        (38, "(on orders above ₹999)", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30, INK, 1165),
    ]
    for t0, s, f, size, col, y in lines:
        k = ease((t - t0) / 8)
        if k > 0:
            lay = Image.new("RGBA", (W, 120), (0, 0, 0, 0))
            ImageDraw.Draw(lay).text((W / 2, 60), s, font=font(f, size), fill=col, anchor="mm")
            comp(im, fade(lay, k), (0, y - 60 + 12 * (1 - k)))
    k = ease((t - 46) / 8)
    if k > 0:
        lay = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((170, 40, 910, 150), radius=55, fill=MAROON)
        dl.text((W / 2, 95), "SHOP AT KALAKARICREATIONS.COM", font=font("mo700.ttf", 36),
                fill=(250, 240, 225), anchor="mm")
        comp(im, fade(lay, k), (0, 1230 + 16 * (1 - k)))
    return im


def frame(n):
    if n < TO_END[0]:
        return stack_frame(n).convert("RGB")
    if n < TO_END[1]:
        k = ease((n - TO_END[0]) / (TO_END[1] - TO_END[0]))
        a = np.asarray(stack_frame(n, slide=k).convert("RGB")).astype(np.float32)
        return Image.fromarray(a.astype(np.uint8))
    return end_frame(n).convert("RGB")


def main():
    global PHOTOS, FONTS
    PHOTOS, FONTS, music, out = sys.argv[1:5]
    build()
    if len(sys.argv) > 6 and sys.argv[5] == "--preview":
        d = sys.argv[6]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in sys.argv[7].split(",")]:
            frame(n).save(os.path.join(d, "wq_%03d.png" % n))
        return
    with tempfile.TemporaryDirectory() as tmp:
        for n in range(N):
            frame(n).save(os.path.join(tmp, "%04d.png" % n))
        dur = N / FPS
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS),
            "-i", os.path.join(tmp, "%04d.png"), "-i", music,
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
            "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p",
            "-af", "volume=0.8,afade=t=out:st=%.2f:d=1.5" % (dur - 1.5),
            "-c:a", "aac", "-b:a", "192k", "-t", "%.3f" % dur, "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    main()
