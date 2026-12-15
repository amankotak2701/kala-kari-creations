"""Kala Kari "New Arrivals" reel.

Built on the "Gifts for Her" reel layout (30 fps, 10 s): a burgundy table, an open kraft
parcel box seen from above, a gold "New Arrivals" title inside, then photo cards of every piece
added to the website in the last two days dropping into the box on the half-beat, each with a
small label, and a dark end card with the welcome offer and the website.

Usage (from marketing/):
    python3 reels/new_arrivals_box_reel.py <ref.mp4> <fonts_dir> <out.mp4> [--preview dir frames_csv]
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
N = 301
HERE = os.path.dirname(os.path.abspath(__file__))
PP = os.path.join(HERE, "..", "product-photos")
LOGO = os.path.join(HERE, "..", "..", "brand", "logo", "kalakari-logo-stacked-gold-flat.png")

# photo, crop centre x, crop centre y, zoom, tilt (deg), label
CARDS = [
    ("new-arrivals-dec/01-white-pink-chikankari-long-kurti.jpg", 0.5, 0.45, 1.0, -3.0, "CHIKANKARI LONG KURTI"),
    ("new-arrivals-dec/02-maroon-patchwork-yoke-suit.jpg", 0.5, 0.45, 1.0, 2.5, "PATCHWORK YOKE SUIT SET"),
    ("new-arrivals-dec/03-coffee-brown-jaipuri-suit.jpg", 0.5, 0.45, 1.0, -1.5, "JAIPURI SUIT SET"),
    ("new-arrivals-dec/04-coral-pink-chikankari-short-kurti.jpg", 0.5, 0.45, 1.0, 3.0, "CHIKANKARI SHORT KURTI"),
    ("new-arrivals-dec/05-black-lace-trim-coord.jpg", 0.5, 0.45, 1.0, -2.5, "LACE TRIM CO-ORD SET"),
    ("new-arrivals-dec/15-mustard-embroidered-yoke-suit.jpg", 0.5, 0.45, 1.0, 2.0, "EMBROIDERED SUIT SET"),
    ("new-arrivals-dec/06-green-leheriya-chanderi-shirt.jpg", 0.5, 0.45, 1.0, 1.5, "LEHERIYA CHANDERI SHIRT"),
    ("new-arrivals-dec/07-red-ajrakh-long-kurti.jpg", 0.5, 0.45, 1.0, -3.0, "AJRAKH LONG KURTI"),
    ("new-arrivals-dec/08-brown-chanderi-coin-shirt.jpg", 0.5, 0.45, 1.0, 2.0, "HAND-PRINTED CHANDERI SHIRT"),
    ("new-arrivals-dec/09-green-indigo-ajrakh-long-kurti.jpg", 0.5, 0.45, 1.0, -2.0, "AJRAKH LONG KURTI"),
    ("new-arrivals-dec/14-pink-embroidered-pintuck-suit.jpg", 0.5, 0.45, 1.0, -2.5, "PINTUCK EMBROIDERED SUIT"),
    ("new-arrivals-dec/10-wine-zigzag-strappy-top.jpg", 0.5, 0.45, 1.0, 2.5, "BLOCK PRINT STRAPPY TOP"),
    ("new-arrivals-dec/11-black-tassel-short-top.jpg", 0.5, 0.45, 1.0, -1.5, "TASSEL TIE SHORT TOP"),
    ("new-arrivals-dec/12-maroon-sleeveless-long-kurti.jpg", 0.5, 0.45, 1.0, 3.0, "BLOCK PRINT LONG KURTI"),
    ("new-arrivals-dec/13-teal-angrakha-suit.jpg", 0.5, 0.45, 1.0, -2.0, "ANGRAKHA SUIT SET"),
]
LAND = [int(round(21 + 11.35 * i)) for i in range(len(CARDS))]   # one card on every half-beat (15 cards end at frame 180)
DROP = 5
TO_END = (198, 211)

CARD_W, CARD_H = 735, 920
BOX = (50, 266, 1030, 1570)                    # outer rim
FLOOR = (135, 368, 945, 1485)                  # inner floor
BURGUNDY = (122, 30, 44)
GOLD = (236, 196, 92)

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


def comp(dst, src, pos):
    x, y = int(round(pos[0])), int(round(pos[1]))
    sx0, sy0 = max(0, -x), max(0, -y)
    sx1, sy1 = min(src.width, dst.width - x), min(src.height, dst.height - y)
    if sx1 > sx0 and sy1 > sy0:
        dst.alpha_composite(src.crop((sx0, sy0, sx1, sy1)), (x + sx0, y + sy0))


def fade(im, a):
    im = im.copy()
    im.putalpha(Image.fromarray((np.asarray(im)[..., 3] * clamp(a)).astype(np.uint8)))
    return im


def noise(shape, sigma, seed):
    rng = np.random.default_rng(seed)
    return cv2.GaussianBlur(rng.normal(0, 1, shape).astype(np.float32), (0, 0), sigma)


def unmark(im):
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
        if 15 < ww < w * 0.08 and 15 < hh < h * 0.08 and x > roi.shape[1] * 0.15 and y > roi.shape[0] * 0.15:
            keep[lab == i] = 255
    if keep.any():
        fixed = cv2.inpaint(cv2.cvtColor(roi, cv2.COLOR_RGB2BGR), keep, 9, cv2.INPAINT_TELEA)
        a[y0:, x0:] = cv2.cvtColor(fixed, cv2.COLOR_BGR2RGB)
    # also clear the fixed spot where Gemini places its mark, in case it was too faint to detect
    m2 = np.zeros((h, w), np.uint8)
    cv2.circle(m2, (int(w * 0.934), int(h * 0.947)), int(w * 0.02), 255, -1)
    a = cv2.cvtColor(cv2.inpaint(cv2.cvtColor(a, cv2.COLOR_RGB2BGR), m2, 11, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB)
    return Image.fromarray(a)


# ---------------------------------------------------------------- set
def kraft(w, h, seed=0):
    """Brown kraft cardboard with paper fibres and faint corrugation lines."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    img = np.zeros((h, w, 3), np.float32) + np.array([196, 156, 112], np.float32)
    img += (noise((h, w), 0.7, seed) * 5 + noise((h, w), 18, seed + 1) * 9)[..., None]
    fib = noise((h, w), 1.2, seed + 2)
    fib = cv2.GaussianBlur(fib, (0, 0), sigmaX=0.6, sigmaY=6)
    img += fib[..., None] * np.array([10, 8, 6]) * 3
    img += (np.sin(yy / 7.0) * 1.6)[..., None]
    return img


