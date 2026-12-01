#!/usr/bin/env python3
"""~22 s 9:16 cinematic reel "The Many Moods of a Shaadi" for Kala Kari's 3-piece suits, in the style of the reference
carousel: a deep-maroon cover with a carved frame, bronze doves and embroidered flowers; then one slide per wedding
function on handmade cream paper inside a maroon border, each with a sun motif, doves, a stamp-edged detail photo,
the full look on the right, a serif title and a short line; and an offer end card.

Effects: a slow push-in on every scene; the model drifts in from the right with parallax; the detail photo grows into
its stamp frame with a slow zoom inside it; titles and lines fade up word by word; the doves glide; warm light-leak
flashes and a soft zoom-dissolve between scenes; film grain and a vignette throughout.

Usage:
    python3 moods_of_shaadi_reel.py <photo-dir> <out.mp4> [--preview dir t1,t2,...]
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/-home-user-kala-kari-creations/"
                       "b594b16c-4df2-59b6-99e4-9ab0ec789fa6/scratchpad/fonts")
LOGO = os.path.join(HERE, "..", "..", "brand", "logo", "kalakari-logo-stacked-gold-flat.png")
MUSIC = os.path.join(HERE, "music", "indian-traditional-instruments.mp3")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MAROON = (78, 24, 28)
INK = (112, 68, 58)
BODY = (126, 92, 80)
CREAM = (238, 226, 206)
BRONZE = (150, 112, 90)

# the wedding in order: (detail photo, detail crop box, cutout, title lines, body)
MOODS = [
    ("pg2", (488, 569, 1208, 1447), "pg1", ["MEHENDI KI MEHEK"],
     "Fresh parrot green with delicate floral embroidery, as fresh as the first stroke of mehendi."),
    ("mc3", (256, 220, 1504, 1742), "mc4", ["A HUE OF HALDI"],
     "Mustard chanderi with a zari medallion: a little sunshine, made for auspicious beginnings."),
    ("pj2", (544, 452, 1376, 1466), "pj1", ["RANGON KI RAUNAQ"],
     "Rosy hand-block prints for sangeet nights filled with music, laughter and colour."),
    ("cc4", (115, 350, 1420, 1942), "cc3", ["SHAGUN KI SHAAM"],
     "Cream silk with coral and zari florals, for the evening the promises are made."),
    ("nb2", (485, 700, 1045, 1383), "nb3", ["NEELI RAAT,", "SHAHI ANDAAZ"],
     "Deep navy with an ivory deer yoke, for receptions that call for something a little regal."),
]
COVER_T, MOOD_T, END_T, XF = 3.2, 3.0, 4.3, 0.5


def font(fam, w, size, style="normal"):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-{style}.woff2"), size)


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = min(1.0, max(0.0, t))
    return 1 - (1 - t) ** 3


def fade(lay, a):
    if a >= 0.999:
        return lay
    l2 = lay.copy()
    l2.putalpha(l2.getchannel("A").point(lambda v: int(v * max(0.0, a))))
    return l2


def unmark(im):
    """Inpaint the generator's sparkle mark in the bottom-right corner."""
    import cv2
    a = cv2.cvtColor(np.asarray(im.convert("RGB")), cv2.COLOR_RGB2BGR)
    h, w = a.shape[:2]
    m = np.zeros((h, w), np.uint8)
    r = int(w * 0.05)
    cx, cy = int(w * 0.935), int(h * (0.962 if h / w > 1.6 else 0.945))
    m[cy - r:cy + r, cx - r:cx + r] = 255
    return Image.fromarray(cv2.cvtColor(cv2.inpaint(a, m, 21, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))


# ---------------- textures and ornaments ----------------

def noise(h, w, seed, scale):
    rng = np.random.default_rng(seed)
    g = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255


def maroon_bg():
    """Deep maroon with a faint mottled texture and a ghost damask pattern."""
    a = np.ones((H, W, 3), np.float32) * np.array(MAROON, np.float32)
    a *= (0.88 + 0.2 * noise(H, W, 1, 90))[..., None]
    a += (np.random.default_rng(2).normal(0, 3, (H, W, 1)))
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for y in range(-60, H + 120, 240):
        for x in range(-60, W + 120, 200):
            ox = 100 if (y // 240) % 2 else 0
            cx, cy = x + ox, y
            for k in range(6):
                a_ = k * math.pi / 3
                d.ellipse((cx + 34 * math.cos(a_) - 22, cy + 34 * math.sin(a_) - 12,
                           cx + 34 * math.cos(a_) + 22, cy + 34 * math.sin(a_) + 12), outline=(120, 46, 50, 70), width=3)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))
    return im


