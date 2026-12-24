"""'The Co-ord Edit' lookbook reel (9:16, 20.16 s).

A maroon Kala Kari lookbook slides onto a sunlit linen table. Its cover opens on the beat and
pages turn on every beat (3D page turn with shadows), showing 18 of the newest 2-piece Jaipuri
cotton co-ord sets. Each page shows the name, a NEW IN stamp and the price (no sizes). The last
page is a collage ("The easiest way to dress in 2027"), the book closes to its back cover, and
the gold KK monogram spins into the full logo with the website.

Music: the reference reel's audio (music/coord-lookbook.wav).
Usage: python3 coord_lookbook_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves still frames instead.
"""
import math, os, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PH = os.path.join(ROOT, "marketing", "product-photos", "coord-lookbook")
LOGO = os.path.join(ROOT, "brand", "logo")
MUSIC = os.path.join(HERE, "music", "coord-lookbook.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-coord-lookbook.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 20.16
MAROON = (117, 44, 57)
MAROON_D = (88, 30, 41)
GOLD1, GOLD2 = (150, 112, 50), (226, 196, 128)
INK = (44, 36, 38)
MUTED = (128, 112, 108)
PAPER = (253, 251, 247)
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)

# book geometry: spine on the left so turned pages swing off-screen
PW, PHT = 860, 1180
SX, PY = 110, 372

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x, s=1.6): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1

# ------------------------------------------------------------------ products
NAMES = {1: "Lemon Yellow Floral", 2: "Peach Watercolour Floral", 3: "Wine Polka Dot", 4: "Cream Palm Print",
         5: "Sage Dotted Leaf", 6: "Rust Self-Stripe", 7: "Olive Geometric", 8: "Red & White Chevron",
         9: "White & Blue Rose", 10: "Navy Floral", 11: "Teal Botanical", 12: "Lime Green Ikat",
         13: "Grey Geometric", 14: "Teal Crochet Lace", 15: "Black Cutwork", 16: "Wine Cross-Stitch",
         17: "Teal Floral Buta", 18: "Maroon & Cream Zig-Zag"}
FILES = {}
for f in sorted(os.listdir(PH)):
    if f.endswith(".jpg"): FILES[(int(f[:2]), int(f[-5]))] = os.path.join(PH, f)
def photo(n, j=1): return Image.open(FILES[(n, j)]).convert("RGB")

def cover_crop(im, w, h, fx=0.5, fy=0.3):
    sc = max(w / im.width, h / im.height)
    im = im.resize((math.ceil(im.width * sc), math.ceil(im.height * sc)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))

def gold_fill(size, angle=0.35):
    w, h = size
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (x * math.cos(angle) + y * math.sin(angle)) / (w * math.cos(angle) + h * math.sin(angle) + 1)
    t = 0.5 + 0.5 * np.sin(t * math.pi * 3.2)
    a = np.array(GOLD1, np.float32); b = np.array(GOLD2, np.float32)
    return Image.fromarray((a + (b - a) * t[..., None]).astype(np.uint8))

def gold_text(img, xy, s, f, anchor="mm"):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).text(xy, s, font=f, fill=255, anchor=anchor)
    img.paste(gold_fill(img.size), (0, 0), m)

def paper_grain(w, h, base, sd=3.0, seed=0):
    rng = np.random.default_rng(seed)
    arr = np.array(base, np.float32) + rng.normal(0, sd, (h, w, 1))
    return Image.fromarray(np.clip(np.repeat(arr, 3, 2) if arr.shape[2] == 1 else arr, 0, 255).astype(np.uint8))

def page_base(seed=0):
    rng = np.random.default_rng(seed)
    arr = np.array(PAPER, np.float32)[None, None, :] + rng.normal(0, 1.6, (PHT, PW, 1))
    # soft gutter shading near the spine
    x = np.arange(PW, dtype=np.float32)[None, :, None]
    arr *= 1 - 0.10 * np.exp(-x / 40)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

