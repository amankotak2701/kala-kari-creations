"""Kala Kari gifting-season reel.

Inspired by a reference reel (30 fps, 9.4 s): a red studio wall with a big soft spotlight
circle; two hands meet in a heart, part, then a gift lands in an open palm and everything
slides away, leaving the empty circle.  Redrawn as motion graphics on the same set:
  0-0.5 s   empty red spotlight circle
  0.5-1.9 s two halves of a gold satin heart glide in and join on the beat
  1.9-5 s   the heart beats softly; "For everyone you love"
  5-5.5 s   the halves part and slide away
  6.4-7 s   a cream Kala Kari gift box flies in and lands with a bounce
  7-7.8 s   the lid pops and three festive looks fan out of the box
  7.9-8.7 s everything glides off to the left
  8.7-9.4 s the empty circle again, with the welcome offer and website

Usage (from marketing/):
    python3 reels/gifting_season_reel.py <ref.mp4> <fonts_dir> <out.mp4> [--preview dir frames_csv]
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
N = 282
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
LOGO = os.path.join(ROOT, "..", "brand", "logo", "kalakari-logo-horizontal-gold-flat.png")
LOOKS = [("product-photos/photoshoot-baby-pink/bp1.jpg", 0.5, 0.42),
         ("product-photos/now-live/jd1.jpg", 0.5, 0.42),
         ("product-photos/cart-calling/m3.jpg", 0.42, 0.40)]

CX, CY, CR = 540, 956, 572           # spotlight circle
HEART_C = (540, 930)

# timeline (frames) - matched to the reference's moves and music hits
H_LEFT = (14, 30)
H_RIGHT = (44, 56)
BEATS = (80, 110, 130)
H_PART = (150, 166)
BOX_IN = (190, 207)
LID = (215, 224)
FAN = (216, 236)
OUT = (238, 262)
L1 = (60, 72, 148, 158)              # text in/out
L2 = (168, 180, 232, 240)
END = 244

CREAM = (250, 236, 220)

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


def ease_in(t):
    t = clamp(t)
    return t ** 2.4


def back(t, c=1.7):
    t = clamp(t)
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def prog(n, span):
    return (n - span[0]) / (span[1] - span[0])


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
        if 15 < ww < w * 0.08 and 15 < hh < h * 0.08 and x > roi.shape[1] * 0.35 and y > roi.shape[0] * 0.35:
            keep[lab == i] = 255
    if keep.any():
        fixed = cv2.inpaint(cv2.cvtColor(roi, cv2.COLOR_RGB2BGR), keep, 9, cv2.INPAINT_TELEA)
        a[y0:, x0:] = cv2.cvtColor(fixed, cv2.COLOR_BGR2RGB)
    return Image.fromarray(a)


# ---------------------------------------------------------------- set
def backdrop():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    wall = np.array([92, 8, 18], np.float32)
    spot = np.array([200, 66, 60], np.float32)
    r = np.sqrt((xx - CX) ** 2 + (yy - CY) ** 2)
    inside = np.clip((CR - r) / 10, 0, 1)
    fall = np.clip(1 - (r / CR) ** 2 * 0.28, 0, 1)
    img = wall * (1 - inside[..., None]) + spot * fall[..., None] * inside[..., None]
    halo = np.exp(-((r - CR) / 60) ** 2) * (r > CR) * 14
    img += halo[..., None] * np.array([1, 0.3, 0.3])
    vig = 1 - 0.28 * np.clip(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2, 0, 1) * 2
    img *= vig[..., None]
    img += (noise((H, W), 1.0, 3) * 2.5 + noise((H, W), 30, 4) * 4)[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def heart_halves():
    S = 2
    w, h = 560, 500
    size = (w * S, h * S)
    pts = []
    for t in np.linspace(0, 2 * math.pi, 400):
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append(((w / 2 + x * 16) * S, (h / 2 + 10 + y * 16) * S))
    full = mask_of(size, lambda d: d.polygon(pts, fill=255))
    full = cv2.GaussianBlur(full, (3, 3), 0)
    out = []
    for side in (0, 1):
        m = full.copy()
        if side == 0:
            m[:, w * S // 2 + 2:] = 0
        else:
            m[:, :w * S // 2 - 2] = 0
        gold = satin(m)
        shade = plush(m, (212, 150, 52), soft=46)
        a = np.asarray(gold).astype(np.float32)
        b = np.asarray(shade).astype(np.float32)
        mix = a.copy()
        mix[..., :3] = a[..., :3] * 0.4 + b[..., :3] * 0.6
        im = Image.fromarray(mix.astype(np.uint8), "RGBA").resize((w, h), Image.LANCZOS)
        out.append(im)
    return out


def drop_shadow(im, blur=18, alpha=0.45, off=(0, 26)):
    a = np.asarray(im)[..., 3].astype(np.float32) * alpha
    sh = Image.new("RGBA", (im.width + 120, im.height + 120), (40, 0, 6, 0))
    m = Image.new("L", sh.size, 0)
    m.paste(Image.fromarray(a.astype(np.uint8)), (60 + off[0], 60 + off[1]))
    sh.putalpha(m.filter(ImageFilter.GaussianBlur(blur)))
    return sh


# ---------------------------------------------------------------- gift box
BW, BH, BD, BDY, LIDH = 420, 290, 96, -58, 74


def gift_box(lid_on=True):
    """Cream box with a gold satin ribbon and a maroon KK tag (2x drawn); returns body, lid."""
    S = 2
    cw, chh = (BW + BD + 40), (BH - BDY + 60)
    size = (cw * S, chh * S)
    x0, y0 = 20, 20 - BDY + 30

    def P(x, y):
        return (int((x0 + x) * S), int((y0 + y) * S))

    front = mask_of(size, lambda d: d.polygon([P(0, 0), P(BW, 0), P(BW, BH), P(0, BH)], fill=255))
    side = mask_of(size, lambda d: d.polygon([P(BW, 0), P(BW + BD, BDY), P(BW + BD, BH + BDY), P(BW, BH)], fill=255))
    body = Image.new("RGBA", size, (0, 0, 0, 0))
    body.alpha_composite(plush(front, CREAM, soft=26))
    body.alpha_composite(plush(side, (214, 192, 168), soft=16))
    rib = mask_of(size, lambda d: (d.polygon([P(BW / 2 - 26, 0), P(BW / 2 + 26, 0), P(BW / 2 + 26, BH), P(BW / 2 - 26, BH)], fill=255),
                                   d.polygon([P(BW, BH * 0.42), P(BW + BD, BH * 0.42 + BDY), P(BW + BD, BH * 0.42 + BDY + 44), P(BW, BH * 0.42 + 44)], fill=255)))
    body.alpha_composite(satin(rib))
    interior = mask_of(size, lambda d: d.polygon([P(0, 0), P(BW, 0), P(BW + BD, BDY), P(BD, BDY)], fill=255))
    inside = Image.new("RGBA", size, (0, 0, 0, 0))
    inside.alpha_composite(plush(interior, (120, 70, 50), soft=20))
    # lid (sits over the top, a little wider)
    pad = 14
    lsize = ((BW + BD + 60) * S, (LIDH - BDY + 60) * S)
    lx0, ly0 = 30, 30 - BDY

    def Q(x, y):
        return (int((lx0 + x) * S), int((ly0 + y) * S))

    lf = mask_of(lsize, lambda d: d.polygon([Q(-pad, 0), Q(BW + pad, 0), Q(BW + pad, LIDH), Q(-pad, LIDH)], fill=255))
    ls = mask_of(lsize, lambda d: d.polygon([Q(BW + pad, 0), Q(BW + pad + BD, BDY), Q(BW + pad + BD, LIDH + BDY), Q(BW + pad, LIDH)], fill=255))
    lt = mask_of(lsize, lambda d: d.polygon([Q(-pad, 0), Q(BW + pad, 0), Q(BW + pad + BD, BDY), Q(-pad + BD, BDY)], fill=255))
    lid = Image.new("RGBA", lsize, (0, 0, 0, 0))
    lid.alpha_composite(plush(lt, (255, 246, 234), soft=14))
    lid.alpha_composite(plush(lf, (240, 222, 200), soft=14))
    lid.alpha_composite(plush(ls, (206, 182, 156), soft=10))
    lm = np.maximum(np.maximum(lf, ls), lt).astype(np.float32) / 255
    band = mask_of(lsize, lambda d: (d.polygon([Q(BW / 2 - 26, 0), Q(BW / 2 + 26, 0), Q(BW / 2 + 26, LIDH), Q(BW / 2 - 26, LIDH)], fill=255),
                                     d.polygon([Q(BW / 2 - 26, 0), Q(BW / 2 + 26, 0), Q(BW / 2 + 26 + BD, BDY), Q(BW / 2 - 26 + BD, BDY)], fill=255)))
    lid.alpha_composite(satin((band * lm).astype(np.uint8)))
    # bow on the lid
    bx, by = BW / 2 + BD / 2, BDY / 2
    bow = mask_of(lsize, lambda d: (d.ellipse(Q(bx - 120, by - 52) + Q(bx - 8, by + 14), fill=255),
                                    d.ellipse(Q(bx + 8, by - 52) + Q(bx + 120, by + 14), fill=255)))
    hole = mask_of(lsize, lambda d: (d.ellipse(Q(bx - 92, by - 34) + Q(bx - 30, by - 2), fill=255),
                                     d.ellipse(Q(bx + 30, by - 34) + Q(bx + 92, by - 2), fill=255)))
    lid.alpha_composite(satin(np.clip(bow.astype(np.int16) - hole, 0, 255).astype(np.uint8)))
    lid.alpha_composite(satin(mask_of(lsize, lambda d: d.ellipse(Q(bx - 24, by - 26) + Q(bx + 24, by + 18), fill=255))))
    # maroon KK tag hanging on the front
    tag = Image.open(os.path.join(ROOT, "..", "brand", "logo", "kalakari-favicon.png")).convert("RGBA").resize((96 * S, 96 * S), Image.LANCZOS)
    tag = tag.rotate(-8, expand=True, resample=Image.BICUBIC)
    body.alpha_composite(tag, P(BW / 2 + 34, 30))
    d = ImageDraw.Draw(body)
    d.line([P(BW / 2 + 26, 4), P(BW / 2 + 70, 34)], fill=(196, 150, 70, 255), width=3 * S)
    ds = lambda im: im.resize((im.width // S, im.height // S), Image.LANCZOS)
    return ds(inside), ds(body), ds(lid), (x0, y0), (lx0, ly0)


def look_card(path, cx, cy):
    im = unmark(Image.open(os.path.join(ROOT, path)).convert("RGB"))
    w, h = im.size
    r = 250 / 330
    cw = min(w, h * r)
    ch = cw / r
    x0 = min(max(cx * w - cw / 2, 0), w - cw)
    y0 = min(max(cy * h - ch / 2, 0), h - ch)
    ph = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((250, 330), Image.LANCZOS)
    card = Image.new("RGBA", (278, 392), (0, 0, 0, 0))
    m = Image.new("L", (278 * 2, 392 * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 278 * 2 - 1, 392 * 2 - 1), 16, fill=255)
    base = Image.new("RGBA", (278, 392), (252, 246, 238, 255))
    base.putalpha(m.resize((278, 392), Image.LANCZOS))
    card.alpha_composite(base)
    card.paste(ph, (14, 14))
    return card


# ---------------------------------------------------------------- text
def text_layer(lines):
    im = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y, s, f, fill in lines:
        bb = d.textbbox((0, 0), s, font=f)
        d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], y), s, font=f, fill=fill)
    return im


def build():
    global A
    A = {"bg": backdrop(), "heart": heart_halves()}
    A["heart_sh"] = [drop_shadow(h, 22, 0.5) for h in A["heart"]]
    inside, body, lid, bo, lo = gift_box()
    A["box"] = dict(inside=inside, body=body, lid=lid, bo=bo, lo=lo)
    full = Image.new("RGBA", body.size, (0, 0, 0, 0))
    full.alpha_composite(body)
    comp(full, lid, (bo[0] - lo[0], bo[1] - lo[1] - 18))
    A["box_sh"] = drop_shadow(full, 20, 0.5, (0, 30))
    A["looks"] = [look_card(*l) for l in LOOKS]
    A["look_sh"] = drop_shadow(A["looks"][0], 14, 0.45, (0, 18))
    logo = Image.open(LOGO).convert("RGBA")
    lw = 430
    A["logo"] = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    cream = (250, 232, 214)
    A["l1"] = text_layer([(0, "For everyone you love", font("nr400i.ttf", 62), cream)])
    A["l2"] = text_layer([(0, "Handcrafted gifts, wrapped with love", font("nr400i.ttf", 52), cream)])
    A["end"] = text_layer([(0, "The gifting season is here", font("nr400i.ttf", 62), cream),
                           (92, "kalakaricreations.com", font("in500.ttf", 36), (244, 206, 140)),
                           (150, "NEW HERE?  FLAT 10% OFF  ·  CODE WELCOME10", font("in500.ttf", 28), cream)])


def heart_frame(n, im):
    left, right = A["heart"]
    hw, hh = left.size
    out = ease_in(prog(n, H_PART))
    beat = 0.0
    for b in BEATS:
        t = (n - b) / 10
        if 0 <= t <= 1:
            beat = max(beat, math.sin(t * math.pi) * 0.06)
    join = ease_out(prog(n, H_RIGHT))
    pop = math.sin(clamp((n - H_RIGHT[1]) / 8) * math.pi) * 0.07 if n >= H_RIGHT[1] else 0
    sc = 1 + beat + pop
    for side, img, shd in ((0, left, A["heart_sh"][0]), (1, right, A["heart_sh"][1])):
        if side == 0:
            k = ease_out(prog(n, H_LEFT))
            if k <= 0:
                continue
            dx = -(1 - k) * 900 - out * 900
            rot = (1 - k) * 18
        else:
            if join <= 0:
                continue
            dx = (1 - join) * 900 + out * 900
            rot = -(1 - join) * 18
        s = sc
        sp = img.resize((int(hw * s), int(hh * s)), Image.LANCZOS).rotate(rot, resample=Image.BICUBIC, expand=True)
        sh = shd.resize((int(shd.width * s), int(shd.height * s))).rotate(rot, expand=True)
        x = HEART_C[0] + dx - sp.width / 2
        y = HEART_C[1] - sp.height / 2
        comp(im, sh, (HEART_C[0] + dx - sh.width / 2, HEART_C[1] - sh.height / 2))
        comp(im, sp, (x, y))


def sparkle(d, x, y, r, a):
    c = (255, 236, 186, int(255 * a))
    d.polygon([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22),
               (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], fill=c)


def box_frame(n, im):
    if n < BOX_IN[0]:
        return
    B = A["box"]
    t = prog(n, BOX_IN)
    k = ease_out(t)
    slide = -1300 * ease_in(prog(n, OUT))
    bx = 540 - BD / 2 + (1 - k) * 900 + slide  # centre of the front face
    by_land = 1130
    by = by_land - math.sin(clamp(t) * math.pi) * 160 * (1 - k)
    bounce = math.sin(clamp((n - BOX_IN[1]) / 10) * math.pi) * 18 if n >= BOX_IN[1] else 0
    by -= bounce
    rot = (1 - k) * -22
    body = B["body"]
    ox, oy = B["bo"]
    pos = (bx - BW / 2 - ox, by - BH - oy + BH)
    # shadow on the set
    comp(im, A["box_sh"], (pos[0] - 60, by - BH - oy + BH - 60 + 10))
    lt = prog(n, LID)
    # cards fan out from the box
    fan = back(prog(n, FAN), 1.4)
    if fan > 0:
        for i, card in enumerate(A["looks"]):
            j = i - 1
            tx = bx + BD / 2 + j * 300 * fan
            ty = by - 140 - 300 * fan - (40 if j == 0 else 0) * fan
            ang = -j * 11 * fan
            c = card.rotate(ang, expand=True, resample=Image.BICUBIC)
            s = drop_shadow(card, 14, 0.4).rotate(ang, expand=True)
            a = clamp(fan * 3)
            comp(im, fade(s, a), (tx - s.width / 2, ty - s.height / 2 + 20))
            comp(im, fade(c, a), (tx - c.width / 2, ty - c.height / 2))
    if n >= LID[0]:
        comp(im, B["inside"], pos)
    comp(im, body, pos)
    lx, ly = B["lo"]
    lid = B["lid"]
    if lt <= 0:
        lp = (pos[0] + ox - lx, pos[1] + oy - ly - 18)
        lr = lid.rotate(rot, expand=False, resample=Image.BICUBIC) if rot else lid
        comp(im, lr, lp)
    else:
        kk = ease_out(lt)
        lr = lid.rotate(-28 * kk, expand=True, resample=Image.BICUBIC)
        cx = pos[0] + ox - lx + lid.width / 2 + 360 * kk
        cy = pos[1] + oy - ly - 18 + lid.height / 2 - 420 * kk + 520 * kk * kk
        comp(im, lr, (cx - lr.width / 2, cy - lr.height / 2))
    if LID[0] <= n < LID[0] + 24:
        d = ImageDraw.Draw(im)
        rng = np.random.default_rng(5)
        for i in range(26):
            ang = rng.uniform(math.pi * 1.05, math.pi * 1.95)
            sp = rng.uniform(8, 18)
            age = n - LID[0]
            x = bx + BD / 2 + math.cos(ang) * sp * age
            y = by - BH + math.sin(ang) * sp * age
            sparkle(d, x, y, rng.uniform(7, 15), 1 - age / 24)


def frame(n):
    im = A["bg"].copy()
    comp(im, A["logo"], ((W - A["logo"].width) / 2, 170))
    heart_frame(n, im)
    box_frame(n, im)
    for span, layer, y in ((L1, A["l1"], 1630), (L2, A["l2"], 1636)):
        a = ease(prog(n, span[:2])) * (1 - ease(prog(n, span[2:])))
        if a > 0:
            comp(im, fade(layer, a), (0, y + 20 * (1 - ease(prog(n, span[:2])))))
    a = ease((n - END) / 14)
    if a > 0:
        comp(im, fade(A["end"], a), (0, 1600 + 20 * (1 - a)))
    if H_RIGHT[1] <= n < H_RIGHT[1] + 18:              # sparkles where the halves meet
        d = ImageDraw.Draw(im)
        rng = np.random.default_rng(9)
        age = n - H_RIGHT[1]
        for i in range(18):
            ang = rng.uniform(0, 2 * math.pi)
            sp = rng.uniform(6, 15)
            sparkle(d, HEART_C[0] + math.cos(ang) * sp * age, HEART_C[1] - 40 + math.sin(ang) * sp * age,
                    rng.uniform(6, 13), 1 - age / 18)
    return im.convert("RGB")


def main():
    global FONTS
    ref, FONTS, out = sys.argv[1:4]
    build()
    if len(sys.argv) > 5 and sys.argv[4] == "--preview":
        d = sys.argv[5]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in sys.argv[6].split(",")]:
            frame(n).save(os.path.join(d, "gs_%03d.png" % n))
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
