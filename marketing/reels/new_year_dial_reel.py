"""Kala Kari "Happy New Year 2027" countdown reel.

Inspired by a reference reel (30 fps, 21.5 s): a gold clock dial with words on its rim and a
gold hand ticking towards twelve, cut across several camera angles; at midnight the tip glows,
gold rays burst out, and the film opens onto the logo, a wish and a script "Happy New Year".
Redrawn from scratch in Kala Kari maroon and gold, with our own words and wish.

Usage (from marketing/):
    python3 reels/new_year_dial_reel.py <ref.mp4> <fonts_dir> <out.mp4> [--preview dir frames_csv]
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from christmas_gift_reel import mask_of, noise, plush, satin  # noqa: E402

FPS, W, H = 30, 1080, 1920
N = 646
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "..", "..", "brand", "logo", "kalakari-logo-stacked-gold-flat.png")

GOLD = (228, 184, 100)
CREAM = (250, 234, 210)

DIAL_C = (540.0, 1180.0)     # dial centre = hand pivot (world coords)
DIAL_R = 760.0

# shots: start frame, words on the rim, camera roll, scale, offset, hand angle start/end (deg, 0 = twelve)
SHOTS = [
    (0, "COUNTING DOWN TO 2027", -14, 1.00, (-40, 60), -44, -36),
    (60, "NEW ARRIVALS", 9, 1.12, (60, 20), -34, -26),
    (121, "NEW CRAFTS", -5, 1.30, (-10, -40), -24, -16),
    (179, "NEW ACCESSORIES", 3, 0.96, (0, 40), -14, -6),
    (232, "HELLO 2027", 0, 1.00, (0, 0), -5, 0),
]
MIDNIGHT = 300
FLASH = (336, 358)
LOGO_IN = (358, 378)
WISH = (386, 402, 466, 482)
HNY = (492, 540)
SITE = (548, 566)

FONTS = None
A = None


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def clamp(t):
    return min(max(t, 0.0), 1.0)


def ease(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def prog(n, a, b):
    return (n - a) / (b - a)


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


# ---------------------------------------------------------------- set
def velvet():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.array([72, 8, 20], np.float32)
    lit = np.array([128, 22, 38], np.float32)
    g = np.exp(-(((xx - W * 0.3) / (W * 0.9)) ** 2 + ((yy - H * 0.25) / (H * 0.6)) ** 2))
    img = base + (lit - base) * g[..., None]
    img += (noise((H, W), 1.0, 1) * 3 + noise((H, W), 60, 2) * 6)[..., None]
    vig = 1 - 0.35 * np.clip(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2, 0, 1) * 2.2
    return np.clip(img * vig[..., None], 0, 255).astype(np.float32)


def hand_sprite():
    """Gold clock hand drawn pointing up; pivot ring at (120, 700) of a 240x780 canvas (1x)."""
    S = 2
    w, h = 240, 780
    px, py = 120, 700
    L = DIAL_R - 70
    tip = py - L

    def Q(x, y):
        return (int(x * S), int(y * S))

    def shape(d):
        d.polygon([Q(px, tip), Q(px + 14, tip + 70), Q(px + 6, tip + 120), Q(px + 22, tip + 300),
                   Q(px + 8, py - 60), Q(px - 8, py - 60), Q(px - 22, tip + 300), Q(px - 6, tip + 120),
                   Q(px - 14, tip + 70)], fill=255)
        d.ellipse(Q(px - 30, py - 30) + Q(px + 30, py + 30), fill=255)
        d.polygon([Q(px - 7, py + 20), Q(px + 7, py + 20), Q(px + 4, py + 70), Q(px - 4, py + 70)], fill=255)
        d.ellipse(Q(px - 14, py + 58) + Q(px + 14, py + 82), fill=255)
    m = mask_of((w * S, h * S), shape)
    hole = mask_of((w * S, h * S), lambda d: d.ellipse(Q(px - 13, py - 13) + Q(px + 13, py + 13), fill=255))
    m = np.clip(m.astype(np.int16) - hole, 0, 255).astype(np.uint8)
    body = plush(m, (214, 160, 66), soft=10)
    sheen = satin(m)
    a = np.asarray(body).astype(np.float32)
    b = np.asarray(sheen).astype(np.float32)
    a[..., :3] = a[..., :3] * 0.55 + b[..., :3] * 0.45
    im = Image.fromarray(a.astype(np.uint8), "RGBA").resize((w, h), Image.LANCZOS)
    return im, (px, py)


def char_sprites(text, f):
    out = []
    for ch in text:
        if ch == " ":
            out.append(None)
            continue
        bb = f.getbbox(ch)
        im = Image.new("RGBA", (bb[2] + 10, bb[3] + 10), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((5, 5), ch, font=f, fill=CREAM + (255,))
        out.append((im, f.getlength(ch)))
    return out


# ---------------------------------------------------------------- dial scenes
def camera(shot, n):
    i0, _, roll, sc, off, _, _ = shot
    k = (n - i0) / 60
    s = sc * (1 + 0.05 * k)
    r = math.radians(roll + 2.0 * k)
    cx, cy = W / 2 + off[0], H / 2 + off[1]
    cs, sn = math.cos(r), math.sin(r)

    def T(x, y):
        dx, dy = (x - W / 2) * s, (y - H / 2) * s
        return (cx + dx * cs - dy * sn, cy + dx * sn + dy * cs)
    return T, s, roll + 2.0 * k


def hand_angle(shot, n, nxt):
    i0, _, _, _, _, a0, a1 = shot
    span = nxt - i0
    steps = 4
    t = (n - i0) / span
    k = min(int(t * steps), steps - 1)
    within = t * steps - k
    snap = 1 - math.exp(-within * 18) * math.cos(within * 30)     # tick with a tiny overshoot
    frac = (k + clamp(snap)) / steps
    return a0 + (a1 - a0) * frac


def dial_frame(n, idx):
    shot = SHOTS[idx]
    nxt = SHOTS[idx + 1][0] if idx + 1 < len(SHOTS) else MIDNIGHT
    T, s, roll = camera(shot, n)
    img = A["velvet"].copy()
    layer = np.zeros((H, W), np.float32)            # gold line art (alpha)
    cx, cy = T(*DIAL_C)
    for rr, wdt in ((DIAL_R + 2, 3), (DIAL_R + 30, 2)):
        R = int(rr * s * 4)
        cv2.ellipse(layer, (int(cx * 4), int(cy * 4)), (R, R), 0, -172 + roll, -8 + roll, 1.0,
                    max(1, int(wdt * s)), cv2.LINE_AA, 2)
    for deg in np.arange(-80, 80.1, 2.5):
        a = math.radians(deg)
        major = abs(deg % 15) < 1e-6
        r0 = DIAL_R - (56 if major else 30)
        x0, y0 = T(DIAL_C[0] + math.sin(a) * r0, DIAL_C[1] - math.cos(a) * r0)
        x1, y1 = T(DIAL_C[0] + math.sin(a) * DIAL_R, DIAL_C[1] - math.cos(a) * DIAL_R)
        cv2.line(layer, (int(x0 * 4), int(y0 * 4)), (int(x1 * 4), int(y1 * 4)), 1.0,
                 max(1, int((7 if major else 4) * s)), cv2.LINE_AA, 2)
    glow = cv2.GaussianBlur(layer, (0, 0), 6 * s)
    gold = np.array(GOLD, np.float32)
    img = img * (1 - layer[..., None]) + gold * layer[..., None] + glow[..., None] * gold * 0.35
    # midnight: the tip glows and rays burst out
    tip_world = (DIAL_C[0], DIAL_C[1] - (DIAL_R - 70))
    if idx == len(SHOTS) - 1 and n >= MIDNIGHT - 6:
        tx, ty = T(*tip_world)
        g = clamp((n - MIDNIGHT + 6) / 14)
        yy, xx = A["grid"]
        d2 = (xx - tx) ** 2 + (yy - ty) ** 2
        bloom = np.exp(-d2 / (2 * (50 + 330 * clamp((n - MIDNIGHT) / 40)) ** 2)) * g
        ang = np.arctan2(yy - ty, xx - tx)
        rays = (np.cos(ang * 60) * 0.5 + 0.5) ** 30 * np.exp(-np.sqrt(d2) / (200 + 1400 * clamp((n - MIDNIGHT) / 36)))
        rays *= clamp((n - MIDNIGHT) / 6)
        img += (bloom * 0.9 + rays * 0.75)[..., None] * np.array([255, 210, 130])
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    # words along the rim
    chars = A["words"][idx]
    total = sum(c[1] if c else 26 for c in chars)
    rt = DIAL_R + 66
    dtheta = lambda w: math.degrees(w / rt)
    th = -dtheta(total) / 2
    for c in chars:
        wdt = c[1] if c else 26
        if c:
            mid = math.radians(th + dtheta(wdt) / 2)
            x, y = T(DIAL_C[0] + math.sin(mid) * rt, DIAL_C[1] - math.cos(mid) * rt)
            spr = c[0].resize((max(1, int(c[0].width * s)), max(1, int(c[0].height * s))), Image.LANCZOS)
            spr = spr.rotate(-(math.degrees(mid) + roll), expand=True, resample=Image.BICUBIC)
            comp(im, spr, (x - spr.width / 2, y - spr.height / 2))
        th += dtheta(wdt)
    # hand with its cast shadow
    ang = hand_angle(shot, n, nxt) if n < MIDNIGHT else 0.0
    hs, (hx, hy) = A["hand"]
    hand = hs.resize((int(hs.width * s), int(hs.height * s)), Image.LANCZOS)
    piv = (hx * s, hy * s)
    rot = -(ang + roll)
    big = Image.new("RGBA", (int(hand.height * 2.2), int(hand.height * 2.2)), (0, 0, 0, 0))
    bc = big.width / 2
    big.alpha_composite(hand, (int(bc - piv[0]), int(bc - piv[1])))
    big = big.rotate(rot, center=(bc, bc), resample=Image.BICUBIC)
    sh = Image.new("RGBA", big.size, (20, 0, 4, 0))
    sh.putalpha(Image.fromarray((np.asarray(big)[..., 3] * 0.55).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10 * s)))
    px, py = T(*DIAL_C)
    comp(im, sh, (px - bc + 34 * s, py - bc + 46 * s))
    comp(im, big, (px - bc, py - bc))
    if idx == len(SHOTS) - 1 and n >= MIDNIGHT - 4:
        tx, ty = T(*tip_world)
        d = ImageDraw.Draw(im)
        r = 10 + 14 * clamp((n - MIDNIGHT + 4) / 10)
        d.ellipse((tx - r, ty - r, tx + r, ty + r), fill=(255, 246, 220, 230))
    return im


# ---------------------------------------------------------------- end card
def bursts():
    """Side clusters of thin gold rays tipped with dots, like quiet fireworks."""
    rng = np.random.default_rng(11)
    out = []
    for side in (-1, 1):
        for k in range(7):
            cx = W / 2 + side * (W / 2 + rng.uniform(20, 140))
            cy = rng.uniform(200, 1800)
            rays = []
            for j in range(rng.integers(10, 18)):
                ang = rng.uniform(0, 2 * math.pi)
                ln = rng.uniform(90, 260)
                rays.append((ang, ln))
            out.append(dict(c=(cx, cy), rays=rays, ph=rng.uniform(0, 6.28), t0=rng.uniform(0, 40)))
    return out


def endcard(n):
    img = A["velvet"].copy()
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for b in A["bursts"]:
        g = clamp((n - FLASH[1] - b["t0"]) / 30)
        if g <= 0:
            continue
        tw = 0.6 + 0.4 * math.sin(n / 8 + b["ph"])
        cx, cy = b["c"]
        for ang, ln in b["rays"]:
            l1 = ln * g
            x1, y1 = cx + math.cos(ang) * l1, cy + math.sin(ang) * l1
            x0, y0 = cx + math.cos(ang) * l1 * 0.25, cy + math.sin(ang) * l1 * 0.25
            d.line([(x0, y0), (x1, y1)], fill=GOLD + (int(150 * tw),), width=2)
            d.ellipse((x1 - 3, y1 - 3, x1 + 3, y1 + 3), fill=(255, 236, 190, int(230 * tw)))
    im.alpha_composite(lay)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)))
    a = ease(prog(n, *LOGO_IN))
    if a > 0:
        comp(im, fade(A["logo"], a), ((W - A["logo"].width) / 2, 130 + 16 * (1 - a)))
    a = ease(prog(n, WISH[0], WISH[1])) * (1 - ease(prog(n, WISH[2], WISH[3])))
    if a > 0:
        comp(im, fade(A["wish"], a), (0, 830 + 16 * (1 - ease(prog(n, WISH[0], WISH[1])))))
    p = prog(n, *HNY)
    if p > 0:
        lay = A["hny"]
        x0, x1 = A["hny_x"]
        edge = x0 - 60 + (x1 - x0 + 120) * ease(p)
        al = np.asarray(lay)[..., 3].astype(np.float32) * np.clip((edge - np.arange(W)[None, :]) / 60, 0, 1)
        h2 = lay.copy()
        h2.putalpha(Image.fromarray(al.astype(np.uint8)))
        comp(im, h2, (0, 620))
    a = ease(prog(n, *SITE))
    if a > 0:
        comp(im, fade(A["site"], a), (0, 1560 + 12 * (1 - a)))
    return im


def hny_layer():
    im = Image.new("RGBA", (W, 760), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    items = [("Happy", font("gv400.ttf", 150), 70), ("New Year", font("gv400.ttf", 250), 250),
             ("2 0 2 7", font("pf600.ttf", 120), 560)]
    xs = []
    txt = Image.new("RGBA", im.size, (0, 0, 0, 0))
    td = ImageDraw.Draw(txt)
    for s, f, yc in items:
        bb = td.textbbox((0, 0), s, font=f)
        x = (W - (bb[2] - bb[0])) / 2 - bb[0]
        td.text((x, yc - (bb[1] + bb[3]) / 2), s, font=f, fill=(255, 255, 255, 255))
        xs += [x + bb[0], x + bb[2]]
    gy = np.linspace(0, 1, im.height)[:, None, None]
    col = (np.array([255, 232, 168]) * (1 - gy) + np.array([206, 148, 60]) * gy) * np.ones((1, W, 1))
    a = np.asarray(txt)[..., 3:4].astype(np.float32)
    fill = Image.fromarray(np.concatenate([col, a], 2).astype(np.uint8), "RGBA")
    glow = Image.new("RGBA", im.size, (255, 196, 100, 0))
    glow.putalpha(Image.fromarray((a[..., 0] * 0.6).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16)))
    return Image.alpha_composite(glow, fill), (min(xs), max(xs))


def text_layer(lines, h=300):
    im = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y, s, f, fill in lines:
        bb = d.textbbox((0, 0), s, font=f)
        d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y), s, font=f, fill=fill)
    return im


def build():
    global A
    A = {"velvet": velvet(), "hand": hand_sprite(), "bursts": bursts()}
    A["grid"] = tuple(np.mgrid[0:H, 0:W].astype(np.float32))
    wf = font("in500.ttf", 42)
    A["words"] = [char_sprites(" ".join(list(s[1])).replace("   ", "  "), wf) for s in SHOTS]
    logo = Image.open(LOGO).convert("RGBA")
    lw = 330
    A["logo"] = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    f = font("nr400i.ttf", 60)
    A["wish"] = text_layer([(0, "Wishing you a year woven with", f, CREAM), (84, "joy, colour and handcrafted", f, CREAM),
                            (168, "moments.", f, CREAM)])
    A["hny"], A["hny_x"] = hny_layer()
    A["site"] = text_layer([(0, "with love,  Kala Kari Creations", font("pf600.ttf", 40), GOLD),
                            (66, "kalakaricreations.com", font("in500.ttf", 32), CREAM)])


def frame(n):
    if n < FLASH[0]:
        idx = max(i for i, s in enumerate(SHOTS) if s[0] <= n)
        im = dial_frame(n, idx)
    elif n < FLASH[1]:
        k = prog(n, *FLASH)
        if k < 0.5:
            im = dial_frame(n, len(SHOTS) - 1)
            w = ease(k * 2)
        else:
            im = endcard(n)
            w = 1 - ease((k - 0.5) * 2)
        a = np.asarray(im).astype(np.float32)
        a[..., :3] = a[..., :3] * (1 - w) + np.array([255, 226, 170]) * w
        im = Image.fromarray(a.astype(np.uint8), "RGBA")
    else:
        im = endcard(n)
    return im.convert("RGB")


def main():
    global FONTS
    ref, FONTS, out = sys.argv[1:4]
    build()
    if len(sys.argv) > 5 and sys.argv[4] == "--preview":
        d = sys.argv[5]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in sys.argv[6].split(",")]:
            frame(n).save(os.path.join(d, "ny_%03d.png" % n))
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
