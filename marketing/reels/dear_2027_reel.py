"""'Dear 2027' wish-letter reel (9:16, 14.96 s), inspired by the merchant's reference (envelope + postcard).

Kala Kari version:
  0.20  ivory envelope with a maroon wax seal pops up on a maroon backdrop
  0.45  five polaroid prints of Kala Kari outfits fly in around it (handwritten labels)
  0.95  seal lifts, flap opens, postcard rises out and grows to centre (1.35-2.70)
  3.00  wishes appear line by line ("Dear 2027, ...")
  9.90  card shrinks back into the envelope; polaroids fly into it one by one (11.0-13.5)
  13.6  flap closes, wax seal stamps shut, "Happy New Year" sign-off.
Music: music/dear-2027.m4a (the reference's audio).
Usage: python3 dear_2027_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves stills instead.
"""
import math, os, subprocess, sys
from functools import lru_cache
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A = os.path.join(HERE, "assets", "dear-2027")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
MUSIC = os.path.join(HERE, "music", "dear-2027.m4a")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-dear-2027.mp4")

W, H, FPS, DUR = 1080, 1920, 25, 14.96
MAROON = (117, 44, 57); INK = (58, 38, 42); IVORY = (248, 242, 230); GOLD = (232, 204, 150)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def back(x, s=1.6): x = clamp(x); return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u

@lru_cache(None)
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)

# ------------------------------------------------------------------ backdrop
@lru_cache(None)
def backdrop():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.5) / H) ** 2)
    c0 = np.array((136, 38, 60), np.float32); c1 = np.array((78, 16, 32), np.float32)
    k = np.clip(r / 0.75, 0, 1)[..., None] ** 1.4
    img = c0 * (1 - k) + c1 * k
    img += cv2.GaussianBlur(np.random.default_rng(1).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.7)[..., None] * 3.0
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")

def drop_shadow(sp, blur=12, alpha=0.38):
    s = Image.new("RGBA", sp.size, (25, 5, 12, 0))
    s.putalpha(sp.split()[3].filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * alpha)); return s

def paste_c(img, sp, cx, cy, shadow=True, sh_off=(10, 16)):
    x, y = int(cx - sp.width / 2), int(cy - sp.height / 2)
    if shadow:
        pad = 30; big = Image.new("RGBA", (sp.width + 2 * pad, sp.height + 2 * pad), (0, 0, 0, 0)); big.alpha_composite(sp, (pad, pad))
        img.alpha_composite(drop_shadow(big), (x - pad + sh_off[0], y - pad + sh_off[1]))
    img.alpha_composite(sp, (x, y))

# ------------------------------------------------------------------ polaroids
POLA = [  # file, label, final (cx, cy), rotation
    ("1-palm-coord.jpg", "palm print co-ord", (240, 360), -7),
    ("2-grey-silk-kurti.jpg", "silk & mirror work", (850, 390), 6),
    ("3-olive-coord.jpg", "olive geometric co-ord", (180, 1470), 8),
    ("4-black-lace-coord.jpg", "lace-trim co-ord", (912, 1350), -7),
    ("5-coffee-tunic.jpg", "tulip pintuck tunic", (600, 1640), 3),
]
PW, PHOTO_W, PHOTO_H = 396, 352, 440

@lru_cache(None)
def polaroid(i):
    fn, label, _, _ = POLA[i]
    ph = Image.open(os.path.join(A, fn)).convert("RGB")
    k = PHOTO_W / ph.width; ph = ph.resize((PHOTO_W, int(ph.height * k)), Image.LANCZOS).crop((0, 0, PHOTO_W, PHOTO_H))
    ph = Image.fromarray(np.clip(np.array(ph, np.float32) * 1.02 + 2, 0, 255).astype(np.uint8))   # tiny print lift
    card = Image.new("RGBA", (PW, PHOTO_H + 22 + 84), (250, 248, 243, 255))
    card.paste(ph, (22, 22))
    d = ImageDraw.Draw(card)
    d.text((PW / 2, PHOTO_H + 22 + 44), label, font=F("cg600i.ttf", 34), fill=(70, 52, 56), anchor="mm")
    d.rectangle((0, 0, PW - 1, card.height - 1), outline=(228, 224, 216))
    return card

