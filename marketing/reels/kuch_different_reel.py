"""'Customer ne bola "kuch different dikhao"' reel (9:16).

A typewriter hook on a dark maroon screen. On the music drop, 4 new 3-piece suits flash in
on the beat: full look, then embroidery close-up. Each has a name, sizes and price tag.
It ends on a "Shop now" card.

Music: the trending audio from the reference reel, with its last bar repeated once
(music/kuch-different-dikhao-ext.wav) to make room for the end card.

Usage: python3 kuch_different_reel.py OUT.mp4   (fonts from $KK_FONTS)
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PH = os.path.join(ROOT, "marketing", "product-photos", "kuch-different-dikhao")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal-inverse.png")
MUSIC = os.path.join(HERE, "music", "kuch-different-dikhao-ext.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-kuch-different-dikhao.mp4")

W, H, FPS = 1080, 1920, 30
DUR = 14.87
CREAM = (247, 242, 233)
GOLD = (217, 188, 121)
GOLD_D = (142, 106, 46)
MAROON = (117, 44, 57)

def font(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)
F_TYPE = font("cg600.ttf", 122)
F_TYPE_I = font("cg600i.ttf", 130)
F_SUB = font("cg600i.ttf", 78)
F_NAME = font("cg700.ttf", 82)
F_CAPS = font("in500.ttf", 27)
F_CHIP = font("in500.ttf", 31)
F_COUNT = font("cinzel600.ttf", 38)
F_PRICE = font("cinzel600.ttf", 44)
F_RUPEE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
F_END_T = font("cg600i.ttf", 120)
F_END_S = font("cg700.ttf", 92)
F_END_URL = font("cg700.ttf", 64)

# ---------------------------------------------------------------- timeline (seconds)
DROP = 4.57                      # first hit after the build-up silence
SLOTS = [  # start, close-up cut, end, photo A, photo B, name, caps A, caps B, sizes A, sizes B, price
    (4.57, 5.53, 6.06, "1a-teal-elephant-full.jpg", "1b-teal-elephant-closeup.jpg",
     "Teal Elephant\nEmbroidered Suit", "JAIPURI COTTON  ·  3-PIECE SUIT", None, ["M", "XL", "2XL"], None, "1,999"),
    (6.06, 7.11, 8.16, "2a-maroon-bandhani-full.jpg", "2b-maroon-bandhani-closeup.jpg",
     "Maroon Bandhani\nPrint Suit", "JAIPURI COTTON  ·  3-PIECE SUIT", None, ["M", "L", "2XL"], None, "1,999"),
    (8.16, 9.21, 10.27, "3a-pink-rose-full.jpg", "3b-pink-rose-closeup.jpg",
     "Pink Rose\nEmbroidered Suit", "JAIPURI COTTON  ·  3-PIECE SUIT", None, ["M", "XL", "2XL"], None, "1,999"),
    (10.27, 11.32, 12.37, "4a-white-pink-full.jpg", "4b-sky-blue-full.jpg",
     "Thread Embroidered\nJaipuri Suit", "WHITE & PINK  ·  3-PIECE SUIT", "SKY BLUE  ·  3-PIECE SUIT",
     ["L", "XL"], ["3XL"], "1,699"),
]
END = 12.37

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x, s=1.7):
    x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1

# ---------------------------------------------------------------- shared assets
def emoji(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((int(size * im.width / im.height), size), Image.LANCZOS)
EYES = emoji("👀", 112)
POINT = emoji("👇", 76)
RELIEVED = emoji("😌", 92)

def gold_fill(w, h):
    top, mid, bot = np.array(GOLD_D), np.array((243, 223, 166)), np.array(GOLD)
    rows = []
    for t in np.linspace(0, 1, h):
        c = (top + (mid - top) * t / 0.5) if t < 0.5 else (mid + (bot - mid) * (t - 0.5) / 0.5)
        rows.append(c)
    arr = np.repeat(np.array(rows, np.uint8)[:, None, :], w, axis=1)
    return Image.fromarray(arr, "RGB")

def make_bg():
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * 0.44) / H) ** 2 * 1.6)
    t = np.clip(d / 0.75, 0, 1)[..., None]
    inner, outer = np.array((86, 26, 38)), np.array((14, 5, 8))
    arr = inner * (1 - t) + outer * t
    rng = np.random.default_rng(7)
    arr += rng.normal(0, 3.0, arr.shape)  # fine grain so the gradient does not band
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
BG = make_bg()

rng = np.random.default_rng(3)
PARTS = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4.5), rng.uniform(20, 70),
          rng.uniform(0, 6.28), rng.uniform(1.5, 3.5)) for _ in range(70)]
def sparkles(img, t, strength=1.0):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, r, v, ph, f in PARTS:
        yy = (y - v * t) % H
        a = (0.35 + 0.65 * (0.5 + 0.5 * math.sin(ph + f * t))) * strength
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=GOLD + (int(170 * a),))
    glow = lay.filter(ImageFilter.GaussianBlur(3))
    img.alpha_composite(glow); img.alpha_composite(lay)

LOGO_IM = Image.open(LOGO).convert("RGBA")
LOGO_SM = LOGO_IM.resize((300, int(300 * LOGO_IM.height / LOGO_IM.width)), Image.LANCZOS)

def cover_base(name, scale=1.18):
    im = Image.open(os.path.join(PH, name)).convert("RGB")
    s = max(W / im.width, H / im.height) * scale
    return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
PHOTOS = {}
for s in SLOTS:
    for n in (s[3], s[4]): PHOTOS[n] = cover_base(n)

def zoom_frame(base, z, fx=0.5, fy=0.45):
    """Crop a W x H window from base at zoom z (1.0 = the whole photo height, sides trimmed to 9:16)."""
    vh = base.height / z
    vw = vh * W / H
    if vw > base.width:
        vw = base.width / z; vh = vw * H / W
    cx = fx * base.width; cy = fy * base.height
    x0 = clamp(cx - vw / 2, 0, base.width - vw); y0 = clamp(cy - vh / 2, 0, base.height - vh)
    return base.transform((W, H), Image.EXTENT, (x0, y0, x0 + vw, y0 + vh), Image.BICUBIC)

def rgb_split(img, amt):
    if amt < 0.5: return img
    r, g, b = img.split()
    a = int(round(amt))
    r = r.transform(img.size, Image.AFFINE, (1, 0, a, 0, 1, 0))
    b = b.transform(img.size, Image.AFFINE, (1, 0, -a, 0, 1, 0))
    return Image.merge("RGB", (r, g, b))

# ---------------------------------------------------------------- intro (typewriter)
INTRO_LINES = [  # each line: list of (text, font, fill) ; fill "gold" = gradient
    [("Customer ne bola", F_TYPE, CREAM)],
    [("“kuch different", F_TYPE_I, "gold")],
    [("dikhao…”", F_TYPE_I, "gold"), (" ", F_TYPE, CREAM), ("@EYES", None, None)],
]
SUB_LINE = [("Toh humne yeh dikhaya ", F_SUB, CREAM), ("@POINT", None, None)]
TYPE_T0, TYPE_CPS = 0.12, 26.0       # start time, characters per second
SUB_T0, SUB_CPS = 2.85, 30.0
LINE_GAP = 148

def seg_w(seg):
    txt, f, _ = seg
    if txt == "@EYES": return EYES.width
    if txt == "@POINT": return POINT.width
    return int(f.getlength(txt))

def draw_line(canvas, segs, n_chars, cy, t, emoji_t0):
    """Draw the first n_chars of a line centred on its full width; return caret x."""
    total = sum(seg_w(s) for s in segs)
    x = (W - total) / 2; shown = 0; caret = x
    for txt, f, fill in segs:
        if txt.startswith("@"):
            em = EYES if txt == "@EYES" else POINT
            if n_chars > shown:
                k = ease_back((t - emoji_t0) / 0.35, 2.4)
                if k > 0.02:
                    e = em.resize((max(1, int(em.width * k)), max(1, int(em.height * k))), Image.LANCZOS)
                    bob = 6 * math.sin((t - emoji_t0) * 7) if txt == "@POINT" else 0
                    canvas.alpha_composite(e, (int(x + (em.width - e.width) / 2), int(cy - e.height / 2 + bob)))
                caret = x + em.width
            shown += 1; x += em.width
            continue
        part = txt[:max(0, n_chars - shown)]
        if part:
            asc = f.getmetrics()[0]
            y = int(cy - asc * 0.62)
            if fill == "gold":
                mask = Image.new("L", (int(f.getlength(part)) + 20, asc + 60), 0)
                ImageDraw.Draw(mask).text((0, 0), part, font=f, fill=255)
                gimg = gold_fill(mask.width, mask.height).convert("RGBA"); gimg.putalpha(mask)
                canvas.alpha_composite(gimg, (int(x), y))
            else:
                ImageDraw.Draw(canvas).text((x, y), part, font=f, fill=fill + (255,))
            caret = x + f.getlength(part)
        shown += len(txt); x += seg_w((txt, f, fill))
    return caret

def line_len(segs): return sum(1 if s[0].startswith("@") else len(s[0]) for s in segs)

def intro_frame(t):
    img = BG.copy().convert("RGBA")
    sparkles(img, t, 0.8)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    n_total = int(max(0, t - TYPE_T0) * TYPE_CPS)
    cy0 = H * 0.37
    caret = None; acc = 0
    lens = [line_len(l) for l in INTRO_LINES]
    for i, segs in enumerate(INTRO_LINES):
        n = clamp(n_total - acc, 0, lens[i])
        if n > 0 or i == 0:
            emoji_t0 = TYPE_T0 + (acc + lens[i] - 1) / TYPE_CPS
            cx = draw_line(txt, segs, int(n), cy0 + i * LINE_GAP, t, emoji_t0)
            if n > 0 or i == 0: caret = (cx, cy0 + i * LINE_GAP)
        acc += lens[i]
    typing_done = n_total >= sum(lens)
    # sub line
    ns = int(max(0, t - SUB_T0) * SUB_CPS)
    if ns > 0:
        cys = cy0 + 3 * LINE_GAP + 80
        cx = draw_line(txt, SUB_LINE, ns, cys, t, SUB_T0 + (line_len(SUB_LINE) - 1) / SUB_CPS)
        caret = (cx, cys)
    # caret: solid while typing, blinking when idle
    if caret and (not typing_done or (t * 2.2) % 1 < 0.55) and t < 4.25:
        cx, cy = caret
        ImageDraw.Draw(txt).rectangle((cx + 7, cy - 56, cx + 13, cy + 48), fill=GOLD + (230,))
    # whoosh into the drop: text rushes toward the camera and fades
    k = clamp((t - 4.30) / (DROP - 4.30))
    if k > 0:
        s = 1 + 0.6 * k * k
        big = txt.resize((int(W * s), int(H * s)), Image.BICUBIC)
        txt = big.crop(((big.width - W) // 2, (big.height - H) // 2, (big.width - W) // 2 + W, (big.height - H) // 2 + H))
        txt = txt.filter(ImageFilter.GaussianBlur(6 * k))
        a = np.array(txt); a[..., 3] = (a[..., 3] * (1 - k)).astype(np.uint8); txt = Image.fromarray(a)
    img.alpha_composite(txt)
    return img.convert("RGB")

# ---------------------------------------------------------------- product overlay
GRAD = None
def bottom_grad():
    global GRAD
    if GRAD is None:
        a = np.zeros((H, W), np.uint8)
        h0 = H - 600
        ys = np.arange(H)
        v = np.clip((ys - h0) / 600, 0, 1) ** 1.5 * 215
        a[:] = v[:, None].astype(np.uint8)
        top = np.clip((240 - ys) / 240, 0, 1) ** 1.5 * 140
        a = np.maximum(a, top[:, None].astype(np.uint8))
        GRAD = Image.new("RGBA", (W, H), (12, 4, 6, 0)); GRAD.putalpha(Image.fromarray(a))
    return GRAD

def rupee_text(d, x, y, txt, fill):
    d.text((x, y + 4), "₹", font=F_RUPEE, fill=fill)
    d.text((x + F_RUPEE.getlength("₹") + 3, y), txt, font=F_PRICE, fill=fill)
    return F_RUPEE.getlength("₹") + 3 + F_PRICE.getlength(txt)

def overlay(img, slot, idx, t, second):
    st, mid, en, _, _, name, capsA, capsB, szA, szB, price = slot
    img.alpha_composite(bottom_grad())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # logo + counter
    lay.alpha_composite(LOGO_SM, (54, 66))
    cnt = "%02d / %02d" % (idx + 1, len(SLOTS))
    d.text((W - 60 - F_COUNT.getlength(cnt), 82), cnt, font=F_COUNT, fill=CREAM + (255,))
    d.line((W - 60 - F_COUNT.getlength(cnt), 136, W - 60, 136), fill=GOLD + (255,), width=2)
    # text block, slides up on entry
    k = ease_out((t - st - 0.06) / 0.35)
    dy = int(60 * (1 - k)); x = 64
    caps = capsB if (second and capsB) else capsA
    sizes = szB if (second and szB) else szA
    yb = H - 318 + dy
    d.text((x, yb), caps, font=F_CAPS, fill=GOLD + (255,))
    nm = name.replace("\n", " "); fs = 74
    while font("cg700.ttf", fs).getlength(nm) > W - 128 and fs > 52: fs -= 2
    d.text((x - 3, yb + 36), nm, font=font("cg700.ttf", fs), fill=CREAM + (255,))
    yc = yb + 36 + 92 + 20
    d.text((x, yc + 8), "SIZES", font=F_CAPS, fill=CREAM + (200,))
    cx = x + F_CAPS.getlength("SIZES") + 22
    for s in sizes:
        bw = max(76, int(F_CHIP.getlength(s)) + 40)
        d.rounded_rectangle((cx, yc - 4, cx + bw, yc + 50), radius=12, outline=GOLD + (255,), width=3, fill=(20, 8, 10, 120))
        d.text((cx + (bw - F_CHIP.getlength(s)) / 2, yc + 6), s, font=F_CHIP, fill=CREAM + (255,))
        cx += bw + 14
    # price pill on the right of the name block
    pw = int(F_RUPEE.getlength("₹") + 3 + F_PRICE.getlength(price)) + 52
    px, py = W - 64 - pw, yc - 10
    d.rounded_rectangle((px, py, px + pw, py + 66), radius=33, fill=GOLD + (255,))
    rupee_text(d, px + 26, py + 9, price, MAROON + (255,))
    a = np.array(lay); a[..., 3] = (a[..., 3] * k).astype(np.uint8)
    img.alpha_composite(Image.fromarray(a))

def product_frame(t):
    for idx, slot in enumerate(SLOTS):
        st, mid, en = slot[:3]
        if st <= t < en: break
    second = t >= mid
    t0 = mid if second else st
    lt = t - t0
    base = PHOTOS[slot[4] if second else slot[3]]
    closeup = "closeup" in (slot[4] if second else slot[3])
    punch = 0.16 * math.exp(-lt / 0.09)           # quick punch-in on the hit
    drift = 0.05 * (lt / max(0.1, (en if second else mid) - t0))
    z = 1.0 + punch + drift
    fy = 0.5 if closeup else 0.42
    frame = zoom_frame(base, z, 0.5, fy)
    frame = rgb_split(frame, 14 * math.exp(-lt / 0.06))
    img = frame.convert("RGBA")
    overlay(img, slot, idx, t, second)
    fl = (0.85 if not second else 0.45) * math.exp(-lt / 0.07)
    if fl > 0.01:
        img.alpha_composite(Image.new("RGBA", (W, H), (255, 250, 240, int(255 * fl))))
    return img.convert("RGB")

# ---------------------------------------------------------------- end card
CARD_W, CARD_H = 400, 500
THUMBS = []
for s in SLOTS:
    im = Image.open(os.path.join(PH, s[3])).convert("RGB")
    sc = max(CARD_W / im.width, CARD_H / im.height); im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    x0 = (im.width - CARD_W) // 2; y0 = int((im.height - CARD_H) * 0.25)
    im = im.crop((x0, y0, x0 + CARD_W, y0 + CARD_H))
    c = Image.new("RGBA", (CARD_W + 16, CARD_H + 16), GOLD + (255,)); c.paste(im, (8, 8))
    THUMBS.append(c)
END_BG = None
def end_frame(t):
    global END_BG
    lt = t - END
    if END_BG is None:
        y, x = np.mgrid[0:H, 0:W]
        d = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H / 2) / H) ** 2)
        tt = np.clip(d / 0.7, 0, 1)[..., None]
        arr = np.array(MAROON) * (1 - tt) + np.array((52, 16, 24)) * tt
        END_BG = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")
        dd = ImageDraw.Draw(END_BG)
        dd.rectangle((28, 28, W - 28, H - 28), outline=GOLD + (255,), width=3)
        dd.rectangle((40, 40, W - 40, H - 40), outline=GOLD + (140,), width=1)
    img = END_BG.copy()
    sparkles(img, t, 0.6)
    d = ImageDraw.Draw(img)
    # title
    k1 = ease_out((lt - 0.05) / 0.35)
    if k1 > 0:
        tl = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
        msk = Image.new("L", (W, 200), 0); ImageDraw.Draw(msk).text((W / 2, 100), "Kuch different?", font=F_END_T, fill=255, anchor="mm")
        g = gold_fill(W, 200).convert("RGBA"); g.putalpha(msk.point(lambda v: int(v * k1)))
        img.alpha_composite(g, (0, 150 + int(30 * (1 - k1))))
    k2 = ease_back((lt - 0.50) / 0.35)
    if k2 > 0.01:
        txt = "Ho gaya. "
        tw = F_END_S.getlength(txt) + RELIEVED.width
        lay = Image.new("RGBA", (int(tw) + 10, 130), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.text((0, 18), txt, font=F_END_S, fill=CREAM + (255,)); lay.alpha_composite(RELIEVED, (int(F_END_S.getlength(txt)), 16))
        s = max(0.05, k2); lay = lay.resize((max(1, int(lay.width * s)), max(1, int(lay.height * s))), Image.LANCZOS)
        img.alpha_composite(lay, (int((W - lay.width) / 2), int(355 + (130 - lay.height) / 2)))
    # 2x2 grid of the looks, popping in one after another
    gx0 = (W - (2 * (CARD_W + 16) + 36)) // 2; gy0 = 520
    for i, th in enumerate(THUMBS):
        k = ease_back((lt - 0.02 - 0.09 * i) / 0.38)
        if k <= 0.01: continue
        col, row = i % 2, i // 2
        x = gx0 + col * (CARD_W + 16 + 36); y = gy0 + row * (CARD_H + 16 + 30)
        th2 = th.rotate((-2.2, 1.8, 1.6, -2.0)[i], resample=Image.BICUBIC, expand=True)
        th2 = th2.resize((max(1, int(th2.width * k)), max(1, int(th2.height * k))), Image.LANCZOS)
        sh = Image.new("RGBA", th2.size, (0, 0, 0, 0)); sh.putalpha(th2.split()[3].point(lambda v: v * 0.45))
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        cxp = x + (CARD_W + 16) / 2; cyp = y + (CARD_H + 16) / 2
        img.alpha_composite(sh, (int(cxp - th2.width / 2 + 8), int(cyp - th2.height / 2 + 14)))
        img.alpha_composite(th2, (int(cxp - th2.width / 2), int(cyp - th2.height / 2)))
    # call to action
    k3 = ease_out((lt - 1.0) / 0.4)
    if k3 > 0:
        lay = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.text((W / 2, 40), "SHOP NOW ON", font=F_CAPS, fill=GOLD + (255,), anchor="mm")
        dl.text((W / 2, 105), "kalakaricreations.com", font=F_END_URL, fill=CREAM + (255,), anchor="mm")
        dl.rounded_rectangle((W / 2 - 150, 160, W / 2 + 150, 218), radius=29, fill=GOLD + (255,))
        dl.text((W / 2, 189), "LINK IN BIO", font=F_CAPS, fill=MAROON + (255,), anchor="mm")
        a = np.array(lay); a[..., 3] = (a[..., 3] * k3).astype(np.uint8)
        img.alpha_composite(Image.fromarray(a), (0, 1600 + int(40 * (1 - k3))))
    fl = 0.8 * math.exp(-lt / 0.08)
    if fl > 0.01: img.alpha_composite(Image.new("RGBA", (W, H), (255, 250, 240, int(255 * fl))))
    return img.convert("RGB")

def frame(t):
    if t < DROP: return intro_frame(t)
    if t < END: return product_frame(t)
    return end_frame(t)

def main():
    n = int(round(DUR * FPS))
    if os.environ.get("KK_PREVIEW"):
        for ts in os.environ["KK_PREVIEW"].split(","):
            frame(float(ts)).save(os.path.join(os.path.dirname(OUT), "prev_%s.jpg" % ts), quality=88)
        return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-i", MUSIC, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT],
                         stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", OUT)

if __name__ == "__main__":
    main()
