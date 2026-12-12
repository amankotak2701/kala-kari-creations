"""Kala Kari "Serving winter looks, one sip at a time" reel.

Follows the reference reel's structure and timing (30 fps, 20 s, 1080x1920):
  * cream crumpled-paper page with a 4x4 tile grid over a portrait photo panel
  * 0.2-1.7 s  coffee tiles drop in right-to-left, bottom row first, carrying
               "Serving winter looks, / one sip at a time"
  * 2.8 s      first drink title; 3.1-4.4 s tiles flip open to the first look
  * four looks (~3.5 s each), each titled after an Indian winter drink, joined
               by a golden light sweep; small white feature labels on each look
  * 17-18.2 s  maroon tiles fill in with the end card, then a full maroon card

Usage (from marketing/):
    python3 reels/winter_sip_reel.py <ref.mp4> <fonts_dir> <out.mp4> [--preview dir frames_csv]
The reference video only supplies the music.
"""
import os
import subprocess
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS, N, W, H = 30, 600, 1080, 1920
PX0, PX1, PY0, PY1 = 30, 1050, 345, 1721          # photo panel (measured from the reference)
PW, PH = PX1 - PX0, PY1 - PY0
COLS = ROWS = 4
LINE = 5
INK = (28, 24, 22)
COFFEE = (54, 32, 30)
MAROON = (92, 28, 38)
GOLD = (214, 178, 102)
CREAM = (247, 242, 233)

HERE = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(HERE, "..", "product-photos")
LOGO = os.path.join(HERE, "..", "..", "brand", "logo", "kalakari-logo-stacked-gold-flat.png")
RUPEE_FONT = "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf"

# start frame of each look's title; the look runs until the next one
LOOKS = [
    dict(t=84, photo="winter-sip/grey2.png", crop=(10, 0, 2390),
         title="Masala Chai", line="Spiced, warm and a little extra",
         labels=[("MIRROR WORK", .73, .30), ("MUSHROO SILK", .80, .46),
                 ("HANDCRAFTED", .16, .72), ("GREY SILK KURTI", .62, .84)]),
    dict(t=192, photo="winter-sip/olive2.png", crop=(0, 250, 1972),
         title="Kashmiri Kahwa", line="Calm, golden and quietly royal",
         labels=[("TASSEL YOKE", .84, .28), ("JAIPURI PRINT", .16, .40),
                 ("MUL COTTON", .84, .55), ("PRINTED BORDER", .16, .74)]),
    dict(t=297, photo="winter-sip/jute-crossbody.png", crop=(58, 0, 2000),
         title="Vanilla Latte", line="Our handmade phone lanyard, soft and sweet",
         labels=[("HAND-BRAIDED", .86, .22), ("JUTE FLOWER", .14, .66),
                 ("WEAR IT CROSSBODY", .86, .50)],
         pill=("HANDMADE PHONE LANYARD", .66, .88)),
    dict(t=403, photo="winter-sip/coffee2.png", crop=(10, 0, 2390),
         title="Hot Chocolate", line="A little indulgence never hurts",
         labels=[("PINTUCK DETAIL", .14, .30), ("COTTON TUNIC", .14, .55),
                 ("TULIP EMBROIDERY", .83, .47), ("SILVER BUTTONS", .80, .80)]),
]
END_T = 509          # maroon tiles start
CARD_T = 546         # full maroon card
REVEAL = (92, 132)   # first look tiles open
SWEEP = 20           # golden sweep length in frames

