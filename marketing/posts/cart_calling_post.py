#!/usr/bin/env python3
"""4:5 "Cart is calling" post for a Lucknowi chikankari kurti (the Maroon Long Kurti with a diya, or the Wine Short
Kurti with a coffee cup), in the style of the reference ad: a deep
red wall, an ornate carved black mirror frame with the model inside it, her hand (with her coffee cup) breaking out
over the frame's bottom edge, staggered white italic lines on both sides, "CART IS calling" bottom left, and a
two-tone offer badge "WELCOME OFFER | FLAT 10% off / IS LIVE" bottom right.

The frame is drawn as a height map (mouldings, beading, a carved crest and corner scrolls) and lit with surface
normals so it reads as carved wood. Inside the frame is the real product photo, its café background toned to the
reference's warm ochre; her hands and cup (cut out with a BiRefNet mask) lean out in front of the frame.

Usage:
    python3 cart_calling_post.py <photo.jpg> <out.jpg> <birefnet-mask.png> [wine|maroon]
"""
import math
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1350
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "logo",
                    "kalakari-logo-stacked-gold-flat.png")
# the frame's opening on the canvas, and the part of the photo shown in it (photo is 1664 x 2588)
IX0, IY0, IX1, IY1 = 330, 230, 750, 790
# per product: the part of the photo shown in the frame (its bottom edge is the frame's bottom rail), and the
# outline of what breaks out over the rail (polygons and ellipses), with the rule that drops the kurta behind it
PRESETS = {
    "wine": dict(crop=(350, 230, 1310, 1510), keep="light",
                 polys=[[(528, 1492), (600, 1460), (700, 1468), (722, 1520), (724, 1650), (640, 1664), (560, 1646),
                         (526, 1560)],
                        [(660, 1500), (700, 1490), (705, 1600), (662, 1590)]],
                 ellipses=[(696, 1472, 930, 1670)]),
    "maroon": dict(crop=(866, 0, 1395, 705), keep="not_red",
                   polys=[[(990, 672), (1040, 652), (1092, 660), (1132, 670), (1146, 652), (1162, 670), (1226, 652),
                           (1268, 668), (1272, 712), (1242, 744), (1180, 756), (1108, 756), (1056, 746), (1008, 734),
                           (988, 702)]],
                   ellipses=[]),
}
RAIL = 56                               # frame width


def font(fam, w, size, style="normal"):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-{style}.woff2"), size)


def unmark(a):
    h, w = a.shape[:2]
    m = np.zeros((h, w), np.uint8)
    r = int(w * 0.05)
    cx, cy = int(w * 0.935), int(h * 0.962)
    m[cy - r:cy + r, cx - r:cx + r] = 255
    return cv2.inpaint(a, m, 21, cv2.INPAINT_TELEA)


# ---------------- wall ----------------