def paper():
    """Handmade cream paper with fibres and a soft mottle."""
    rng = np.random.default_rng(5)
    a = np.ones((H, W, 3), np.float32) * np.array((240, 234, 224), np.float32)
    a *= (0.97 + 0.04 * noise(H, W, 6, 70))[..., None]
    g = rng.normal(0, 1, (H, W)).astype(np.float32)
    g = np.asarray(Image.fromarray(((g * 20) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)),
                   np.float32) - 128
    a += g[..., None] * 0.35
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    for _ in range(700):                                    # fibres
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        L, ang = rng.uniform(6, 22), rng.uniform(0, math.pi)
        c = int(rng.uniform(200, 225))
        d.line([(x, y), (x + L * math.cos(ang), y + L * math.sin(ang))], fill=(c, c - 6, c - 14), width=1)
    return im


def dove(size, flap=0.0, color=BRONZE):
    """A bronze dove in flight; flap (-1..1) lifts or lowers the wing."""
    S = size * 2
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = S * 0.5, S * 0.55
    dark = tuple(int(c * 0.72) for c in color) + (255,)
    light = tuple(min(255, int(c * 1.18)) for c in color) + (255,)
    body = [(cx - S * 0.32, cy + S * 0.05), (cx - S * 0.1, cy - S * 0.04), (cx + S * 0.18, cy - S * 0.06),
            (cx + S * 0.3, cy - S * 0.1), (cx + S * 0.36, cy - S * 0.06), (cx + S * 0.28, cy + S * 0.02),
            (cx + S * 0.05, cy + S * 0.12), (cx - S * 0.2, cy + S * 0.14)]
    tail = [(cx - S * 0.25, cy + S * 0.06), (cx - S * 0.46, cy - S * 0.02), (cx - S * 0.48, cy + S * 0.12),
            (cx - S * 0.2, cy + S * 0.13)]
    lift = -0.30 + 0.22 * flap
    wing = [(cx - S * 0.08, cy), (cx - S * 0.02, cy + S * lift), (cx + S * 0.12, cy + S * (lift - 0.08)),
            (cx + S * 0.14, cy + S * (lift + 0.02)), (cx + S * 0.12, cy - S * 0.02)]
    d.polygon(tail, fill=dark)
    d.polygon(wing, fill=light)
    for k in range(4):                                     # feather lines
        t = 0.25 + 0.18 * k
        x0 = cx - S * 0.06 + S * 0.18 * t
        d.line([(x0, cy - S * 0.02), (x0 + S * 0.02, cy + S * lift * (1 - t * 0.6))], fill=dark, width=3)
    d.polygon(body, fill=color + (255,))
    d.ellipse((cx + S * 0.28, cy - S * 0.09, cx + S * 0.31, cy - S * 0.06), fill=(40, 30, 26, 255))
    d.polygon([(cx + S * 0.35, cy - S * 0.08), (cx + S * 0.41, cy - S * 0.06), (cx + S * 0.35, cy - S * 0.05)],
              fill=(120, 80, 60, 255))
    im = im.filter(ImageFilter.GaussianBlur(0.6)).resize((size, size), Image.LANCZOS)
    # soft drop shadow, like a metal ornament on paper
    sh = Image.new("RGBA", im.size, (60, 30, 20, 0))
    sh.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.4)))
    out = Image.new("RGBA", (size + 8, size + 8), (0, 0, 0, 0))
    out.alpha_composite(sh, (6, 6))
    out.alpha_composite(im, (0, 0))
    return out