@lru_cache(None)
def pola_rot(i, ang10, sc100):
    p = polaroid(i)
    if sc100 != 100: p = p.resize((max(2, int(p.width * sc100 / 100)), max(2, int(p.height * sc100 / 100))), Image.LANCZOS)
    return p.rotate(ang10 / 10, resample=Image.BICUBIC, expand=True)

def pola_state(i, t):
    """returns (cx, cy, angle, scale, layer) ; layer 'front' or 'inside' or None"""
    _, _, (fx, fy), rot = POLA[i]
    t_in = 0.45 + 0.09 * i
    u = eo((t - t_in) / 0.55)
    if u <= 0: return None
    dx, dy = fx - W / 2, fy - 990; L = math.hypot(dx, dy)
    sx, sy = fx + dx / L * 900, fy + dy / L * 900
    cx, cy = lerp(sx, fx, u), lerp(sy, fy, u); ang = rot + (1 - u) * (35 if i % 2 else -35)
    cy += math.sin(t * 2.1 + i * 1.7) * 5 * u; ang += math.sin(t * 1.6 + i) * 0.8 * u      # gentle float
    t_out = 11.0 + 0.5 * i
    v = (t - t_out) / 0.62
    if v > 0:
        e = eio(v); mx, my = ENV_C[0], ENV_C[1] - 40
        cx, cy = lerp(cx, mx, e), lerp(cy, my - 60 * math.sin(math.pi * min(1, v)), e)
        cx = lerp(cx, mx, e); cy = lerp(cy, ENV_C[1] + 30, clamp((v - 0.6) / 0.4))
        ang = lerp(ang, 0, e); s = lerp(1.0, 0.30, e)
        if v >= 1.15: return None
        return cx, cy, ang, s, ("inside" if v > 0.62 else "front")
    return cx, cy, ang, 1.0, "front"

# ------------------------------------------------------------------ envelope
ENV_C = (540, 1000); EW, EH = 420, 280
ENV_BODY = (240, 229, 213); ENV_IN = (214, 194, 174); ENV_FLAP = (246, 237, 224); ENV_POCKET = (236, 224, 207)

def env_geom(s):
    w, h = EW * s, EH * s; x0, y0 = ENV_C[0] - w / 2, ENV_C[1] - h / 2
    return x0, y0, w, h

