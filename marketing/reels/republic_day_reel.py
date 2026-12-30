"""Republic Day reel (9:16, 35 s) for 26 January: "Bharat, in every thread".

Built from the reference slides the merchant supplied (an India map quilted from crafts and eight
artisan photos). The photos were cropped out of the screenshots and cleaned with LaMa inpainting:
the Instagram counter pill, like/comment/share icons, burned-in labels and the map slide's old
text are removed. New typography and effects are added here.

Flow: a saffron stitch traces India's outline and the craft map fills in, with "This Republic Day,
let's celebrate BHARAT / हर धागे में भारत"; then eight crafts cut on the sitar's beat (0.69 s) with
punch-zoom, whip-pan and light-leak transitions, Ken Burns motion, golden dust and grain; then a
"Happy Republic Day" finale with tricolour brush strokes and the Kala Kari logo.

Music: music/republic-day-sitar.wav (merchant's sitar track from 0:11, 35 s, faded).
Usage: python3 republic_day_reel.py OUT.mp4    KK_PREVIEW="t1,t2" saves stills instead.
"""
import math, os, subprocess, sys
from functools import lru_cache
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A = os.path.join(HERE, "assets", "republic-day")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
MUSIC = os.path.join(HERE, "music", "republic-day-sitar.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-republic-day.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 35.0
SAFFRON = (240, 128, 36); GREEN = (22, 136, 62); INK = (58, 38, 28); MAROON = (112, 30, 34)
NAVY = (24, 44, 104); CREAM = (255, 246, 228); WHITE = (255, 255, 255); GOLD = (236, 190, 90)
def B(k): return 6.23 + 0.6896 * k          # sitar beat grid (rhythm enters at 6.23 s)

CRAFTS = [  # file, name, regions, line, crop-x focus
    ("1-toda", "Toda", "TAMIL NADU", "Red & black motifs, hand-stitched by the Toda tribe of the Nilgiris.", 0.50),
    ("2-ajrakh", "Ajrakh", "GUJARAT  ·  RAJASTHAN", "Carved wooden blocks and natural dyes, printed layer by layer.", 0.50),
    ("3-dokra", "Dokra", "ODISHA  ·  WEST BENGAL  ·  CHHATTISGARH", "Ancient lost-wax metal casting, shaped entirely by hand.", 0.62),
    ("4-tangaliya", "Tangaliya", "GUJARAT", "Tiny knotted dots, woven right into the cloth.", 0.52),
    ("5-block-print", "Block Print", "RAJASTHAN", "Hand-carved blocks, stamped one motif at a time.", 0.46),
    ("6-dongaria", "Dongaria", "ODISHA", "Bright tribal embroidery from the hills of Niyamgiri.", 0.52),
    ("7-jamdani", "Jamdani", "WEST BENGAL", "Motifs woven by hand on the loom, thread by thread.", 0.55),
    ("8-chikankari", "Chikankari", "UTTAR PRADESH", "Delicate white threadwork, born in Lucknow.", 0.46),
]
TRANS = ["zoom", "whip", "leak", "zoom", "whip", "leak", "zoom"]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def eback(x, s=1.7): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1

@lru_cache(None)
def F(n, s):
    return ImageFont.truetype(n if "/" in n else os.path.join(FONTS, n), s, layout_engine=ImageFont.Layout.RAQM)

@lru_cache(None)
def T(s, font, size, fill, track=0, shadow=0, salpha=0.6):
    f = F(font, size)
    if track:
        asc, desc = f.getmetrics(); w = int(sum(f.getlength(c) + track for c in s)) + 80
        im = Image.new("RGBA", (w, asc + desc + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 40
        for c in s: d.text((x, 40 + asc), c, font=f, fill=fill + (255,), anchor="ls"); x += f.getlength(c) + track
    else:
        bb = f.getbbox(s); im = Image.new("RGBA", (bb[2] - bb[0] + 80, bb[3] - bb[1] + 80), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((40 - bb[0], 40 - bb[1]), s, font=f, fill=fill + (255,))
    im = im.crop(im.getbbox())
    if shadow:
        p = shadow * 3; o = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p), (0, 0, 0, 0))
        a = np.array(im)[..., 3]; sh = np.zeros((im.height, im.width, 4), np.uint8); sh[..., 3] = (a * salpha).astype(np.uint8)
        o.alpha_composite(Image.fromarray(sh), (p, p + shadow // 2)); o = o.filter(ImageFilter.GaussianBlur(shadow)); o.alpha_composite(im, (p, p)); im = o
    return im

def put(img, sp, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.004 or scale <= 0.01: return
    if abs(scale - 1) > 1e-3: sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BICUBIC)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

def reveal_up(img, sp, cx, cy, p, alpha=1.0):
    """text rises out of an invisible line (masked slide-up)."""
    if p <= 0: return
    h = sp.height; vis = int(h * eo(p)); off = int((1 - eo(p)) * h * 0.9)
    c = sp.crop((0, 0, sp.width, vis))
    put(img, c, cx, cy - h / 2 + off + vis / 2, alpha=alpha)

# ------------------------------------------------------------------ map scene assets
MAP_SCALE = W / 1284; MAP_Y0 = 470
@lru_cache(None)
def map_assets():
    src = cv2.cvtColor(cv2.imread(os.path.join(A, "0-map.png")), cv2.COLOR_BGR2RGB)
    m = cv2.imread(os.path.join(A, "0-map.mask.png"), 0)
    mh = int(src.shape[0] * MAP_SCALE)
    sharp = cv2.resize(src, (W, mh), interpolation=cv2.INTER_AREA)
    mm = cv2.resize(m, (W, mh), interpolation=cv2.INTER_LINEAR)
    # parchment plate: the map slide with the map painted out, extended to 9:16
    plate_src = src.copy(); plate_src = cv2.inpaint(cv2.resize(plate_src, (321, 401)), cv2.resize(cv2.dilate(m, np.ones((25, 25), np.uint8)), (321, 401)), 9, cv2.INPAINT_TELEA)
    cover = cv2.resize(plate_src, (int(1920 * 321 / 401), 1920), interpolation=cv2.INTER_CUBIC)
    x0 = (cover.shape[1] - W) // 2; cover = cover[:, x0:x0 + W]
    cover = cv2.GaussianBlur(cover, (0, 0), 6).astype(np.float32)
    rng = np.random.default_rng(5); cover += rng.normal(0, 3.0, cover.shape[:2])[..., None]
    plate = cover.copy()
    # paste the sharp slide (minus the map) so the paper grain matches near the map
    flat = cv2.resize(plate_src, (W, mh), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    flat = cv2.GaussianBlur(flat, (0, 0), 3)
    fy = np.ones(mh, np.float32); ramp = 180
    fy[:ramp] = np.linspace(0, 1, ramp); fy[-ramp:] = np.linspace(1, 0, ramp)
    a = fy[:, None, None]
    y1 = min(H, MAP_Y0 + mh)
    plate[MAP_Y0:y1] = plate[MAP_Y0:y1] * (1 - a[:y1 - MAP_Y0]) + flat[:y1 - MAP_Y0] * a[:y1 - MAP_Y0]
    plate = np.clip(plate, 0, 255).astype(np.uint8)
    full_map = np.zeros((H, W, 3), np.uint8); full_map[MAP_Y0:y1] = sharp[:y1 - MAP_Y0]
    full_m = np.zeros((H, W), np.float32); full_m[MAP_Y0:y1] = mm[:y1 - MAP_Y0] / 255.0
    cs, _ = cv2.findContours((full_m > 0.5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cnt = max(cs, key=cv2.contourArea)[:, 0, :].astype(np.float32)
    # start the stitch at the top of Kashmir and walk the coastline
    k0 = int(np.argmin(cnt[:, 1])); cnt = np.roll(cnt, -k0, axis=0)
    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(cnt, axis=0).T))]
    shadow = cv2.GaussianBlur(full_m, (0, 0), 14)
    return plate, full_map, full_m, cnt, seg, shadow

def stitch(img_np, prog, alpha):
    plate, full_map, full_m, cnt, seg, _ = map_assets()
    if prog <= 0 or alpha <= 0: return
    L = seg[-1] * prog; k = int(np.searchsorted(seg, L))
    pts = cnt[:max(2, k)]
    lay = np.zeros_like(img_np)
    dash, gap = 16, 10
    s = seg[:len(pts)]
    on = ((s % (dash + gap)) < dash)
    for i in range(1, len(pts)):
        if on[i]: cv2.line(lay, tuple(map(int, pts[i - 1])), tuple(map(int, pts[i])), SAFFRON, 5, cv2.LINE_AA)
    m = (lay.max(2) > 0).astype(np.float32)
    glow = cv2.GaussianBlur(m, (0, 0), 4) * 0.5
    a = np.clip(m + glow, 0, 1)[..., None] * alpha
    col = np.array(SAFFRON, np.float32)
    img_np[:] = (img_np * (1 - a) + col * a).astype(np.uint8)
    if prog < 1:   # glowing needle tip
        x, y = map(int, pts[-1]); g = np.zeros(img_np.shape[:2], np.float32); cv2.circle(g, (x, y), 9, 1, -1)
        g = cv2.GaussianBlur(g, (0, 0), 7)[..., None] * 0.9 * alpha
        img_np[:] = np.clip(img_np * (1 - g) + np.array((255, 236, 190)) * g, 0, 255).astype(np.uint8)

def map_frame(t):
    plate, full_map, full_m, cnt, seg, shadow = map_assets()
    img = plate.astype(np.float32)
    rp = eio((t - 1.7) / 1.8)           # radial reveal from the heart of India
    if rp > 0:
        cy0 = MAP_Y0 + 560; cx0 = 470
        yy, xx = np.ogrid[:H, :W]
        r = np.sqrt((xx - cx0) ** 2 + ((yy - cy0) * 0.9) ** 2)
        R = rp * 1050
        front = np.clip((R - r) / 90, 0, 1).astype(np.float32)
        a = (full_m * front)[..., None]
        sh = (shadow * front * 0.35)[..., None]
        img = img * (1 - sh) + np.array((70, 40, 20)) * sh
        img = img * (1 - a) + full_map * a
        # golden sparkle along the reveal front
        if rp < 1:
            band = np.clip(1 - np.abs(R - r) / 26, 0, 1) * full_m
            img += band[..., None] * np.array((255, 214, 130)) * 0.6
    img = np.clip(img, 0, 255).astype(np.uint8)
    stitch(img, eio((t - 0.35) / 2.3), 1 - clamp((t - 3.6) / 0.6))
    pil = Image.fromarray(img).convert("RGBA")
    # typography
    put(pil, T("This Republic Day, let's celebrate", "cg600i.ttf", 54, INK), W / 2, 150 - 14 * (1 - eo((t - 0.9) / 0.6)), alpha=clamp((t - 0.9) / 0.5))
    word = "BHARAT"; f = F("cinzel600.ttf", 196); xs = []; tw = sum(f.getlength(c) for c in word) + 14 * (len(word) - 1); x = W / 2 - tw / 2
    for i, c in enumerate(word):
        u = t - (1.5 + 0.12 * i); sp = T(c, "cinzel600.ttf", 196, MAROON, shadow=6, salpha=0.25)
        put(pil, sp, x + f.getlength(c) / 2, 290 - 40 * (1 - eo(u / 0.5)), alpha=clamp(u / 0.35)); x += f.getlength(c) + 14
    # gold shimmer sweeping across BHARAT
    su = (t - 2.7) / 0.9
    if 0 < su < 1:
        band = Image.new("L", (W, 260), 0); bd = ImageDraw.Draw(band); cx = -200 + su * (W + 400)
        bd.polygon([(cx - 60, 0), (cx + 20, 0), (cx + 60, 260), (cx - 20, 260)], fill=200); band = band.filter(ImageFilter.GaussianBlur(18))
        txt = Image.new("L", (W, 260), 0); x = W / 2 - tw / 2
        for c in word:
            g = T(c, "cinzel600.ttf", 196, WHITE).split()[3]; txt.paste(g, (int(x + f.getlength(c) / 2 - g.width / 2), int(130 - g.height / 2)), g); x += f.getlength(c) + 14
        a = (np.array(band, np.float32) * np.array(txt, np.float32) / 255 / 255)
        lay = np.zeros((260, W, 4), np.uint8); lay[..., :3] = (255, 226, 150); lay[..., 3] = (a * 255).astype(np.uint8)
        pil.alpha_composite(Image.fromarray(lay), (0, 290 - 130))
    put(pil, T("हर धागे में भारत", "tiro-dev.ttf", 76, SAFFRON, shadow=4, salpha=0.2), W / 2, 432, eback((t - 3.0) / 0.6) * 0.15 + 0.85, clamp((t - 3.0) / 0.4))
    # quote where the old one was (parchment, bottom right)
    qa = clamp((t - 3.7) / 0.6)
    put(pil, T("\u201c", "pf700.ttf", 200, SAFFRON), 640, 1440, alpha=qa * 0.85)
    put(pil, T("In every thread,", "cg600i.ttf", 64, INK), 845, 1520 - 16 * (1 - eo((t - 3.8) / 0.6)), alpha=clamp((t - 3.8) / 0.5))
    put(pil, T("a story of Bharat.", "cg600i.ttf", 64, INK), 860, 1596 - 16 * (1 - eo((t - 4.1) / 0.6)), alpha=clamp((t - 4.1) / 0.5))
    put(pil, T("\u201d", "pf700.ttf", 200, GREEN), 1010, 1700, alpha=clamp((t - 4.3) / 0.6) * 0.85)
    return np.array(pil.convert("RGB"))

# ------------------------------------------------------------------ craft scenes
@lru_cache(None)
def craft_src(i):
    im = cv2.cvtColor(cv2.imread(os.path.join(A, CRAFTS[i][0] + ".png")), cv2.COLOR_BGR2RGB).astype(np.float32)
    # gentle grade: lift contrast, warm the mids, unsharp to hold detail when scaled up
    blur = cv2.GaussianBlur(im, (0, 0), 2.0); im = im + (im - blur) * 0.6
    im = (im - 128) * 1.06 + 128; im[..., 0] *= 1.03; im[..., 2] *= 0.97
    return np.clip(im, 0, 255).astype(np.uint8)

@lru_cache(None)
def vignette():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.42 * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.7)) ** 2)
    return np.clip(v, 0.5, 1)[..., None]

@lru_cache(None)
def bottom_grad():
    y = np.arange(H, dtype=np.float32)
    g = np.clip((y - H * 0.56) / (H * 0.44), 0, 1) ** 1.3 * 0.86
    top = np.clip(1 - y / 300, 0, 1) ** 2 * 0.45
    return np.maximum(g, top)[:, None, None]

def photo(i, u, zoom_extra=1.0):
    src = craft_src(i); sh, sw = src.shape[:2]; fx = CRAFTS[i][4]
    k = max(W / sw, H / sh) * (1.02 + 0.07 * u) * zoom_extra
    dx = (i % 2 * 2 - 1) * 18 * (u - 0.5)
    cx = clamp(sw * fx + dx / k, W / (2 * k), sw - W / (2 * k)); cy = sh * 0.5
    M = np.array([[k, 0, W / 2 - k * cx], [0, k, H / 2 - k * cy]], np.float32)
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

class Dust:
    def __init__(s, n=40, seed=9):
        r = np.random.default_rng(seed)
        s.p = np.c_[r.uniform(0, W, n), r.uniform(0, H, n), r.uniform(-14, 14, n), r.uniform(-40, -12, n), r.uniform(1.5, 4.0, n), r.uniform(0, 6.28, n)]
    def draw(s, img, t, alpha=1.0):
        lay = np.zeros(img.shape[:2], np.float32)
        for x, y, vx, vy, r, ph in s.p:
            xx = (x + vx * t + 10 * math.sin(t + ph)) % W; yy = (y + vy * t) % H
            tw = 0.5 + 0.5 * math.sin(t * 3 + ph)
            cv2.circle(lay, (int(xx), int(yy)), int(r), 0.6 + 0.4 * tw, -1, cv2.LINE_AA)
        lay = cv2.GaussianBlur(lay, (0, 0), 1.6)[..., None] * alpha
        img[:] = np.clip(img + lay * np.array((255, 220, 150)) * 0.8, 0, 255).astype(np.uint8)
DUST = Dust()

def light_leak(img, t, strength):
    if strength <= 0: return
    yy, xx = np.ogrid[:H:4, :W:4]
    cx = W * (0.85 + 0.25 * math.sin(t * 0.7)); cy = H * (0.25 + 0.15 * math.cos(t * 0.5))
    g = np.exp(-(((xx - cx) / 520.0) ** 2 + ((yy - cy) / 760.0) ** 2)).astype(np.float32)
    g = cv2.resize(g, (W, H))[..., None] * strength
    col = np.array((255, 150, 60), np.float32)
    img[:] = np.clip(255 - (255 - img.astype(np.float32)) * (1 - g * col / 255), 0, 255).astype(np.uint8)   # screen blend

@lru_cache(None)
def tricolour_line(w=300, h=6):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = w // 3
    d.rectangle((0, 0, s, h), fill=SAFFRON + (255,)); d.rectangle((s, 0, 2 * s, h), fill=WHITE + (255,)); d.rectangle((2 * s, 0, w, h), fill=GREEN + (255,))
    return im

def wrap(s, font, size, maxw):
    f = F(font, size); words = s.split(); lines = [""]
    for w_ in words:
        tryl = (lines[-1] + " " + w_).strip()
        if f.getlength(tryl) <= maxw: lines[-1] = tryl
        else: lines.append(w_)
    return lines

def craft_text(pil, i, lt):
    name, regions, line = CRAFTS[i][1], CRAFTS[i][2], CRAFTS[i][3]
    put(pil, T("CRAFTS OF BHARAT", "mo700.ttf", 26, WHITE, 7), W / 2, 96, alpha=0.9)
    put(pil, T("%02d / %02d" % (i + 1, len(CRAFTS)), "mo700.ttf", 30, SAFFRON, 6, shadow=4), W / 2, 1352, alpha=clamp((lt - 0.05) / 0.3))
    reveal_up(pil, T(name, "pf700.ttf", 134, WHITE, shadow=10), W / 2, 1460, (lt - 0.12) / 0.45)
    lp = eo((lt - 0.4) / 0.5)
    if lp > 0:
        tl = tricolour_line(); c = tl.crop((0, 0, max(1, int(tl.width * lp)), tl.height))
        pil.alpha_composite(c, (int(W / 2 - tl.width / 2), 1556))
    put(pil, T(regions, "mo700.ttf", 33 if len(regions) < 30 else 28, CREAM, 5, shadow=5), W / 2, 1612, alpha=clamp((lt - 0.55) / 0.35))
    for k, ln in enumerate(wrap(line, "cg600i.ttf", 46, 860)):
        u = lt - 0.75 - 0.12 * k
        put(pil, T(ln, "cg600i.ttf", 46, (255, 236, 214), shadow=6), W / 2, 1690 + k * 56 - 10 * (1 - eo(u / 0.5)), alpha=clamp(u / 0.4))

def craft_frame(i, t, zoom_extra=1.0):
    t0, t1 = B(4 * i), B(4 * i + 4); u = (t - t0) / (t1 - t0)
    img = photo(i, clamp(u, -0.2, 1.2), zoom_extra).astype(np.float32)
    img = img * vignette(); g = bottom_grad(); img = img * (1 - g) + np.array((18, 10, 6)) * g
    img = np.clip(img, 0, 255).astype(np.uint8)
    light_leak(img, t, 0.16)
    DUST.draw(img, t, 0.55)
    pil = Image.fromarray(img).convert("RGBA"); craft_text(pil, i, t - t0)
    return np.array(pil.convert("RGB"))

# ------------------------------------------------------------------ finale
_L = Image.open(LOGO).convert("RGBA"); _L = _L.crop(_L.getbbox()); LOGO_IM = _L.resize((560, int(_L.height * 560 / _L.width)), Image.LANCZOS)

def brush_stroke(img, col, y, prog, amp=30, thick=58, seed=1, direction=1):
    if prog <= 0: return
    r = np.random.default_rng(seed); lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
    n = 90; xs = np.linspace(70, W - 70, n)
    if direction < 0: xs = xs[::-1]
    k = max(2, int(n * eo(prog)))
    for j in range(k):
        x = xs[j]; yy = y + amp * math.sin(j / n * math.pi * 1.1 + seed); w_ = thick * (0.55 + 0.45 * math.sin(math.pi * j / n))
        for b in range(9):   # bristles
            off = (b - 4) / 4 * w_ / 2; jit = r.normal(0, 1.5)
            d.ellipse((x - 7, yy + off - 4 + jit, x + 7, yy + off + 4 + jit), fill=int(190 + 60 * r.random()))
    lay = lay.filter(ImageFilter.GaussianBlur(1.2))
    c = Image.new("RGBA", (W, H), col + (0,)); c.putalpha(lay); img.alpha_composite(c)

def end_frame(t):
    t0 = B(32); u = t - t0
    plate, full_map, full_m, *_ = map_assets()
    img = plate.astype(np.float32)
    # small map floating in, softly
    sc = 0.5 + 0.03 * eo(u / 1.2); a0 = clamp(u / 0.6) * 0.95
    M = np.array([[sc, 0, W / 2 - sc * 470], [0, sc, 520 - sc * (MAP_Y0 + 560)]], np.float32)
    mp = cv2.warpAffine(full_map, M, (W, H)); mm = cv2.warpAffine(full_m, M, (W, H))[..., None] * a0
    sh = cv2.GaussianBlur(mm[..., 0], (0, 0), 10)[..., None] * 0.3
    img = img * (1 - sh) + np.array((70, 40, 20)) * sh
    img = img * (1 - mm) + mp * mm
    img = np.clip(img, 0, 255).astype(np.uint8)
    pil = Image.fromarray(img).convert("RGBA")
    brush_stroke(pil, SAFFRON, 925, (u - 0.5) / 0.7, seed=2)
    brush_stroke(pil, GREEN, 1255, (u - 0.8) / 0.7, seed=5, direction=-1)
    put(pil, T("Happy", "ds700.ttf", 120, WHITE, shadow=5, salpha=0.3), W / 2, 925, eback((u - 0.9) / 0.6), clamp((u - 0.9) / 0.3), -4)
    reveal_up(pil, T("Republic Day", "pf700.ttf", 138, NAVY), W / 2, 1090, (u - 1.2) / 0.6)
    put(pil, T("26 JANUARY", "mo700.ttf", 40, WHITE, 10), W / 2, 1255, alpha=clamp((u - 1.6) / 0.4))
    put(pil, T("Celebrating the hands that weave India", "cg600i.ttf", 52, INK), W / 2, 1385 - 12 * (1 - eo((u - 2.0) / 0.5)), alpha=clamp((u - 2.0) / 0.5))
    lu = u - 2.6
    put(pil, LOGO_IM, W / 2, 1560, 0.9 + 0.1 * eback(lu / 0.6), clamp(lu / 0.4))
    put(pil, T("kalakaricreations.com", "mo700.ttf", 34, MAROON, 4), W / 2, 1720, alpha=clamp((lu - 0.4) / 0.4))
    out = np.array(pil.convert("RGB")); DUST.draw(out, t, 0.5)
    return out

# ------------------------------------------------------------------ transitions & timeline
def mblur(img, k):
    k = int(k)
    return img if k < 3 else cv2.blur(img, (k, 1))

def frame(t):
    if t < B(0) - 0.6:
        out = map_frame(t)
    elif t < B(0):       # dive into the map, flash into the first craft
        u = (t - (B(0) - 0.6)) / 0.6; base = map_frame(t)
        s = 1 + 0.9 * eio(u) ** 2; M = np.array([[s, 0, W / 2 - s * 470], [0, s, H / 2 - s * (MAP_Y0 + 560)]], np.float32)
        out = cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        out = cv2.GaussianBlur(out, (0, 0), 0.1 + 6 * u ** 2)
        f = np.clip((u - 0.6) / 0.4, 0, 1) ** 2
        out = np.clip(out * (1 - f) + np.array((255, 240, 220)) * f, 0, 255).astype(np.uint8)
    elif t < B(32):
        i = min(7, int((t - B(0)) // (4 * 0.6896)))
        out = craft_frame(i, t)
        if t - B(0) < 0.3:   # flash out of the map dive
            f = 1 - (t - B(0)) / 0.3; out = np.clip(out * (1 - f) + np.array((255, 240, 220)) * f, 0, 255).astype(np.uint8)
        # transition into the next craft
        for j in range(7):
            tc = B(4 * j + 4); d = t - tc
            if -0.2 < d < 0.24:
                kind = TRANS[j]; p = (d + 0.2) / 0.44
                if kind == "zoom":
                    if d < 0:
                        a = craft_frame(j, t, 1 + 0.25 * eio(p * 2) ** 2); out = cv2.GaussianBlur(a, (0, 0), 0.1 + 5 * p)
                    else:
                        b = craft_frame(j + 1, t, 1 + 0.25 * (1 - eo((p - 0.45) / 0.55))); out = cv2.GaussianBlur(b, (0, 0), 0.1 + 5 * (1 - p))
                elif kind == "whip":
                    a = craft_frame(j, t) if d < 0.02 else None; b = craft_frame(j + 1, t) if d > -0.02 else None
                    sh = int(W * eio(p)); canvas = np.zeros((H, W, 3), np.uint8)
                    if a is not None: canvas[:, :W - sh] = a[:, sh:]
                    if b is not None: canvas[:, W - sh:] = b[:, :sh]
                    out = mblur(canvas, 90 * math.sin(math.pi * p))
                else:  # light-leak burn
                    a = craft_frame(j, t); b = craft_frame(j + 1, t); m = eio(p)
                    out = (a * (1 - m) + b * m).astype(np.uint8)
                    light_leak(out, t * 3, 1.1 * math.sin(math.pi * p))
                    f = 0.55 * math.sin(math.pi * p) ** 3; out = np.clip(out * (1 - f) + np.array((255, 214, 160)) * f, 0, 255).astype(np.uint8)
        if t > B(32) - 0.35:   # soft white into the finale
            f = eio((t - (B(32) - 0.35)) / 0.35); out = np.clip(out * (1 - f) + np.array((250, 238, 214)) * f, 0, 255).astype(np.uint8)
    else:
        out = end_frame(t)
        if t < B(32) + 0.3:
            f = 1 - (t - B(32)) / 0.3; out = np.clip(out * (1 - f) + np.array((250, 238, 214)) * f, 0, 255).astype(np.uint8)
    # fine film grain
    g = np.random.default_rng(int(t * FPS)).normal(0, 3.2, (H // 2, W // 2)).astype(np.float32)
    out = np.clip(out + cv2.resize(g, (W, H))[..., None], 0, 255).astype(np.uint8)
    return out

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
    p.stdin.close(); p.wait(); print("wrote", OUT)

if __name__ == "__main__":
    main()