def sun(size):
    S = size * 2
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    for k in range(36):
        a = 2 * math.pi * k / 36
        r0, r1 = S * 0.22, S * (0.48 if k % 2 else 0.40)
        w = 0.05
        d.polygon([(c + r0 * math.cos(a - w), c + r0 * math.sin(a - w)), (c + r1 * math.cos(a), c + r1 * math.sin(a)),
                   (c + r0 * math.cos(a + w), c + r0 * math.sin(a + w))], fill=(120, 90, 76, 255))
    d.ellipse((c - S * 0.21, c - S * 0.21, c + S * 0.21, c + S * 0.21), fill=(132, 98, 82, 255))
    d.ellipse((c - S * 0.16, c - S * 0.16, c + S * 0.16, c + S * 0.16), fill=(150, 116, 98, 255))
    return im.resize((size, size), Image.LANCZOS)


def buti(size):
    """A small ornamental motif scattered on the paper."""
    S = size * 2
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    col = (176, 158, 146, 255)
    d.polygon([(c, 0), (c + S * 0.16, c), (c, S), (c - S * 0.16, c)], fill=col)
    d.polygon([(0, c), (c, c - S * 0.12), (S, c), (c, c + S * 0.12)], fill=col)
    d.ellipse((c - S * 0.12, c - S * 0.12, c + S * 0.12, c + S * 0.12), fill=(200, 186, 176, 255))
    return im.resize((size, size), Image.LANCZOS)


def embroidered_cluster(size, seed):
    """Zardozi-style flowers for the cover's corners: sequin heads, gold thread spokes and olive leaves."""
    rng = np.random.default_rng(seed)
    S = size
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for _ in range(9):                                     # leaves
        x, y = rng.uniform(0.1, 0.9) * S, rng.uniform(0.2, 1.0) * S
        a = rng.uniform(-2.4, -0.7)
        L, w = rng.uniform(0.18, 0.3) * S, S * 0.04
        pts = [(L * j / 12, w * math.sin(math.pi * j / 12)) for j in range(13)]
        poly = [(x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a)) for p, q in pts]
        poly += [(x + p * math.cos(a) + q * math.sin(a), y + p * math.sin(a) - q * math.cos(a)) for p, q in pts[::-1]]
        d.polygon(poly, fill=(122, 118, 60, 255), outline=(170, 150, 80, 255))
    for k in range(4):                                     # thread-spoke flowers
        x, y = rng.uniform(0.2, 0.8) * S, rng.uniform(0.2, 0.85) * S
        r = rng.uniform(0.07, 0.12) * S
        for j in range(18):
            a = 2 * math.pi * j / 18
            d.line([(x, y), (x + r * math.cos(a), y + r * math.sin(a))], fill=(196, 160, 96, 255), width=2)
        d.ellipse((x - r * 0.2, y - r * 0.2, x + r * 0.2, y + r * 0.2), fill=(160, 120, 70, 255))
    for k in range(3):                                     # sequin heads (silver, lilac, ivory)
        x, y = rng.uniform(0.25, 0.8) * S, rng.uniform(0.3, 0.9) * S
        col = [(214, 210, 196), (170, 160, 196), (230, 222, 200)][k]
        for _ in range(70):
            a, rr = rng.uniform(0, 2 * math.pi), rng.uniform(0, 0.09) * S
            px, py = x + rr * math.cos(a), y + rr * math.sin(a) * 0.7
            v = rng.uniform(0.8, 1.1)
            d.ellipse((px - 5, py - 5, px + 5, py + 5), fill=tuple(min(255, int(c * v)) for c in col) + (255,))
    return im.filter(ImageFilter.GaussianBlur(0.4))


def stamp_frame(photo, box, w=420, h=520):
    """The detail photo inside a stamp-edged shape: a domed top, a wavy bottom and a perforated white edge."""
    src = photo.crop(box)
    xs = np.arange(w)
    top = 70 - 70 * np.sin(np.pi * xs / (w - 1)) ** 0.7
    top[: int(w * 0.18)] = np.minimum(top[: int(w * 0.18)], 80)
    bot = h - 40 - 34 * np.sin(np.pi * xs / (w - 1) * 1.0) + 18 * np.sin(2 * np.pi * xs / (w - 1) * 1.5)
    mask = np.zeros((h, w), np.uint8)
    for x in xs:
        mask[int(top[x]):int(bot[x]), x] = 255
    mask[:, :0] = 0
    m = Image.fromarray(mask)
    edge = m.filter(ImageFilter.MaxFilter(15))
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    white = Image.new("RGBA", (w, h), (250, 247, 240, 255))
    out.paste(white, (0, 0), edge)
    # perforations: dark dots along the outer edge
    d = ImageDraw.Draw(out)
    pts = [(x, top[x] - 6) for x in range(0, w, 9)] + [(x, bot[x] + 6) for x in range(0, w, 9)]
    pts += [(4, y) for y in range(int(top[0]), int(bot[0]), 9)] + [(w - 5, y) for y in range(int(top[-1]), int(bot[-1]), 9)]
    for x, y in pts:
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(90, 70, 60, 200))
    return out, m, src