def warp(tex, quad, size):
    h, w = tex.shape[:2]
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    M = cv2.getPerspectiveTransform(src, np.float32(quad))
    out = cv2.warpPerspective(tex, M, size, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    m = cv2.warpPerspective(np.ones((h, w), np.float32), M, size, flags=cv2.INTER_LINEAR)
    return out, m


def ribbon(points, width, seed):
    """A curled satin ribbon: a band that twists along a path (dark green with sheen)."""
    lay = np.zeros((H, W, 3), np.float32)
    al = np.zeros((H, W), np.float32)
    pts = np.array(points, np.float32)
    for i in range(len(pts) - 1):
        p, q = pts[i], pts[i + 1]
        d = q - p
        nrm = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        tw = math.cos(i * 0.22 + seed)
        hw = width * (0.25 + 0.75 * abs(tw)) / 2
        poly = np.array([p + nrm * hw, q + nrm * hw, q - nrm * hw, p - nrm * hw], np.int32)
        shade = 0.55 + 0.45 * abs(tw)
        col = np.array([214, 186, 140]) * shade + np.array([250, 236, 210]) * max(0, tw) ** 6 * 0.4
        cv2.fillConvexPoly(lay, poly, col.tolist(), cv2.LINE_AA)
        cv2.fillConvexPoly(al, poly, 1.0, cv2.LINE_AA)
    return lay, al


def table():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32) + np.array(BURGUNDY, np.float32)
    light = np.exp(-(((xx - W * 0.25) / (W * 0.9)) ** 2 + ((yy - H * 0.2) / (H * 0.7)) ** 2))
    img += light[..., None] * np.array([28, 10, 10])
    img += (noise((H, W), 1.0, 1) * 3 + noise((H, W), 50, 2) * 5)[..., None]
    img *= (1 - 0.25 * np.clip(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2, 0, 1) * 2)[..., None]
    # box shadow on the table
    sh = np.zeros((H, W), np.float32)
    cv2.rectangle(sh, (BOX[0] + 10, BOX[1] + 26), (BOX[2] + 18, BOX[3] + 30), 1.0, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), 22)
    img *= (1 - 0.45 * sh)[..., None]
    # the box: four gingham walls in perspective around a gingham floor
    tex = kraft(900, 900)
    ox0, oy0, ox1, oy1 = BOX
    fx0, fy0, fx1, fy1 = FLOOR
    walls = [([[ox0, oy0], [ox1, oy0], [fx1, fy0], [fx0, fy0]], 1.04),     # far wall (lit)
             ([[ox0, oy0], [fx0, fy0], [fx0, fy1], [ox0, oy1]], 0.93),     # left wall
             ([[fx1, fy0], [ox1, oy0], [ox1, oy1], [fx1, fy1]], 0.84),     # right wall
             ([[fx0, fy1], [fx1, fy1], [ox1, oy1], [ox0, oy1]], 0.97)]     # near wall
    floor, fm = warp(tex, [[fx0, fy0], [fx1, fy0], [fx1, fy1], [fx0, fy1]], (W, H))
    img = img * (1 - fm[..., None]) + floor * fm[..., None]
    for quad, sh_ in walls:
        t, m = warp(tex, quad, (W, H))
        img = img * (1 - m[..., None]) + t * sh_ * m[..., None]
    # soft shading where the walls meet the floor
    inner = np.zeros((H, W), np.float32)
    cv2.rectangle(inner, (fx0, fy0), (fx1, fy1), 1.0, -1)
    edge = cv2.GaussianBlur(inner, (0, 0), 18)
    img *= (1 - 0.18 * (inner - edge).clip(0, 1) * 4)[..., None]
    # rim highlight
    rim = np.zeros((H, W), np.float32)
    cv2.rectangle(rim, (ox0, oy0), (ox1, oy1), 1.0, 5, cv2.LINE_AA)
    img = img * (1 - rim[..., None] * 0.6) + np.array([252, 246, 236]) * rim[..., None] * 0.6
    for pts, wd, sd in ((ribbon_path(640, 60, 1), 22, 0.4), (ribbon_path(-80, 1700, 1), 20, 1.7)):
        lay, al = ribbon(pts, wd, sd)
        shadow = cv2.GaussianBlur(al, (0, 0), 6)
        img *= (1 - 0.35 * np.roll(np.roll(shadow, 10, 0), 6, 1))[..., None]
        img = img * (1 - al[..., None]) + lay * al[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def ribbon_path(x0, y0, sgn):
    pts = []
    for i in range(70):
        t = i / 69
        x = x0 + sgn * t * 380
        y = y0 + math.sin(t * 9) * 26 + t * (90 if sgn > 0 else 40) * sgn
        pts.append((x, y))
    return pts


def card(path, cx, cy, zoom, tilt=0, label=""):
    im = unmark(Image.open(os.path.join(PP, path)).convert("RGB"))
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
    out = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((CARD_W, CARD_H), Image.LANCZOS).convert("RGBA")
    if label:
        d = ImageDraw.Draw(out)
        f = font("in500.ttf", 26)
        s = "JUST IN  \u00b7  " + label
        tw = d.textlength(s, font=f)
        bx0, by0 = (CARD_W - tw) / 2 - 26, CARD_H - 96
        d.rounded_rectangle((bx0, by0, bx0 + tw + 52, by0 + 54), radius=27, fill=(250, 244, 234))
        d.text((bx0 + 26, by0 + 12), s, font=f, fill=BURGUNDY)
    # a white photo-print border
    fr = Image.new("RGBA", (CARD_W, CARD_H), (252, 250, 245, 255))
    fr.paste(out.resize((CARD_W - 36, CARD_H - 36), Image.LANCZOS), (18, 18))
    return fr


def card_shadow():
    pad = 60
    m = Image.new("L", (CARD_W + 2 * pad, CARD_H + 2 * pad), 0)
    ImageDraw.Draw(m).rectangle((pad, pad + 10, pad + CARD_W, pad + CARD_H + 10), fill=120)
    sh = Image.new("RGBA", m.size, (40, 20, 10, 0))
    sh.putalpha(m.filter(ImageFilter.GaussianBlur(16)))
    return sh


def title_layer():
    im = Image.new("RGBA", (W, 600), (0, 0, 0, 0))
    txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    f = font("pf700i.ttf", 150)
    for s, y in (("New", 190), ("Arrivals", 360)):
        bb = d.textbbox((0, 0), s, font=f)
        d.text(((W - (bb[2] - bb[0])) / 2 - bb[0] + (-120 if s == "New" else 40), y - (bb[1] + bb[3]) / 2), s, font=f,
               fill=(255, 255, 255, 255))
    txt = txt.rotate(8, resample=Image.BICUBIC, center=(W / 2, 300))
    a = np.asarray(txt)[..., 3:4].astype(np.float32)
    gy = np.linspace(0, 1, im.height)[:, None, None]
    col = (np.array([138, 34, 50]) * (1 - gy) + np.array([96, 20, 34]) * gy) * np.ones((1, W, 1))
    sh = Image.new("RGBA", im.size, (250, 226, 170, 0))
    sh.putalpha(Image.fromarray((a[..., 0] * 0.35).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)))
    im.alpha_composite(sh, (4, 6))
    im.alpha_composite(Image.fromarray(np.concatenate([col, a], 2).astype(np.uint8), "RGBA"))
    return im


