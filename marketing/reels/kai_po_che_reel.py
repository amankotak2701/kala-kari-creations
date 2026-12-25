"""'Kai Po Che!' Makar Sankranti / Uttarayan greeting reel (9:16, 29.4 s).

Story, on the music's beats:
  0.0  a marigold dot opens like an iris into a warm Uttarayan sky with a big soft sun
  2.6  a Jaipur-style rooftop skyline rises (havelis, chhatris, water tanks, a far temple),
       with women and kids flying colourful patangs from the terraces; birds cross the sky
  7.3  a teal rival kite comes after our maroon-and-gold Kala Kari kite... and gets cut:
       "Kai po che!" pops up as it tumbles away
  9.4  the music drops and the camera tilts up after our kite, through the clouds
 13.0  the kite glides into place as the "O" of KAI PO CHE, then the Makar Sankranti wish
       builds line by line (with मकर संक्रांति and a "fly safe" note for the birds)
 23.0  the sky melts to cream, the kite flies down and becomes the diamond in the
       Kala Kari logo's divider, the website appears, and an iris closes on a maroon dot

Music: the reference reel's audio (music/kai-po-che.wav).
Usage: python3 kai_po_che_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves still frames instead.
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
LOGO = os.path.join(ROOT, "brand", "logo")
MUSIC = os.path.join(HERE, "music", "kai-po-che.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-kai-po-che.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 29.39
MAROON = (117, 44, 57)
GOLD = (214, 172, 86)
INK = (58, 26, 32)            # silhouettes: deep maroon-brown instead of flat black
CREAM = (250, 245, 237)
SKY_LOW, SKY_MID, SKY_TOP = (253, 214, 146), (247, 188, 66), (241, 164, 42)
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x, s=1.7): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, u): return a + (b - a) * u

BEAT0, BEAT = 0.47, 0.5215    # beat grid measured from the track
def beat_pulse(t, k=0.10):
    ph = ((t - BEAT0) / BEAT) % 1.0
    return math.exp(-ph * BEAT / k)

# ------------------------------------------------------------------ camera / sky
TILT = 1750
def cam(t):           # how far the camera has tilted up (world moves down on screen)
    return TILT * ease_io((t - 9.38) / 1.9)

WORLD_TOP = -TILT - 200
def make_sky():
    hh = H + TILT + 200
    y = np.arange(hh, dtype=np.float32)[:, None] + WORLD_TOP     # world y of each row
    u = np.clip((1700 - y) / 1500, 0, 1)                         # 0 near horizon -> 1 high up
    u2 = np.clip((-200 - y) / 1600, 0, 1)
    low, mid, top = (np.array(c, np.float32) for c in (SKY_LOW, SKY_MID, SKY_TOP))
    col = low * (1 - u[..., None]) + mid * u[..., None]
    col = col * (1 - u2[..., None]) + top * u2[..., None]
    arr = np.repeat(col, W, axis=1)
    x = np.arange(W, dtype=np.float32)[None, :, None]
    arr *= 1 - 0.06 * ((x - W / 2) / (W / 2)) ** 2
    return arr
SKY = make_sky()
GRAIN = [np.random.default_rng(i).normal(0, 3.2, (H, W, 1)).astype(np.float32) for i in range(4)]

def sky_frame(t):
    c = cam(t)
    y0 = int(-WORLD_TOP - c)
    return SKY[y0:y0 + H].copy()

# ------------------------------------------------------------------ sprites
def cloud_sprite(w, seed):
    rng = np.random.default_rng(seed); s = 2
    hgt = int(w * 0.42)
    im = Image.new("L", (w * s, hgt * s), 0); d = ImageDraw.Draw(im)
    base = hgt * s * 0.82
    n = 5 + seed % 3
    for i in range(n):
        cx = (0.14 + 0.72 * i / (n - 1)) * w * s
        r = w * s * rng.uniform(0.11, 0.2) * (1.25 if 0 < i < n - 1 else 0.8)
        d.ellipse((cx - r, base - 2 * r * 0.9, cx + r, base), fill=255)
    d.rectangle((w * s * 0.12, base - w * s * 0.06, w * s * 0.88, base), fill=255)
    im = im.resize((w, hgt), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    sp = Image.new("RGBA", (w, hgt), (255, 246, 222, 0)); sp.putalpha(im.point(lambda v: int(v * 0.92)))
    return sp
# (world x, world y, width, parallax, drift px/s)
CLOUDS = [(120, 520, 300, 0.55, 6), (760, 380, 240, 0.5, -5), (880, 760, 200, 0.6, 4),
          (60, -300, 380, 0.8, 7), (700, -520, 330, 0.85, -6), (300, -900, 420, 0.95, 5),
          (840, -1150, 300, 0.9, -7), (120, -1450, 360, 1.0, 6), (620, -1720, 260, 0.95, -5),
          (980, -260, 220, 0.75, -4)]
CLOUD_SP = [cloud_sprite(int(c[2]), i) for i, c in enumerate(CLOUDS)]

def sun_sprite(r):
    s = 2; n = int(r * 7) * s
    glow = Image.new("L", (n, n), 0); d = ImageDraw.Draw(glow)
    d.ellipse((n / 2 - r * 1.9 * s, n / 2 - r * 1.9 * s, n / 2 + r * 1.9 * s, n / 2 + r * 1.9 * s), fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(r * 0.7 * s))
    core = Image.new("L", (n, n), 0); ImageDraw.Draw(core).ellipse((n / 2 - r * s, n / 2 - r * s, n / 2 + r * s, n / 2 + r * s), fill=255)
    a = Image.fromarray(np.maximum(np.array(glow), np.array(core)))
    sp = Image.new("RGBA", (n, n), (255, 248, 226, 0)); sp.putalpha(a)
    return sp.resize((n // s, n // s), Image.LANCZOS)
SUN = sun_sprite(120)

def kite_sprite(size, col_a, col_b, accent, hero=False):
    s = 4; w, h = int(size * 0.86) * s, int(size) * s
    pad = int(size * 0.5) * s
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, top, bot, mid = pad + w / 2, pad, pad + h, pad + h * 0.42
    L, R = (pad, mid), (pad + w, mid)
    d.polygon([(cx, top), R, (cx, bot), L], fill=col_a)
    d.polygon([(cx, top), R, (cx + w * 0.001, mid), L], fill=col_b)          # upper half two-tone
    if hero:
        d.polygon([(cx, top), R, (cx, bot), L], outline=accent, width=int(size * 0.045 * s))
        k = 0.30
        d.polygon([(cx, mid - h * k * 0.62), (cx + w * k * 0.5, mid), (cx, mid + h * k * 0.75), (cx - w * k * 0.5, mid)], fill=accent)
    else:
        d.polygon([(cx, mid - h * 0.16), (cx + w * 0.16, mid), (cx, mid + h * 0.2), (cx - w * 0.16, mid)], fill=accent)
    stick = (60, 36, 30, 150)
    d.line([(cx, top), (cx, bot)], fill=stick, width=int(1.2 * s))
    for j in range(31):     # bowed cross-stick
        pass
    pts = [(L[0] + (R[0] - L[0]) * u, mid - math.sin(math.pi * u) * h * 0.09) for u in np.linspace(0, 1, 30)]
    d.line(pts, fill=stick, width=int(1.2 * s))
    # small tail triangle (tukkal)
    d.polygon([(cx, bot - h * 0.02), (cx + w * 0.13, bot + h * 0.13), (cx - w * 0.13, bot + h * 0.13)], fill=accent if not hero else GOLD)
    return im.resize((im.width // s, im.height // s), Image.LANCZOS)

HERO = kite_sprite(240, MAROON, (140, 54, 68), GOLD, hero=True)
KITES = [  # world anchor (hand), kite base world pos, size, colours, bob phase
    dict(hand=(170, 1405), pos=(250, 640), size=74, sp=kite_sprite(74, (226, 64, 86), (250, 222, 96), (255, 255, 255)), ph=0.0),
    dict(hand=(398, 1338), pos=(420, 420), size=62, sp=kite_sprite(62, (70, 64, 140), (246, 246, 236), (230, 90, 60)), ph=1.7),
    dict(hand=(930, 1452), pos=(905, 560), size=70, sp=kite_sprite(70, (232, 124, 40), (120, 40, 110), (250, 220, 120)), ph=3.1),
    dict(hand=(560, 1520), pos=(150, 300), size=52, sp=kite_sprite(52, (40, 150, 110), (250, 214, 90), (226, 64, 86)), ph=4.4),
]
RIVAL = dict(hand=(760, 1392), size=78, sp=kite_sprite(78, (24, 122, 132), (240, 240, 228), (250, 210, 90)))
HERO_HAND = (650, 1360)
FAR_KITES = [(80, -200, 30, 0.6), (980, -600, 26, 0.7), (190, -1000, 34, 0.85), (900, -1350, 30, 0.9),
             (470, -1600, 24, 0.95), (1000, 150, 22, 0.5), (40, 80, 20, 0.5)]
FAR_SP = [kite_sprite(int(f[2]), [(226, 64, 86), (70, 64, 140), (24, 122, 132), (232, 124, 40)][i % 4],
                      (250, 236, 200), (255, 255, 255)) for i, f in enumerate(FAR_KITES)]

# ------------------------------------------------------------------ skyline + people
def person(d, x, yf, hgt, kind, arm=1, col=INK):
    hd = hgt * 0.13
    if kind == "woman":
        d.ellipse((x - hd * 0.5, yf - hgt, x + hd * 0.5, yf - hgt + hd), fill=col)
        d.ellipse((x - hd * 0.75 * arm - hd * 0.15, yf - hgt + hd * 0.05, x - hd * 0.75 * arm + hd * 0.25, yf - hgt + hd * 0.45), fill=col)  # bun
        d.polygon([(x - hgt * 0.07, yf - hgt + hd * 1.05), (x + hgt * 0.07, yf - hgt + hd * 1.05),
                   (x + hgt * 0.15, yf - hgt * 0.38), (x - hgt * 0.15, yf - hgt * 0.38)], fill=col)          # kurta
        d.polygon([(x - hgt * 0.05, yf - hgt * 0.38), (x - hgt * 0.025, yf), (x - hgt * 0.06, yf),
                   (x - hgt * 0.1, yf - hgt * 0.38)], fill=col)
        d.polygon([(x + hgt * 0.05, yf - hgt * 0.38), (x + hgt * 0.025, yf), (x + hgt * 0.06, yf),
                   (x + hgt * 0.1, yf - hgt * 0.38)], fill=col)
        # dupatta flowing behind in the breeze
        dx = -arm
        pts = [(x + dx * hgt * 0.02, yf - hgt * 0.8)]
        for j in range(1, 12):
            u = j / 11
            pts.append((x + dx * (hgt * 0.06 + u * hgt * 0.42), yf - hgt * 0.8 + u * hgt * 0.22 + math.sin(u * 5) * hgt * 0.03))
        for j in range(11, -1, -1):
            u = j / 11
            pts.append((x + dx * (hgt * 0.06 + u * hgt * 0.42), yf - hgt * 0.8 + u * hgt * 0.22 + hgt * 0.05 + math.sin(u * 5 + 0.6) * hgt * 0.03))
        d.polygon(pts, fill=col)
    else:   # kid
        d.ellipse((x - hd * 0.55, yf - hgt, x + hd * 0.55, yf - hgt + hd * 1.1), fill=col)
        d.polygon([(x - hgt * 0.1, yf - hgt + hd * 1.15), (x + hgt * 0.1, yf - hgt + hd * 1.15),
                   (x + hgt * 0.12, yf - hgt * 0.42), (x - hgt * 0.12, yf - hgt * 0.42)], fill=col)
        d.line([(x - hgt * 0.05, yf - hgt * 0.43), (x - hgt * 0.09, yf)], fill=col, width=int(hgt * 0.07))
        d.line([(x + hgt * 0.05, yf - hgt * 0.43), (x + hgt * 0.1, yf)], fill=col, width=int(hgt * 0.07))
    # arm raised to the string (hand point returned)
    sh = (x + arm * hgt * 0.06, yf - hgt * 0.8)
    hand = (x + arm * hgt * 0.28, yf - hgt * 1.08)
    d.line([sh, hand], fill=col, width=max(3, int(hgt * 0.055)))
    other = (x - arm * hgt * 0.16, yf - hgt * 0.5)
    d.line([(x - arm * hgt * 0.06, yf - hgt * 0.78), other], fill=col, width=max(3, int(hgt * 0.05)))
    return hand

def chhatri(d, cx, base, w, col):
    d.rectangle((cx - w * 0.5, base - w * 0.12, cx + w * 0.5, base), fill=col)
    for k in (-0.4, -0.13, 0.13, 0.4):
        d.rectangle((cx + k * w - w * 0.035, base - w * 0.62, cx + k * w + w * 0.035, base - w * 0.1), fill=col)
    d.rectangle((cx - w * 0.56, base - w * 0.7, cx + w * 0.56, base - w * 0.6), fill=col)
    d.pieslice((cx - w * 0.45, base - w * 1.15, cx + w * 0.45, base - w * 0.25), 180, 360, fill=col)
    d.polygon([(cx - w * 0.04, base - w * 0.7), (cx, base - w * 0.98), (cx + w * 0.04, base - w * 0.7)], fill=col)
    d.ellipse((cx - w * 0.04, base - w * 1.02, cx + w * 0.04, base - w * 0.94), fill=col)

SKY_Y0 = 1080   # world y where the skyline image starts
def make_skyline():
    s = 2; hh = H - SKY_Y0
    front = Image.new("RGBA", (W * s, hh * s), (0, 0, 0, 0)); d = ImageDraw.Draw(front)
    back = Image.new("RGBA", (W * s, hh * s), (0, 0, 0, 0)); db = ImageDraw.Draw(back)
    S = lambda v: v * s
    # far layer: temple shikhara, domes, a fort wall, in a hazy tone
    bc = (176, 92, 66, 255)
    db.rectangle((0, S(300), W * s, hh * s), fill=bc)
    for x0, top, w in ((0, 210, 160), (150, 250, 120), (330, 190, 150), (560, 240, 140), (720, 170, 120), (860, 230, 220)):
        db.rectangle((S(x0), S(top), S(x0 + w), hh * s), fill=bc)
    db.polygon([(S(760), S(170)), (S(780), S(70)), (S(800), S(20)), (S(820), S(70)), (S(840), S(170))], fill=bc)  # shikhara
    db.ellipse((S(795), S(5), S(805), S(25)), fill=bc)
    db.pieslice((S(360), S(130), S(470), S(250)), 180, 360, fill=bc)
    db.pieslice((S(590), S(170), S(680), S(260)), 180, 360, fill=bc)
    for k in range(0, W, 24):   # fort crenellations
        db.rectangle((S(k), S(285), S(k + 12), S(300)), fill=bc)
    hands = {}
    c = INK + (255,)
    # front rooftops (world y = SKY_Y0 + local y)
    roofs = [(0, 330, 250), (230, 270, 220), (440, 360, 170), (590, 300, 250), (830, 380, 250)]
    for x0, top, w in roofs:
        d.rectangle((S(x0), S(top), S(x0 + w), hh * s), fill=c)
        for k in range(x0, x0 + w, 22):          # parapet pattern
            d.rectangle((S(k), S(top - 14), S(k + 11), S(top)), fill=c)
        d.rectangle((S(x0), S(top - 18), S(x0 + w), S(top - 12)), fill=c)
    # jharokha windows cut as warm openings
    win = (232, 150, 80, 255)
    for x, y in ((60, 430), (150, 430), (300, 380), (360, 380), (650, 420), (720, 420), (900, 470), (980, 470), (480, 460)):
        d.rectangle((S(x), S(y + 20), S(x + 34), S(y + 70)), fill=win)
        d.pieslice((S(x), S(y), S(x + 34), S(y + 40)), 180, 360, fill=win)
        d.rectangle((S(x - 6), S(y + 70), S(x + 40), S(y + 78)), fill=c)
    chhatri(d, S(520), S(346), S(90), c)
    chhatri(d, S(1020), S(366), S(70), c)
    # water tank + antenna + clothesline
    d.rectangle((S(80), S(250), S(150), S(316)), fill=c); d.ellipse((S(80), S(238), S(150), S(262)), fill=c)
    d.line([(S(980), S(366)), (S(980), S(250))], fill=c, width=S(4)); d.line([(S(955), S(280)), (S(1005), S(280))], fill=c, width=S(3))
    d.line([(S(255), S(200)), (S(255), S(256))], fill=c, width=S(4)); d.line([(S(420), S(210)), (S(420), S(256))], fill=c, width=S(4))
    pts = [(S(255 + u * 165), S(205 + math.sin(math.pi * u) * 18)) for u in np.linspace(0, 1, 20)]
    d.line(pts, fill=c, width=S(2))
    for u, wd in ((0.2, 24), (0.45, 30), (0.72, 22)):
        x = 255 + u * 165; y = 205 + math.sin(math.pi * u) * 18
        d.polygon([(S(x - wd / 2), S(y)), (S(x + wd / 2), S(y)), (S(x + wd / 2 - 3), S(y + 34)), (S(x - wd / 2 + 3), S(y + 34))], fill=c)
    # people (hands are kite-string anchors, in world coords)
    def P(name, x, yf, hgt, kind, arm):
        hx, hy = person(d, S(x), S(yf), S(hgt), kind, arm, c)
        hands[name] = (hx / s, SKY_Y0 + hy / s)
    P("k0", 150, 330 - 18, 120, "woman", 1)
    P("k1", 380, 270 - 18, 92, "kid", 1)
    P("hero", 640, 300 - 18, 128, "woman", 1)
    P("rival", 760, 300 - 18, 112, "woman", 1)
    P("k2", 920, 380 - 18, 118, "woman", -1)
    P("k3", 470, 360 - 18, 80, "kid", -1)
    person(d, S(300), S(270 - 18), S(70), "kid", -1, c)     # a little one cheering
    front = front.resize((W, hh), Image.LANCZOS); back = back.resize((W, hh), Image.LANCZOS)
    return front, back, hands
SKYLINE, SKYBACK, HANDS = make_skyline()
for k, key in zip(KITES, ("k0", "k1", "k2", "k3")): k["hand"] = HANDS[key]
RIVAL["hand"] = HANDS["rival"]; HERO_HAND = HANDS["hero"]

def skyline_rise(t):     # extra downward offset while the skyline rises into view
    return 760 * (1 - ease_out((t - 2.55) / 1.08))

# ------------------------------------------------------------------ type layout
F_BIG = F("bm600.ttf", 250)
ROWS = [("KAI", 760), ("P", 1010), ("CHE!", 1260)]
_pw = F_BIG.getlength("P"); KITE_O_H = 180; KITE_O_W = KITE_O_H * 0.86
_gap = 26; _tot = _pw + _gap + KITE_O_W
P_X = W / 2 - _tot / 2
O_POS = (P_X + _pw + _gap + KITE_O_W / 2, 1010 - 82)   # centre of the kite that plays the "O"
HERO_O_SCALE = KITE_O_H / 240

HLOGO = Image.open(os.path.join(LOGO, "kalakari-logo-horizontal.png")).convert("RGBA")
HLOGO = HLOGO.crop(HLOGO.getbbox())
LOGO_W = 900; _ls = LOGO_W / HLOGO.width
HLOGO = HLOGO.resize((LOGO_W, int(HLOGO.height * _ls)), Image.LANCZOS)
LOGO_C = (W / 2, 930)
DIAMOND = (LOGO_C[0] - LOGO_W / 2 + 608 * _ls, LOGO_C[1] - HLOGO.height / 2 + 191 * _ls)
DIAMOND_SCALE = 30 * _ls / 240 * 1.15

# ------------------------------------------------------------------ helpers
def paste_c(img, sp, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if scale != 1.0:
        sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.LANCZOS)
    if rot:
        sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1.0:
        a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

def kite_anchor(cx, cy, size, rot, scale=1.0):
    """bridle point where the string attaches (a little below the centre)."""
    r = math.radians(-rot); dy = size * scale * 0.18
    return cx - math.sin(r) * dy, cy + math.cos(r) * dy

def string(d, a, b, sag=0.12, col=(70, 34, 34, 170), width=2):
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + L * sag
    pts = [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1)
           for u in np.linspace(0, 1, 40)]
    d.line(pts, fill=col, width=width, joint="curve")

def text_layer(img, xy, s, f, col, alpha, scale=1.0, anchor="mm", rot=0):
    if alpha <= 0: return
    bb = f.getbbox(s, anchor=anchor)
    pad = 30
    lay = Image.new("RGBA", (bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((pad - bb[0], pad - bb[1]), s, font=f, fill=col + (255,), anchor=anchor)
    cx = xy[0] + (bb[0] + bb[2]) / 2; cy = xy[1] + (bb[1] + bb[3]) / 2
    paste_c(img, lay, cx, cy, scale, rot, alpha)

def birds(d, t, t0, t1, y, n, seed, cam_par=0.0, c=0.0):
    if not (t0 <= t <= t1): return
    rng = np.random.default_rng(seed); u = (t - t0) / (t1 - t0)
    for i in range(n):
        bx = -120 + u * (W + 240) + rng.uniform(-90, 90) + i * 30
        by = y + rng.uniform(-60, 60) + math.sin(t * 2 + i) * 8 + c * cam_par
        fl = math.sin(t * 14 + i * 1.3) * 7; sz = rng.uniform(9, 15)
        d.line([(bx - sz, by - fl), (bx, by), (bx + sz, by - fl)], fill=INK + (200,), width=3, joint="curve")

# ------------------------------------------------------------------ hero kite path
def hero_state(t, c):
    """screen x, y, scale, rotation of our kite."""
    bob = math.sin(t * 2.1) * 14 + beat_pulse(t) * -10
    if t < 9.38:
        x, y = 640 + math.sin(t * 1.3) * 22, 330 + bob + c
        return x, y, 0.42, math.sin(t * 1.7) * 7
    if t < 11.3:
        u = ease_io((t - 9.38) / 1.9)
        x, y = lerp(640, 560, u), lerp(330, 760, u) + bob * (1 - u) + math.sin(t * 1.6) * 18 * u
        return x, y, lerp(0.42, 0.55, u), math.sin(t * 1.7) * 7
    if t < 13.03:
        return 560 + math.sin(t * 1.2) * 60, 760 + math.sin(t * 1.9) * 26, 0.55, math.sin(t * 1.5) * 9
    if t < 14.07:
        u = ease_io((t - 13.03) / 1.04)
        x0, y0 = 560 + math.sin(13.03 * 1.2) * 60, 760 + math.sin(13.03 * 1.9) * 26
        return lerp(x0, O_POS[0], u), lerp(y0, O_POS[1], u), lerp(0.55, HERO_O_SCALE, u), lerp(math.sin(t * 1.5) * 9, 0, u)
    if t < 22.94:
        return O_POS[0], O_POS[1] + math.sin(t * 2.0) * 5, HERO_O_SCALE * (1 + 0.035 * beat_pulse(t)), math.sin(t * 1.4) * 2.5
    if t < 24.0:
        u = ease_io((t - 22.94) / 1.06)
        return lerp(O_POS[0], DIAMOND[0], u), lerp(O_POS[1], DIAMOND[1], u) - math.sin(u * math.pi) * 120, lerp(HERO_O_SCALE, DIAMOND_SCALE, u), lerp(0, 0, u) + math.sin(u * math.pi) * 20
    return DIAMOND[0], DIAMOND[1], DIAMOND_SCALE, 0

def rival_state(t, c):
    """returns (x, y, rot, attached) or None when gone."""
    if t < 7.24:
        return 800 + math.sin(t * 1.5 + 1) * 26, 470 + math.sin(t * 2.3) * 16 + c, math.sin(t * 2) * 8, True
    if t < 8.85:     # swoops across our kite's string
        u = ease_io((t - 7.24) / 1.61)
        return lerp(800, 600, u) + math.sin(t * 6) * 10, lerp(470, 395, u) + c, lerp(0, -24, u) + math.sin(t * 7) * 10, True
    tt = t - 8.85
    if tt > 2.0: return None
    return 600 + tt * 160 + math.sin(tt * 9) * 30, 395 + tt * tt * 260 + tt * 60 + c, -24 + tt * 400, False

# ------------------------------------------------------------------ frame
def iris(img, t):
    if t < 1.05:
        r = 14 + 10 * math.sin(t * 9) * (1 - ease_out(t / 0.47)) if t < 0.47 else 14 + ease_io((t - 0.47) / 0.58) * 1150
        return r
    if t > 28.3:
        return max(0, 1150 * (1 - ease_io((t - 28.3) / 0.75)))
    return None

def frame(t):
    c = cam(t)
    arr = sky_frame(t)
    # sky melts to cream for the logo
    m = ease_io((t - 22.9) / 1.1)
    typ = ease_io((t - 13.4) / 0.8) * (1 - ease_io((t - 22.6) / 0.6))   # soften the sky behind the type
    if m > 0: arr = arr * (1 - m) + np.array(CREAM, np.float32) * m
    img = Image.fromarray(np.clip(arr + GRAIN[0], 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(img)
    # sun (slow parallax), pulses gently with the beat
    sun_y = 330 + c * 0.32
    if sun_y < H + 300:
        paste_c(img, SUN, 250, sun_y, 1 + 0.025 * beat_pulse(t), alpha=(1 - 0.5 * m) * (1 - 0.55 * typ))
    # far kites + clouds
    for (fx, fy, fs, par), sp in zip(FAR_KITES, FAR_SP):
        yy = fy + c * par + math.sin(t * 1.3 + fx) * 10
        if -80 < yy < H + 80: paste_c(img, sp, fx + math.sin(t * 0.9 + fy) * 14, yy, rot=math.sin(t + fx) * 8, alpha=0.75 * (1 - m))
    for (cx0, cy0, cw, par, drift), sp in zip(CLOUDS, CLOUD_SP):
        yy = cy0 + c * par
        if -200 < yy < H + 200:
            xx = (cx0 + drift * t + 200) % (W + 400) - 200
            paste_c(img, sp, xx, yy, alpha=(1 - 0.6 * m) * (1 - 0.5 * typ))
    birds(d, t, 3.4, 9.2, 230, 5, 1, 1.0, c)
    birds(d, t, 10.6, 14.6, 420, 4, 2)
    # skyline (rises at the start, slides away during the tilt)
    rise = skyline_rise(t)
    sy = SKY_Y0 + rise + c
    if sy < H:
        img.alpha_composite(SKYBACK, (0, int(SKY_Y0 + rise * 1.15 + c * 0.92 - 60)))
    # strings + kites in the scene
    sd = ImageDraw.Draw(img)
    vis = clamp((t - 2.75) / 0.6)
    if vis > 0 and sy < H + 200:
        for k in KITES:
            kx = k["pos"][0] + math.sin(t * 1.4 + k["ph"]) * 26
            ky = k["pos"][1] + math.sin(t * 2.2 + k["ph"]) * 18 - beat_pulse(t) * 8 + c + (1 - vis) * 500
            hx, hy = k["hand"][0], k["hand"][1] + rise + c
            ax, ay = kite_anchor(kx, ky, k["size"], 0)
            string(sd, (hx, hy), (ax, ay), 0.07)
            paste_c(img, k["sp"], kx, ky, rot=math.sin(t * 1.8 + k["ph"]) * 9)
        rv = rival_state(t, c)
        if rv:
            rx, ry, rr, att = rv; ry += (1 - vis) * 500
            if att:
                hx, hy = RIVAL["hand"][0], RIVAL["hand"][1] + rise + c
                string(sd, (hx, hy), kite_anchor(rx, ry, RIVAL["size"], rr), 0.06)
            else:   # cut: a short loose thread trails the falling kite
                tt = t - 8.85
                sd.line([(rx, ry + 20), (rx - 30 - tt * 40, ry + 90), (rx - 10, ry + 150)], fill=(70, 34, 34, int(170 * clamp(1 - tt))), width=2)
            paste_c(img, RIVAL["sp"], rx, ry, rot=rr)
    # our kite
    hx_, hy_, hs, hr = hero_state(t, c)
    if t < 2.75: hy_ += (1 - vis) * 500 if t > 2.0 else 2000
    else: hy_ += (1 - vis) * 500
    if t >= 2.0:
        hand = (HERO_HAND[0], HERO_HAND[1] + rise + c)
        if t > 22.94: hand = (hand[0], hand[1] + 2000)
        sa = (1 - ease_io((t - 23.6) / 0.5)) * (1 - 0.65 * ease_io((t - 15.6) / 0.6))
        if sa > 0:
            string(sd, hand, kite_anchor(hx_, hy_, 240, hr, hs), 0.05 if t < 9.38 else 0.0, col=(70, 34, 34, int(180 * sa)), width=2 if hs < 0.5 else 3)
        if t < 24.3:
            paste_c(img, HERO, hx_, hy_, hs, hr)
    if sy < H:
        img.alpha_composite(SKYLINE, (0, int(sy)))
    # "Kai po che!" shout when the rival is cut
    if 8.85 <= t < 9.7:
        u = (t - 8.85)
        text_layer(img, (700, 250 + c), "Kai po che!", F("ds700.ttf", 104), MAROON, clamp(1 - (u - 0.55) / 0.3), ease_back(u / 0.25), rot=8)
    # ---- typography
    if 13.6 <= t < 23.2:
        out = lambda k: clamp(1 - (t - (22.42 + 0.06 * k)) / 0.4)
        text_layer(img, (W / 2, 450), "Patang, pehnava aur dher saari khushiyan", F("ds700.ttf", 62), INK,
                   ease_out((t - 13.56) / 0.4) * out(0))
        for k, (word, y) in enumerate(ROWS):
            t0 = 14.07 + 0.52 * k - 0.52 * (k == 1) * 0.5
            a = ease_out((t - t0) / 0.2) * out(k + 1)
            sc = ease_back((t - t0) / 0.32)
            if word == "P":
                text_layer(img, (P_X, y), "P", F_BIG, INK, a, sc, anchor="ls")
            else:
                text_layer(img, (W / 2, y), word, F_BIG, INK, a, sc, anchor="ms")
        text_layer(img, (W / 2, 1350), "W I S H I N G   Y O U   A", F("in500.ttf", 30), INK, ease_out((t - 16.16) / 0.3) * out(5))
        text_layer(img, (W / 2, 1430), "Happy & Safe", F("bm600.ttf", 82), MAROON, ease_out((t - 16.68) / 0.3) * out(6), ease_back((t - 16.68) / 0.35))
        text_layer(img, (W / 2, 1555), "Makar Sankranti", F("ds700.ttf", 124), MAROON, ease_out((t - 17.21) / 0.3) * out(7), ease_back((t - 17.21) / 0.35))
        a8 = ease_out((t - 18.26) / 0.35) * out(8)
        text_layer(img, (W / 2 - 30, 1680), "मकर संक्रांति", F("tiro-dev.ttf", 50), INK, a8, anchor="rm")
        text_layer(img, (W / 2 + 30, 1680), "उत्तरायण", F("tiro-dev.ttf", 50), INK, a8, anchor="lm")
        if a8 > 0:
            dm = Image.new("RGBA", (24, 28), (0, 0, 0, 0)); ImageDraw.Draw(dm).polygon([(12, 0), (24, 12), (12, 28), (0, 12)], fill=MAROON + (255,))
            paste_c(img, dm, W / 2, 1684, alpha=a8)
        text_layer(img, (W / 2, 1772), "FLY SAFE  ·  BE KIND TO THE BIRDS", F("in500.ttf", 26), (110, 70, 50), ease_out((t - 19.81) / 0.35) * out(9))
    # ---- logo ending
    if t >= 23.7:
        k2 = ease_out((t - 23.75) / 0.5)
        al = np.array(HLOGO); al[..., 3] = (al[..., 3] * k2).astype(np.uint8)
        img.alpha_composite(Image.fromarray(al), (int(LOGO_C[0] - HLOGO.width / 2), int(LOGO_C[1] - HLOGO.height / 2)))
        k3 = ease_out((t - 24.52) / 0.4)
        text_layer(img, (W / 2, 700), "Happy Uttarayan!", F("ds700.ttf", 110), MAROON, k3, 0.9 + 0.1 * k3)
        k4 = ease_back((t - 25.03) / 0.4)
        if k4 > 0.01:
            pw, ph = 720, 116
            pill = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
            pd.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=58, fill=MAROON + (255,))
            pd.text((pw / 2, ph / 2 + 2), "kalakaricreations.com", font=F("cg700.ttf", 58), fill=(250, 244, 232, 255), anchor="mm")
            paste_c(img, pill, W / 2, 1160, k4)
        text_layer(img, (W / 2, 1270), "with love from Kala Kari Creations", F("cg600i.ttf", 40), (110, 80, 70), ease_out((t - 25.55) / 0.4))
        if t < 24.3:   # the kite settles into the logo's diamond
            paste_c(img, HERO, hx_, hy_, hs, hr, alpha=1 - ease_io((t - 23.95) / 0.35))
    out = np.array(img.convert("RGB"))
    r = iris(img, t)
    if r is not None:
        yy, xx = np.ogrid[0:H, 0:W]
        cy0 = H / 2 if t > 28 else 330
        cx0 = W / 2 if t > 28 else 250
        mk = ((xx - cx0) ** 2 + (yy - cy0) ** 2) <= r * r
        bg = np.empty_like(out); bg[:] = CREAM
        if t < 0.47 or r < 30:
            dot_col = (247, 188, 66) if t < 2 else MAROON
            mk2 = ((xx - cx0) ** 2 + (yy - cy0) ** 2) <= max(r, 14) ** 2
            bg[mk2] = dot_col
            out = bg if t < 0.47 or t > 29.0 else np.where(mk[..., None], out, bg)
        else:
            out = np.where(mk[..., None], out, bg)
    return out

def main():
    if os.environ.get("KK_PREVIEW"):
        for ts in os.environ["KK_PREVIEW"].split(","):
            Image.fromarray(frame(float(ts))).save(os.path.join(os.path.dirname(os.path.abspath(OUT)), "prev_%s.jpg" % ts), quality=88)
        return
    n = int(round(DUR * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-i", MUSIC, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", OUT)

if __name__ == "__main__":
    main()