# ---------------- type ----------------

def title_layer(lines, size=50, width=350):
    f = font("cinzel", 500, size)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    while max(tmp.textlength(ln, font=f) for ln in lines) > width:
        size -= 2
        f = font("cinzel", 500, size)
    lays = []
    for ln in lines:
        tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
        tw = int(tmp.textlength(ln, font=f)) + 8
        lay = Image.new("RGBA", (tw, int(size * 1.4)), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((0, size * 0.1), ln, font=f, fill=INK + (255,))
        lays.append(lay)
    return lays


def body_lines(text, width, size=34):
    """Justified lines of the body text (the last line ragged), as RGBA layers."""
    f = font("jost", 400, size)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    words, lines, cur = text.split(), [], []
    for wd in words:
        if tmp.textlength(" ".join(cur + [wd]), font=f) > width and cur:
            lines.append(cur)
            cur = [wd]
        else:
            cur.append(wd)
    lines.append(cur)
    out = []
    for i, ln in enumerate(lines):
        lay = Image.new("RGBA", (width, int(size * 1.45)), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        if i < len(lines) - 1 and len(ln) > 1:
            gaps = len(ln) - 1
            extra = (width - sum(tmp.textlength(w_, font=f) for w_ in ln)) / gaps
            x = 0
            for w_ in ln:
                d.text((x, 4), w_, font=f, fill=BODY + (255,))
                x += tmp.textlength(w_, font=f) + extra
        else:
            d.text((0, 4), " ".join(ln), font=f, fill=BODY + (255,))
        out.append(lay)
    return out


# ---------------- the reel ----------------

class Reel:
    def __init__(self, src):
        self.bg = maroon_bg()
        pap = paper().convert("RGBA")
        self.paper_slide = self.bg.copy()
        inner = Image.new("L", (W, H), 0)
        ImageDraw.Draw(inner).rectangle((40, 40, W - 40, H - 40), fill=255)
        self.paper_slide.paste(pap, (0, 0), inner)
        d = ImageDraw.Draw(self.paper_slide)
        self.paper_slide.alpha_composite(sun(150), (95, 260))
        rng = np.random.default_rng(3)
        b = buti(34)
        for x, y in ((290, 190), (720, 230), (980, 640), (130, 1120), (600, 1260), (130, 1700), (410, 1580),
                     (900, 1150)):
            self.paper_slide.alpha_composite(b, (x, y))
        self.doves = [dove(130, f) for f in np.linspace(-1, 1, 9)]
        self.cluster_l = embroidered_cluster(420, 1)
        self.cluster_r = embroidered_cluster(420, 2).transpose(Image.FLIP_LEFT_RIGHT)
        logo = Image.open(LOGO).convert("RGBA")
        self.logo = logo.resize((300, int(300 * logo.height / logo.width)), Image.LANCZOS)
        self.moods = []
        for det, box, cut, title, text in MOODS:
            frame, mask, crop = stamp_frame(unmark(Image.open(os.path.join(src, det + ".jpg"))), box)
            fig = Image.open(os.path.join(src, "cutouts", cut + ".png")).convert("RGBA")
            fh = 1420
            fw = round(fig.width * fh / fig.height)
            if fw > 565:                                   # keep the look on the right half
                fw, fh = 565, round(fig.height * 565 / fig.width)
            fig = fig.resize((fw, fh), Image.LANCZOS)
            sh = Image.new("RGBA", fig.size, (60, 34, 24, 0))
            sh.putalpha(fig.getchannel("A").filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.35)))
            self.moods.append(dict(frame=frame, mask=mask, crop=crop, fig=fig, sh=sh, title=title_layer(title),
                                   body=body_lines(text, 340)))
        self.dur = COVER_T + MOOD_T * len(MOODS) + END_T
        self.grain = [np.random.default_rng(100 + k).normal(0, 7, (H // 2, W // 2)).astype(np.float32)
                      for k in range(6)]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        self.vig = (1 - 0.32 * (((xx - W / 2) / (W * 0.7)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2))[..., None]

    def place_dove(self, im, x, y, t, k, scale=1.0):
        f = 0.5 + 0.5 * math.sin(t * 7 + k)
        dv = self.doves[int(f * (len(self.doves) - 1))]
        if scale != 1.0:
            dv = dv.resize((int(dv.width * scale), int(dv.height * scale)), Image.LANCZOS)
        im.alpha_composite(dv, (int(x), int(y + 8 * math.sin(t * 2.3 + k))))

    def cover(self, t):
        im = self.bg.copy()
        d = ImageDraw.Draw(im)
        # carved frame
        for inset, wd in ((110, 3), (126, 1)):
            d.rectangle((inset, 330 + inset - 110, W - inset, 1700 - inset + 110), outline=(120, 52, 54, 255), width=wd)
        for k in range(0, W - 260, 26):
            d.arc((130 + k, 340, 156 + k, 366), 0, 180, fill=(120, 52, 54, 255), width=2)
            d.arc((130 + k, 1664, 156 + k, 1690), 180, 360, fill=(120, 52, 54, 255), width=2)
        # embroidered flowers grow up from the bottom corners
        p = ease_out(t / 1.2)
        for cl, x in ((self.cluster_l, -40), (self.cluster_r, W - 380)):
            s = 0.6 + 0.4 * p
            c2 = cl.resize((int(420 * s), int(420 * s)), Image.LANCZOS)
            im.alpha_composite(fade(c2, p), (int(x + (420 - c2.width) / 2), int(H - 470 + (420 - c2.height))))
        # doves glide in
        a = ease_out(t / 1.8)
        self.place_dove(im, -120 + 300 * a, 560, t, 0, 0.9)
        self.place_dove(im, -160 + 240 * a, 700, t, 1, 0.75)
        self.place_dove(im, W + 40 - 270 * a, 1040, t, 2, 0.85)
        # title: letters settle in from wide spacing
        q = ease_out((t - 0.3) / 1.2)
        f = font("cinzel", 500, 82)
        for line, y in (("THE MANY", 830), ("MOODS OF A SHAADI", 930)):
            track = 26 * (1 - q)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            dd = ImageDraw.Draw(lay)
            wsum = sum(dd.textlength(c, font=f) + track for c in line) - track
            x = W / 2 - wsum / 2
            for c in line:
                dd.text((x, y), c, font=f, fill=CREAM + (255,), anchor="lm")
                x += dd.textlength(c, font=f) + track
            im.alpha_composite(fade(lay, q))
        q2 = ease((t - 1.2) / 0.6)
        if q2 > 0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            dd = ImageDraw.Draw(lay)
            dd.line([(300, 1010), (500, 1010)], fill=(150, 90, 84, 255), width=2)
            dd.line([(580, 1010), (780, 1010)], fill=(150, 90, 84, 255), width=2)
            dd.polygon([(540, 996), (556, 1010), (540, 1024), (524, 1010)], fill=(170, 106, 96, 255))
            fb = font("jost", 400, 38)
            dd.text((W / 2, 1090), "Because every wedding celebration", font=fb, fill=(226, 206, 196, 255), anchor="mm")
            dd.text((W / 2, 1142), "deserves its own beautiful ensemble.", font=fb, fill=(226, 206, 196, 255),
                    anchor="mm")
            im.alpha_composite(fade(lay, q2), (0, int(20 * (1 - q2))))
        return im

    def mood(self, i, t):
        m = self.moods[i]
        im = self.paper_slide.copy()
        self.place_dove(im, 820 + 40 * math.sin(t * 0.8), 430, t, 3 + i, 0.75)
        self.place_dove(im, 50, 1000 + 30 * math.sin(t * 0.6), t, 7 + i, 0.75)
        # detail photo grows into the stamp, with a slow zoom inside
        p = ease_out((t - 0.1) / 0.7)
        if p > 0:
            fw, fh = m["frame"].size
            z = 1.12 - 0.08 * (t / MOOD_T)
            cw, ch = m["crop"].size
            inner = m["crop"].resize((int(fw * z), int(fw * z * ch / cw)), Image.LANCZOS)
            ox, oy = (inner.width - fw) // 2, max(0, (inner.height - fh) // 2)
            photo = inner.crop((ox, oy, ox + fw, oy + fh)).convert("RGBA")
            card = m["frame"].copy()
            card.paste(photo, (0, 0), m["mask"])
            s = 0.86 + 0.14 * p
            card = card.resize((int(fw * s), int(fh * s)), Image.LANCZOS)
            sh = Image.new("RGBA", card.size, (70, 40, 30, 0))
            sh.putalpha(card.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.3 * p)))
            x, y = 100 + (fw - card.width) / 2, 500 + (fh - card.height) / 2
            im.alpha_composite(sh, (int(x + 8), int(y + 12)))
            im.alpha_composite(fade(card, p), (int(x), int(y)))
        # the model drifts in from the right (parallax: she keeps moving slowly)
        q = ease_out((t - 0.25) / 0.9)
        if q > 0:
            fig, sh = m["fig"], m["sh"]
            x = max(500, W - 35 - fig.width) + 140 * (1 - q) - 14 * (t / MOOD_T)
            y = H - fig.height + 10
            im.alpha_composite(fade(sh, q), (int(x + 20), int(y + 14)))
            im.alpha_composite(fade(fig, q), (int(x), int(y)))
        # title and body fade up line by line
        y = 1080
        for k, lay in enumerate(m["title"]):
            r = ease((t - 0.7 - 0.12 * k) / 0.45)
            if r > 0:
                im.alpha_composite(fade(lay, r), (110, int(y + 22 * (1 - r))))
            y += lay.height
        y += 18
        for k, lay in enumerate(m["body"]):
            r = ease((t - 1.0 - 0.1 * k) / 0.45)
            if r > 0:
                im.alpha_composite(fade(lay, r), (110, int(y + 16 * (1 - r))))
            y += 50
        return im

    def end(self, t):
        im = self.bg.copy()
        p = ease_out(t / 1.2)
        for cl, x in ((self.cluster_l, -40), (self.cluster_r, W - 380)):
            im.alpha_composite(fade(cl, p), (x, H - 450))
        self.place_dove(im, W - 260, 300 + 20 * math.sin(t), t, 11, 0.8)
        self.place_dove(im, 110, 420, t, 12, 0.7)
        q = ease((t - 0.1) / 0.6)
        im.alpha_composite(fade(self.logo, q), (int(W / 2 - self.logo.width / 2), 470 + int(20 * (1 - q))))
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.text((W / 2, 880), "BEGIN YOUR SHAADI STORY", font=font("cinzel", 500, 56), fill=CREAM + (255,), anchor="mm")
        r = ease((t - 0.5) / 0.6)
        im.alpha_composite(fade(lay, r), (0, int(20 * (1 - r))))
        r = ease_out((t - 1.0) / 0.7)
        if r > 0:
            card = Image.new("RGBA", (820, 330), (0, 0, 0, 0))
            cd = ImageDraw.Draw(card)
            cd.rectangle((0, 0, 819, 329), fill=(244, 236, 222, 255))
            cd.rectangle((12, 12, 807, 317), outline=(176, 130, 100, 255), width=2)
            cd.text((410, 62), "NEW HERE?", font=font("cinzel", 500, 34), fill=INK + (255,), anchor="mm")
            cd.text((410, 128), "FLAT 10% OFF", font=font("cinzel", 600, 66), fill=MAROON + (255,), anchor="mm")
            cd.text((410, 200), "on your first order with code", font=font("jost", 400, 34), fill=BODY + (255,),
                    anchor="mm")
            cd.text((410, 256), "WELCOME10", font=font("cinzel", 600, 50), fill=INK + (255,), anchor="mm")
            fj = font("jost", 400, 26)
            fr = ImageFont.truetype(RUPEE, 22)
            parts = [("(on orders above ", fj), ("₹", fr), ("999)", fj)]
            tw = sum(cd.textlength(s_, font=f_) for s_, f_ in parts)
            x = 410 - tw / 2
            for s_, f_ in parts:
                cd.text((x, 300), s_, font=f_, fill=BODY + (255,), anchor="lm")
                x += cd.textlength(s_, font=f_)
            s = 0.9 + 0.1 * r
            card = card.resize((int(820 * s), int(330 * s)), Image.LANCZOS)
            im.alpha_composite(fade(card, r), (int(W / 2 - card.width / 2), int(1160 - card.height / 2)))
        r = ease((t - 1.8) / 0.6)
        if r > 0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            d.text((W / 2, 1420), "Shop now at", font=font("jost", 400, 36), fill=(226, 206, 196, 255), anchor="mm")
            d.text((W / 2, 1478), "www.kalakaricreations.com", font=font("cinzel", 500, 44), fill=CREAM + (255,),
                   anchor="mm")
            im.alpha_composite(fade(lay, r))
        return im

    def scene(self, t):
        if t < COVER_T:
            return self.cover(t), t, COVER_T
        t2 = t - COVER_T
        i = int(t2 // MOOD_T)
        if i < len(MOODS):
            return self.mood(i, t2 - i * MOOD_T), t2 - i * MOOD_T, MOOD_T
        return self.end(t2 - len(MOODS) * MOOD_T), t2 - len(MOODS) * MOOD_T, END_T

    def frame(self, t):
        img, lt, dur = self.scene(t)
        img = self.push(img.convert("RGB"), 1 + 0.045 * lt / dur)
        cuts = [COVER_T + MOOD_T * k for k in range(len(MOODS) + 1)]
        for c in cuts:
            if c <= t < c + XF:                          # zoom-dissolve from the last frame of the previous scene
                a = ease((t - c) / XF)
                prev, plt, pdur = self.scene(c - 1 / FPS)
                prev = self.push(prev.convert("RGB"), (1 + 0.045 * plt / pdur) * (1 + 0.06 * a))
                img = Image.blend(prev, img, a)
        a = np.asarray(img, np.float32)
        for c in cuts:                                   # a warm light leak sweeping across each cut
            d = t - c
            if -0.25 < d < 0.45:
                k = math.exp(-((d - 0.05) / 0.2) ** 2)
                xx = np.linspace(0, 1, W)[None, :]
                yy = np.linspace(0, 1, H)[:, None]
                cx = 0.1 + 1.2 * (d + 0.25) / 0.7
                leak = np.exp(-(((xx - cx) / 0.35) ** 2 + ((yy - 0.35) / 0.6) ** 2)) * k
                a = a + leak[..., None] * np.array([110, 60, 20], np.float32)
        g = self.grain[int(t * FPS) % len(self.grain)]
        g = np.repeat(np.repeat(g, 2, 0), 2, 1)
        a = a * self.vig + g[..., None]
        return Image.fromarray(a.clip(0, 255).astype(np.uint8))

    @staticmethod
    def push(img, z):
        w, h = int(W * z), int(H * z)
        return img.resize((w, h), Image.BILINEAR).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H))