def text_layer(lines, h):
    im = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y, s, f, fill, sp in lines:
        if sp:
            s = (" " * sp).join(s)
        bb = d.textbbox((0, 0), s, font=f)
        d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y), s, font=f, fill=fill)
    return im


def build():
    global A
    A = {"table": table(), "title": title_layer(), "shadow": card_shadow()}
    A["cards"] = [card(*c) for c in CARDS]
    d = ImageDraw.Draw(A["table"])
    f = font("in500.ttf", 34)
    s = "  ".join("KALA KARI")
    d.text((90, 152), s, font=f, fill=(252, 240, 226))
    cream = (246, 236, 222)
    A["end"] = [
        text_layer([(0, "KALA KARI CREATIONS", font("in500.ttf", 44), cream, 1)], 80),
        text_layer([(0, "NEW ARRIVALS ARE HERE", font("in500.ttf", 22), (200, 190, 176), 1)], 40),
        text_layer([(0, "Handcrafted pieces, just landed", font("nr400.ttf", 56), cream, 0)], 90),
        text_layer([(0, "FLAT 10% OFF", font("pf700.ttf", 110), GOLD, 0)], 150),
        text_layer([(0, "on your first order  ·  code WELCOME10", font("in500.ttf", 30), cream, 0)], 60),
    ]
    btn = Image.new("RGBA", (W, 120), (0, 0, 0, 0))
    bd = ImageDraw.Draw(btn)
    bf = font("in500.ttf", 30)
    lab = "SHOP NOW  ·  KALAKARICREATIONS.COM"
    tw = bd.textlength(lab, font=bf)
    bd.rectangle(((W - tw) / 2 - 34, 20, (W + tw) / 2 + 34, 96), outline=cream, width=3)
    bd.text(((W - tw) / 2, 40), lab, font=bf, fill=cream)
    A["end"].append(btn)