def stamp(text1, text2, r, col=MAROON, rot=-14):
    s = 4; n = 2 * r * s
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=col + (240,))
    d.ellipse((7 * s, 7 * s, n - 7 * s, n - 7 * s), outline=GOLD2 + (255,), width=2 * s)
    f1 = F("cinzel600.ttf", int(r * 0.25 * s)); f2 = F("cg700.ttf", int(r * 0.52 * s))
    if text2:
        d.text((n / 2, n * 0.38), text1, font=f1, fill=GOLD2 + (255,), anchor="mm")
        d.text((n / 2, n * 0.62), text2, font=f2, fill=(255, 255, 255, 255), anchor="mm")
    else:
        d.text((n / 2, n / 2), text1, font=f1, fill=GOLD2 + (255,), anchor="mm")
    im = im.resize((2 * r, 2 * r), Image.LANCZOS)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def price_label(d, x, y, anchor_right=True, size=40):
    fr = ImageFont.truetype(RUPEE, int(size * 0.72)); fp = F("cg700.ttf", size)
    tw = fr.getlength("₹") + 3 + fp.getlength("799")
    x0 = x - tw if anchor_right else x
    d.text((x0, y + 2), "₹", font=fr, fill=MAROON, anchor="lm")
    d.text((x0 + fr.getlength("₹") + 3, y), "799", font=fp, fill=MAROON, anchor="lm")

def header(d, no):
    f = F("in500.ttf", 17)
    d.text((54, 34), "T H E   C O - O R D   E D I T", font=f, fill=MUTED, anchor="lm")
    d.text((PW - 46, 34), "%02d" % no, font=F("cinzel600.ttf", 20), fill=MUTED, anchor="rm")

def page_single(n, no):
    pg = page_base(n).convert("RGBA"); d = ImageDraw.Draw(pg)
    header(d, no)
    ph = cover_crop(photo(n), PW - 100, 930, 0.5, 0.25); pg.paste(ph, (50, 62))
    st = stamp("NEW IN", None, 62); pg.alpha_composite(st, (PW - 50 - st.width + 26, 62 - 26))
    d.text((54, 1050), "No. %02d" % n, font=F("cinzel600.ttf", 22), fill=GOLD1, anchor="lm")
    d.text((54, 1104), NAMES[n], font=F("pf700i.ttf", 50), fill=INK, anchor="lm")
    d.text((54, 1150), "Jaipuri cotton co-ord set", font=F("cg600i.ttf", 28), fill=MUTED, anchor="lm")
    price_label(d, PW - 54, 1104, True, 52)
    return pg.convert("RGB")

def page_duo(a, b, no):
    pg = page_base(a).convert("RGBA"); d = ImageDraw.Draw(pg)
    header(d, no)
    cw = (PW - 100 - 24) // 2
    for k, n in enumerate((a, b)):
        x = 50 + k * (cw + 24)
        pg.paste(cover_crop(photo(n), cw, 880, 0.5, 0.25), (x, 62 + (0 if k == 0 else 40)))
        y = 990 + (0 if k == 0 else 40)
        d.text((x + 4, y), "No. %02d" % n, font=F("cinzel600.ttf", 19), fill=GOLD1, anchor="lm")
        fs = 38
        while F("pf700i.ttf", fs).getlength(NAMES[n]) > cw - 8: fs -= 1
        d.text((x + 4, y + 44), NAMES[n], font=F("pf700i.ttf", fs), fill=INK, anchor="lm")
        price_label(d, x + 4, y + 90, False, 38)
    st = stamp("NEW IN", None, 54, rot=12); pg.alpha_composite(st, (PW - 50 - st.width + 24, 102 - 26))
    return pg.convert("RGB")