FONTS = None


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- assets
def unmark(im):
    """Remove the small Gemini sparkle mark in the bottom-right corner."""
    a = np.asarray(im.convert("RGB")).copy()
    h, w = a.shape[:2]
    x0, y0 = int(w * 0.88), int(h * 0.88)
    roi = a[y0:, x0:]
    g = cv2.cvtColor(roi, cv2.COLOR_RGB2GRAY).astype(np.int16)
    med = cv2.medianBlur(g.astype(np.uint8), 31).astype(np.int16)
    m = (np.abs(g - med) > 10).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((9, 9), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for i in range(1, n):
        x, y, ww, hh, area = stats[i]
        if 15 < ww < w * 0.08 and 15 < hh < h * 0.08 and x > roi.shape[1] * 0.35 and y > roi.shape[0] * 0.35:
            keep[lab == i] = 255
    if keep.any():
        fixed = cv2.inpaint(cv2.cvtColor(roi, cv2.COLOR_RGB2BGR), keep, 9, cv2.INPAINT_TELEA)
        a[y0:, x0:] = cv2.cvtColor(fixed, cv2.COLOR_BGR2RGB)
    return Image.fromarray(a)


def paper():
    """Cream crumpled-paper background."""
    rng = np.random.default_rng(7)
    base = np.zeros((H, W), np.float32)
    for s, amp in ((420, 3.0), (160, 2.4), (40, 1.4)):
        n = rng.normal(0, 1, (H // s + 3, W // s + 3)).astype(np.float32)
        base += cv2.resize(n, (W + 3 * s, H + 3 * s), interpolation=cv2.INTER_CUBIC)[s:s + H, s:s + W] * amp
    crease = np.zeros((H, W), np.float32)
    for _ in range(40):                                  # soft folds: a light edge next to a dark edge
        x0, y0 = rng.uniform(-200, W + 200), rng.uniform(-200, H + 200)
        ang = rng.uniform(0, np.pi)
        L = rng.uniform(300, 1100)
        x1, y1 = x0 + np.cos(ang) * L, y0 + np.sin(ang) * L
        tmp = np.zeros((H, W), np.float32)
        cv2.line(tmp, (int(x0), int(y0)), (int(x1), int(y1)), 1.0, 3, cv2.LINE_AA)
        sh = np.roll(tmp, (2, 2), (0, 1))
        crease += cv2.GaussianBlur(tmp - sh, (0, 0), 2.2) * rng.uniform(5, 10)
    crease = cv2.GaussianBlur(crease, (0, 0), 1.2)
    fine = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8) * 1.6
    v = base + crease + fine
    col = np.array([241, 237, 231], np.float32)
    img = np.clip(col[None, None, :] + v[..., None], 0, 255).astype(np.uint8)
    return Image.fromarray(img)


def load_look(lk):
    im = unmark(Image.open(os.path.join(PHOTOS, lk["photo"])).convert("RGB"))
    l, t, h = lk["crop"]
    w = round(h * PW / PH)
    big = im.crop((l, t, l + w, t + h)).resize((int(PW * 1.08), int(PH * 1.08)), Image.LANCZOS)
    # gentle warm, matte grade shared by all looks
    a = np.asarray(big).astype(np.float32)
    a = a * 0.94 + 10
    a[..., 0] *= 1.02
    a[..., 2] *= 0.97
    return np.clip(a, 0, 255).astype(np.uint8)


def ken_burns(arr, p):
    """Slow push-in; p in [0, 1]."""
    s = 1.0 + 0.07 * p
    bh, bw = arr.shape[:2]
    cw, ch = bw / (1.08 * s) * 1.0, bh / (1.08 * s)
    cx, cy = bw / 2, bh * (0.5 - 0.01 * p)
    M = np.float32([[PW / cw, 0, -(cx - cw / 2) * PW / cw], [0, PH / ch, -(cy - ch / 2) * PH / ch]])
    return cv2.warpAffine(arr, M, (PW, PH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def tile_rects():
    cw, rh = PW / COLS, PH / ROWS
    return [[(int(PX0 + c * cw), int(PY0 + r * rh), int(PX0 + (c + 1) * cw), int(PY0 + (r + 1) * rh))
             for c in range(COLS)] for r in range(ROWS)]


def fill_order():
    """Right-to-left in each row, bottom row first (as in the reference)."""
    return [(r, c) for r in range(ROWS - 1, -1, -1) for c in range(COLS - 1, -1, -1)]


def text_center(d, y, s, f, fill, stroke=0, sfill=None):
    w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)


def opening_layer():
    """Coffee tiles with the opening line (drawn full; tiles reveal it)."""
    im = Image.new("RGB", (W, H), COFFEE)
    a = np.asarray(im).astype(np.float32)
    rng = np.random.default_rng(3)                       # faint fabric-like grain
    a += cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.5)[..., None] * 3
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    text_center(d, 885, "Serving winter looks,", font("nr400i.ttf", 104), CREAM)
    text_center(d, 1030, "one sip at a time", font("in300.ttf", 62), CREAM)
    return im


def end_layer():
    """Maroon end card content (also used for the full card)."""
    im = Image.new("RGB", (W, H), MAROON)
    a = np.asarray(im).astype(np.float32)
    rng = np.random.default_rng(5)
    a += cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.5)[..., None] * 3
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    logo = Image.open(LOGO).convert("RGBA")
    lw = 420
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(logo, ((W - lw) // 2, 520), logo)
    d = ImageDraw.Draw(im)
    text_center(d, 935, "The Winter Edit", font("nr400i.ttf", 92), CREAM)
    d.line([(W / 2 - 150, 1062), (W / 2 + 150, 1062)], fill=GOLD, width=2)
    text_center(d, 1095, "NEW HERE? FLAT 10% OFF YOUR FIRST ORDER", font("in500.ttf", 34), CREAM)
    f = font("in300.ttf", 30)
    s1, s2 = "CODE WELCOME10  ·  ON ORDERS ABOVE ", "999"
    fr = ImageFont.truetype(RUPEE_FONT, 33)
    w = d.textlength(s1, font=f) + d.textlength("₹", font=fr) + d.textlength(s2, font=f)
    x = (W - w) / 2
    d.text((x, 1150), s1, font=f, fill=CREAM)
    x += d.textlength(s1, font=f)
    d.text((x, 1148), "₹", font=fr, fill=CREAM)
    x += d.textlength("₹", font=fr)
    d.text((x, 1150), s2, font=f, fill=CREAM)
    text_center(d, 1262, "SHOP NOW AT KALAKARICREATIONS.COM", font("in500.ttf", 36), GOLD)
    return im


def title_layer(lk):
    im = Image.new("RGBA", (W, 330), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    text_center(d, 190, lk["title"], font("nr400.ttf", 50), INK)
    text_center(d, 252, lk["line"], font("nr400.ttf", 50), INK)
    return im


def labels_layer(lk):
    im = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    sh = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    f = font("in500.ttf", 23)
    for s, rx, ry in lk["labels"]:
        w = ImageDraw.Draw(im).textlength(s, font=f)
        x, y = rx * PW - w / 2, ry * PH
        ImageDraw.Draw(sh).text((x, y + 1), s, font=f, fill=(0, 0, 0, 150))
        ImageDraw.Draw(im).text((x, y), s, font=f, fill=(255, 255, 255, 240))
    sh = sh.filter(ImageFilter.GaussianBlur(3))
    return Image.alpha_composite(sh, im)


def pill_layer(lk):
    out = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    if lk.get("pill"):                                   # a clear product tag, e.g. for accessories
        s, rx, ry = lk["pill"]
        fp = font("in500.ttf", 30)
        d = ImageDraw.Draw(out)
        tw = d.textlength(s, font=fp)
        bw, bh = tw + 56, 62
        x0, y0 = rx * PW - bw / 2, ry * PH - bh / 2
        shadow = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle((x0, y0 + 6, x0 + bw, y0 + bh + 6), bh / 2, fill=(0, 0, 0, 90))
        out = Image.alpha_composite(out, shadow.filter(ImageFilter.GaussianBlur(8)))
        d = ImageDraw.Draw(out)
        d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), bh / 2, fill=MAROON + (245,))
        d.text((x0 + 28, y0 + 13), s, font=fp, fill=CREAM + (255,))
    return out


def build():
    A = dict(paper=paper(), opening=np.asarray(opening_layer()), end=np.asarray(end_layer()))
    A["looks"] = [load_look(lk) for lk in LOOKS]
    A["titles"] = [title_layer(lk) for lk in LOOKS]
    A["labels"] = [np.asarray(labels_layer(lk)).astype(np.float32) / 255 for lk in LOOKS]
    A["pills"] = [np.asarray(pill_layer(lk)).astype(np.float32) / 255 for lk in LOOKS]
    rng = np.random.default_rng(11)
    order = [(r, c) for r in range(ROWS) for c in range(COLS)]
    rng.shuffle(order)
    A["reveal"] = {rc: REVEAL[0] + i * (REVEAL[1] - REVEAL[0]) / 15 for i, rc in enumerate(order)}
    return A


A = None


# ---------------------------------------------------------------- frames
def look_index(n):
    k = 0
    for i, lk in enumerate(LOOKS):
        if n >= lk["t"] - 6:
            k = i
    return k


def panel_photo(n):
    """The photo panel at frame n, with Ken Burns and golden sweeps."""
    k = look_index(n)
    start = LOOKS[k]["t"] - 6 if k else REVEAL[0] - 10
    stop = LOOKS[k + 1]["t"] - 6 if k + 1 < len(LOOKS) else END_T + 40
    cur = ken_burns(A["looks"][k], (n - start) / (stop - start)).astype(np.float32)
    if k == 0:
        return cur
    t = (n - start) / SWEEP
    if t >= 1:
        return cur
    pk = k - 1
    pstart = LOOKS[pk]["t"] - 6 if pk else REVEAL[0] - 10
    prev = ken_burns(A["looks"][pk], (n - pstart) / (start - pstart)).astype(np.float32)
    e = ease(t)
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    u = (xx + (PH - yy) * 0.28) / (PW + PH * 0.28)        # slanted sweep coordinate 0..1
    edge = -0.15 + 1.3 * e
    m = np.clip((edge - u) / 0.06 + 0.5, 0, 1)[..., None]
    out = cur * m + prev * (1 - m)
    glow = np.exp(-((u - edge) / 0.07) ** 2)[..., None]
    glow2 = np.exp(-((u - edge) / 0.22) ** 2)[..., None] * 0.35
    gold = np.array([255, 214, 140], np.float32)
    amt = np.sin(np.pi * min(t * 1.05, 1)) * 0.95
    out = out + (glow + glow2) * gold * amt
    return np.clip(out, 0, 255)


def frame(n):
    la = 0
    canvas = np.asarray(A["paper"]).astype(np.float32).copy()
    rects = tile_rects()
    # photo panel (from the first reveal onwards)
    if n >= REVEAL[0]:
        ph = panel_photo(n)
        k = look_index(n)
        lk = LOOKS[k]
        ls = (LOOKS[k]["t"] + 14) if k else REVEAL[1] + 4
        le = (LOOKS[k + 1]["t"] - 8) if k + 1 < len(LOOKS) else END_T + 30
        la = min(ease((n - ls) / 10), ease((le - n) / 8))
        if la > 0:
            L = A["labels"][k]
            al = L[..., 3:4] * la
            ph = ph * (1 - al) + L[..., :3] * 255 * al
        photo = np.zeros_like(canvas)
        photo[PY0:PY1, PX0:PX1] = ph
    order = fill_order()
    for r in range(ROWS):
        for c in range(COLS):
            x0, y0, x1, y1 = rects[r][c]
            i = order.index((r, c))
            src = None
            if 7 + i * 2.8 <= n:
                src = A["opening"]
            if n >= A["reveal"][(r, c)]:
                src = photo
            if n >= END_T + i * 2.4:
                src = A["end"]
            if src is not None:
                canvas[y0:y1, x0:x1] = src[y0:y1, x0:x1]
    if n >= CARD_T:
        canvas = A["end"].astype(np.float32).copy()
    else:
        # grid lines over the panel
        for k in range(1, COLS):
            x = PX0 + k * PW / COLS
            canvas[PY0:PY1, int(x - LINE / 2):int(x + LINE / 2 + 1)] = 250
        for k in range(1, ROWS):
            y = PY0 + k * PH / ROWS
            canvas[int(y - LINE / 2):int(y + LINE / 2 + 1), PX0:PX1] = 250
    if la > 0 and n < END_T and LOOKS[look_index(n)].get("pill"):   # product tag sits above the grid lines
        P = A["pills"][look_index(n)]
        al = P[..., 3:4] * la
        sub = canvas[PY0:PY1, PX0:PX1]
        canvas[PY0:PY1, PX0:PX1] = sub * (1 - al) + P[..., :3] * 255 * al
    im = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
    if LOOKS[0]["t"] <= n < END_T:
        im.paste(A["titles"][look_index(n) if n >= LOOKS[1]["t"] - 2 else 0].convert("RGB"), (0, 0),
                 A["titles"][look_index(n) if n >= LOOKS[1]["t"] - 2 else 0])
    return im


def main():
    global FONTS, A
    ref, FONTS, out = sys.argv[1:4]
    A = build()
    if len(sys.argv) > 5 and sys.argv[4] == "--preview":
        d = sys.argv[5]
        os.makedirs(d, exist_ok=True)
        for n in [int(x) for x in sys.argv[6].split(",")]:
            frame(n).save(os.path.join(d, "ws_%03d.png" % n))
        return
    with tempfile.TemporaryDirectory() as tmp:
        for n in range(N):
            frame(n).save(os.path.join(tmp, "%04d.png" % n))
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS),
            "-i", os.path.join(tmp, "%04d.png"), "-i", ref,
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
            "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-t", "20", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    main()