def box_frame(n):
    im = A["table"].copy()
    cx, cy = (FLOOR[0] + FLOOR[2]) / 2, (FLOOR[1] + FLOOR[3]) / 2
    # title, gently scaling in
    ta = ease(n / 8)
    if ta > 0:
        t = A["title"]
        s = 0.9 + 0.1 * ease_out(n / 10)
        t2 = t.resize((int(W * s), int(t.height * s)), Image.LANCZOS)
        comp(im, fade(t2, ta), (cx - t2.width / 2, cy - t2.height / 2 + 20))
    for i, (c, land) in enumerate(zip(A["cards"], LAND)):
        t = (n - (land - DROP)) / DROP
        if t < 0:
            break
        k = ease_out(t)
        tilt = CARDS[i][4] + (1 - k) * 7 * (1 if i % 2 else -1)
        sc = 1.22 - 0.22 * k
        jx = (8 if i % 2 else -10)
        cc = c.resize((int(CARD_W * sc), int(CARD_H * sc)), Image.LANCZOS).rotate(tilt, expand=True, resample=Image.BICUBIC)
        sh = A["shadow"].resize((int(A["shadow"].width * sc), int(A["shadow"].height * sc))).rotate(tilt, expand=True)
        off = 14 + 30 * (1 - k)
        comp(im, fade(sh, k), (cx + jx - sh.width / 2 + off * 0.4, cy - sh.height / 2 + off))
        comp(im, fade(cc, clamp(t * 2.5)), (cx + jx - cc.width / 2, cy - cc.height / 2))
    return im


def end_frame(n):
    im = Image.new("RGBA", (W, H), (10, 8, 8, 255))
    lay = [(A["end"][0], 700, 211), (A["end"][1], 790, 214), (A["end"][2], 870, 222),
           (A["end"][3], 960, 230), (A["end"][4], 1120, 238), (A["end"][5], 1190, 246)]
    for img, y, t0 in lay:
        a = ease((n - t0) / 10)
        if a > 0:
            comp(im, fade(img, a), (0, y + 14 * (1 - a)))
    return im


def frame(n):
    if n < TO_END[0]:
        return box_frame(n).convert("RGB")
    if n < TO_END[1]:
        k = ease((n - TO_END[0]) / (TO_END[1] - TO_END[0]))
        a = np.asarray(box_frame(n).convert("RGB")).astype(np.float32)
        return Image.fromarray((a * (1 - k) + np.array([10, 8, 8]) * k).astype(np.uint8))
    return end_frame(n).convert("RGB")


def main():
    global FONTS
    ref, FONTS, out = sys.argv[1:4]
    build()
    if len(sys.argv) > 5 and sys.argv[4] == "--preview":
        d = sys.argv[5]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in sys.argv[6].split(",")]:
            frame(n).save(os.path.join(d, "gh_%03d.png" % n))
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
