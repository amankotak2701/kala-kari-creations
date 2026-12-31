"""'Pick your Long weekend VIBES' accordion reel (9:16, 8.87 s), recreating the merchant's reference.

Same layout, motion and music as the reference:
  * a strip of rounded colour panels (x 41-686, y 44-1238 in the reference's 720 px frame):
    the active panel is 411 wide, the others 96, gaps 21.
  * 0-0.45 s panels rise from the bottom one after another, headline lines rise in.
  * each look: model cut-out on a backdrop matched to the outfit (contour / swirl texture),
    headline "Pick your / Long weekend" + "VIBES" box in a deeper shade of the panel.
  * quick accordion swap to the next look on the music (2.85 s, 4.80 s).
  * 7.20 s motion-blur whoosh to white, logo card, patterned borders slide in from the sides.
Three Kala Kari pieces (none used in earlier reels):
  1 Navy Floral Print Jaipuri Cotton Co-Ord Set with Shirt Collar  (blue panel)
  2 Teal Botanical Print Jaipuri Cotton Co-Ord Set with Collar     (teal panel)
  3 Off-White Deer-Motif Co-Ord Set                                (sand panel)
Garment colours are untouched. Music: music/long-weekend.m4a (the reference's audio).
Usage: python3 long_weekend_reel.py OUT.mp4    KK_PREVIEW="t1,t2" saves stills instead.
"""
import math, os, subprocess, sys
from functools import lru_cache
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A = os.path.join(HERE, "assets", "long-weekend")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
MUSIC = os.path.join(HERE, "music", "long-weekend.m4a")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-long-weekend.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 8.87
S = 1.5                                    # reference (720 px) -> render scale
def sc(v): return v * S
X0, X1, Y0, Y1 = sc(41), sc(686), sc(44), sc(1238)
GAP, WIDE = sc(21), sc(411)
N = 3
NARROW = (X1 - X0 - WIDE - GAP * (N - 1)) / (N - 1)
PH = int(round(Y1 - Y0)); CW = int(round(WIDE)); RAD = sc(22)
WHITE = (252, 252, 251)
CUTS = [2.85, 4.80]; SWAP = 0.20; END = 7.20

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eio(x): x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3

@lru_cache(None)
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)

LOOKS = [
    dict(file="1-navy-floral-coord.png", body=2000, top=0.01, top_bg=(160, 186, 228), bot_bg=(118, 150, 206), box=(26, 50, 118), tex="topo"),
    dict(file="2-teal-botanical-coord.png", body=2000, top=0.01, top_bg=(40, 98, 94), bot_bg=(26, 74, 72), box=(84, 140, 128), tex="swirl"),
    dict(file="3-off-white-deer-coord.png", body=2480, top=0.0, top_bg=(222, 196, 128), bot_bg=(200, 168, 98), box=(176, 134, 58), tex="swirl"),
]

# ------------------------------------------------------------------ panel content (full wide size)
def _field(seed, h, w, sig):
    return cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, (h, w)).astype(np.float32), (0, 0), sig)

def backdrop(look, seed):
    h, w = PH, CW
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    u = (yy / h)[..., None]
    img = np.array(look["top_bg"], np.float32) * (1 - u) + np.array(look["bot_bg"], np.float32) * u
    img *= (1 + 0.05 * np.exp(-((xx - w * 0.5) ** 2 + (yy - h * 0.38) ** 2) / (2 * (w * 0.6) ** 2)))[..., None]
    if look["tex"] == "topo":       # topographic contour lines, strongest around the figure
        f = _field(seed, h, w, 60); f = (f - f.min()) / (f.max() - f.min())
        ph = (f * 22) % 1.0; line = np.exp(-((np.minimum(ph, 1 - ph)) / 0.035) ** 2)
        wgt = np.clip((yy - h * 0.22) / (h * 0.2), 0, 1) * (0.55 + 0.45 * np.exp(-((xx - w * 0.5) / (w * 0.7)) ** 2))
        img = img * (1 - (line * wgt * 0.48)[..., None]) + 255 * (line * wgt * 0.48)[..., None]
    else:                           # big soft light swirls
        f = _field(seed, h, w, 90) * 40
        v = np.sin(xx / w * 5.0 + yy / h * 3.0 + f * 0.9)
        band = np.clip((v - 0.55) / 0.45, 0, 1) ** 1.5
        edge = np.exp(-((v - 0.55) / 0.05) ** 2) * 0.5
        k = ((band * 0.13 + edge * 0.14) * np.clip((yy - h * 0.18) / (h * 0.25), 0, 1))[..., None]
        img = img * (1 - k) + 255 * k
    img += _field(seed + 5, h, w, 0.8)[..., None] * 1.5
    return np.clip(img, 0, 255).astype(np.uint8)

