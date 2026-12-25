"""'New Year Gift Fest' offer reel (9:16, ~21 s), cut word-by-word on the beat.

  0.4   THE / NEW / YEAR / GIFT / FEST / IS / HERE!  -> lockup card
  4.3   STARTS / TONIGHT / 12 AM / TILL / 31st JANUARY
  6.7   SHOP / ABOVE / Rs 2,000 / GET A / LANYARD / FREE!  (gift box pops open)
  9.5   the four lanyards, two beats each, with a spinning FREE GIFT stamp and struck-out price
 13.3   PLUS / EXTRA / 10% OFF / ON YOUR FIRST ORDER / code WELCOME10 ticket
 15.6   quick outfit flashes: SUITS / CO-ORDS / KURTIS
 17.1   a maroon gift tag swings in with the full offer + website, confetti

Music: the reference reel's track, looped on the beat to 21 s (music/new-year-gift-fest.wav).
Usage: python3 gift_fest_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves still frames instead.
"""
import math, os, subprocess, sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PH = os.path.join(ROOT, "marketing", "product-photos")
MUSIC = os.path.join(HERE, "music", "new-year-gift-fest.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
RUPEE_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-new-year-gift-fest.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 21.1
MAROON = (117, 44, 57); DEEP = (74, 24, 34)
CREAM = (250, 244, 234); GOLD = (228, 188, 104); MARI = (238, 170, 52)
PAL = {"cream": (CREAM, MAROON), "maroon": (MAROON, GOLD), "mari": (MARI, DEEP)}

@lru_cache(None)
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n) if not n.startswith("/") else n, s)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_back(x, s=1.9): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1

B = [0.40, 0.97, 1.45, 1.94, 2.41, 2.88, 3.36, 3.84, 4.31, 4.78, 5.25, 5.73, 6.19, 6.66, 7.13, 7.60,
     8.08, 8.56, 9.03, 9.50, 9.97, 10.43, 10.91, 11.38, 11.86, 12.33, 12.80, 13.28, 13.75, 14.21, 14.69,
     15.16, 15.64, 16.11, 16.58, 17.06, 17.53, 18.00, 18.47, 18.94, 19.41]