def page_collage():
    pg = page_base(99).convert("RGBA"); d = ImageDraw.Draw(pg)
    picks = [(3, 1), (6, 1), (8, 1), (9, 1), (11, 1), (12, 1), (14, 1), (15, 2), (18, 1)]
    cw, ch, g = 244, 300, 14
    x0 = (PW - (3 * cw + 2 * g)) // 2
    for i, (n, j) in enumerate(picks):
        pg.paste(cover_crop(photo(n, j), cw, ch, 0.5, 0.22), (x0 + (i % 3) * (cw + g), 46 + (i // 3) * (ch + g)))
    fh = F("cg700.ttf", 46)
    d.text((PW / 2, 1036), "THE EASIEST WAY TO DRESS", font=fh, fill=MAROON, anchor="mm")
    d.text((PW / 2, 1096), "IN 2027", font=fh, fill=MAROON, anchor="mm")
    d.text((PW / 2, 1146), "18 new Jaipuri cotton co-ords  ·  now live", font=F("cg600i.ttf", 30), fill=MUTED, anchor="mm")
    # the ₹ glyph isn't in Cormorant, so the price stamp draws it with DejaVu
    st = stamp_price(92, -12)
    pg.alpha_composite(st, (PW - st.width - 10, 46 + 3 * (ch + g) - st.height + 30))
    return pg.convert("RGB")

def stamp_price(r, rot):
    s = 4; n = 2 * r * s
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, n - 1, n - 1), fill=MAROON + (245,))
    d.ellipse((7 * s, 7 * s, n - 7 * s, n - 7 * s), outline=GOLD2 + (255,), width=2 * s)
    d.text((n / 2, n * 0.33), "ALL AT", font=F("cinzel600.ttf", int(r * 0.3 * s)), fill=GOLD2 + (255,), anchor="mm")
    fr = ImageFont.truetype(RUPEE, int(r * 0.36 * s)); fp = F("cg700.ttf", int(r * 0.62 * s))
    tw = fr.getlength("₹") + 2 * s + fp.getlength("799"); x = n / 2 - tw / 2
    d.text((x, n * 0.62), "₹", font=fr, fill=(255, 255, 255, 255), anchor="lm")
    d.text((x + fr.getlength("₹") + 2 * s, n * 0.6), "799", font=fp, fill=(255, 255, 255, 255), anchor="lm")
    im = im.resize((2 * r, 2 * r), Image.LANCZOS)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)