def draw_poly(img, pts, fill, outline=None):
    ss = 2
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    bx0, by0 = int(min(xs)) - 4, int(min(ys)) - 4; bx1, by1 = int(max(xs)) + 4, int(max(ys)) + 4
    if bx1 - bx0 < 2 or by1 - by0 < 2: return
    lay = Image.new("RGBA", ((bx1 - bx0) * ss, (by1 - by0) * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.polygon([((x - bx0) * ss, (y - by0) * ss) for x, y in pts], fill=fill + (255,), outline=(outline + (255,)) if outline else None)
    img.alpha_composite(lay.resize((bx1 - bx0, by1 - by0), Image.LANCZOS), (bx0, by0))

def env_back(img, s, flap):
    """back panel + inside + (open) flap behind the card. flap: +1 closed ... -1 fully open."""
    x0, y0, w, h = env_geom(s)
    sh = Image.new("RGBA", (int(w) + 80, int(h) + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((40, 40, 40 + w, 40 + h), fill=(0, 0, 0, 255))
    img.alpha_composite(drop_shadow(sh, 14, 0.40), (int(x0) - 40 + 10, int(y0) - 40 + 16))
    draw_poly(img, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], ENV_BODY)
    draw_poly(img, [(x0 + 6 * s, y0 + 6 * s), (x0 + w - 6 * s, y0 + 6 * s), (x0 + w - 6 * s, y0 + h * 0.6), (x0 + 6 * s, y0 + h * 0.6)], ENV_IN)
    if flap < 0:   # open flap stands up behind
        tip = y0 + flap * h * 0.62
        draw_poly(img, [(x0, y0), (x0 + w, y0), (x0 + w / 2, tip)], (232, 220, 203))

def env_front(img, s, flap, seal):
    x0, y0, w, h = env_geom(s)
    # full front face with side / bottom fold lines (card stays hidden until it rises over the top edge)
    draw_poly(img, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], ENV_POCKET)
    draw_poly(img, [(x0, y0 + 2), (x0 + w * 0.5, y0 + h * 0.58), (x0, y0 + h)], (240, 229, 213))
    draw_poly(img, [(x0 + w, y0 + 2), (x0 + w * 0.5, y0 + h * 0.58), (x0 + w, y0 + h)], (240, 229, 213))
    draw_poly(img, [(x0, y0 + h), (x0 + w / 2, y0 + h * 0.52), (x0 + w, y0 + h)], (231, 217, 199))
    if flap >= 0:
        tip = y0 + flap * h * 0.62
        draw_poly(img, [(x0 - 1, y0), (x0 + w + 1, y0), (x0 + w / 2, tip)], ENV_FLAP)
        if seal > 0:
            wax(img, x0 + w / 2, tip - 6 * s, 40 * s * seal, alpha=min(1.0, seal))

@lru_cache(None)
def wax_sprite(r):
    ss = 3; R = r * ss; size = int(R * 2.6)
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = size / 2
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48; rr = R * (1 + 0.07 * math.sin(a * 7 + 1) + 0.04 * math.sin(a * 13))
        pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
    d.polygon(pts, fill=(134, 28, 46, 255))
    d.ellipse((c - R * 0.74, c - R * 0.74, c + R * 0.74, c + R * 0.74), fill=(112, 20, 38, 255))
    d.ellipse((c - R * 0.70, c - R * 0.70, c + R * 0.70, c + R * 0.70), outline=(160, 52, 70, 255), width=max(1, int(R * 0.05)))
    d.text((c, c + R * 0.04), "KK", font=F("cinzel600.ttf", int(R * 0.62)), fill=(196, 92, 108, 255), anchor="mm")
    hl = Image.new("L", im.size, 0); ImageDraw.Draw(hl).ellipse((c - R * 0.8, c - R * 0.95, c + R * 0.1, c - R * 0.1), fill=70)
    hl = hl.filter(ImageFilter.GaussianBlur(R * 0.2))
    white = Image.new("RGBA", im.size, (255, 220, 225, 0)); white.putalpha(Image.fromarray(np.minimum(np.array(hl), np.array(im.split()[3]))))
    im.alpha_composite(white)
    return im.resize((size // ss, size // ss), Image.LANCZOS)

def wax(img, cx, cy, r, alpha=1.0):
    if r < 2: return
    sp = wax_sprite(int(r)).copy()
    if alpha < 1: a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    paste_c(img, sp, cx, cy, shadow=True, sh_off=(3, 5))

# ------------------------------------------------------------------ postcard
CW_, CH_ = 960, 636
LINES = ["Dear 2027,", "More handcrafted favourites", "Fewer \u2018nothing to wear\u2019 days", "New prints to fall in love with",
         "Colours that feel like me", "An outfit for every mood", "A little more Kala Kari every day"]
LINE_T = [3.0, 3.9, 4.8, 5.7, 6.6, 7.5, 8.4]

@lru_cache(None)
def card_base():
    im = Image.new("RGBA", (CW_, CH_), IVORY + (255,))
    g = cv2.GaussianBlur(np.random.default_rng(5).normal(0, 1, (CH_, CW_)).astype(np.float32), (0, 0), 1.0) * 3
    a = np.array(im).astype(np.float32); a[..., :3] += g[..., None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    L = Image.open(LOGO).convert("RGBA"); L = L.crop(L.getbbox()); L = L.resize((330, int(L.height * 330 / L.width)), Image.LANCZOS)
    im.alpha_composite(L, (int(CW_ * 0.235 - L.width / 2), int(CH_ * 0.52 - L.height / 2)))
    d.text((CW_ * 0.235, CH_ * 0.52 + L.height / 2 + 34), "handcrafted with love", font=F("cg600i.ttf", 28), fill=(120, 80, 86), anchor="mm")
    d.line((CW_ * 0.47, CH_ * 0.16, CW_ * 0.47, CH_ * 0.90), fill=INK, width=3)
    # stamp: scalloped maroon square with the jharokha emblem
    sx0, sy0, ss_ = int(CW_ * 0.80), int(CH_ * 0.08), 124
    st = Image.new("RGBA", (ss_, ss_), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rectangle((0, 0, ss_ - 1, ss_ - 1), fill=(150, 36, 58, 255))
    for k in range(0, ss_ + 1, 14):
        for (x, y) in [(k, 0), (k, ss_ - 1), (0, k), (ss_ - 1, k)]:
            sd.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(0, 0, 0, 0))
    sd.rectangle((12, 12, ss_ - 13, ss_ - 13), outline=(235, 200, 170, 255), width=2)
    E = L.crop((0, 0, int(L.width * 0.215), L.height)); E = E.crop(E.getbbox()); E = E.resize((int(E.width * 74 / E.height), 74), Image.LANCZOS)
    ew = Image.new("RGBA", E.size, (250, 232, 210, 0)); ew.putalpha(E.split()[3]); st.alpha_composite(ew, (ss_ // 2 - E.width // 2, ss_ // 2 - 37))
    im.alpha_composite(st, (sx0, sy0))
    # postmark
    pc = (int(CW_ * 0.755), int(CH_ * 0.185)); r = 56
    d.ellipse((pc[0] - r, pc[1] - r, pc[0] + r, pc[1] + r), outline=INK, width=3)
    d.text((pc[0], pc[1] - 20), "JAN", font=F("cinzel600.ttf", 24), fill=INK, anchor="mm")
    d.text((pc[0], pc[1] + 14), "28 \u00b7 2027", font=F("cg700.ttf", 24), fill=INK, anchor="mm")
    for k in range(4):
        y = pc[1] - 30 + k * 20; pts = [(pc[0] - r - 150 + x, y + 6 * math.sin(x / 11)) for x in range(0, 150, 3)]
        d.line(pts, fill=INK, width=3)
    # dashed rules
    x0, x1 = CW_ * 0.50, CW_ * 0.955
    for k in range(len(LINES)):
        y = CH_ * 0.40 + k * 56 + 14
        x = x0
        while x < x1: d.line((x, y, min(x + 7, x1), y), fill=(150, 130, 130), width=2); x += 12
    return im

def card_image(t):
    im = card_base().copy(); d = ImageDraw.Draw(im)
    x0 = CW_ * 0.50
    for k, (ln, t0) in enumerate(zip(LINES, LINE_T)):
        u = clamp((t - t0) / 0.5)
        if u <= 0: continue
        f = F("cg700.ttf", 37) if k == 0 else F("cg600.ttf", 35)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text((x0, CH_ * 0.40 + k * 56 + 8), ln, font=f, fill=INK + (255,), anchor="ls")
        if u < 1:   # left-to-right "written" wipe
            tw = f.getlength(ln); m = np.array(lay); cut = int(x0 + tw * u); m[:, cut:] = 0
            fe = 18; s0 = max(0, cut - fe); m[:, s0:cut, 3] = (m[:, s0:cut, 3] * np.linspace(1, 0, cut - s0)[None, :]).astype(np.uint8); lay = Image.fromarray(m)
        im.alpha_composite(lay)
    return im

@lru_cache(None)
def card_small(w100, done):
    c = card_image(99 if done else 0)
    return c.resize((max(2, int(CW_ * w100 / 1000)), max(2, int(CH_ * w100 / 1000))), Image.LANCZOS)

def card_state(t):
    """(cx, cy, width, layer) layer 'inside' (between back & pocket) or 'top'."""
    _, y0, _, h = env_geom(1.0)
    in_w = EW * 0.86
    inside_c = (ENV_C[0], ENV_C[1]); peek_c = (ENV_C[0], y0 - 60); big_c = (W / 2, 990)
    if t < 1.35: return inside_c[0], inside_c[1], in_w, "inside"
    if t < 1.95:
        u = eio((t - 1.35) / 0.6); return peek_c[0], lerp(inside_c[1], peek_c[1], u), in_w, "inside"
    if t < 9.9:
        u = eio((t - 1.95) / 0.75); return lerp(peek_c[0], big_c[0], u), lerp(peek_c[1], big_c[1], u), lerp(in_w, CW_, u), "top"
    if t < 10.5:
        u = eio((t - 9.9) / 0.6); return lerp(big_c[0], peek_c[0], u), lerp(big_c[1], peek_c[1], u), lerp(CW_, in_w, u), "top"
    u = eio((t - 10.5) / 0.45); return peek_c[0], lerp(peek_c[1], inside_c[1], u), in_w, "inside"

# ------------------------------------------------------------------ frame
def frame(t):
    img = backdrop().copy()
    s = back((t - 0.20) / 0.35) if t < 14.6 else 1.0
    if t < 0.20: s = 0
    # flap: closed (+1) until 0.95, opens by 1.30, closes 13.6-13.95
    flap = 1 - 2 * eio((t - 0.95) / 0.35)
    if t >= 13.6: flap = -1 + 2 * eio((t - 13.6) / 0.35)
    seal = 1 - clamp((t - 0.80) / 0.18)
    if t >= 13.95: seal = 1.4 - 0.4 * eo((t - 13.95) / 0.16) if t < 14.11 else 1.0
    seal_on = t < 0.98 or t >= 13.95
    # polaroids on the front layer (behind the big card)
    states = [pola_state(i, t) for i in range(len(POLA))]
    for i, stt in enumerate(states):
        if stt and stt[4] == "front" and t < 11.0:
            cx, cy, ang, sc, _ = stt; paste_c(img, pola_rot(i, int(round(ang * 10)), int(round(sc * 100))), cx, cy)
    if s > 0:
        env_back(img, s, flap)
        ccx, ccy, cw, layer = card_state(t)
        if layer == "inside" and s >= 0.99:
            paste_c(img, card_small(int(cw / CW_ * 1000), t > 9), ccx, ccy, shadow=False)
        for i, stt in enumerate(states):
            if stt and stt[4] == "inside":
                cx, cy, ang, sc, _ = stt; paste_c(img, pola_rot(i, int(round(ang * 10)), int(round(sc * 100))), cx, cy, shadow=False)
        env_front(img, s, flap, seal if seal_on else 0)
    # polaroids flying into the envelope pass in front of it
    for i, stt in enumerate(states):
        if stt and stt[4] == "front" and t >= 11.0:
            cx, cy, ang, sc, _ = stt; paste_c(img, pola_rot(i, int(round(ang * 10)), int(round(sc * 100))), cx, cy)
    if s > 0:
        ccx, ccy, cw, layer = card_state(t)
        if layer == "top":
            if abs(cw - CW_) < 1: c = card_image(t)
            else: c = card_small(int(cw / CW_ * 1000), t > 9)
            paste_c(img, c, ccx, ccy, sh_off=(12, 20))
    # sign-off
    if t >= 14.1:
        a = eio((t - 14.1) / 0.45)
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.text((W / 2, 1245), "HERE'S TO 2027", font=F("cinzel600.ttf", 64), fill=GOLD + (int(255 * a),), anchor="mm")
        d.text((W / 2, 1325), "love, Kala Kari Creations", font=F("cg600i.ttf", 46), fill=(246, 232, 214, int(255 * a)), anchor="mm")
        img.alpha_composite(lay)
    return np.array(img.convert("RGB"))

def main():
    if os.environ.get("KK_PREVIEW"):
        for ts in os.environ["KK_PREVIEW"].split(","):
            Image.fromarray(frame(float(ts))).save(os.path.join(os.path.dirname(os.path.abspath(OUT)), "prev_%s.jpg" % ts), quality=90)
        return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-i", MUSIC, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(DUR), OUT], stdin=subprocess.PIPE)
    for i in range(int(round(DUR * FPS))):
        p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait(); print("wrote", OUT)

if __name__ == "__main__":
    main()
