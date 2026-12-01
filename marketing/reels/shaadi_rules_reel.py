#!/usr/bin/env python3
"""~20 s 9:16 "Shaadi Season: rules you need to know" reel for Kala Kari's 3-piece suits, in the style of the
reference carousel (cream textured paper, flat illustrated lotus and marigold-style flowers behind cut-out models,
burnt-orange heavy sans type with italic accent words, light spaced caps sublines, a small wordmark at the
bottom), with soft original music.

Scenes (30 fps):
  cover  0.0-3.0 s  the Cream Jamdani Silk suit (zari dupatta) photo with a slow push-in, marigold strings swaying at the top,
                    "SHAADI SEASON" popping in, "RULES YOU NEED TO KNOW!" sliding up, two dhols swinging in
  rules  5 x 2.6 s  paper slide: the flowers bloom open behind the model (scale + turn), the model rises in,
                    the headline appears line by line, then the subline; marigold petals drift down
  end    4.0 s      haldi bowl illustration, "YOUR WEDDING, YOUR STORY, YOUR STYLE.", the WELCOME10 offer and website
Scenes change with a soft cross-dissolve plus a gentle zoom.

Usage:
    python3 shaadi_rules_reel.py <photo-dir> <out.mp4> [--preview dir t1,t2,...]   (times in seconds)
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
sys.path.insert(0, HERE)
import music as M  # noqa: E402

W, H = 1080, 1920
FPS = 30
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/-home-user-kala-kari-creations/"
                       "b594b16c-4df2-59b6-99e4-9ab0ec789fa6/scratchpad/fonts")
LOGO = os.path.join(HERE, "..", "..", "brand", "logo", "kalakari-logo-horizontal-maroon-flat.png")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MUSIC = os.path.join(HERE, "music", "happy-indian-fusion.mp3")    # background track chosen by the brand
ORANGE = (196, 98, 36)
ORANGE_SOFT = (172, 104, 52)
PAPER = (240, 234, 222)

# each rule: cutout, model side, headline lines (words in *stars* are italic), subline, flower layout
RULES = [
    ("1-dusty-pink-chanderi", "L", ["YOUR", "*SHAADI*", "LOOK,", "YOUR", "RULES."],
     ["WHO SAID YOU", "HAVE TO FOLLOW", "THE USUAL?"]),
    ("2-beige-chanderi", "R", ["*RED* IS", "BEAUTIFUL,", "BUT SO", "IS EVERY", "COLOUR", "THAT", "FEELS LIKE", "YOU."], []),
    ("3-maroon-striped-jaipuri", "L", ["DON'T", "DRESS TO", "*FIT* THE", "OCCASION."],
     ["DRESS TO MAKE IT", "YOUR OCCASION"]),
    ("4-indigo-dabu", "R", ["TRADITION", "HAS", "NO *RULES.*"], ["GIVE YOUR FAV", "CLASSICS A MODERN-", "DAY TWIST"]),
    ("5-rich-brown-bandhani", "L", ["BECAUSE THE", "BEST-DRESSED", "ISN'T ALWAYS", "THE MOST", "DRESSED-UP.",
                                     "IT'S THE ONE", "WHO OWNS", "THEIR LOOK."], []),
]
COVER_T, RULE_T, END_T, XF = 3.0, 2.6, 4.2, 0.4      # seconds; XF = cross-dissolve length


def font(fam, w, size, style="normal"):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-{style}.woff2"), size)


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def back_out(t, s=1.6):
    t = min(1.0, max(0.0, t)) - 1
    return 1 + t * t * ((s + 1) * t + s)


# ---------------- paper and illustrations ----------------

def paper():
    rng = np.random.default_rng(3)
    a = np.ones((H, W, 3), np.float32) * np.array(PAPER, np.float32)
    grain = rng.normal(0, 1, (H, W)).astype(np.float32)
    grain = np.asarray(Image.fromarray(((grain * 18) + 128).clip(0, 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(0.8)), np.float32) - 128
    blot = np.asarray(Image.fromarray((rng.random((H // 60, W // 60)) * 255).astype(np.uint8)).resize(
        (W, H), Image.BICUBIC), np.float32) / 255 - 0.5
    a += grain[..., None] * 0.55 + blot[..., None] * 6
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def lotus(size=520, seed=1):
    """Flat illustrated lotus: a fan of pointed petals in peach, coral and orange with darker vein strokes,
    a leaf at the base, and stamen stalks with round yellow-orange heads."""
    S = size * 2
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = S * 0.5, S * 0.72
    rng = np.random.default_rng(seed)
    # stamens behind
    for k, ang in enumerate((-115, -100, -82, -66)):
        a = math.radians(ang)
        L = S * rng.uniform(0.36, 0.46)
        ex, ey = cx + L * math.cos(a), cy + L * math.sin(a)
        d.line([(cx, cy - S * 0.1), (ex, ey)], fill=(214, 150, 60, 255), width=int(S * 0.012))
        r = S * 0.035
        d.ellipse((ex - r, ey - r * 1.3, ex + r, ey + r * 1.3), fill=(236, 168, 52, 255),
                  outline=(190, 112, 40, 255), width=4)
    petals = [(-150, 0.42, (240, 166, 136)), (-30, 0.42, (240, 166, 136)), (-130, 0.48, (233, 132, 96)),
              (-50, 0.48, (233, 132, 96)), (-110, 0.52, (244, 178, 150)), (-70, 0.52, (244, 178, 150)),
              (-90, 0.50, (236, 160, 70))]
    for ang, L, col in petals:
        a = math.radians(ang)
        L *= S
        w = L * 0.30
        pts = []
        for j in range(25):
            t = j / 24
            pts.append((L * t, w * math.sin(math.pi * t) ** 0.85 * (1 - 0.35 * t)))
        c, s_ = math.cos(a), math.sin(a)
        poly = [(cx + x * c - y * s_, cy + x * s_ + y * c) for x, y in pts]
        poly += [(cx + x * c + y * s_, cy + x * s_ - y * c) for x, y in reversed(pts)]
        d.polygon(poly, fill=col + (255,))
        dark = tuple(int(v * 0.78) for v in col) + (255,)
        d.line(poly + [poly[0]], fill=dark, width=5)
        for q in (-0.12, 0.0, 0.12):                     # veins
            d.line([(cx, cy), (cx + 0.75 * L * math.cos(a + q), cy + 0.75 * L * math.sin(a + q))], fill=dark, width=3)
    # leaves at the base
    for ang, col in ((150, (122, 150, 92)), (30, (138, 166, 100))):
        a = math.radians(ang)
        L, w = S * 0.30, S * 0.08
        pts = [(L * j / 20, w * math.sin(math.pi * j / 20)) for j in range(21)]
        c, s_ = math.cos(a), math.sin(a)
        poly = [(cx + x * c - y * s_, cy + x * s_ + y * c) for x, y in pts]
        poly += [(cx + x * c + y * s_, cy + x * s_ - y * c) for x, y in reversed(pts)]
        d.polygon(poly, fill=col + (255,), outline=(90, 112, 66, 255))
    return im.resize((size, size), Image.LANCZOS)


def sunflower(size=380, seed=2):
    """Flat illustrated yellow-ochre flower seen from the side: rounded petals with darker stripes."""
    S = size * 2
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = S / 2, S / 2
    for ring, (R, col, n) in enumerate(((0.46, (236, 166, 48), 11), (0.32, (244, 190, 70), 9))):
        for k in range(n):
            a = 2 * math.pi * k / n + ring * 0.3
            L, w = S * R, S * R * 0.36
            pts = [(L * j / 20, w * math.sin(math.pi * j / 20) ** 0.7) for j in range(21)]
            c, s_ = math.cos(a), math.sin(a)
            poly = [(cx + x * c - y * s_, cy + x * s_ + y * c) for x, y in pts]
            poly += [(cx + x * c + y * s_, cy + x * s_ - y * c) for x, y in reversed(pts)]
            d.polygon(poly, fill=col + (255,), outline=(150, 86, 24, 255), width=5)
            for q in (-0.06, 0.06):
                d.line([(cx + L * 0.25 * math.cos(a + q), cy + L * 0.25 * math.sin(a + q)),
                        (cx + L * 0.85 * math.cos(a + q), cy + L * 0.85 * math.sin(a + q))],
                       fill=(176, 100, 28, 255), width=5)
    d.ellipse((cx - S * 0.1, cy - S * 0.1, cx + S * 0.1, cy + S * 0.1), fill=(170, 92, 30, 255))
    return im.resize((size, size), Image.LANCZOS)


def marigold(d, x, y, r, col=(240, 134, 30)):
    for ring, rr in ((0, 1.0), (1, 0.65)):
        n = 10 - ring * 3
        for k in range(n):
            a = 2 * math.pi * k / n + ring * 0.4
            px, py = x + r * rr * 0.55 * math.cos(a), y + r * rr * 0.55 * math.sin(a)
            pr = r * 0.38 * rr + 2
            d.ellipse((px - pr, py - pr, px + pr, py + pr), fill=tuple(int(c * (1 - 0.06 * ring)) for c in col) + (255,))
    d.ellipse((x - r * 0.2, y - r * 0.2, x + r * 0.2, y + r * 0.2), fill=(200, 96, 20, 255))


def haldi_bowl(size=620):
    """Brass bowl of haldi paste with a pestle on a banana leaf, with coconuts, turmeric, marigolds and jasmine."""
    S = size * 2
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = S * 0.5, S * 0.56
    # banana leaf
    d.ellipse((S * 0.06, cy + S * 0.04, S * 0.94, cy + S * 0.2), fill=(92, 150, 60, 255))
    d.line([(S * 0.08, cy + S * 0.12), (S * 0.92, cy + S * 0.12)], fill=(70, 120, 46, 255), width=6)
    # coconuts
    for x in (0.22, 0.78):
        d.ellipse((S * x - S * 0.12, cy - S * 0.08, S * x + S * 0.12, cy + S * 0.14), fill=(126, 74, 40, 255),
                  outline=(90, 50, 26, 255), width=6)
    d.ellipse((S * 0.70, cy - S * 0.02, S * 0.86, cy + S * 0.15), fill=(250, 246, 236, 255),
              outline=(126, 74, 40, 255), width=10)
    # pestle
    d.line([(S * 0.55, cy - S * 0.05), (S * 0.66, cy - S * 0.36)], fill=(196, 150, 60, 255), width=int(S * 0.04))
    d.ellipse((S * 0.63, cy - S * 0.40, S * 0.69, cy - S * 0.33), fill=(214, 168, 70, 255))
    # bowl
    d.chord((S * 0.27, cy - S * 0.26, S * 0.73, cy + S * 0.14), 0, 180, fill=(214, 162, 64, 255),
            outline=(160, 110, 36, 255), width=8)
    d.ellipse((S * 0.27, cy - S * 0.10, S * 0.73, cy - S * 0.02), fill=(244, 190, 40, 255),
              outline=(160, 110, 36, 255), width=8)
    d.ellipse((S * 0.33, cy - S * 0.13, S * 0.62, cy - S * 0.04), fill=(250, 206, 60, 255))
    for k in range(5):                                     # engraved band
        x = S * (0.33 + 0.08 * k)
        d.arc((x - 20, cy + S * 0.02, x + 20, cy + S * 0.07), 0, 180, fill=(170, 120, 40, 255), width=5)
    # marigolds, turmeric, jasmine, petals
    for x, y in ((0.36, 0.15), (0.50, 0.17), (0.62, 0.15), (0.30, 0.12)):
        marigold(d, S * x, cy + S * y, S * 0.04)
    for x in (0.42, 0.56):
        d.rounded_rectangle((S * x, cy + S * 0.13, S * x + S * 0.08, cy + S * 0.16), radius=10, fill=(214, 130, 40, 255))
    for x, y in ((0.27, 0.16), (0.68, 0.17)):
        for k in range(5):
            a = 2 * math.pi * k / 5
            d.ellipse((S * x + 16 * math.cos(a) - 10, cy + S * y + 16 * math.sin(a) - 10,
                       S * x + 16 * math.cos(a) + 10, cy + S * y + 16 * math.sin(a) + 10), fill=(255, 255, 255, 255))
    rng = np.random.default_rng(4)
    for _ in range(12):
        x, y = rng.uniform(0.15, 0.85), rng.uniform(0.25, 0.3)
        d.ellipse((S * x - 9, cy + S * y - 6, S * x + 9, cy + S * y + 6),
                  fill=[(220, 50, 40), (240, 140, 30)][rng.integers(2)] + (255,))
    return im.resize((size, size), Image.LANCZOS)


def dhol(w=170, h=140, flip=False):
    S = 2
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = w * S * 0.1, h * S * 0.2, w * S * 0.9, h * S * 0.8
    d.rounded_rectangle((x0, y0, x1, y1), radius=(y1 - y0) * 0.45, fill=(226, 150, 60, 255))
    for k, c in enumerate([(220, 60, 60), (60, 150, 70), (240, 200, 60), (60, 120, 200)]):
        xx = x0 + (x1 - x0) * (0.3 + 0.12 * k)
        d.rectangle((xx, y0 + 4, xx + 12, y1 - 4), fill=c + (255,))
    for k in range(6):
        ya, yb = y0 + (y1 - y0) * k / 6, y0 + (y1 - y0) * (k + 1) / 6
        d.line([(x0 + 14, ya), (x1 - 14, yb)], fill=(250, 230, 160, 255), width=4)
    d.ellipse((x1 - w * S * 0.14, y0 - 4, x1 + w * S * 0.06, y1 + 4), fill=(246, 232, 210, 255),
              outline=(90, 60, 40, 255), width=6)
    im = im.resize((w, h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im


# ---------------- type ----------------

def headline(lines, size, align, color=ORANGE):
    """Heavy sans headline; *word* is set in the italic face. Returns an RGBA layer per line."""
    fn, fi = font("poppins", 800, size), font("poppins", 800, size, "italic")
    out = []
    for ln in lines:
        parts = []
        for wd in ln.split(" "):
            it = "*" in wd
            parts.append((wd.replace("*", ""), fi if it else fn))
        widths = []
        tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
        for k, (wd, f) in enumerate(parts):
            widths.append(tmp.textlength(wd + (" " if k < len(parts) - 1 else ""), font=f))
        tw = int(sum(widths)) + 10
        lay = Image.new("RGBA", (tw, int(size * 1.25)), (0, 0, 0, 0))
        dd = ImageDraw.Draw(lay)
        x = 0
        for (wd, f), w in zip(parts, widths):
            dd.text((x, size * 0.05), wd, font=f, fill=color + (255,))
            x += w
        out.append(lay)
    return out


def subline(lines, size=34):
    f = font("jost", 400, size)
    out = []
    for ln in lines:
        tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
        tw = int(sum(tmp.textlength(c, font=f) + 3 for c in ln)) + 4
        lay = Image.new("RGBA", (tw, int(size * 1.4)), (0, 0, 0, 0))
        dd = ImageDraw.Draw(lay)
        x = 0
        for c in ln:
            dd.text((x, 2), c, font=f, fill=ORANGE_SOFT + (255,))
            x += dd.textlength(c, font=f) + 3
        out.append(lay)
    return out


def fade(lay, a):
    if a >= 1:
        return lay
    l2 = lay.copy()
    l2.putalpha(l2.getchannel("A").point(lambda v: int(v * max(0.0, a))))
    return l2


# ---------------- scenes ----------------

class Reel:
    def __init__(self, src):
        self.src = src
        self.paper = paper()
        self.lotus = lotus(560)
        self.sun = sunflower(400)
        logo = Image.open(LOGO).convert("RGBA")
        self.logo = logo.resize((300, int(300 * logo.height / logo.width)), Image.LANCZOS)
        self.figs = [Image.open(os.path.join(src, "cutouts", r[0] + ".png")).convert("RGBA") for r in RULES]
        cov = Image.open(os.path.join(src, "0-cover-cream-jamdani-zari.jpg")).convert("RGB")
        import cv2                                          # inpaint the generator's sparkle mark (bottom right)
        a = cv2.cvtColor(np.asarray(cov), cv2.COLOR_RGB2BGR)
        ch, cw = a.shape[:2]
        m = np.zeros((ch, cw), np.uint8)
        r = int(cw * 0.05)
        cx_, cy_ = int(cw * 0.935), int(ch * 0.962)
        m[cy_ - r:cy_ + r, cx_ - r:cx_ + r] = 255
        cov = Image.fromarray(cv2.cvtColor(cv2.inpaint(a, m, 21, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))
        s = H / cov.height * 1.02
        cov = cov.resize((round(cov.width * s), round(cov.height * s)), Image.LANCZOS)
        x = (cov.width - W) // 2
        self.cover = cov.crop((x, 0, x + W, H))
        self.dhol_l, self.dhol_r = dhol(), dhol(flip=True)
        self.bowl = haldi_bowl(600)
        self.rng = np.random.default_rng(9)
        self.petals = [(self.rng.uniform(0, W), self.rng.uniform(-H, H), self.rng.uniform(10, 18),
                        self.rng.uniform(40, 90), self.rng.uniform(0, 6.28), [(232, 70, 50), (240, 140, 30),
                                                                               (236, 110, 90)][k % 3])
                       for k in range(14)]
        self.layout, self.texts = [], []
        for i, (_, side, head, sub) in enumerate(RULES):
            fig = self.figs[i]
            wide = fig.width / fig.height > 0.6
            fh = 700 if wide else 1080
            fw = round(fig.width * fh / fig.height)
            L = side == "L"
            fcx = W * (0.31 if L else 0.69) if not wide else W * 0.28
            fig = fig.resize((fw, fh), Image.LANCZOS)
            # free side for the type, with a gap from the model
            x0, x1 = (fcx + fw / 2 + 24, W - 60) if L else (60, fcx - fw / 2 - 24)
            avail = x1 - x0
            size = 90 if len(head) <= 5 else 76
            while True:
                hs = headline(head, size, side)
                if max(l.width for l in hs) <= avail and sum(int(l.height * 0.86) for l in hs) <= 760:
                    break
                size -= 2
            self.figs[i] = fig
            self.layout.append((fcx, x0, x1))
            self.texts.append((hs, subline(sub, 32 if avail > 380 else 26)))
        self.dur = COVER_T + RULE_T * len(RULES) + END_T

    def petals_layer(self, t, alpha=200):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for x, y, r, v, ph, col in self.petals:
            yy = (y + v * t * 3) % (H + 200) - 100
            xx = x + 30 * math.sin(t * 1.3 + ph)
            a = t * 2 + ph
            pts = [(xx + r * math.cos(a + q) * (1 if k % 2 == 0 else 0.45), yy + r * math.sin(a + q) *
                    (1 if k % 2 == 0 else 0.45)) for k, q in enumerate(np.linspace(0, 2 * math.pi, 9)[:-1])]
            d.polygon(pts, fill=col + (alpha,))
        return lay.filter(ImageFilter.GaussianBlur(0.8))

    def scene_cover(self, t):
        z = 1 + 0.05 * (t / COVER_T)
        w, h = int(W * z), int(H * z)
        im = self.cover.resize((w, h), Image.BILINEAR).crop(((w - W) // 2, (h - H) // 3, (w - W) // 2 + W,
                                                             (h - H) // 3 + H)).convert("RGBA")
        # soft darkening at the bottom for the title
        g = np.zeros((H, W), np.float32)
        g[:] = np.clip((np.arange(H)[:, None] - H * 0.45) / (H * 0.5), 0, 1) * 0.55
        sh = Image.new("RGBA", (W, H), (30, 14, 8, 0))
        sh.putalpha(Image.fromarray((g * 255).astype(np.uint8)))
        im.alpha_composite(sh)
        d = ImageDraw.Draw(im)
        for gx in (150, W - 150):                          # marigold strings swaying from the top
            sway = 10 * math.sin(t * 2.2 + gx)
            for k in range(14):
                marigold(d, gx + sway * k / 14, 20 + k * 30, 15)
            d.polygon([(gx + sway - 18, 470), (gx + sway + 18, 470), (gx + sway, 430)], fill=(250, 240, 220, 255))
        a = back_out((t - 0.35) / 0.5)
        if t > 0.35:
            f = font("poppins", 800, 150)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            dd = ImageDraw.Draw(lay)
            for txt, y in (("SHAADI", 1240), ("SEASON", 1400)):
                dd.text((W / 2 + 4, y + 6), txt, font=f, fill=(40, 20, 0, 160), anchor="mm")
                dd.text((W / 2, y), txt, font=f, fill=(232, 240, 104, 255), anchor="mm")
            s = max(0.01, a)
            lay = lay.resize((int(W * s), int(H * s)), Image.BILINEAR)
            im.alpha_composite(fade(lay, min(1, (t - 0.35) / 0.25)), (int((W - lay.width) / 2),
                                                                        int(1320 - 1320 * s)))
        if t > 0.9:
            p = ease((t - 0.9) / 0.5)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).text((W / 2, 1545 + 40 * (1 - p)), "RULES YOU NEED TO KNOW!",
                                     font=font("oswald", 500, 92), fill=(255, 255, 255, 255), anchor="mm")
            im.alpha_composite(fade(lay, p))
        if t > 0.6:
            p = back_out((t - 0.6) / 0.5)
            for img, x, sgn in ((self.dhol_l, 95, 1), (self.dhol_r, W - 95 - 170, -1)):
                rot = sgn * (8 * math.sin(t * 5))
                dh = img.rotate(rot, resample=Image.BICUBIC, expand=True)
                s = max(0.05, p)
                dh = dh.resize((max(1, int(dh.width * s)), max(1, int(dh.height * s))), Image.BILINEAR)
                im.alpha_composite(dh, (int(x + 85 - dh.width / 2), int(1320 - dh.height / 2)))
        return im

    def scene_rule(self, i, t):
        _, side, head, sub = RULES[i]
        im = self.paper.copy().convert("RGBA")
        L = side == "L"                                     # model on the left, text on the right
        fig = self.figs[i]
        fh = fig.height
        fcx, tx0, tx1 = self.layout[i]
        fbot = 1580
        # flowers bloom behind the model
        for k, (fl, ox, oy, delay, spin) in enumerate(((self.lotus, 0.17 if L else -0.17, -0.30, 0.0, 22),
                                                       (self.sun, -0.20 if L else 0.20, 0.02, 0.15, -30))):
            p = back_out((t - delay) / 0.7)
            if p <= 0:
                continue
            s = 0.2 + 0.8 * p
            ang = spin * (1 - min(1, p)) + 3 * math.sin(t * 1.5 + k)
            f2 = fl.rotate(ang, resample=Image.BICUBIC, expand=True)
            f2 = f2.resize((max(1, int(f2.width * s)), max(1, int(f2.height * s))), Image.BILINEAR)
            cx = fcx + W * ox
            cy = fbot - fh * 0.55 + H * oy * 0.6
            im.alpha_composite(fade(f2, min(1, (t - delay) / 0.3)), (int(cx - f2.width / 2), int(cy - f2.height / 2)))
        # the model rises in
        p = ease((t - 0.2) / 0.6)
        if p > 0:
            im.alpha_composite(fade(fig, p), (int(fcx - fig.width / 2), int(fbot - fig.height + 60 * (1 - p))))
        # headline, line by line
        heads, subs = self.texts[i]
        pitch = int(heads[0].height * 0.86)
        block = pitch * len(heads) + (24 + 44 * len(subs) if subs else 0)
        y = 960 - block / 2
        for k, lay in enumerate(heads + subs):
            st = 0.55 + 0.12 * k
            p = ease((t - st) / 0.35)
            if p > 0:
                x = (tx1 - lay.width) if L else tx0
                im.alpha_composite(fade(lay, p), (int(x), int(y + 30 * (1 - p))))
            y += pitch if k < len(heads) else 44
            if k == len(heads) - 1:
                y += 24
        im.alpha_composite(self.logo, (int(W / 2 - self.logo.width / 2), 1700))
        im.alpha_composite(self.petals_layer(t + i * 3, 150))
        return im

    def scene_end(self, t):
        im = self.paper.copy().convert("RGBA")
        d = ImageDraw.Draw(im)
        d.rectangle((26, 26, W - 26, H - 26), outline=ORANGE + (255,), width=5)
        p = back_out(t / 0.6)
        if p > 0:
            b = self.bowl.resize((max(1, int(600 * p)), max(1, int(600 * p))), Image.BILINEAR)
            im.alpha_composite(b, (int(W / 2 - b.width / 2), int(560 - b.height / 2 + 6 * math.sin(t * 3))))
        lines = headline(["YOUR *WEDDING,*", "YOUR *STORY*, YOUR", "*STYLE.*"], 80, "C")
        y = 900
        for k, lay in enumerate(lines):
            q = ease((t - 0.4 - 0.15 * k) / 0.35)
            if q > 0:
                im.alpha_composite(fade(lay, q), (int(W / 2 - lay.width / 2), int(y + 30 * (1 - q))))
            y += 96
        for k, ln in enumerate(subline(["(SAVE THIS LITTLE NOTE FOR", "YOUR SHAADI MOODBOARD)"], 34)):
            q = ease((t - 1.0) / 0.4)
            if q > 0:
                im.alpha_composite(fade(ln, q), (int(W / 2 - ln.width / 2), 1205 + 48 * k))
        q = back_out((t - 1.5) / 0.5)
        if q > 0:
            card = Image.new("RGBA", (860, 250), (0, 0, 0, 0))
            cd = ImageDraw.Draw(card)
            cd.rounded_rectangle((0, 0, 859, 249), radius=24, fill=ORANGE + (255,))
            cd.rounded_rectangle((10, 10, 849, 239), radius=18, outline=(250, 224, 190, 255), width=2)
            cd.text((430, 52), "NEW HERE?  FLAT 10% OFF", font=font("poppins", 800, 48), fill=(255, 246, 232, 255),
                    anchor="mm")
            cd.text((430, 120), "USE CODE: WELCOME10", font=font("poppins", 700, 44), fill=(250, 226, 120, 255),
                    anchor="mm")
            fj = font("jost", 500, 32)
            fr = ImageFont.truetype(RUPEE, 26)
            parts = [("on your first order above ", fj), ("₹", fr), ("999", fj)]
            tw = sum(cd.textlength(s_, font=f_) for s_, f_ in parts)
            x = 430 - tw / 2
            for s_, f_ in parts:
                cd.text((x, 190), s_, font=f_, fill=(255, 240, 220, 255), anchor="lm")
                x += cd.textlength(s_, font=f_)
            s = max(0.05, q)
            card = card.resize((max(1, int(860 * s)), max(1, int(250 * s))), Image.BILINEAR)
            im.alpha_composite(card, (int(W / 2 - card.width / 2), int(1450 - card.height / 2)))
        q = ease((t - 2.0) / 0.4)
        if q > 0:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).text((W / 2, 1640), "Shop now: kalakaricreations.com", font=font("jost", 500, 44),
                                     fill=ORANGE + (255,), anchor="mm")
            im.alpha_composite(fade(lay, q))
            im.alpha_composite(fade(self.logo, q), (int(W / 2 - self.logo.width / 2), 1715))
        im.alpha_composite(self.petals_layer(t + 20, 140))
        return im

    def scene_at(self, t):
        if t < COVER_T:
            return self.scene_cover(t)
        t2 = t - COVER_T
        i = int(t2 // RULE_T)
        if i < len(RULES):
            return self.scene_rule(i, t2 - i * RULE_T)
        return self.scene_end(t2 - len(RULES) * RULE_T)

    def frame(self, t):
        """The scene at t, cross-dissolved (with a slight zoom) from the previous scene near each cut."""
        cuts = [COVER_T + RULE_T * k for k in range(len(RULES) + 1)]
        img = self.scene_at(t).convert("RGB")
        for c in cuts:
            if c <= t < c + XF:
                a = ease((t - c) / XF)
                prev = self.scene_at(c - 0.001 - (t - c) * 0).convert("RGB")
                z = 1 + 0.04 * a
                prev = prev.resize((int(W * z), int(H * z)), Image.BILINEAR).crop(
                    (int(W * (z - 1) / 2), int(H * (z - 1) / 2), int(W * (z - 1) / 2) + W, int(H * (z - 1) / 2) + H))
                img = Image.blend(prev, img, a)
        return img


def felt_piano(f, dur=3.0):
    """A soft felt-piano note: a few gently detuned partials with a quick attack and a long, muffled decay."""
    n = int(dur * M.SR)
    t = np.arange(n) / M.SR
    x = sum(a * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k)) * np.exp(-t * (1.2 + 0.9 * k))
            for k, a in ((1, 1.0), (2, 0.35), (3, 0.12), (4, 0.05)))
    return x * M.env(n, 0.008, 0.4)


def flute(f, dur):
    """A breathy, flute-like tone with slow vibrato that swells in and out."""
    n = int(dur * M.SR)
    t = np.arange(n) / M.SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(t / 0.6, 1)
    ph = 2 * np.pi * f * np.cumsum(vib) / M.SR
    x = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.05 * np.sin(3 * ph)
    x += np.random.default_rng(int(f)).normal(0, 0.03, n)          # breath
    return x * M.env(n, dur * 0.35, dur * 0.4)


def write_music(path, seconds):
    """Soft original track in G major at 66 bpm: felt-piano arpeggios over a warm pad, with a gentle bansuri-like
    flute melody in the middle. No samples; royalty-free."""
    import wave
    SR, beat = M.SR, 60 / 66
    n = int((seconds + 3) * SR)
    piano, pad, mel = np.zeros(n), np.zeros(n), np.zeros(n)
    G3 = 196.0
    hzg = lambda s_: G3 * 2 ** (s_ / 12)
    # I - vi - IV - V (G, Em, C, D), one bar each, as rolling arpeggios
    chords = [[0, 4, 7, 12, 16], [-3, 4, 9, 12, 16], [-7, 5, 9, 12, 17], [-5, 2, 7, 11, 14]]
    t, k = 0.0, 0
    while t < seconds + 1:
        ch = chords[k % 4]
        for j, st in enumerate([0, 1, 2, 3, 4, 3, 2, 1]):
            M.add(piano, felt_piano(hzg(ch[st])) * (0.9 if j == 0 else 0.6), t + j * beat / 2)
        for s_ in ch[:3]:
            M.add(pad, M.pad_note(hzg(s_ - 12), beat * 4 + 1.5), t)
        t += beat * 4
        k += 1
    # flute melody: two short pentatonic phrases (G A B D E)
    phrase = [(14, 1.5), (16, 0.5), (19, 2), (16, 1), (14, 1), (11, 2), (9, 1.5), (11, 0.5), (14, 3),
              (16, 1.5), (19, 0.5), (21, 2), (19, 1), (16, 1), (14, 2), (11, 1), (14, 3)]
    t = beat * 8
    for s_, d_ in phrase:
        if t > seconds - 2:
            break
        M.add(mel, flute(hzg(s_), d_ * beat + 0.3) * 0.5, t)
        t += d_ * beat
    mix = 0.55 * M.lowpass(piano, 3000) + 0.35 * M.lowpass(pad, 1200) + 0.35 * M.lowpass(mel, 4000)
    mix = M.reverb(mix, seconds=2.8, mix=0.35, seed=5)[: int(seconds * SR)]
    mix *= M.env(len(mix), 1.0, 2.5)
    mix *= 10 ** (-3 / 20) / (np.max(np.abs(mix)) + 1e-9)
    d = int(0.012 * SR)
    right = np.concatenate([np.zeros(d), mix[:-d]]) * 0.95 + mix * 0.05
    pcm = (np.stack([mix, right], axis=1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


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
            r.frame(t).resize((360, 640), Image.LANCZOS).save(os.path.join(d, f"sr_{t:05.2f}.png"))
        return
    tmp = tempfile.mkdtemp()
    try:
        n = int(r.dur * FPS)
        for k in range(n):
            r.frame(k / FPS).save(os.path.join(tmp, f"{k:04d}.png"), compress_level=1)
        if os.path.exists(MUSIC):                          # the chosen track: skip its silent first second,
            audio_in = ["-ss", "1.0", "-i", MUSIC]          # soften it and fade it out at the end
            af = f"volume=0.55,afade=t=in:st=0:d=0.6,afade=t=out:st={r.dur - 2:.2f}:d=2.0"
        else:
            wav = os.path.join(tmp, "music.wav")
            write_music(wav, r.dur)
            audio_in, af = ["-i", wav], "anull"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i",
                        os.path.join(tmp, "%04d.png")] + audio_in +
                       ["-map", "0:v", "-map", "1:a", "-af", af, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{r.dur:.2f}",
                        "-movflags", "+faststart", out], check=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(out)


if __name__ == "__main__":
    main()