def cover_front():
    arr = np.array(MAROON, np.float32)[None, None, :] + np.random.default_rng(4).normal(0, 3.2, (PHT, PW, 1))
    y, x = np.mgrid[0:PHT, 0:PW].astype(np.float32)
    arr *= (1 - 0.18 * ((x / PW - 0.6) ** 2 + (y / PHT - 0.4) ** 2))[..., None]
    pg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(pg)
    d.rectangle((34, 34, PW - 34, PHT - 34), outline=GOLD1 + (255,), width=2)
    gold_text(pg, (PW / 2, 120), "KALA KARI CREATIONS", F("cinzel600.ttf", 30))
    gold_text(pg, (PW / 2, 166), "L O O K B O O K   ·   2 0 2 7", F("in500.ttf", 20))
    gold_text(pg, (PW / 2, 520), "Naya saal,", F("pf700i.ttf", 128))
    gold_text(pg, (PW / 2, 670), "naye co-ords.", F("pf700i.ttf", 116))
    m = Image.new("L", pg.size, 0); md = ImageDraw.Draw(m)
    md.line((PW / 2 - 150, 790, PW / 2 - 20, 790), fill=255, width=2); md.line((PW / 2 + 20, 790, PW / 2 + 150, 790), fill=255, width=2)
    md.polygon([(PW / 2, 778), (PW / 2 + 12, 790), (PW / 2, 802), (PW / 2 - 12, 790)], fill=255)
    pg.paste(gold_fill(pg.size), (0, 0), m)
    gold_text(pg, (PW / 2, 870), "THE CO-ORD EDIT", F("cinzel600.ttf", 44))
    gold_text(pg, (PW / 2, 930), "Jaipuri cotton  ·  2-piece sets", F("cg600i.ttf", 34))
    mono = MONO.resize((150, int(150 * MONO.height / MONO.width)), Image.LANCZOS)
    pg.alpha_composite(mono, (int(PW / 2 - mono.width / 2), PHT - 120 - mono.height // 2))
    return pg.convert("RGB")

def cover_back():
    arr = np.array(MAROON, np.float32)[None, None, :] + np.random.default_rng(5).normal(0, 3.2, (PHT, PW, 1))
    pg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(pg); d.rectangle((34, 34, PW - 34, PHT - 34), outline=GOLD1 + (255,), width=2)
    lg = Image.open(os.path.join(LOGO, "kalakari-logo-stacked-gold-flat.png")).convert("RGBA"); lg = lg.crop(lg.getbbox())
    lg = lg.resize((420, int(420 * lg.height / lg.width)), Image.LANCZOS)
    pg.alpha_composite(lg, (int(PW / 2 - lg.width / 2), 470 - lg.height // 2))
    gold_text(pg, (PW / 2, 860), "kalakaricreations.com", F("cg700.ttf", 56))
    gold_text(pg, (PW / 2, 930), "Handcrafted in small batches", F("cg600i.ttf", 34))
    return pg.convert("RGB")

def page_inside():   # back of a turning page: plain paper
    arr = np.array((246, 242, 234), np.float32)[None, None, :] + np.random.default_rng(7).normal(0, 1.5, (PHT, PW, 1))
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

# monogram / logos
fav = Image.open(os.path.join(LOGO, "kalakari-favicon.png")).convert("RGBA")
_a = np.array(fav.crop((55, 140, 457, 430))).astype(np.float32)
_a[..., 3] = np.clip((np.sqrt(((_a[..., :3] - np.array(MAROON)) ** 2).sum(-1)) - 40) * 4, 0, 255)
MONO = Image.fromarray(_a.astype(np.uint8)); MONO = MONO.crop(MONO.getbbox())
HLOGO = Image.open(os.path.join(LOGO, "kalakari-logo-horizontal.png")).convert("RGBA")
HLOGO = HLOGO.crop(HLOGO.getbbox()); HLOGO = HLOGO.resize((880, int(880 * HLOGO.height / HLOGO.width)), Image.LANCZOS)

# ------------------------------------------------------------------ sequence
PAGES = [cover_front(), page_single(1, 1), page_single(2, 2), page_duo(3, 4, 3), page_single(5, 4),
         page_duo(6, 7, 5), page_single(8, 6), page_duo(9, 10, 7), page_single(11, 8), page_duo(12, 13, 9),
         page_single(14, 10), page_duo(15, 16, 11), page_duo(17, 18, 12), page_collage(), cover_back()]
INSIDE = page_inside()
# landing time of each turn (on the beat): page i turns away to reveal page i+1
LAND = [2.29, 4.75, 5.27, 5.73, 6.25, 6.72, 7.24, 7.73, 8.22, 8.71, 9.20, 10.19, 11.66, 15.10]
TURN = [0.50, 0.34, 0.32, 0.32, 0.32, 0.32, 0.32, 0.32, 0.32, 0.32, 0.32, 0.40, 0.46, 0.55]
LOGO_T = 16.08

PAGE_NP = [np.array(p) for p in PAGES]
INSIDE_NP = np.array(INSIDE)

# ------------------------------------------------------------------ table
def make_table():
    rng = np.random.default_rng(8)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.array((238, 230, 218), np.float32)
    arr = base * (1 + 0.05 * (1 - y / H))[..., None]
    # linen weave
    weave = (np.sin(x * 1.9) * 0.5 + np.sin(y * 2.3) * 0.5) * 2.2
    arr += weave[..., None] + rng.normal(0, 2.0, (H, W, 1))
    # warm window light from the top right
    light = np.exp(-(((x - 900) / 700) ** 2 + ((y - 200) / 900) ** 2))
    arr = arr * (0.9 + 0.16 * light)[..., None] + np.array((10, 6, 0)) * light[..., None]
    v = 1 - 0.22 * (((x / W - 0.5) * 1.3) ** 2 + ((y / H - 0.5)) ** 2)
    return np.clip(arr * v[..., None], 0, 255).astype(np.uint8)
TABLE = make_table()

def leaf_shadow():
    s = 4; im = Image.new("L", (W // s * s, H // s * s), 0); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(3)
    for k in range(16):
        cx, cy = rng.uniform(-100, 600), rng.uniform(-200, 900)
        ang = rng.uniform(0.3, 1.2); L = rng.uniform(260, 520); wd = rng.uniform(50, 110)
        pts = []
        for j in range(30):
            u = j / 29
            px = cx + math.cos(ang) * L * u; py = cy + math.sin(ang) * L * u
            off = wd * math.sin(math.pi * u)
            pts.append((px - math.sin(ang) * off, py + math.cos(ang) * off))
        for j in range(29, -1, -1):
            u = j / 29
            px = cx + math.cos(ang) * L * u; py = cy + math.sin(ang) * L * u
            off = wd * math.sin(math.pi * u)
            pts.append((px + math.sin(ang) * off, py - math.cos(ang) * off))
        d.polygon(pts, fill=255)
    return np.array(im.filter(ImageFilter.GaussianBlur(26)), np.float32) / 255
LEAF = leaf_shadow()

def table_at(t):
    dx = int(14 * math.sin(t * 0.7)); dy = int(10 * math.sin(t * 0.5 + 1))
    sh = np.roll(np.roll(LEAF, dy, 0), dx, 1)
    return (TABLE.astype(np.float32) * (1 - 0.17 * sh[..., None])).astype(np.uint8)

# ------------------------------------------------------------------ drawing helpers
def put_page(frame, pnp, ox=0, oy=0):
    x0, y0 = SX + ox, PY + oy
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + PW), min(H, y0 + PHT)
    if xb > xa and yb > ya:
        frame[ya:yb, xa:xb] = pnp[ya - y0:yb - y0, xa - x0:xb - x0]

def book_shadow(frame, ox=0, oy=0, k=1.0):
    m = np.zeros((H, W), np.uint8)
    cv2.rectangle(m, (SX + ox + 10, PY + oy + 26), (SX + ox + PW + 18, PY + oy + PHT + 34), 255, -1)
    m = cv2.GaussianBlur(m, (0, 0), 28).astype(np.float32) / 255 * 0.42 * k
    frame[:] = (frame.astype(np.float32) * (1 - m[..., None]) + np.array((60, 40, 36)) * m[..., None]).astype(np.uint8)

def page_stack(frame, ox=0, oy=0, n=7):
    for i in range(n, 0, -1):   # visible page edges at right and bottom
        c = 232 - i * 4
        cv2.rectangle(frame, (SX + ox + i * 2, PY + oy + i * 2), (SX + ox + PW + i * 2, PY + oy + PHT + i * 2), (c, c - 3, c - 8), -1)

def warp_turn(frame, pnp, theta):
    """Draw a page rotating around the spine by theta (0 = flat, pi = fully turned)."""
    c, s = math.cos(theta), math.sin(theta)
    xe = SX + PW * c
    lift = 1 + 0.10 * s
    top, bot = PY - PHT * (lift - 1) * 0.55, PY + PHT + PHT * (lift - 1) * 0.45
    src = np.float32([[0, 0], [PW, 0], [PW, PHT], [0, PHT]])
    dst = np.float32([[SX, PY], [xe, top], [xe, bot], [SX, PY + PHT]])
    img = pnp if c >= 0 else INSIDE_NP[:, ::-1]
    if c < 0:
        dst = np.float32([[xe, top], [SX, PY], [SX, PY + PHT], [xe, bot]])
    if abs(xe - SX) < 2: return
    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(img, M, (W, H), flags=cv2.INTER_LINEAR)
    mask = cv2.warpPerspective(np.full((PHT, PW), 255, np.uint8), M, (W, H))
    # shading: darker as the page stands up
    shade = 1 - 0.38 * s if c >= 0 else 0.78 + 0.2 * (1 - s)
    # cast shadow onto the page below, just beyond the turning edge
    if c > 0:
        sm = np.zeros((H, W), np.float32)
        x_end = int(min(W, xe + 140 * s))
        if x_end > int(xe):
            ramp = np.linspace(0.42 * s, 0, x_end - int(xe))
            sm[PY:PY + PHT, int(xe):x_end] = ramp
        frame[:] = (frame.astype(np.float32) * (1 - sm[..., None])).astype(np.uint8)
    mk = (mask.astype(np.float32) / 255)[..., None]
    frame[:] = (frame.astype(np.float32) * (1 - mk) + warped.astype(np.float32) * shade * mk).astype(np.uint8)

def sheen(frame, t, t0, dur=0.9):
    u = (t - t0) / dur
    if not 0 <= u <= 1: return
    y, x = np.mgrid[PY:PY + PHT, SX:SX + PW].astype(np.float32)
    pos = SX - 300 + (PW + 600) * ease_io(u)
    band = np.exp(-(((x - pos) + (y - PY) * 0.45) / 70) ** 2) * 0.55
    reg = frame[PY:PY + PHT, SX:SX + PW].astype(np.float32)
    frame[PY:PY + PHT, SX:SX + PW] = np.clip(reg + band[..., None] * np.array((80, 64, 40)), 0, 255).astype(np.uint8)

def handheld(frame, t, zoom):
    a = 0.35 * math.sin(t * 0.9); tx = 6 * math.sin(t * 0.63); ty = 5 * math.sin(t * 0.81 + 0.4)
    M = cv2.getRotationMatrix2D((W / 2, H / 2), a, zoom); M[0, 2] += tx; M[1, 2] += ty
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ------------------------------------------------------------------ logo ending
CREAM = (250, 245, 237)
def logo_frame(t):
    lt = t - LOGO_T
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    cx, cy = W / 2, H * 0.44
    if lt < 1.9:
        k = ease_out(lt / 1.0); turns = 2.0 * (1 - k)
        sx = abs(math.cos(turns * math.pi)) * (0.3 + 0.7 * ease_back(lt / 1.0, 1.2))
        sy = 0.3 + 0.7 * ease_back(lt / 1.0, 1.2)
        mv = ease_io((lt - 1.25) / 0.45); fade = 1 - ease_io((lt - 1.55) / 0.25)
        arch_dx = -HLOGO.width / 2 + HLOGO.width * 0.095; arch_dy = HLOGO.height * 0.12
        scl = 1.3 * (1 - mv) + 0.16 * mv
        mx, my = cx + arch_dx * mv, cy + arch_dy * mv
        bw, bh = int(MONO.width * scl * sx), int(MONO.height * scl * sy)
        if bw > 2 and bh > 2 and fade > 0:
            gm = Image.new("L", (W, H), 0); r = 320 * sy * (1 - 0.6 * mv)
            ImageDraw.Draw(gm).ellipse((mx - r, my - r, mx + r, my + r), fill=int(120 * fade * ease_out(lt / 0.6)))
            gl = Image.new("RGBA", (W, H), (236, 214, 170, 0)); gl.putalpha(gm.filter(ImageFilter.GaussianBlur(80)))
            img.alpha_composite(gl)
            m = MONO.resize((bw, bh), Image.LANCZOS)
            if fade < 1:
                al = np.array(m); al[..., 3] = (al[..., 3] * fade).astype(np.uint8); m = Image.fromarray(al)
            img.alpha_composite(m, (int(mx - bw / 2), int(my - bh / 2)))
    k2 = ease_out((lt - 1.5) / 0.5)
    if k2 > 0:
        s = 0.88 + 0.12 * k2
        lg = HLOGO.resize((int(HLOGO.width * s), int(HLOGO.height * s)), Image.LANCZOS)
        al = np.array(lg); al[..., 3] = (al[..., 3] * k2).astype(np.uint8)
        img.alpha_composite(Image.fromarray(al), (int(cx - lg.width / 2), int(cy - lg.height / 2)))
    k3 = ease_out((lt - 2.1) / 0.45)
    if k3 > 0:
        lay = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.text((W / 2, 70), "The Co-ord Edit is live", font=F("pf700i.ttf", 76), fill=MAROON + (255,), anchor="mm")
        d.text((W / 2, 150), "18 NEW JAIPURI COTTON CO-ORD SETS", font=F("in500.ttf", 26), fill=MUTED + (255,), anchor="mm")
        al = np.array(lay); al[..., 3] = (al[..., 3] * k3).astype(np.uint8)
        img.alpha_composite(Image.fromarray(al), (0, int(cy + 160 + 30 * (1 - k3))))
    k4 = ease_back((lt - 2.6) / 0.4)
    if k4 > 0.01:
        pw, ph = 740, 120
        pill = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
        d.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=60, fill=MAROON + (255,))
        d.text((pw / 2, ph / 2 + 2), "kalakaricreations.com", font=F("cg700.ttf", 60), fill=(250, 244, 232, 255), anchor="mm")
        pill = pill.resize((max(1, int(pw * k4)), max(1, int(ph * k4))), Image.LANCZOS)
        img.alpha_composite(pill, (int(W / 2 - pill.width / 2), int(cy + 520 - pill.height / 2)))
    return np.array(img.convert("RGB"))

# ------------------------------------------------------------------ frame
def current(t):
    """index of the page lying flat on top, and (turning page index, theta) if a turn is running."""
    top = 0; turning = None
    for i, (land, dur) in enumerate(zip(LAND, TURN)):
        start = land - dur * 0.8
        if t >= land + dur * 0.2:
            top = i + 1
        elif t >= start:
            u = (t - start) / dur
            turning = (i, math.pi * ease_io(u)); top = i + 1
            break
        else:
            break
    return top, turning

def frame(t):
    if t >= LOGO_T:
        fr = logo_frame(t)
        if t < LOGO_T + 0.25:   # quick fade from the closed book
            prev = frame(LOGO_T - 0.001).astype(np.float32); a = (t - LOGO_T) / 0.25
            fr = (prev * (1 - a) + fr * a).astype(np.uint8)
        return fr
    f = table_at(t).copy()
    # book slides in from the right at the start, lands on the beat (0.84 s)
    k = ease_out(t / 0.84)
    ox = int((1 - k) * 1100); oy = int((1 - k) * 80)
    book_shadow(f, ox, oy)
    page_stack(f, ox, oy)
    top, turning = current(t)
    if ox == 0:
        put_page(f, PAGE_NP[min(top, len(PAGES) - 1)])
        if turning: warp_turn(f, PAGE_NP[turning[0]], turning[1])
        # spine shadow
        reg = f[PY:PY + PHT, SX:SX + 30].astype(np.float32)
        f[PY:PY + PHT, SX:SX + 30] = (reg * np.linspace(0.78, 1, 30)[None, :, None]).astype(np.uint8)
        sheen(f, t, 1.05, 0.9)
        sheen(f, t, 15.25, 0.75)
    else:
        put_page(f, PAGE_NP[0], ox, oy)
    # slow push-in while holding, gentle handheld drift
    zoom = 1.0 + 0.025 * math.sin(clamp(t / 16) * math.pi / 2)
    return handheld(f, t, zoom)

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
