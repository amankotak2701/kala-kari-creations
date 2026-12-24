"""'Choose your pink for the season' reel (9:16).

A blush-toned shop carousel: 8 pink pieces from the newest collection swipe in on every 4th beat.
The centre card's heart pops "liked" as it lands, and its name, price and size fade in underneath.
At the music break the gold KK monogram spins in, turns into the full logo, and the reel ends
on "The Pink Edit" with the website.

Music: the audio from the reference reel (music/choose-your-colour.wav).
Usage: python3 choose_pink_reel.py OUT.mp4   (fonts from $KK_FONTS)
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PH = os.path.join(ROOT, "marketing", "product-photos", "choose-your-pink")
LOGO_DIR = os.path.join(ROOT, "brand", "logo")
MUSIC = os.path.join(HERE, "music", "choose-your-colour.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-choose-your-pink.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 14.6
INK = (46, 31, 31)
PINK = (214, 72, 132)
PINK_L = (246, 205, 221)
BLUSH = (252, 243, 240)
GOLD = (190, 150, 80)
MAROON = (117, 44, 57)
MUTED = (122, 100, 96)

def font(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)
F_T = font("cg600.ttf", 104)
F_TI = font("cg600i.ttf", 112)
F_NAME = font("cg700.ttf", 54)
F_META = font("in500.ttf", 30)
F_RUPEE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
F_SMALL = font("in500.ttf", 26)
F_EDIT = font("cg600i.ttf", 104)
F_URL = font("cg700.ttf", 60)

PRODUCTS = [  # file, name, price, sizes
    ("01-pink-floral-sleeveless-jaipuri-cotton-co-ord-set.jpg", "Pink Floral Sleeveless Co-ord", "799", "M"),
    ("02-pink-purple-leheriya-jaipuri-cotton-co-ord-set.jpg", "Pink & Purple Leheriya Co-ord", "799", "M"),
    ("03-ivory-pink-tribal-motif-print-jaipuri-cotton-co-ord-set.jpg", "Ivory & Pink Tribal Print Co-ord", "799", "M"),
    ("04-pink-plum-floral-print-jaipuri-cotton-co-ord-set.jpg", "Pink & Plum Floral Co-ord", "799", "3XL"),
    ("05-pink-bold-floral-print-jaipuri-cotton-co-ord-set.jpg", "Pink Bold Floral Co-ord", "799", "2XL"),
    ("06-cream-ikat-print-jaipuri-cotton-co-ord-set.jpg", "Cream Ikat Co-ord, Pink Lace", "799", "S"),
    ("07-pink-dotted-floral-print-jaipuri-cotton-co-ord-set.jpg", "Pink Dotted Floral Co-ord", "799", "M · L"),
    ("08-dusty-pink-pearl-pintuck-embroidered-jaipuri-mul-cotton-3-piece-suit.jpg", "Dusty Pink Pearl Pintuck Suit", "1,999", "4XL · 5XL"),
]
SWIPES = [1.05, 2.30, 3.57, 4.83, 6.10, 7.37, 8.63]   # centre of each swipe, every 4 beats
SWIPE_HALF = 0.18
LOGO_T = 9.60                                          # hard cut to the logo on the break

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x, s=1.8): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1

# ---------------------------------------------------------------- background
def make_bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.clip(y / H, 0, 1)[..., None]
    arr = np.array(BLUSH) * (1 - t) + np.array((248, 228, 230)) * t
    # soft pink glow behind the carousel
    g = np.exp(-(((x - W / 2) / 520) ** 2 + ((y - 980) / 560) ** 2))[..., None]
    arr = arr * (1 - 0.35 * g) + np.array((247, 214, 226)) * 0.35 * g
    arr += np.random.default_rng(5).normal(0, 1.6, arr.shape)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
BG = make_bg()

def petal_img(size, shade):
    s = 4
    im = Image.new("RGBA", (size * s, int(size * 0.62 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); d.ellipse((0, 0, im.width - 1, im.height - 1), fill=shade + (210,))
    d.ellipse((im.width * 0.15, im.height * 0.2, im.width * 0.6, im.height * 0.55), fill=(255, 255, 255, 60))
    return im.resize((size, int(size * 0.62)), Image.LANCZOS)
rng = np.random.default_rng(11)
PETALS = [(rng.uniform(0, W), rng.uniform(-H, H), rng.uniform(26, 48), rng.uniform(60, 120),
           rng.uniform(0, 360), rng.uniform(-70, 70), rng.uniform(0, 6.28),
           petal_img(int(rng.uniform(26, 48)), [(236, 140, 176), (244, 180, 202), (226, 104, 150)][i % 3]))
          for i in range(16)]
def petals(img, t, alpha=1.0):
    for x, y, s, v, rot, vr, ph, pim in PETALS:
        yy = (y + v * t) % (H + 200) - 100
        xx = x + 40 * math.sin(ph + t * 1.3)
        p = pim.rotate(rot + vr * t, resample=Image.BICUBIC, expand=True)
        if alpha < 1:
            a = np.array(p); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); p = Image.fromarray(a)
        img.alpha_composite(p, (int(xx), int(yy)))

# ---------------------------------------------------------------- cards
CW, CH, RAD, BORDER = 640, 800, 30, 12

def heart_img(size, filled):
    s = 6; n = size * s
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = []
    for k in range(200):
        a = 2 * math.pi * k / 200
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((n / 2 + x * n / 36, n / 2 - y * n / 36 - n * 0.04))
    if filled:
        d.polygon(pts, fill=PINK + (255,))
    else:
        d.line(pts + [pts[0]], fill=INK + (255,), width=int(n * 0.07), joint="curve")
    return im.resize((size, size), Image.LANCZOS)
HEART_O = heart_img(46, False)
HEART_F = heart_img(46, True)

def make_card(fn):
    im = Image.open(os.path.join(PH, fn)).convert("RGB")
    iw, ih = CW - 2 * BORDER, CH - 2 * BORDER
    sc = max(iw / im.width, ih / im.height)
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    x0 = (im.width - iw) // 2; y0 = int((im.height - ih) * 0.2)
    im = im.crop((x0, y0, x0 + iw, y0 + ih))
    card = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    m = Image.new("L", (CW, CH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, CW - 1, CH - 1), RAD, fill=255)
    card.paste((255, 255, 255, 255), (0, 0), m)
    mi = Image.new("L", (iw, ih), 0); ImageDraw.Draw(mi).rounded_rectangle((0, 0, iw - 1, ih - 1), RAD - 8, fill=255)
    card.paste(im, (BORDER, BORDER), mi)
    # little shop-card details: white disc for the heart, "+" at the bottom
    d = ImageDraw.Draw(card)
    d.ellipse((CW - 96, 30, CW - 30, 96), fill=(255, 255, 255, 235))
    d.ellipse((CW - 92, CH - 92, CW - 30, CH - 30), fill=(255, 255, 255, 235))
    c = (CW - 61, CH - 61); d.line((c[0] - 13, c[1], c[0] + 13, c[1]), fill=INK + (255,), width=4)
    d.line((c[0], c[1] - 13, c[0], c[1] + 13), fill=INK + (255,), width=4)
    return card
CARDS = [make_card(p[0]) for p in PRODUCTS]

def shadow_of(card, blur=22, alpha=0.28):
    pad = blur * 2
    m = Image.new("L", (card.width + 2 * pad, card.height + 2 * pad), 0)
    m.paste(card.split()[3].point(lambda v: int(v * alpha)), (pad, pad))
    big = Image.new("RGBA", m.size, (120, 40, 70, 0)); big.putalpha(m.filter(ImageFilter.GaussianBlur(blur)))
    return big, pad
SHADOW, SPAD = shadow_of(CARDS[0])

def carousel_pos(t):
    """Continuous index of the card in the centre."""
    p = 0.0
    for s in SWIPES:
        p += ease_io((t - (s - SWIPE_HALF)) / (2 * SWIPE_HALF))
    return p

def landed_at(k):
    return 0.0 if k == 0 else SWIPES[k - 1] + SWIPE_HALF * 0.6

CY = 1000          # centre of the main card
def draw_carousel(img, t):
    p = carousel_pos(t)
    intro = ease_out(t / 0.55)                      # cards rise in at the start
    items = []
    for i, card in enumerate(CARDS):
        o = i - p
        if abs(o) > 2.3: continue
        ao = abs(o)
        sc = 1 - 0.24 * min(ao, 1) - 0.1 * max(0, ao - 1)
        x = W / 2 + math.copysign(min(ao, 1) * 590 + max(0, ao - 1) * 330, o)
        y = CY + 40 * min(ao, 1) + (1 - intro) * 500
        rot = -4 * max(-1, min(1, o))
        items.append((ao, i, card, sc, x, y, rot))
    for ao, i, card, sc, x, y, rot in sorted(items, key=lambda z: -z[0]):
        cw, ch = int(CW * sc), int(CH * sc)
        c = card.resize((cw, ch), Image.BICUBIC)
        # heart: outline, or pink "liked" with a pop once the card has landed in the centre
        lt = t - landed_at(i)
        hk = 0 if ao > 0.15 or lt < 0 else 1
        hs = 1 + 0.45 * math.exp(-lt / 0.12) * math.sin(min(lt, 0.5) * 18) if hk else 1
        hv = HEART_F if hk else HEART_O
        hsz = int(46 * sc * hs)
        hh = hv.resize((max(1, hsz), max(1, hsz)), Image.LANCZOS)
        c.alpha_composite(hh, (int((CW - 63) * sc - hsz / 2), int(63 * sc - hsz / 2)))
        if rot:
            c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
        sh = SHADOW.resize((int(SHADOW.width * sc), int(SHADOW.height * sc)), Image.BICUBIC)
        if rot: sh = sh.rotate(rot, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(sh, (int(x - sh.width / 2 + 10), int(y - sh.height / 2 + 24)))
        img.alpha_composite(c, (int(x - c.width / 2), int(y - c.height / 2)))
        if ao > 0.02:   # side cards sit slightly back in a blush haze
            haze = Image.new("RGBA", c.size, BLUSH + (0,))
            haze.putalpha(c.split()[3].point(lambda v: int(v * 0.22 * min(ao, 1))))
            img.alpha_composite(haze, (int(x - c.width / 2), int(y - c.height / 2)))

def draw_title(img, t):
    k = ease_out(t / 0.45)
    lay = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    l1 = [("Choose your ", F_T, INK), ("pink", F_TI, PINK)]
    l2 = [("for the ", F_T, INK), ("season", F_TI, INK)]
    for row, segs in enumerate((l1, l2)):
        tw = sum(f.getlength(s) for s, f, _ in segs); x = (W - tw) / 2
        for s, f, col in segs:
            d.text((x, 150 + row * 118), s, font=f, fill=col + (255,), anchor="ls")
            if s == "pink":   # hand-drawn swash under "pink"
                pw = f.getlength(s); wv = []
                for j in range(40):
                    u = j / 39
                    wv.append((x + 6 + u * (pw - 4), 168 + 7 * math.sin(u * math.pi * 1.6) - 6 * u))
                n = int(len(wv) * ease_out((t - 0.35) / 0.45))
                if n > 1: d.line(wv[:n], fill=PINK + (255,), width=6, joint="curve")
            x += f.getlength(s)
    a = np.array(lay); a[..., 3] = (a[..., 3] * k).astype(np.uint8)
    img.alpha_composite(Image.fromarray(a), (0, 60 + int(30 * (1 - k))))

def draw_info(img, t):
    p = carousel_pos(t)
    i = int(round(p)); frac = abs(p - round(p))
    a = clamp(1 - frac / 0.25) * ease_out((t - 0.3) / 0.4)
    if a <= 0: return
    name, price, sizes = PRODUCTS[i][1], PRODUCTS[i][2], PRODUCTS[i][3]
    lay = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((W / 2, 50), name, font=F_NAME, fill=INK + (255,), anchor="mm")
    # price + size pill
    ptxt = "  ·  SIZE " + sizes
    wv = F_RUPEE.getlength("₹") + 2 + F_META.getlength(price) + F_META.getlength(ptxt)
    x0 = W / 2 - wv / 2 - 30
    d.rounded_rectangle((x0, 100, x0 + wv + 60, 160), radius=30, fill=(255, 255, 255, 220), outline=PINK_L + (255,), width=2)
    x = x0 + 30
    d.text((x, 131), "₹", font=F_RUPEE, fill=PINK + (255,), anchor="lm"); x += F_RUPEE.getlength("₹") + 2
    d.text((x, 131), price, font=F_META, fill=PINK + (255,), anchor="lm"); x += F_META.getlength(price)
    d.text((x, 131), ptxt, font=F_META, fill=INK + (255,), anchor="lm")
    # dots
    n = len(PRODUCTS); gap = 26; xs = W / 2 - (n - 1) * gap / 2
    for k in range(n):
        r = 7 if k == i else 5
        d.ellipse((xs + k * gap - r, 215 - r, xs + k * gap + r, 215 + r), fill=(PINK if k == i else (225, 190, 200)) + (255,))
    al = np.array(lay); dy = int(18 * frac / 0.25)
    al[..., 3] = (al[..., 3] * a).astype(np.uint8)
    img.alpha_composite(Image.fromarray(al), (0, CY + CH // 2 + 40 + dy))

def draw_footer(img, t):
    k = ease_out((t - 0.5) / 0.5)
    if k <= 0: return
    d = ImageDraw.Draw(img)
    d.text((W / 2, H - 92), "KALAKARICREATIONS.COM", font=F_SMALL, fill=MUTED + (int(255 * k),), anchor="mm")

# ---------------------------------------------------------------- logo ending
fav = Image.open(os.path.join(LOGO_DIR, "kalakari-favicon.png")).convert("RGBA")
kk = fav.crop((55, 140, 457, 430))
a = np.array(kk).astype(np.float32)
dist = np.sqrt(((a[..., :3] - np.array((117, 44, 57))) ** 2).sum(-1))   # key out the maroon tile
a[..., 3] = np.clip((dist - 40) * 4, 0, 255)
MONO = Image.fromarray(a.astype(np.uint8)); MONO = MONO.crop(MONO.getbbox())
HLOGO = Image.open(os.path.join(LOGO_DIR, "kalakari-logo-horizontal.png")).convert("RGBA")
HLOGO = HLOGO.crop(HLOGO.getbbox()); HLOGO = HLOGO.resize((860, int(860 * HLOGO.height / HLOGO.width)), Image.LANCZOS)
# where the small KK inside the logo's arch sits, relative to the logo centre
_al = np.array(HLOGO)[..., 3]; _cols = np.where(_al.max(0) > 0)[0]
_gap = np.where(np.diff(_cols) > 25)[0]
_arch_r = _cols[_gap[0]] if len(_gap) else int(HLOGO.width * 0.18)
ARCH_DX = (_cols[0] + _arch_r) / 2 - HLOGO.width / 2
ARCH_DY = HLOGO.height * 0.12

def logo_frame(t):
    lt = t - LOGO_T
    img = BG.copy()
    petals(img, t, 0.8)
    cx, cy = W / 2, H * 0.43
    # 1) KK monogram spins in (flip around the vertical axis), settles with a pink glow
    if lt < 1.75:
        k = ease_out(lt / 0.95)
        turns = 2.0 * (1 - k)
        sx = abs(math.cos(turns * math.pi)) * (0.35 + 0.65 * ease_back(lt / 0.95, 1.2))
        sy = 0.35 + 0.65 * ease_back(lt / 0.95, 1.2)
        # shrink into the arch of the full logo, then hand over to it
        mv = ease_io((lt - 1.15) / 0.45)
        fade = 1 - ease_io((lt - 1.45) / 0.25)
        scl = 1.25 * (1 - mv) + 0.16 * mv
        mx, my = cx + (ARCH_DX - 0) * mv, cy + ARCH_DY * mv
        bw = int(MONO.width * scl * sx); bh = int(MONO.height * scl * sy)
        if bw > 2 and bh > 2:
            m = MONO.resize((bw, bh), Image.LANCZOS)
            if fade < 1:
                al = np.array(m); al[..., 3] = (al[..., 3] * fade).astype(np.uint8); m = Image.fromarray(al)
            gm = Image.new("L", (W, H), 0)
            r = 330 * sy * (1 - 0.6 * mv)
            ImageDraw.Draw(gm).ellipse((mx - r, my - r, mx + r, my + r), fill=int(170 * fade * ease_out(lt / 0.6)))
            glow = Image.new("RGBA", (W, H), (244, 190, 212, 0)); glow.putalpha(gm.filter(ImageFilter.GaussianBlur(70)))
            img.alpha_composite(glow)
            img.alpha_composite(m, (int(mx - bw / 2), int(my - bh / 2)))
    # 2) full logo grows in where the monogram was
    k2 = ease_out((lt - 1.40) / 0.45)
    if k2 > 0:
        s = 0.86 + 0.14 * k2
        lg = HLOGO.resize((int(HLOGO.width * s), int(HLOGO.height * s)), Image.LANCZOS)
        al = np.array(lg); al[..., 3] = (al[..., 3] * k2).astype(np.uint8)
        img.alpha_composite(Image.fromarray(al), (int(cx - lg.width / 2), int(cy - lg.height / 2)))
    # 3) "The Pink Edit" + website
    k3 = ease_out((lt - 2.05) / 0.45)
    if k3 > 0:
        lay = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.text((W / 2, 80), "The Pink Edit", font=F_EDIT, fill=PINK + (255,), anchor="mm")
        d.text((W / 2, 175), "JAIPURI COTTON CO-ORDS & SUITS  ·  NOW LIVE", font=F_SMALL, fill=MUTED + (255,), anchor="mm")
        al = np.array(lay); al[..., 3] = (al[..., 3] * k3).astype(np.uint8)
        img.alpha_composite(Image.fromarray(al), (0, int(cy + 150 + 30 * (1 - k3))))
    k4 = ease_back((lt - 2.6) / 0.4)
    if k4 > 0.01:
        pw, ph = 720, 118
        pill = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
        d.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=59, fill=MAROON + (255,))
        d.text((pw / 2, ph / 2 + 2), "kalakaricreations.com", font=F_URL, fill=(247, 242, 233, 255), anchor="mm")
        pill = pill.resize((max(1, int(pw * k4)), max(1, int(ph * k4))), Image.LANCZOS)
        img.alpha_composite(pill, (int(W / 2 - pill.width / 2), int(cy + 520 - pill.height / 2)))
    return img.convert("RGB")

def frame(t):
    if t >= LOGO_T: return logo_frame(t)
    img = BG.copy()
    petals(img, t)
    draw_title(img, t)
    draw_carousel(img, t)
    draw_info(img, t)
    draw_footer(img, t)
    return img.convert("RGB")

def main():
    if os.environ.get("KK_PREVIEW"):
        for ts in os.environ["KK_PREVIEW"].split(","):
            frame(float(ts)).save(os.path.join(os.path.dirname(OUT), "prev_%s.jpg" % ts), quality=88)
        return
    n = int(round(DUR * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-i", MUSIC, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", OUT)

if __name__ == "__main__":
    main()