@lru_cache(None)
def content(i):
    """RGB content of panel i at full wide size, plus the model's alpha (for nothing else)."""
    look = LOOKS[i]
    bg = backdrop(look, 10 + i).astype(np.float32)
    rgba = cv2.cvtColor(cv2.imread(os.path.join(A, look["file"]), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    k = look["body"] / rgba.shape[0] if i != 2 else look["body"] * 0.80 / rgba.shape[0]
    rgba = cv2.resize(rgba, (int(rgba.shape[1] * k), int(rgba.shape[0] * k)), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    mh, mw = rgba.shape[:2]
    x0 = int(CW * 0.49 - mw / 2); y0 = int(sc(258))                  # head top just under the VIBES box
    a = np.zeros((PH, CW), np.float32); col = np.zeros((PH, CW, 3), np.float32)
    ys = slice(max(0, y0), min(PH, y0 + mh)); xs = slice(max(0, x0), min(CW, x0 + mw))
    sub = rgba[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
    a[ys, xs] = sub[..., 3] / 255.0; col[ys, xs] = sub[..., :3]
    # soft studio shadow on the backdrop (key light from front-left)
    sh = cv2.GaussianBlur(np.roll(np.roll(a, int(sc(16)), 1), int(sc(6)), 0), (0, 0), sc(14)) * 0.28
    bg = bg * (1 - sh[..., None]) + np.array(look["bot_bg"], np.float32) * 0.35 * sh[..., None]
    # light wrap so the edge picks up the backdrop colour like a real studio shot
    edge = np.clip(cv2.GaussianBlur(a, (0, 0), 2.5) - a, 0, 1)[..., None] * 0.0
    out = bg * (1 - a[..., None]) + col * a[..., None]
    inner = np.clip(a - cv2.GaussianBlur(a, (0, 0), 3), 0, 1)
    wrap = (1 - inner * 0) * np.clip(cv2.GaussianBlur(a, (0, 0), 3) * (1 - cv2.erode(a, np.ones((7, 7), np.uint8))), 0, 1)
    glow = cv2.GaussianBlur(bg, (0, 0), 8)
    out = out * (1 - wrap[..., None] * 0.22) + glow * wrap[..., None] * 0.22
    return np.clip(out, 0, 255).astype(np.uint8), np.clip(bg, 0, 255).astype(np.uint8)

# ------------------------------------------------------------------ headline
def sprite(s, font, size, fill, track=0):
    f = F(font, size)
    if track == 0:
        bb = f.getbbox(s); im = Image.new("RGBA", (bb[2] - bb[0] + 8, bb[3] - bb[1] + 8), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((4 - bb[0], 4 - bb[1]), s, font=f, fill=fill); return im
    ws = [f.getlength(c) for c in s]; tw = int(sum(ws) + track * (len(s) - 1)) + 8
    bb = f.getbbox("VIBES"); im = Image.new("RGBA", (tw, bb[3] - bb[1] + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 4
    for c, w_ in zip(s, ws): d.text((x, 4 - bb[1]), c, font=f, fill=fill); x += w_ + track
    return im

@lru_cache(None)
def headline(i):
    """headline layer in panel coordinates (wide size), RGBA."""
    look = LOOKS[i]; im = Image.new("RGBA", (CW, PH), (0, 0, 0, 0))
    l1 = sprite("Pick your", "pf600.ttf", int(sc(50)), (246, 242, 234, 255))
    l2 = sprite("Long weekend", "pf600.ttf", int(sc(50)), (246, 242, 234, 255))
    im.alpha_composite(l1, (int(sc(38)), int(sc(78)))); im.alpha_composite(l2, (int(sc(38)), int(sc(136))))
    d = ImageDraw.Draw(im)
    bx0, by0, bx1, by1 = sc(41), sc(208), sc(371), sc(286)
    d.rectangle((bx0, by0, bx1, by1), fill=look["box"] + (255,))
    v = sprite("VIBES", "mo700.ttf", int(sc(40)), (255, 255, 255, 255), track=int(sc(30)))
    im.alpha_composite(v, (int((bx0 + bx1) / 2 - v.width / 2), int((by0 + by1) / 2 - v.height / 2)))
    return im

def headline_lines(i):
    """separate line layers for the intro rise."""
    full = np.array(headline(i))
    return [(full[:int(sc(128))], 0), (full[int(sc(128)):int(sc(200))], int(sc(128))), (full[int(sc(200)):int(sc(300))], int(sc(200)))]

# ------------------------------------------------------------------ masks
@lru_cache(None)
def round_mask(w, h, r):
    ss = 3
    m = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), radius=int(r * ss), fill=255)
    return np.array(m.resize((w, h), Image.LANCZOS), np.float32) / 255.0

def active(t):
    a = 0.0
    for k, c in enumerate(CUTS):
        a += eio((t - c) / SWAP)
    return a

# ------------------------------------------------------------------ frame
def strip(t):
    """composite the panel strip over white."""
    img = np.full((H, W, 3), WHITE, np.float32)
    a = active(t)
    x = X0
    for i in range(N):
        wgt = max(0.0, 1 - abs(i - a)); pw = NARROW + (WIDE - NARROW) * wgt
        px0, pw_i = int(round(x)), int(round(pw))
        # intro: rise from the bottom, staggered
        rise = eo((t - 0.02 - 0.07 * i) / 0.34)
        top = int(round(Y0 + (1 - rise) * PH))
        if rise > 0 and pw_i > 2:
            off = 0 if i <= a else int(round(WIDE - pw))     # shrinking panels keep their left, growing ones their right
            pw_i = min(pw_i, CW); off = max(0, min(off, CW - pw_i))
            full, bgo = content(i)
            mv = clamp(wgt * 1.8)
            src = full[:, off:off + pw_i].astype(np.float32) * mv + bgo[:, off:off + pw_i].astype(np.float32) * (1 - mv)
            hl = np.array(headline(i))[:, off:off + pw_i]
            ha = hl[..., 3:4] / 255.0
            # headline: lines rise in during the intro, visible on the active panel only
            vis = clamp(wgt * 1.6 - 0.3)
            if t < 0.8:
                layer = np.zeros_like(hl)
                for li, (part, y0) in enumerate(headline_lines(i)):
                    p = eo((t - 0.22 - 0.07 * (2 - li)) / 0.28)
                    if p <= 0: continue
                    dy = int((1 - p) * sc(26)); seg = part[:, off:off + pw_i].copy(); seg[..., 3] = (seg[..., 3] * p).astype(np.uint8)
                    yy0 = y0 + dy; layer[yy0:yy0 + seg.shape[0]] = np.maximum(layer[yy0:yy0 + seg.shape[0]], seg)
                hl = layer; ha = hl[..., 3:4] / 255.0
            src = src * (1 - ha * vis) + hl[..., :3] * ha * vis
            m = round_mask(pw_i, PH, RAD).copy()
            if top > Y0:   # soft top edge while rising
                cut = top - int(round(Y0)); m[:cut] = 0
                fe = int(sc(18)); m[cut:cut + fe] *= np.linspace(0, 1, min(fe, PH - cut))[:, None]
            yA = int(round(Y0)); m3 = m[..., None]
            region = img[yA:yA + PH, px0:px0 + pw_i]
            img[yA:yA + PH, px0:px0 + pw_i] = region * (1 - m3) + src * m3
        x += pw + GAP
    return img

@lru_cache(None)
def border_strip():
    """maroon band with gold buti motifs, like the reference's patterned borders."""
    bw = int(sc(20)); im = Image.new("RGB", (bw, H), (106, 34, 48)); d = ImageDraw.Draw(im)
    gold = (212, 168, 88)
    d.line((bw - 2, 0, bw - 2, H), fill=gold, width=2)
    step = int(sc(46))
    for k, y in enumerate(range(step // 2, H, step)):
        cx = bw // 2 - 1
        if k % 2 == 0:
            for ang in range(0, 360, 60):
                r = math.radians(ang); d.ellipse((cx + 6 * math.cos(r) - 3, y + 6 * math.sin(r) - 3, cx + 6 * math.cos(r) + 3, y + 6 * math.sin(r) + 3), outline=gold)
            d.ellipse((cx - 2, y - 2, cx + 2, y + 2), fill=gold)
        else:
            d.polygon([(cx, y - 7), (cx + 4, y), (cx, y + 7), (cx - 4, y)], outline=gold)
    return np.array(im)

_L = Image.open(LOGO).convert("RGBA"); _L = _L.crop(_L.getbbox())
LOGO_IMG = _L.resize((int(sc(400)), int(_L.height * sc(400) / _L.width)), Image.LANCZOS)

def end_card(t):
    img = Image.new("RGB", (W, H), WHITE)
    la = eio((t - 7.62) / 0.26)
    if la > 0:
        lg = np.array(LOGO_IMG); lg[..., 3] = (lg[..., 3] * la).astype(np.uint8)
        img.paste(Image.fromarray(lg), (int(W / 2 - LOGO_IMG.width / 2), int(H / 2 - LOGO_IMG.height / 2 - sc(10))), Image.fromarray(lg))
        site = sprite("kalakaricreations.com", "mo700.ttf", int(sc(15)), (117, 44, 57, int(255 * clamp((t - 7.85) / 0.3))))
        img.paste(site, (int(W / 2 - site.width / 2), int(H / 2 + LOGO_IMG.height / 2 + sc(18))), site)
    out = np.array(img)
    b = border_strip(); bw = b.shape[1]
    p = eo((t - 7.68) / 0.30)
    if p > 0:
        sh = int(round((1 - p) * bw))
        out[:, :bw - sh] = b[:, sh:]                     # left border slides in
        out[:, W - (bw - sh):] = b[:, ::-1][:, :bw - sh]  # right border, mirrored
    return out

def frame(t):
    if t < END:
        return np.clip(strip(t), 0, 255).astype(np.uint8)
    if t < END + 0.30:     # whoosh: strip accelerates left with motion blur, fading to white
        u = (t - END) / 0.30
        img = strip(END - 1e-3)
        shift = int(W * 1.25 * u ** 2); speed = int(W * 2.5 * u * 0.30 / 8) + 1
        moved = np.full_like(img, 0); moved[:] = WHITE
        if shift < W: moved[:, :W - shift] = img[:, shift:]
        k = max(1, min(301, speed * 2 + 1))
        moved = cv2.blur(moved, (k, 1))
        fade = clamp((u - 0.55) / 0.45)
        moved = moved * (1 - fade) + np.array(WHITE, np.float32) * fade
        return np.clip(moved, 0, 255).astype(np.uint8)
    return end_card(t)

def main():
    if os.environ.get("KK_PREVIEW"):
        for ts in os.environ["KK_PREVIEW"].split(","):
            Image.fromarray(frame(float(ts))).save(os.path.join(os.path.dirname(os.path.abspath(OUT)), "prev_%s.jpg" % ts), quality=90)
        return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-i", MUSIC, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(DUR), OUT], stdin=subprocess.PIPE)
    for i in range(int(round(DUR * FPS))):
        p.stdin.write(np.ascontiguousarray(frame(i / FPS)).tobytes())
    p.stdin.close(); p.wait(); print("wrote", OUT)

if __name__ == "__main__":
    main()