# ------------------------------------------------------------------ text
@lru_cache(None)
def text_img(s, font, size, fill, track=0):
    """tight RGBA image of a string; the rupee sign comes from DejaVu (brand fonts lack it)."""
    f = F(font, size); fr = F(RUPEE_FONT, int(size * 0.86))
    parts = []
    for ch in s:
        ff = fr if ch == "₹" else f
        parts.append((ch, ff, ff.getlength(ch) + track))
    tw = int(sum(p[2] for p in parts) - track) + 4
    asc, desc = f.getmetrics()
    im = Image.new("RGBA", (tw + 40, asc + desc + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = 20
    for ch, ff, adv in parts:
        d.text((x, 20 + asc), ch, font=ff, fill=fill + (255,), anchor="ls"); x += adv
    return im.crop(im.getbbox())

def fit(s, font, cap, maxw, track=0):
    w = text_img(s, font, cap, (0, 0, 0), track).width
    return cap if w <= maxw else int(cap * maxw / w)

def paste_c(img, sp, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if alpha <= 0.003 or scale <= 0.01: return
    if abs(scale - 1) > 1e-3:
        sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BICUBIC)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

def put(img, s, font, size, fill, cx, cy, scale=1.0, alpha=1.0, rot=0, track=0, shadow=None):
    sp = text_img(s, font, size, fill, track)
    if shadow:
        sh = text_img(s, font, size, shadow, track)
        paste_c(img, sh, cx + 6 * scale, cy + 8 * scale, scale, rot, alpha * 0.35)
    paste_c(img, sp, cx, cy, scale, rot, alpha)

# ------------------------------------------------------------------ backgrounds (block-print buti pattern)
def buti(d, x, y, r, col):
    for k in range(6):
        a = k * math.pi / 3
        d.ellipse((x + math.cos(a) * r * 0.62 - r * 0.32, y + math.sin(a) * r * 0.62 - r * 0.32,
                   x + math.cos(a) * r * 0.62 + r * 0.32, y + math.sin(a) * r * 0.62 + r * 0.32), fill=col)
    d.ellipse((x - r * 0.26, y - r * 0.26, x + r * 0.26, y + r * 0.26), fill=col)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        d.ellipse((x + math.cos(a) * r * 1.35 - 4, y + math.sin(a) * r * 1.35 - 4, x + math.cos(a) * r * 1.35 + 4, y + math.sin(a) * r * 1.35 + 4), fill=col)

def make_bg(base, ink, a):
    im = Image.new("RGB", (W, H + 240), base); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    col = ink + (int(255 * a),)
    for j, y in enumerate(range(-60, H + 300, 160)):
        for x in range(-60 + (80 if j % 2 else 0), W + 120, 160):
            buti(d, x, y, 22, col)
    im = im.convert("RGBA"); im.alpha_composite(lay)
    arr = np.array(im.convert("RGB")).astype(np.float32)
    yy, xx = np.mgrid[0:arr.shape[0], 0:W]
    v = 1 - 0.18 * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
    arr *= v[..., None]
    arr += np.random.default_rng(3).normal(0, 2.6, arr.shape[:2] + (1,))
    return np.clip(arr, 0, 255).astype(np.uint8)
BGS = {"cream": make_bg(CREAM, MAROON, 0.06), "maroon": make_bg(MAROON, GOLD, 0.08), "mari": make_bg(MARI, MAROON, 0.08)}

def bg(name, t):
    off = int((t * 40) % 160)
    return Image.fromarray(BGS[name][off:off + H]).convert("RGBA")

# ------------------------------------------------------------------ photos
def cover(path, scale=1.0, fy=0.45):
    im = Image.open(path).convert("RGB"); k = max(W / im.width, H / im.height) * scale
    im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    x0 = (im.width - W) // 2; y0 = int((im.height - H) * fy)
    return im.crop((x0, y0, x0 + W, y0 + H))
@lru_cache(None)
def photo(path, fy=0.45): return cover(path, 1.12, fy)
def photo_at(path, z, fy=0.45):   # z in [1, 1.12]: zoom by cropping the pre-scaled image
    big = photo(path, fy); cw, ch = int(W * 1.12 / z), int(H * 1.12 / z)
    cw, ch = min(cw, big.width), min(ch, big.height)
    x0, y0 = (big.width - cw) // 2, (big.height - ch) // 2
    return big.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR).convert("RGBA")

G = os.path.join(PH, "new-year-gift-fest")
LANYARDS = [(os.path.join(G, "lanyard-1-classic-pearl.jpg"), "Classic Ivory Pearl", "349", 0.55),
            (os.path.join(G, "lanyard-2-ivory-braided.jpg"), "Ivory Hand-Braided", "299", 0.35),
            (os.path.join(G, "lanyard-3-pearl-rainbow.jpg"), "Pearl & Rainbow Flower", "349", 0.35),
            (os.path.join(G, "lanyard-4-taupe-jute.jpg"), "Taupe Braid · Jute Flower", "349", 0.35)]
OUTFITS = [(os.path.join(PH, "kuch-different-dikhao", "1a-teal-elephant-full.jpg"), "SUITS"),
           (os.path.join(PH, "coord-lookbook", "01-lemon-yellow-floral-mirror-collar-1.jpg"), "CO-ORDS"),
           (os.path.join(PH, "chikankari-three-shades", "navy-pose.jpg"), "KURTIS")]

# ------------------------------------------------------------------ decorations
def star4(d, x, y, r, col):
    pts = []
    for k in range(8):
        a = k * math.pi / 4 - math.pi / 2; rr = r if k % 2 == 0 else r * 0.28
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    d.polygon(pts, fill=col)

def sparkles(img, t, t0, col, n=7, seed=0, spread=(380, 300), cy=960):
    d = ImageDraw.Draw(img); rng = np.random.default_rng(seed)
    for i in range(n):
        ang = rng.uniform(0, 2 * math.pi); rad = rng.uniform(0.75, 1.0)
        x = W / 2 + math.cos(ang) * spread[0] * rad; y = cy + math.sin(ang) * spread[1] * rad
        ph = (t - t0) * 6 + i * 1.7
        r = (10 + 16 * rng.random()) * (0.5 + 0.5 * math.sin(ph)) * ease_out((t - t0 - i * 0.02) / 0.15)
        if r > 1: star4(d, x, y, r, col + (230,))

CONF_COLS = [GOLD, CREAM, MARI, (196, 74, 96), (32, 128, 128), (255, 255, 255)]
def confetti(img, t, t0, seed, n=130, origin=(540, 960), power=1.0):
    u = t - t0
    if u < 0 or u > 2.6: return
    rng = np.random.default_rng(seed); d = ImageDraw.Draw(img)
    for i in range(n):
        a = rng.uniform(-math.pi, 0) if rng.random() < 0.8 else rng.uniform(0, math.pi)
        sp = rng.uniform(700, 1900) * power
        vx, vy = math.cos(a) * sp, math.sin(a) * sp - 300
        drag = 2.2
        k = (1 - math.exp(-drag * u)) / drag
        x = origin[0] + vx * k + math.sin(u * 4 + i) * 30
        y = origin[1] + vy * k + 520 * u * u
        if not (-40 < x < W + 40 and -40 < y < H + 40): continue
        s = rng.uniform(10, 22); rot = u * rng.uniform(4, 12) + i; flip = abs(math.cos(u * 8 + i))
        col = CONF_COLS[i % len(CONF_COLS)] + (int(255 * clamp(1 - (u - 1.9) / 0.7)),)
        dx, dy = math.cos(rot) * s, math.sin(rot) * s * 0.45 * flip + 0.1
        ex, ey = -math.sin(rot) * s * 0.45 * flip, math.cos(rot) * s * 0.45 * flip
        d.polygon([(x - dx - ex, y - dy - ey), (x + dx - ex, y + dy - ey), (x + dx + ex, y + dy + ey), (x - dx + ex, y - dy + ey)], fill=col)

def gift_box(img, cx, cy, s, col, ribbon, lid_up=0.0):
    lay = Image.new("RGBA", (int(s * 2.4), int(s * 2.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ox, oy = s * 1.2, s * 1.6
    d.rounded_rectangle((ox - s * 0.8, oy - s * 0.3, ox + s * 0.8, oy + s * 0.9), radius=int(s * 0.06), fill=col)
    d.rectangle((ox - s * 0.12, oy - s * 0.3, ox + s * 0.12, oy + s * 0.9), fill=ribbon)
    ly = oy - s * 0.3 - lid_up * s * 0.9
    d.rounded_rectangle((ox - s * 0.92, ly - s * 0.32, ox + s * 0.92, ly), radius=int(s * 0.06), fill=col)
    d.rectangle((ox - s * 0.12, ly - s * 0.32, ox + s * 0.12, ly), fill=ribbon)
    for sg in (-1, 1):
        d.ellipse((ox + sg * s * 0.42 - s * 0.3, ly - s * 0.68, ox + sg * s * 0.42 + s * 0.3, ly - s * 0.3), outline=ribbon, width=int(s * 0.11))
    d.ellipse((ox - s * 0.12, ly - s * 0.46, ox + s * 0.12, ly - s * 0.24), fill=ribbon)
    paste_c(img, lay, cx, cy - s * 0.3)

def moon(img, cx, cy, r, col):
    lay = Image.new("L", (int(r * 2.2), int(r * 2.2)), 0); d = ImageDraw.Draw(lay)
    d.ellipse((r * 0.1, r * 0.1, r * 2.1, r * 2.1), fill=255); d.ellipse((r * 0.62, -r * 0.05, r * 2.5, r * 1.75), fill=0)
    sp = Image.new("RGBA", lay.size, col + (0,)); sp.putalpha(lay); paste_c(img, sp, cx, cy)

def stamp(r, text, col, ink):
    s = 3; n = int(r * 2 * s)
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=col + (255,))
    d.ellipse((n * 0.06, n * 0.06, n * 0.94, n * 0.94), outline=ink + (255,), width=int(2.5 * s))
    f = F("mo800.ttf", int(r * 0.2 * s)); fr = F(RUPEE_FONT, int(r * 0.19 * s)); L = len(text)
    for i, ch in enumerate(text):
        a = 2 * math.pi * i / L - math.pi / 2
        ci = Image.new("RGBA", (int(r * 0.4 * s), int(r * 0.4 * s)), (0, 0, 0, 0))
        ImageDraw.Draw(ci).text((ci.width / 2, ci.height / 2), ch, font=fr if ch == "₹" else f, fill=ink + (255,), anchor="mm")
        ci = ci.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
        rr = n / 2 * 0.76
        im.alpha_composite(ci, (int(n / 2 + math.cos(a) * rr - ci.width / 2), int(n / 2 + math.sin(a) * rr - ci.height / 2)))
    fb = F("mo800.ttf", int(r * 0.44 * s))
    d.text((n / 2, n / 2 - r * 0.12 * s), "FREE", font=fb, fill=ink + (255,), anchor="mm")
    d.text((n / 2, n / 2 + r * 0.3 * s), "GIFT", font=F("mo700.ttf", int(r * 0.26 * s)), fill=ink + (255,), anchor="mm")
    return im.resize((n // s, n // s), Image.LANCZOS)
STAMP = stamp(150, "  ON ORDERS ABOVE ₹2,000  •  ", MARI, DEEP)

def brand_foot(img, col, a=0.55):
    put(img, "K A L A   K A R I   C R E A T I O N S", "in500.ttf", 24, col, W / 2, 1830, alpha=a)

# ------------------------------------------------------------------ word screens
WORDS = {  # beat index -> (text, palette, size cap)
    0: ("THE", "cream", 300), 1: ("NEW", "maroon", 330), 2: ("YEAR", "mari", 330), 3: ("GIFT", "cream", 340),
    4: ("FEST", "maroon", 340), 5: ("IS", "mari", 380), 6: ("HERE!", "maroon", 330),
    8: ("STARTS", "cream", 260), 9: ("TONIGHT", "maroon", 250), 10: ("12 AM", "mari", 300), 11: ("TILL", "cream", 330),
    13: ("SHOP", "mari", 330), 14: ("ABOVE", "cream", 300), 15: ("₹2,000", "maroon", 290), 16: ("GET A", "cream", 300),
    17: ("LANYARD", "mari", 240), 18: ("FREE!", "maroon", 330),
    27: ("PLUS", "cream", 330), 28: ("EXTRA", "maroon", 300),
}
BURSTS = [(3.36, 11, (540, 980), 1.0), (9.03, 12, (540, 1060), 1.1), (14.21, 13, (540, 900), 1.0), (18.00, 14, (540, 760), 1.25)]

def word_screen(t, k):
    text, pal, cap = WORDS[k]; base, ink = PAL[pal]
    img = bg(pal, t); u = t - B[k]
    size = fit(text, "mo800.ttf", cap, 940, 6)
    sc = 1.0 + 0.35 * (1 - ease_out(u / 0.13)) + 0.025 * math.sin(clamp(u / 0.45) * math.pi)
    shake = (1 - ease_out(u / 0.2)) * 10
    cx, cy = W / 2 + math.sin(u * 90) * shake, 960 + math.cos(u * 77) * shake
    if u < 0.06:   # motion ghost
        put(img, text, "mo800.ttf", size, ink, cx, cy, sc * 1.12, 0.25, track=6)
    put(img, text, "mo800.ttf", size, ink, cx, cy, sc, track=6)
    if k == 9:
        moon(img, W / 2 + 300, 700, 70, GOLD); d = ImageDraw.Draw(img)
        for i, (x, y, r) in enumerate([(180, 650, 18), (300, 1260, 12), (860, 1250, 16), (120, 1140, 10), (960, 900, 10)]):
            star4(d, x, y, r * (0.7 + 0.3 * math.sin(t * 8 + i)), CREAM + (230,))
    if k == 10: put(img, "midnight", "ds700.ttf", 96, MAROON, W / 2, 1180, alpha=ease_out(u / 0.2))
    if k == 15:
        put(img, "worth of shopping", "ds700.ttf", 84, CREAM, W / 2, 1150, alpha=ease_out(u / 0.2))
    if k == 18:
        gift_box(img, W / 2, 690, 150, GOLD, CREAM, lid_up=ease_back((t - 9.03) / 0.3) * 0.6)
        sparkles(img, t, B[k], CREAM, 9, 5, (420, 360), 900)
    if k in (6, 4, 1): sparkles(img, t, B[k], GOLD, 6, k, (440, 280))
    brand_foot(img, ink)
    return img

# ------------------------------------------------------------------ special screens
def lockup(t):   # beat 7: the full name card
    img = bg("maroon", t); u = t - B[7]
    put(img, "The New Year", "ds700.ttf", 150, GOLD, W / 2 - 40 * (1 - ease_out(u / 0.18)), 820, alpha=ease_out(u / 0.12))
    put(img, "GIFT FEST", "mo800.ttf", fit("GIFT FEST", "mo800.ttf", 220, 960, 8), CREAM, W / 2, 1010, ease_back(u / 0.2), track=8)
    d = ImageDraw.Draw(img); g = ease_out((u - 0.08) / 0.2)
    d.line([(W / 2 - 330 * g, 1150), (W / 2 - 30, 1150)], fill=GOLD, width=3); d.line([(W / 2 + 30, 1150), (W / 2 + 330 * g, 1150)], fill=GOLD, width=3)
    star4(d, W / 2, 1150, 20 * g, GOLD + (255,))
    put(img, "IS HERE", "in500.ttf", 40, CREAM, W / 2, 1220, alpha=g, track=14)
    sparkles(img, t, B[7], GOLD, 8, 21, (470, 330))
    confetti(img, t, 3.36, 11, origin=(540, 980))
    brand_foot(img, GOLD); return img

def date_screen(t):   # beat 12
    img = bg("maroon", t); u = t - B[12]
    sc = 1 + 0.3 * (1 - ease_out(u / 0.13))
    put(img, "31st", "mo800.ttf", 330, GOLD, W / 2, 880, sc, track=4)
    put(img, "JANUARY", "mo800.ttf", fit("JANUARY", "mo800.ttf", 170, 900, 10), CREAM, W / 2, 1120, ease_back((u - 0.05) / 0.2), track=10)
    brand_foot(img, GOLD); return img

def lanyard_screen(t, i):
    path, name, price, fy = LANYARDS[i]; t0 = B[19 + 2 * i]; u = t - t0
    img = photo_at(path, 1.0 + 0.08 * clamp(u / 0.95), fy)
    if u < 0.14:   # quick wipe in from the right over the previous slide
        prev = bg("maroon", t) if i == 0 else photo_at(LANYARDS[i - 1][0], 1.08, LANYARDS[i - 1][3])
        x = int(W * (1 - ease_out(u / 0.14))); prev.alpha_composite(img.crop((0, 0, W - x, H)), (x, 0)); img = prev
    grad = np.zeros((H, W, 4), np.uint8); grad[..., :3] = DEEP
    yy = np.arange(H)[:, None]; grad[..., 3] = (np.clip((yy - 1180) / 520, 0, 1) * 235).astype(np.uint8)
    img.alpha_composite(Image.fromarray(grad))
    a = ease_out((u - 0.08) / 0.2)
    put(img, "FREE  GIFT  %d / 4" % (i + 1), "in500.ttf", 30, GOLD, W / 2, 1480, alpha=a, track=6)
    put(img, name, "pf700i.ttf", fit(name, "pf700i.ttf", 82, 940), CREAM, W / 2, 1575, alpha=a)
    pr = text_img("₹" + price, "mo700.ttf", 64, (230, 210, 200)); fr = text_img("FREE", "mo800.ttf", 92, GOLD)
    gx = W / 2 - (pr.width + 40 + fr.width) / 2
    paste_c(img, pr, gx + pr.width / 2, 1700, alpha=a * 0.85)
    d = ImageDraw.Draw(img); s = ease_out((u - 0.2) / 0.15)
    if s > 0: d.line([(gx - 6, 1704), (gx - 6 + (pr.width + 12) * s, 1696)], fill=MARI + (255,), width=7)
    paste_c(img, fr, gx + pr.width + 40 + fr.width / 2, 1695, ease_back((u - 0.25) / 0.22), alpha=clamp((u - 0.25) / 0.05))
    paste_c(img, STAMP, 860, 300, ease_back(u / 0.25) * (1 + 0.04 * math.sin(u * 10)), rot=-u * 40 + 12)
    return img

def ten_off(t):   # beat 29
    img = bg("mari", t); u = t - B[29]
    sc = 1 + 0.4 * (1 - ease_out(u / 0.13))
    put(img, "10%", "mo800.ttf", 400, DEEP, W / 2, 860, sc, track=4)
    put(img, "OFF", "mo800.ttf", 230, CREAM, W / 2, 1150, ease_back((u - 0.06) / 0.2), track=14, shadow=DEEP)
    sparkles(img, t, B[29], CREAM, 8, 31, (460, 380))
    confetti(img, t, 14.21, 13, origin=(540, 900))
    brand_foot(img, DEEP); return img

def first_order(t):   # beat 30
    img = bg("cream", t); u = t - B[30]
    put(img, "ON YOUR", "mo800.ttf", 190, MAROON, W / 2, 840, 1 + 0.3 * (1 - ease_out(u / 0.13)), track=6)
    put(img, "FIRST ORDER", "mo800.ttf", fit("FIRST ORDER", "mo800.ttf", 190, 960, 6), MAROON, W / 2, 1060, ease_back((u - 0.05) / 0.2), track=6)
    confetti(img, t, 14.21, 13, origin=(540, 900))
    brand_foot(img, MAROON); return img

def ticket_screen(t):   # beat 31
    img = bg("maroon", t); u = t - B[31]
    tw, th = 900, 430; s = 2
    tk = Image.new("RGBA", (tw * s, th * s), (0, 0, 0, 0)); d = ImageDraw.Draw(tk)
    d.rounded_rectangle((0, 0, tw * s - 1, th * s - 1), radius=30 * s, fill=CREAM + (255,))
    for sx in (0, tw * s): d.ellipse((sx - 42 * s, th * s / 2 - 42 * s, sx + 42 * s, th * s / 2 + 42 * s), fill=(0, 0, 0, 0))
    for x in range(70 * s, (tw - 70) * s, 34 * s): d.line([(x, 24 * s), (x + 18 * s, 24 * s)], fill=MAROON + (255,), width=3 * s); d.line([(x, (th - 24) * s), (x + 18 * s, (th - 24) * s)], fill=MAROON + (255,), width=3 * s)
    tk = tk.resize((tw, th), Image.LANCZOS)
    put(tk, "USE CODE", "in500.ttf", 34, MAROON, tw / 2, 110, track=12)
    put(tk, "WELCOME10", "mo800.ttf", fit("WELCOME10", "mo800.ttf", 150, 780, 4), MAROON, tw / 2, 240, track=4)
    put(tk, "at checkout", "ds700.ttf", 58, (150, 90, 80), tw / 2, 345)
    paste_c(img, tk, W / 2, 960, ease_back(u / 0.25), rot=-4 + 4 * (1 - ease_out(u / 0.3)))
    sparkles(img, t, B[31], GOLD, 7, 41, (500, 300))
    brand_foot(img, GOLD); return img

def outfit_screen(t, i):
    path, word = OUTFITS[i]; t0 = B[32 + i]; u = t - t0
    img = photo_at(path, 1.12 - 0.12 * ease_out(u / 0.45), 0.3)
    shade = Image.new("RGBA", (W, H), DEEP + (int(70 + 50 * (1 - ease_out(u / 0.1))),)); img.alpha_composite(shade)
    if u < 0.05: img.alpha_composite(Image.new("RGBA", (W, H), (255, 250, 240, int(200 * (1 - u / 0.05)))))
    put(img, word, "mo800.ttf", fit(word, "mo800.ttf", 260, 960, 8), CREAM, W / 2, 1380, 1 + 0.3 * (1 - ease_out(u / 0.13)), track=8, shadow=DEEP)
    put(img, "ALL ELIGIBLE", "in500.ttf", 34, GOLD, W / 2, 1540, alpha=ease_out((u - 0.08) / 0.15), track=12)
    return img

# ------------------------------------------------------------------ finale: swinging gift tag
TAG_W, TAG_H = 860, 1080
def tag_sprite(t):
    s = 2; n_w, n_h = TAG_W * s, TAG_H * s
    im = Image.new("RGBA", (n_w, n_h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ch = 150 * s
    d.polygon([(ch, 0), (n_w - ch, 0), (n_w, ch), (n_w, n_h), (0, n_h), (0, ch)], fill=MAROON + (255,))
    i = 22 * s; ci = ch * 0.86
    d.polygon([(i + ci - i, i), (n_w - ci, i), (n_w - i, ci), (n_w - i, n_h - i), (i, n_h - i), (i, ci)], outline=GOLD + (255,), width=3 * s)
    d.ellipse((n_w / 2 - 30 * s, 52 * s, n_w / 2 + 30 * s, 112 * s), fill=(0, 0, 0, 0), outline=GOLD + (255,), width=6 * s)
    im = im.resize((TAG_W, TAG_H), Image.LANCZOS)
    u = t - 17.06
    def A(k): return ease_out((u - k) / 0.25)
    put(im, "K A L A   K A R I   C R E A T I O N S", "in500.ttf", 26, GOLD, TAG_W / 2, 190, alpha=A(0.15))
    put(im, "New Year", "ds700.ttf", 140, GOLD, TAG_W / 2, 300, alpha=A(0.25), scale=0.85 + 0.15 * A(0.25))
    put(im, "GIFT FEST", "mo800.ttf", fit("GIFT FEST", "mo800.ttf", 150, 700, 6), CREAM, TAG_W / 2, 445, ease_back((u - 0.35) / 0.3), alpha=clamp((u - 0.35) / 0.06), track=6)
    dd = ImageDraw.Draw(im); g = A(0.5)
    dd.line([(TAG_W / 2 - 280 * g, 545), (TAG_W / 2 - 26, 545)], fill=GOLD, width=3); dd.line([(TAG_W / 2 + 26, 545), (TAG_W / 2 + 280 * g, 545)], fill=GOLD, width=3)
    star4(dd, TAG_W / 2, 545, 16 * g, GOLD + (255,))
    put(im, "FREE LANYARD", "mo800.ttf", 78, GOLD, TAG_W / 2, 625, alpha=A(0.94), track=4)
    put(im, "on orders above ₹2,000", "cg600i.ttf", 56, CREAM, TAG_W / 2, 700, alpha=A(1.0))
    put(im, "+ EXTRA 10% OFF", "mo800.ttf", 62, CREAM, TAG_W / 2, 800, alpha=A(1.41), track=3)
    put(im, "your first order · code WELCOME10", "in500.ttf", 32, (236, 214, 190), TAG_W / 2, 860, alpha=A(1.47))
    a = A(1.88)
    if a > 0:
        pw, ph = 520, 86
        pl = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); ImageDraw.Draw(pl).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=43, fill=GOLD + (255,))
        put(pl, "26 DEC – 31 JAN", "mo800.ttf", 46, DEEP, pw / 2, ph / 2 + 2, track=3)
        paste_c(im, pl, TAG_W / 2, 975, ease_back((u - 1.88) / 0.25), alpha=a)
    return im

def finale(t):
    img = bg("cream", t); u = t - 17.06
    drop = 1 - ease_out(u / 0.45)
    ang = 9 * math.exp(-1.3 * u) * math.cos(u * 4.6) if u > 0 else 0
    pivot = (W / 2, -40)
    hole = (W / 2, 200 - drop * 1300)
    L = hole[1] - pivot[1]
    hx, hy = pivot[0] + math.sin(math.radians(ang)) * L, pivot[1] + math.cos(math.radians(ang)) * L
    d = ImageDraw.Draw(img)
    d.line([pivot, (hx, hy)], fill=GOLD + (255,), width=4)
    tg = tag_sprite(t)
    sh = Image.new("RGBA", (TAG_W + 80, TAG_H + 80), (0, 0, 0, 0))
    sh.paste(Image.new("RGBA", (TAG_W, TAG_H), DEEP + (90,)), (40, 40), tg.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    # place so the hole (at tag-local (TAG_W/2, 82)) hangs on the string end, rotating around it
    def place(sp, extra=(0, 0)):
        r = sp.rotate(ang, resample=Image.BICUBIC, expand=True, center=(sp.width / 2, 82 + (sp.height - TAG_H) / 2))
        cx = hx + math.sin(math.radians(ang)) * (sp.height / 2 - 82 - (sp.height - TAG_H) / 2)
        cy = hy + math.cos(math.radians(ang)) * (sp.height / 2 - 82 - (sp.height - TAG_H) / 2)
        img.alpha_composite(r, (int(cx - r.width / 2 + extra[0]), int(cy - r.height / 2 + extra[1])))
    place(sh, (14, 22)); place(tg)
    a = ease_out((t - 18.47) / 0.3)
    if a > 0:
        pw, ph = 720, 112
        pl = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); ImageDraw.Draw(pl).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=56, fill=MAROON + (255,))
        put(pl, "kalakaricreations.com", "cg700.ttf", 58, CREAM, pw / 2, ph / 2 + 2)
        paste_c(img, pl, W / 2, 1390, ease_back((t - 18.47) / 0.3), alpha=a)
        put(img, "Add any lanyard to your cart, it's on us!", "cg600i.ttf", 44, (120, 80, 70), W / 2, 1500, alpha=ease_out((t - 18.94) / 0.3))
        put(img, "VALID TILL 31 JANUARY 2027", "in500.ttf", 28, (140, 100, 90), W / 2, 1565, alpha=ease_out((t - 19.2) / 0.3), track=4)
    sparkles(img, t, 18.0, MARI, 8, 51, (500, 560), 700)
    confetti(img, t, 18.0, 14, origin=(540, 760), power=1.25)
    return img

# ------------------------------------------------------------------ frame dispatch
def intro(t):
    img = bg("maroon", t); d = ImageDraw.Draw(img)
    r = 30 + 120 * ease_out(t / 0.4); star4(d, W / 2, 960, r, GOLD + (255,))
    for i in range(6):
        a = i * math.pi / 3 + t * 2; rr = 160 * ease_out(t / 0.4)
        star4(d, W / 2 + math.cos(a) * rr * 1.6, 960 + math.sin(a) * rr * 1.6, 14 * ease_out(t / 0.4), CREAM + (220,))
    return img

def frame(t):
    if t < B[0]: img = intro(t)
    elif t >= 17.06: img = finale(t)
    else:
        k = max(i for i, b in enumerate(B) if b <= t)
        if k in WORDS: img = word_screen(t, k)
        elif k == 7: img = lockup(t)
        elif k == 12: img = date_screen(t)
        elif 19 <= k <= 26: img = lanyard_screen(t, (k - 19) // 2)
        elif k == 29: img = ten_off(t)
        elif k == 30: img = first_order(t)
        elif k == 31: img = ticket_screen(t)
        elif 32 <= k <= 34: img = outfit_screen(t, k - 32)
        else: img = bg("cream", t)
        for t0, seed, org, pw in BURSTS[:3]:
            if t0 <= t < t0 + 0.47 and k in WORDS: confetti(img, t, t0, seed, origin=org, power=pw)
    # tiny white flash on every cut
    for b in B:
        if 0 <= t - b < 1.5 / FPS and b < 17.06:
            img.alpha_composite(Image.new("RGBA", (W, H), (255, 252, 245, 70)))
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