def main():
    args = sys.argv[1:]
    preview = None
    if "--preview" in args:
        k = args.index("--preview")
        preview, args = args[k + 1:k + 3], args[:k]
    src, out = args
    r = Reel(src)
    if preview:
        d, ts = preview
        for t in map(float, ts.split(",")):
            r.frame(t).resize((360, 640), Image.LANCZOS).save(os.path.join(d, f"ms_{t:05.2f}.png"))
        return
    tmp = tempfile.mkdtemp()
    try:
        n = int(r.dur * FPS)
        for k in range(n):
            r.frame(k / FPS).save(os.path.join(tmp, f"{k:04d}.png"), compress_level=1)
        af = f"volume=0.42,afade=t=in:st=0:d=0.3,afade=t=out:st={r.dur - 2.2:.2f}:d=2.2"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i",
                        os.path.join(tmp, "%04d.png"), "-i", MUSIC, "-map", "0:v", "-map", "1:a", "-af", af,
                        "-c:v", "libx264", "-preset", "slow", "-b:v", "9M", "-maxrate", "11M", "-bufsize", "18M",
                        "-tune", "grain", "-pix_fmt", "yuv420p", "-c:a", "aac",
                        "-b:a", "192k", "-t", f"{r.dur:.2f}", "-movflags", "+faststart", out], check=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(out)


if __name__ == "__main__":
    main()
