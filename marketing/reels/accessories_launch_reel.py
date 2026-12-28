"""'New in Accessories' launch reel (9:16, 23.2 s): Bow Charms, Wrist Lanyards, Lily + Starfish phone lanyards.

Scrapbook / sticker style on a blush background, cut on the music's beat (0.4935 s, drop at 9.90 s):
  0.5   a pink bow doodle draws itself, "psst..."  -> "NEW YEAR LAUNCH · Accessories" sticker
  4.5   Bow Charms (new category): styled shot, then the colour sheet with a magnifier bubble
        hopping charm to charm on every half beat, naming each colour
  8.7   the music breaks: "wait... there's more"
  9.9   drop -> Wrist Lanyards (new category): both colours, then how to wear / clip / carry each
 15.3   New Phone Lanyards: Lily, then Starfish (twinkling)
 19.3   finale: "New Year Launch · now on our website" + logo + website

Music: music/accessories-launch.wav (the merchant's chosen track, first 23.2 s).
Usage: python3 accessories_launch_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves still frames instead.
"""
import math, os, subprocess, sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
P = os.path.join(ROOT, "marketing", "product-photos", "accessories-launch")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
MUSIC = os.path.join(HERE, "music", "accessories-launch.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-new-in-accessories.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 23.2
BLUSH = (250, 230, 226); ROSE = (226, 112, 136); PINK = (245, 178, 190)
MAROON = (117, 44, 57); COCOA = (92, 42, 38); WHITE = (255, 255, 255)
def b(k): return 0.52 + 0.4935 * k

@lru_cache(None)
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)
def clamp(x, a=0.0, c=1.0): return max(a, min(c, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_back(x, s=1.8): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1

def paste_c(img, sp, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if alpha <= 0.003 or scale <= 0.01: return
    if abs(scale - 1) > 1e-3:
        sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BICUBIC)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

@lru_cache(None)
def text_img(s, font, size, fill, track=0):
    f = F(font, size); asc, desc = f.getmetrics()
    w = int(sum(f.getlength(c) + track for c in s)) + 60
    im = Image.new("RGBA", (w, asc + desc + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 30
    for c in s:
        d.text((x, 30 + asc), c, font=f, fill=fill + (255,), anchor="ls"); x += f.getlength(c) + track
    return im.crop(im.getbbox())

def put(img, s, font, size, fill, cx, cy, scale=1.0, alpha=1.0, rot=0, track=0):
    paste_c(img, text_img(s, font, size, fill, track), cx, cy, scale, rot, alpha)

# ------------------------------------------------------------------ doodles
def heart_pts(x, y, r):
    return [(x + r * 16 * math.sin(t) ** 3 / 17, y - r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 17)
            for t in np.linspace(0, 2 * math.pi, 60)]
def heart(d, x, y, r, col, outline=False, w=4):
    pts = heart_pts(x, y, r)
    if outline: d.line(pts + [pts[0]], fill=col, width=w, joint="curve")
    else: d.polygon(pts, fill=col)
def star4(d, x, y, r, col):
    pts = []
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2; rr = r if k % 2 == 0 else r * 0.3
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    d.polygon(pts, fill=col)

def bow_path(cx, cy, s):
    """polyline of a ribbon bow, drawn in one stroke: left loop, right loop, two tails."""
    pts = []
    for t in np.linspace(0, 2 * math.pi, 70):          # left loop
        pts.append((cx - s * (0.55 - 0.5 * math.cos(t)) , cy - s * 0.42 * math.sin(t) * (1 + 0.3 * math.cos(t))))
    for t in np.linspace(0, 2 * math.pi, 70):          # right loop
        pts.append((cx + s * (0.55 - 0.5 * math.cos(t)), cy - s * 0.42 * math.sin(t) * (1 + 0.3 * math.cos(t))))
    for u in np.linspace(0, 1, 30): pts.append((cx - s * 0.5 * u - s * 0.1 * math.sin(u * 3), cy + s * 1.05 * u))
    for u in np.linspace(0, 1, 30): pts.append((cx + s * 0.5 * u + s * 0.1 * math.sin(u * 3), cy + s * 1.05 * u))
    return pts
BOW = bow_path(540, 760, 230)

def gingham(w, h, col, cell=26):
    im = Image.new("RGBA", (w, h), WHITE + (255,)); a = np.array(im).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    v = ((xx // cell) % 2).astype(np.float32) * 0.5 + ((yy // cell) % 2).astype(np.float32) * 0.5
    for c in range(3): a[..., c] = 255 - (255 - col[c]) * v
    return Image.fromarray(a.astype(np.uint8))

# ------------------------------------------------------------------ background
def make_bg():
    im = Image.new("RGBA", (W, H + 400), BLUSH + (255,)); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(4)
    for i in range(46):
        x, y = rng.uniform(0, W), rng.uniform(0, H + 400)
        if i % 3 == 0: heart(d, x, y, rng.uniform(14, 24), (238, 196, 200, 255), outline=True, w=3)
        elif i % 3 == 1: star4(d, x, y, rng.uniform(8, 14), (240, 204, 160, 255))
        else: d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(240, 200, 204, 255))
    arr = np.array(im).astype(np.float32)
    yy, xx = np.mgrid[0:arr.shape[0], 0:W]
    arr[..., :3] *= (1 - 0.07 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2))[..., None]
    arr[..., :3] += np.random.default_rng(2).normal(0, 2.0, arr.shape[:2] + (1,))
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    # gingham ribbon strips in two corners
    for (cx, cy, rot) in ((70, 120, 35), (W - 60, H + 280, 35)):
        g = gingham(620, 70, PINK); paste_c(im, g, cx, cy, rot=rot, alpha=0.9)
    return im
BG = make_bg()
def bg(t):
    off = int((t * 22) % 400)
    return BG.crop((0, 400 - off, W, 400 - off + H))

# ------------------------------------------------------------------ stickers, cards
@lru_cache(None)
def sticker(text, font, size, fill, sub=None, pad=(54, 34)):
    t = text_img(text, font, size, fill)
    s2 = text_img(sub, "mo700.ttf", 30, ROSE, 6) if sub else None
    w = max(t.width, s2.width if s2 else 0) + 2 * pad[0]
    h = t.height + (s2.height + 20 if s2 else 0) + 2 * pad[1]
    im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((34, 40, 30 + w, 36 + h), radius=42, fill=(150, 80, 90, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d.rounded_rectangle((30, 30, 30 + w, 30 + h), radius=42, fill=(255, 250, 250, 255))
    # dashed stitching
    r = 30; x0, y0, x1, y1 = 30 + 16, 30 + 16, 30 + w - 16, 30 + h - 16
    for x in range(int(x0 + r), int(x1 - r), 22):
        d.line([(x, y0), (x + 11, y0)], fill=PINK + (255,), width=3); d.line([(x, y1), (x + 11, y1)], fill=PINK + (255,), width=3)
    for y in range(int(y0 + r), int(y1 - r), 22):
        d.line([(x0, y), (x0, y + 11)], fill=PINK + (255,), width=3); d.line([(x1, y), (x1, y + 11)], fill=PINK + (255,), width=3)
    for (cx, cy, a0) in ((x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90)):
        d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 90, fill=PINK + (255,), width=3)
    im.alpha_composite(t, (30 + (w - t.width) // 2, 30 + pad[1]))
    if s2: im.alpha_composite(s2, (30 + (w - s2.width) // 2, 30 + pad[1] + t.height + 20))
    return im

@lru_cache(None)
def pill(text, bgc, fg, size=34, padx=34, h=70, font="mo800.ttf", track=5):
    t = text_img(text, font, size, fg, track); w = t.width + 2 * padx
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=bgc + (255,))
    im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2)); return im

@lru_cache(None)
def card(path, width, crop=None, tape=True):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    k = width / im.width; ph = im.resize((width, int(im.height * k)), Image.LANCZOS)
    pad = 16; cw, ch = width + 2 * pad, ph.height + 2 * pad
    out = Image.new("RGBA", (cw + 80, ch + 110), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((46, 66, 40 + cw, 60 + ch), radius=18, fill=(120, 60, 70, 90))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    ImageDraw.Draw(out).rounded_rectangle((40, 50, 40 + cw, 50 + ch), radius=18, fill=WHITE + (255,))
    out.paste(ph, (40 + pad, 50 + pad))
    if tape:
        tp = gingham(220, 64, PINK, 16); a = np.array(tp); a[..., 3] = 200; tp = Image.fromarray(a)
        paste_c(out, tp, out.width / 2, 62, rot=-6)
    return out

def show_card(img, sp, t, t0, cx, cy, rot, dur):
    u = t - t0
    y = cy + 900 * (1 - ease_out(u / 0.32)); r = rot + 10 * (1 - ease_out(u / 0.4))
    z = 1.0 + 0.035 * clamp(u / dur)
    paste_c(img, sp, cx, y, z, r)

# ------------------------------------------------------------------ fx
def burst(img, t, t0, seed, origin=(540, 900), n=36, power=1.0):
    u = t - t0
    if u < 0 or u > 1.6: return
    rng = np.random.default_rng(seed); d = ImageDraw.Draw(img)
    for i in range(n):
        a = rng.uniform(0, 2 * math.pi); sp = rng.uniform(500, 1300) * power
        k = (1 - math.exp(-3 * u)) / 3
        x = origin[0] + math.cos(a) * sp * k; y = origin[1] + math.sin(a) * sp * k + 300 * u * u
        al = int(255 * clamp(1 - (u - 1.0) / 0.6)); r = rng.uniform(12, 26)
        col = [ROSE, PINK, (255, 255, 255), (240, 190, 120)][i % 4] + (al,)
        if i % 2: heart(d, x, y, r, col)
        else: star4(d, x, y, r, col)

def twinkle(img, pts, t, t0, col=(255, 246, 210)):
    d = ImageDraw.Draw(img)
    for i, (x, y) in enumerate(pts):
        ph = (t - t0) * 7 + i * 1.3
        r = 30 * max(0, math.sin(ph)) ** 2 * ease_out((t - t0 - 0.15) / 0.2)
        if r > 2: star4(d, x, y, r, col + (240,)); star4(d, x, y, r * 0.45, WHITE + (255,))

# ------------------------------------------------------------------ scenes
CH_CROP = (0, 270, 1086, 1448)            # drops the printed title of the colour sheet
CH_W = 940; CH_S = CH_W / 1086
CH_CX, CH_CY = 540, 1060
CHARMS = [((165, 600), "Sky Blue Smiley"), ((425, 660), "Red Heart"), ((625, 660), "Coffee Brown"), ((860, 660), "Lilac Flower"),
          ((230, 1130), "Baby Pink"), ((470, 1160), "Green Shell"), ((670, 1165), "Hot Pink Shell"), ((915, 1160), "Sunny Yellow Shell")]
SRC2 = Image.open(os.path.join(P, "2-bow-charms-colours.jpg")).convert("RGB")
HOP0, HOP = b(13), 0.4935 / 2

def ch_screen(px, py):
    h = (CH_CROP[3] - CH_CROP[1]) * CH_S
    return CH_CX - CH_W / 2 + px * CH_S, CH_CY - h / 2 + (py - CH_CROP[1]) * CH_S

@lru_cache(None)
def magnifier(i, R=175, zoom=2.4):
    (px, py), name = CHARMS[i]
    rs = int(R / (CH_S * zoom))
    reg = SRC2.crop((px - rs, py - rs, px + rs, py + rs)).resize((2 * R, 2 * R), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255); reg.putalpha(m)
    out = Image.new("RGBA", (2 * R + 60, 2 * R + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((26, 36, 2 * R + 34, 2 * R + 44), fill=(110, 50, 60, 110))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d.ellipse((18, 18, 2 * R + 42, 2 * R + 42), fill=WHITE + (255,))
    out.alpha_composite(reg, (30, 30))
    d.ellipse((24, 24, 2 * R + 36, 2 * R + 36), outline=PINK + (255,), width=5)
    return out

def scene_intro(t):
    img = bg(t); d = ImageDraw.Draw(img)
    n = int(len(BOW) * ease_io((t - 0.52) / 1.3))
    if n > 1: d.line(BOW[:n], fill=ROSE + (255,), width=16, joint="curve")
    if n > 3: d.ellipse((540 - 30, 760 - 30, 540 + 30, 760 + 30), fill=ROSE + (255,)) if n > 140 else None
    put(img, "psst...", "cv700.ttf", 130, COCOA, 540, 1210, ease_back((t - b(1)) / 0.3), alpha=clamp((t - b(1)) / 0.1), rot=-4)
    if t >= b(3):
        put(img, "a new year surprise just landed", "cv700.ttf", 76, ROSE, 540, 1350, ease_back((t - b(3)) / 0.3), rot=-3)
    for i, (x, y) in enumerate([(220, 520), (860, 560), (190, 1000), (880, 1020)]):
        heart(d, x, y + math.sin(t * 3 + i) * 12, 26 * ease_out((t - 0.6 - i * 0.2) / 0.3), PINK + (255,))
    return img

def scene_newin(t):
    img = bg(t); u = t - b(4); d = ImageDraw.Draw(img)
    paste_c(img, pill("NEW YEAR LAUNCH", MAROON, WHITE, 42, 44, 90), 540, 700, ease_back(u / 0.25))
    twinkle(img, [(170, 620), (910, 640), (150, 1020), (930, 1000), (540, 560)], t, b(4), (240, 196, 110))
    paste_c(img, sticker("Accessories", "ds700.ttf", 190, MAROON), 540, 920, ease_back((u - 0.1) / 0.3), rot=-3 + math.sin(t * 2) * 1.5)
    put(img, "new year, new little extras", "cv700.ttf", 80, COCOA, 540, 1150, alpha=ease_out((u - b(6) + b(4)) / 0.25))
    heart(d, 540, 1300 + math.sin(t * 5) * 8, 40 * ease_back((u - 1.2) / 0.3), ROSE + (255,))
    burst(img, t, b(4), 1, (540, 920))
    return img

def scene_header(t, t0, title, sub, tag, seed):
    img = bg(t); u = t - t0
    burst(img, t, t0, seed, (540, 930), power=1.1)
    paste_c(img, pill(tag, ROSE, WHITE, 34, 34, 76), 540, 700, ease_back(u / 0.22))
    sz = min(180, int(180 * 860 / text_img(title, "ds700.ttf", 180, MAROON).width))
    paste_c(img, sticker(title, "ds700.ttf", sz, MAROON, sub), 540, 930, ease_back((u - 0.08) / 0.3), rot=2.5 + math.sin(t * 2.4) * 1.5)
    return img

def scene_charm_styled(t):
    img = bg(t)
    show_card(img, card(os.path.join(P, "1-bow-charms-styled.jpg"), 940), t, b(10), 540, 990, -2, 1.5)
    return img

def scene_charm_colours(t):
    img = bg(t); u = t - b(13)
    paste_c(img, sticker("Pick your colour", "ds700.ttf", 104, MAROON, pad=(44, 22)), 540, 300, ease_back(u / 0.3), rot=-3)
    show_card(img, card(os.path.join(P, "2-bow-charms-colours.jpg"), CH_W, CH_CROP, tape=False), t, b(13), CH_CX, CH_CY, 0, 3.0)
    d = ImageDraw.Draw(img)
    j = int((t - HOP0) / HOP) if t >= HOP0 + 0.12 else -1
    for i in range(min(j, 7)):    # visited charms keep a little heart
        x, y = ch_screen(*CHARMS[i][0]); heart(d, x + 70, y - 70, 18, ROSE + (255,))
    if 0 <= j <= 7 and t < b(17) + 0.3:
        tt = t - (HOP0 + j * HOP)
        x, y = ch_screen(*CHARMS[j][0])
        mx = min(max(x, 225), W - 225); my = y - 40
        paste_c(img, magnifier(j), mx, my, ease_back(tt / 0.16))
        paste_c(img, pill(CHARMS[j][1], MAROON, WHITE, 32, 28, 66, "mo700.ttf", 2), mx, my + 232, ease_back((tt - 0.03) / 0.16))
    return img

def scene_break(t):     # music break: zoomed-out colour sheet + tease
    img = bg(t); u = t - (b(17) + 0.3)
    z = 1 - 0.25 * ease_io(u / 0.6)
    paste_c(img, card(os.path.join(P, "2-bow-charms-colours.jpg"), CH_W, CH_CROP, tape=False), CH_CX, CH_CY - 120 * ease_io(u / 0.6), z, -3 * ease_io(u / 0.6), alpha=1 - 0.55 * ease_io(u / 0.6))
    put(img, "wait...", "cv700.ttf", 140, COCOA, 540, 1450, ease_back((u - 0.15) / 0.3), alpha=clamp((u - 0.15) / 0.08), rot=-5)
    put(img, "there's more!", "cv700.ttf", 120, ROSE, 540, 1600, ease_back((u - 0.55) / 0.3), alpha=clamp((u - 0.55) / 0.08), rot=-3)
    return img

def scene_pair(t):
    img = bg(t); t0 = b(21)
    for k, (f, name, x, rot, dt) in enumerate([("3-rainbow-wrist-lanyard.jpg", "Rainbow Pearl Bow", 290, -4, 0), ("5-green-wrist-lanyard.jpg", "Sage Green Shell", 790, 4, 0.12)]):
        show_card(img, card(os.path.join(P, f), 470), t, t0 + dt, x, 900 + 60 * k, rot, 1.4)
        put(img, name, "cv700.ttf", 66, MAROON, x, 1330 + 60 * k, ease_back((t - t0 - 0.35 - dt) / 0.25), alpha=clamp((t - t0 - 0.35 - dt) / 0.06), rot=rot)
    put(img, "wear it · clip it · carry it", "cv700.ttf", 76, ROSE, 540, 1610, alpha=ease_out((t - t0 - 0.6) / 0.25))
    return img

def scene_uses(t, t0, f, name):
    img = bg(t)
    show_card(img, card(os.path.join(P, f), 960), t, t0, 540, 1000, 1.5 if "rainbow" in f else -1.5, 1.4)
    paste_c(img, pill(name, MAROON, WHITE, 32, 30, 70, "mo700.ttf", 3), 540, 300, ease_back((t - t0 - 0.2) / 0.25))
    return img

def scene_lily(t):
    img = bg(t); t0 = b(32)
    show_card(img, card(os.path.join(P, "7-lily-phone-lanyard.jpg"), 880), t, t0, 540, 1010, -2, 1.5)
    return img

STARS8 = [(598, 712), (708, 722), (598, 884), (690, 882), (626, 1006), (670, 1012)]
def scene_starfish(t):
    img = bg(t); t0 = b(35); cw = 880; cy = 1040
    show_card(img, card(os.path.join(P, "8-starfish-phone-lanyard.jpg"), cw), t, t0, 540, cy, 1.5, 1.5)
    if t - t0 > 0.32:
        s = cw / 1086; hh = 1448 * s
        pts = [(540 - cw / 2 + x * s, cy - hh / 2 + y * s) for x, y in STARS8]
        twinkle(img, pts, t, t0 + 0.3)
    paste_c(img, sticker("Starfish Pearl Lanyard", "ds700.ttf", 88, MAROON, "NEW", pad=(40, 20)), 540, 250, ease_back((t - t0 - 0.25) / 0.3), rot=-2)
    return img

LOGO_IM = Image.open(LOGO).convert("RGBA"); LOGO_IM = LOGO_IM.crop(LOGO_IM.getbbox())
LOGO_IM = LOGO_IM.resize((640, int(LOGO_IM.height * 640 / LOGO_IM.width)), Image.LANCZOS)
def polaroid(path, w, crop=None):
    return card(path, w, crop, tape=False)

def scene_finale(t):
    img = bg(t); t0 = b(38); u = t - t0
    minis = [("1-bow-charms-styled.jpg", 330, 190, 610, -9, 0.0, (0, 300, 1199, 1312)), ("3-rainbow-wrist-lanyard.jpg", 290, 890, 610, 8, 0.12, None),
             ("7-lily-phone-lanyard.jpg", 270, 215, 1690, 7, 0.24, None), ("8-starfish-phone-lanyard.jpg", 270, 865, 1690, -8, 0.36, None)]
    for f, w, x, y, rot, dt, cr in minis:
        sp = polaroid(os.path.join(P, f), w, cr)
        paste_c(img, sp, x + math.sin(t * 1.6 + x) * 6, y + 700 * (1 - ease_out((u - dt) / 0.35)), 1, rot + math.sin(t * 1.3 + y) * 1.2, alpha=clamp((u - dt) / 0.1))
    paste_c(img, LOGO_IM, 540, 250, ease_back((u - 0.1) / 0.3), alpha=clamp((u - 0.1) / 0.1))
    paste_c(img, pill("NEW YEAR LAUNCH", ROSE, WHITE, 40, 40, 86), 540, 900, ease_back((u - 0.45) / 0.25))
    paste_c(img, sticker("now on our website", "ds700.ttf", 110, MAROON, pad=(46, 22)), 540, 1080, ease_back((u - 0.6) / 0.3), rot=-2 + math.sin(t * 2) * 1.2)
    put(img, "Bow Charms · Wrist Lanyards · Phone Lanyards", "mo700.ttf", 30, COCOA, 540, 1210, alpha=ease_out((u - 1.0) / 0.3), track=1)
    paste_c(img, pill("kalakaricreations.com", MAROON, WHITE, 52, 46, 108, "cg700.ttf", 0), 540, 1305, ease_back((u - 1.3) / 0.3))
    put(img, "Accessories section · link in bio", "cv700.ttf", 58, ROSE, 540, 1405, alpha=ease_out((u - 1.8) / 0.3))
    burst(img, t, t0 + 0.6, 9, (540, 1080), n=44, power=1.2)
    return img

def frame(t):
    if t < b(4): img = scene_intro(t)
    elif t < b(8): img = scene_newin(t)
    elif t < b(10): img = scene_header(t, b(8), "Bow Charms", "FOR BAGS · KEYS · JEANS", "NEW CATEGORY", 2)
    elif t < b(13): img = scene_charm_styled(t)
    elif t < b(17) + 0.3: img = scene_charm_colours(t)
    elif t < b(19): img = scene_break(t)
    elif t < b(21): img = scene_header(t, b(19), "Wrist Lanyards", "LIGHT · HANDY · MULTI-PURPOSE", "NEW CATEGORY", 3)
    elif t < b(24): img = scene_pair(t)
    elif t < b(27): img = scene_uses(t, b(24), "4-rainbow-wrist-lanyard-uses.jpg", "RAINBOW PEARL BOW")
    elif t < b(30): img = scene_uses(t, b(27), "6-green-wrist-lanyard-uses.jpg", "SAGE GREEN SHELL")
    elif t < b(32): img = scene_header(t, b(30), "Phone Lanyards", "TWO NEW DESIGNS", "JUST DROPPED", 4)
    elif t < b(35): img = scene_lily(t)
    elif t < b(38): img = scene_starfish(t)
    else: img = scene_finale(t)
    return np.array(img.convert("RGB"))

def main():
    if os.environ.get("KK_PREVIEW"):
        for ts in os.environ["KK_PREVIEW"].split(","):
            Image.fromarray(frame(float(ts))).save(os.path.join(os.path.dirname(os.path.abspath(OUT)), "prev_%s.jpg" % ts), quality=88)
        return
    n = int(round(DUR * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-i", MUSIC, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", OUT)

if __name__ == "__main__":
    main()