def wall():
    rng = np.random.default_rng(2)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.array([34, 30, 150], np.float32)                      # BGR deep red
    light = 1.08 - 0.32 * (((x - W * 0.5) / W) ** 2 + ((y - H * 0.38) / H) ** 2) * 2.2
    a = base[None, None] * light[..., None]
    g = cv2.resize(rng.random((H // 6, W // 6)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    a += (g[..., None] - 0.5) * 10
    a += rng.normal(0, 2.0, (H, W, 1))
    return a


# ---------------- frame ----------------

def frame_height():
    """Height map (0..1) of the carved frame at 2x, plus its coverage mask."""
    S = 2
    w, h = W * S, H * S
    hm = np.zeros((h, w), np.float32)
    x0, y0, x1, y1 = (IX0 - RAIL) * S, (IY0 - RAIL) * S, (IX1 + RAIL) * S, (IY1 + RAIL) * S
    # mouldings: a rounded profile across the rail, from the outer edge to the opening
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx = np.minimum(xx - x0, x1 - xx)
    dy = np.minimum(yy - y0, y1 - yy)
    d = np.minimum(dx, dy)                                            # distance in from the outer edge
    inside = (d >= 0) & (d <= RAIL * S)
    t = np.clip(d / (RAIL * S), 0, 1)
    profile = (0.6 * np.clip(np.sin(np.pi * np.clip(t / 0.42, 0, 1)), 0, 1) ** 0.7
               + 0.35 * np.sin(np.pi * np.clip((t - 0.46) / 0.22, 0, 1))
               + 0.25 * np.sin(np.pi * np.clip((t - 0.72) / 0.28, 0, 1)))
    hm = np.where(inside, profile, 0).astype(np.float32)
    # beading along the inner lip
    lay = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(lay)
    for k in range(int(x0 + 46 * S), int(x1 - 46 * S), 13 * S):
        for yb in (y0 + 40 * S, y1 - 40 * S):
            dr.ellipse((k, yb - 4 * S, k + 8 * S, yb + 4 * S), fill=255)
    for k in range(int(y0 + 46 * S), int(y1 - 46 * S), 13 * S):
        for xb in (x0 + 40 * S, x1 - 40 * S):
            dr.ellipse((xb - 4 * S, k, xb + 4 * S, k + 8 * S), fill=255)
    # carved crest on top, and scrolls at the corners and bottom
    cx = (x0 + x1) / 2

    def scroll(px, py, r, flip=1, turns=1.6):
        pts = []
        for j in range(60):
            tt = j / 59
            a = flip * (turns * 2 * math.pi * tt)
            rr = r * (1 - 0.8 * tt)
            pts.append((px + rr * math.cos(a), py + rr * math.sin(a)))
        dr.line(pts, fill=255, width=int(r * 0.32))

    def leaf(px, py, ang, L, wd):
        pts = []
        for j in range(21):
            tt = j / 20
            pts.append((L * tt, wd * math.sin(math.pi * tt) * (1 - 0.3 * tt)))
        c, s_ = math.cos(ang), math.sin(ang)
        poly = [(px + p * c - q * s_, py + p * s_ + q * c) for p, q in pts]
        poly += [(px + p * c + q * s_, py + p * s_ - q * c) for p, q in pts[::-1]]
        dr.polygon(poly, fill=255)

    top = y0
    # crest: a shell fan of leaves rising from the top rail, flanked by scrolls
    for k in range(11):
        a = math.pi + math.pi * (k + 0.5) / 11
        leaf(cx, top + 20 * S, a, 140 * S * (1 - abs(k - 5) / 9), 26 * S)
    dr.ellipse((cx - 34 * S, top - 30 * S, cx + 34 * S, top + 38 * S), fill=255)
    for sgn in (-1, 1):
        scroll(cx + sgn * 120 * S, top - 6 * S, 34 * S, sgn)
        scroll(cx + sgn * 200 * S, top + 6 * S, 22 * S, -sgn)
        for k in range(4):
            leaf(cx + sgn * (60 + 40 * k) * S, top + 8 * S, -math.pi / 2 + sgn * (0.5 + 0.25 * k), 50 * S, 12 * S)
    # corner scrolls and acanthus
    for (px, py, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        scroll(px + sx * 8 * S, py + sy * 8 * S, 38 * S, sx * sy)
        for k in range(5):
            leaf(px + sx * 10 * S, py + sy * 10 * S, math.atan2(sy, sx) + (k - 2) * 0.35, 70 * S, 14 * S)
    # side and bottom cartouches
    for (px, py) in ((x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)):
        dr.ellipse((px - 22 * S, py - 60 * S, px + 22 * S, py + 60 * S), fill=255)
        scroll(px, py - 70 * S, 20 * S, 1)
        scroll(px, py + 70 * S, 20 * S, -1)
    for sgn in (-1, 1):
        scroll(cx + sgn * 70 * S, y1 + 6 * S, 26 * S, sgn)
    # a running scroll-and-leaf carving along the middle of every rail
    mid = 22 * S
    for k in range(int(x0 + 70 * S), int(x1 - 70 * S), 40 * S):
        for yb, sg in ((y0 + mid, 1), (y1 - mid, -1)):
            scroll(k, yb, 9 * S, sg if (k // (40 * S)) % 2 else -sg, 1.2)
            leaf(k + 14 * S, yb, 0, 18 * S, 5 * S)
    for k in range(int(y0 + 70 * S), int(y1 - 70 * S), 40 * S):
        for xb, sg in ((x0 + mid, 1), (x1 - mid, -1)):
            scroll(xb, k, 9 * S, sg if (k // (40 * S)) % 2 else -sg, 1.2)
            leaf(xb, k + 14 * S, math.pi / 2, 18 * S, 5 * S)
    carve = cv2.GaussianBlur(np.asarray(lay, np.float32) / 255, (0, 0), 1.6 * S)
    hm = np.maximum(hm, carve * 0.9)
    mask = np.clip(np.maximum(inside.astype(np.float32), (np.asarray(lay) > 30).astype(np.float32)), 0, 1)
    return hm, mask


def shade_frame(hm, mask):
    """Light the height map from the top left: dark carved wood with warm worn highlights."""
    gx = cv2.Sobel(hm, cv2.CV_32F, 1, 0, ksize=5)
    gy = cv2.Sobel(hm, cv2.CV_32F, 0, 1, ksize=5)
    nz = np.ones_like(hm) * 0.035
    n = np.stack([-gx, -gy, nz], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-6
    L = np.array([-0.55, -0.65, 0.52], np.float32)
    L /= np.linalg.norm(L)
    diff = np.clip((n * L).sum(-1), 0, 1)
    spec = np.clip((n * L).sum(-1), 0, 1) ** 9
    base = np.array([34, 48, 70], np.float32)                       # dark antique wood, BGR
    col = base[None, None] * (0.4 + 1.5 * diff[..., None]) + np.array([60, 130, 190], np.float32) * spec[..., None] * 1.1
    col += np.array([10, 14, 18], np.float32) * hm[..., None]
    rng = np.random.default_rng(5)
    col += rng.normal(0, 3, hm.shape)[..., None]
    col = cv2.resize(col, (W, H), interpolation=cv2.INTER_AREA)
    m = cv2.resize(mask.astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
    # fine wood grain along the rails
    grain = cv2.resize(rng.random((H, W // 40)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    col += (grain[..., None] - 0.5) * 8
    # a thin worn-gold fillet around the opening
    fil = np.zeros((H, W), np.float32)
    cv2.rectangle(fil, (IX0 - 7, IY0 - 7), (IX1 + 7, IY1 + 7), 1.0, 5)
    fil = cv2.GaussianBlur(fil, (0, 0), 0.8)
    gold = np.array([70, 150, 205], np.float32) * (0.85 + 0.3 * (np.mgrid[0:H, 0:W][1] / W))[..., None]
    col = col * (1 - fil[..., None]) + gold * fil[..., None]
    return col, np.clip(m, 0, 1)


# ---------------- side table and shopping bag ----------------

def table_and_bag(canvas):
    """A small dark wood side table under the frame, with a maroon Kala Kari shopping bag on it."""
    img = Image.fromarray(cv2.cvtColor(np.clip(np.nan_to_num(canvas), 0, 255).astype(np.uint8),
                                       cv2.COLOR_BGR2RGB)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    tx0, tx1, ty = 330, 690, 1236
    # shadow on the wall
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((tx0 + 20, ty + 10, tx1 + 26, H), fill=(40, 0, 0, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)))
    # legs and apron
    for lx in (tx0 + 30, tx1 - 58):
        d.rectangle((lx, ty + 40, lx + 28, H), fill=(34, 20, 16, 255))
        d.rectangle((lx + 18, ty + 40, lx + 28, H), fill=(24, 14, 12, 255))
    d.rectangle((tx0 + 18, ty + 26, tx1 - 18, ty + 74), fill=(40, 24, 19, 255))
    d.line([(tx0 + 18, ty + 74), (tx1 - 18, ty + 74)], fill=(22, 12, 10, 255), width=3)
    # top
    d.polygon([(tx0, ty), (tx1, ty), (tx1 + 14, ty + 26), (tx0 - 14, ty + 26)], fill=(62, 38, 30, 255))
    d.rectangle((tx0 - 14, ty + 26, tx1 + 14, ty + 40), fill=(46, 28, 22, 255))
    d.line([(tx0, ty + 1), (tx1, ty + 1)], fill=(110, 72, 52, 255), width=2)
    img.alpha_composite(lay)
    # the bag
    bag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    b = ImageDraw.Draw(bag)
    bx0, bx1, by0, by1 = 420, 580, 1096, 1236
    b.polygon([(bx0, by0), (bx1, by0), (bx1, by1), (bx0, by1)], fill=(110, 30, 44, 255))
    b.polygon([(bx1, by0), (bx1 + 34, by0 + 10), (bx1 + 34, by1 - 4), (bx1, by1)], fill=(80, 20, 32, 255))
    b.rectangle((bx0, by0, bx1, by0 + 12), fill=(130, 40, 56, 255))
    for hx in (bx0 + 48, bx1 - 48):                                # rope handles
        b.arc((hx - 30, by0 - 54, hx + 30, by0 + 10), 180, 360, fill=(212, 176, 110, 255), width=5)
    logo = Image.open(LOGO).convert("RGBA")
    lw = 120
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    bag.alpha_composite(logo, (int((bx0 + bx1) / 2 - lw / 2), int((by0 + by1) / 2 - logo.height / 2)))
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shade).polygon([(bx0, by0), (bx0 + 40, by0), (bx0 + 10, by1), (bx0, by1)], fill=(255, 255, 255, 26))
    bag.alpha_composite(shade)
    bsh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(bsh).ellipse((bx0 - 10, by1 - 10, bx1 + 60, by1 + 14), fill=(0, 0, 0, 110))
    img.alpha_composite(bsh.filter(ImageFilter.GaussianBlur(6)))
    img.alpha_composite(bag)
    return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR).astype(np.float32)


# ---------------- type ----------------

def typography(lay):
    d = ImageDraw.Draw(lay)
    fi = font("poppins", 400, 38, "italic")
    white = (255, 246, 240, 255)
    for t, x, y in (("A little", 74, 300), ("too", 44, 368), ("exciting", 74, 436)):
        d.text((x, y), t, font=fi, fill=white)
    for t, x, y in (("to stay", 858, 470), ("picture-", 892, 538), ("perfect", 858, 606)):
        d.text((x, y), t, font=fi, fill=white)
    d.text((58, 1030), "CART IS", font=font("cinzel", 600, 74), fill=white)
    d.text((54, 1104), "calling", font=font("poppins", 700, 88), fill=white)
    # the offer badge
    bx, by = 690, 1010
    d.rectangle((bx, by, bx + 150, by + 112), fill=(14, 14, 16, 255))
    d.rectangle((bx + 150, by, bx + 330, by + 112), fill=(214, 40, 44, 255))
    d.text((bx + 75, by + 36), "WELCOME", font=font("poppins", 800, 24), fill=white, anchor="mm")
    d.text((bx + 75, by + 76), "OFFER", font=font("poppins", 800, 31), fill=white, anchor="mm")
    d.text((bx + 166, by + 30), "Flat", font=font("poppins", 600, 21), fill=white, anchor="lm")
    d.text((bx + 166, by + 74), "10%", font=font("poppins", 800, 52), fill=white, anchor="lm")
    d.text((bx + 280, by + 84), "off", font=font("poppins", 700, 24), fill=white, anchor="lm")
    cx = bx + 165
    d.text((cx, by + 150), "IS LIVE", font=font("poppins", 700, 38), fill=white, anchor="mm")
    fo = font("poppins", 500, 22)
    fr = ImageFont.truetype(RUPEE, 18)
    d.text((cx, by + 194), "Code WELCOME10", font=font("poppins", 600, 24), fill=(255, 236, 232, 255), anchor="mm")
    parts = [("first order above ", fo), ("\u20b9", fr), ("999", fo)]
    tw = sum(d.textlength(t, font=f) for t, f in parts)
    x = cx - tw / 2
    for t, f in parts:
        d.text((x, by + 226), t, font=f, fill=(255, 236, 232, 255), anchor="lm")
        x += d.textlength(t, font=f)
    d.text((cx, by + 266), "kalakaricreations.com", font=font("poppins", 600, 24), fill=white, anchor="mm")
    d.text((50, 1300), "*T&C Apply", font=font("poppins", 400, 18), fill=(255, 230, 226, 230))


def main():
    src, out = sys.argv[1:3]
    global MASK, CROP
    MASK = sys.argv[3]
    P = PRESETS[sys.argv[4] if len(sys.argv) > 4 else "wine"]
    CROP = P["crop"]
    photo = unmark(cv2.imread(src))
    canvas = wall()
    # the photo inside the frame, its café background toned towards warm ochre
    x0, y0, x1, y1 = CROP
    crop = photo[y0:y1, x0:x1]
    iw, ih = IX1 - IX0, IY1 - IY0
    s = iw / crop.shape[1]
    crop = cv2.resize(crop, (iw, int(crop.shape[0] * s)), interpolation=cv2.INTER_AREA)
    crop = crop[-ih:] if crop.shape[0] >= ih else cv2.resize(crop, (iw, ih))
    pm = np.asarray(Image.open(MASK).convert("L"), np.float32) / 255          # BiRefNet: her, with the cup
    pm_c = cv2.resize(pm[y0:y1, x0:x1], (iw, int((y1 - y0) * s)))[-ih:]
    ochre = np.array([70, 150, 214], np.float32)
    bgm = (1 - cv2.GaussianBlur(pm_c, (0, 0), 3))[..., None]
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY).astype(np.float32)[..., None] / 255
    toned = ochre * (0.55 + 0.6 * gray)
    toned = cv2.GaussianBlur(toned, (0, 0), 3)
    if crop.shape[0] != ih:                                             # rounding: match the opening exactly
        crop = cv2.resize(crop, (iw, ih))
    if bgm.shape[0] != ih:
        bgm = cv2.resize(bgm[..., 0], (iw, ih))[..., None]
        gray = cv2.resize(gray[..., 0], (iw, ih))[..., None]
        toned = cv2.GaussianBlur(ochre * (0.55 + 0.6 * gray), (0, 0), 3)
    inner = crop.astype(np.float32) * (1 - bgm * 0.85) + toned * bgm * 0.85
    # vignette inside the frame
    yy, xx = np.mgrid[0:ih, 0:iw].astype(np.float32)
    v = 1 - 0.25 * (((xx - iw / 2) / iw) ** 2 + ((yy - ih / 2) / ih) ** 2) * 2
    canvas[IY0:IY1, IX0:IX1] = inner * v[..., None]
    # inner shadow cast by the frame
    sh = np.zeros((H, W), np.float32)
    sh[IY0:IY1, IX0:IX1] = 1
    sh = 1 - cv2.GaussianBlur(1 - sh, (0, 0), 14)
    canvas[IY0:IY1, IX0:IX1] *= (0.6 + 0.4 * np.clip(sh, 0, 1))[IY0:IY1, IX0:IX1, None]
    # frame (with a soft drop shadow on the wall)
    hm, mask = frame_height()
    fcol, fm = shade_frame(hm, mask)
    drop = cv2.GaussianBlur(fm, (0, 0), 16)
    drop = np.roll(np.roll(drop, 14, 0), 10, 1)
    canvas *= (1 - 0.45 * drop * (1 - fm))[..., None]
    canvas = canvas * (1 - fm[..., None]) + fcol * fm[..., None]
    canvas = table_and_bag(canvas)
    # her hand and cup lean out over the bottom rail
    outline = Image.new("L", (photo.shape[1], photo.shape[0]), 0)
    od = ImageDraw.Draw(outline)
    for poly in P["polys"]:
        od.polygon(poly, fill=255)
    for e in P["ellipses"]:
        od.ellipse(e, fill=255)
    hsv = cv2.cvtColor(photo, cv2.COLOR_BGR2HSV).astype(np.float32)
    if P["keep"] == "light":                                            # skin and ceramic, not the wine kurta
        light = np.clip((hsv[..., 2] - 105) / 35, 0, 1)
    else:                                                               # everything but the red kurta fabric
        red = ((hsv[..., 0] < 7) | (hsv[..., 0] > 172)) & (hsv[..., 1] > 110)
        light = 1 - cv2.GaussianBlur(red.astype(np.float32), (0, 0), 1.5)
    light = cv2.morphologyEx(light, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    pop = np.asarray(outline, np.float32) / 255 * light
    pop = cv2.GaussianBlur(pop, (0, 0), 1.2)
    pop[: y1 - 2] = 0
    # place it with the same scale and offset as the photo in the frame
    full_h = int(photo.shape[0] * s)
    big = cv2.resize(photo, (int(photo.shape[1] * s), full_h), interpolation=cv2.INTER_AREA).astype(np.float32)
    bigm = cv2.resize(pop, (big.shape[1], big.shape[0]))
    ox = IX0 - int(x0 * s)
    oy = IY1 - int(y1 * s)
    region = np.zeros((H, W, 3), np.float32)
    rmask = np.zeros((H, W), np.float32)
    ys, xs = max(0, oy), max(0, ox)
    ye, xe = min(H, oy + big.shape[0]), min(W, ox + big.shape[1])
    region[ys:ye, xs:xe] = big[ys - oy:ye - oy, xs - ox:xe - ox]
    rmask[ys:ye, xs:xe] = bigm[ys - oy:ye - oy, xs - ox:xe - ox]
    rmask[:IY1 - 30] = 0
    shadow = np.roll(cv2.GaussianBlur(rmask, (0, 0), 10), 16, 0)
    canvas *= (1 - 0.5 * shadow * (1 - rmask))[..., None]
    canvas = canvas * (1 - rmask[..., None]) + region * rmask[..., None]
    img = Image.fromarray(cv2.cvtColor(np.clip(np.nan_to_num(canvas), 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    typography(lay)
    soft = Image.new("RGBA", (W, H), (40, 0, 0, 0))
    soft.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.35)))
    img.alpha_composite(soft, (2, 3))
    img.alpha_composite(lay)
    img.convert("RGB").save(out, quality=95)
    print(out)


if __name__ == "__main__":
    main()
