"""'New outfits' elevator reel (9:16, 17.68 s), recreating the merchant's reference reel.

Same structure, timing and music as the reference:
  0-1.62  brushed-steel elevator doors, closed      1.62-2.45 doors slide open
  2.24    category label fades in (top left)        2.92 "Now on" decodes letter by letter
  3.44    "Gift Fest" fades in                      5.70-6.12 crossfade to the second outfit
  9.80    text fades, 9.96 wash to white            10.0 "Find what speaks to your style."
  10.84   "Shop the" / 11.20 "New Year" / 11.44-11.80 block-cursor wipe reveals "Gift Fest."
  15.92-16.16 block wipe erases the text, logo takes over until the end.
Models: two Kala Kari products (cut out of their product photos with BiRefNet) on a light studio
wall and a warm wood-panel wall. Product colours are untouched.
Music: music/new-outfits.m4a (the reference's audio).
Usage: python3 new_outfits_reel.py OUT.mp4    KK_PREVIEW="t1,t2" saves stills instead.
"""
import math, os, random, subprocess, sys
from functools import lru_cache
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
A = os.path.join(HERE, "assets", "new-outfits")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
MUSIC = os.path.join(HERE, "music", "new-outfits.m4a")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-new-outfits.mp4")

W, H, FPS, DUR = 1080, 1920, 25, 17.68
INK = (20, 20, 20); PAPER = (250, 250, 250)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3

@lru_cache(None)
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)

def text_sprite(s, font, size, fill, alpha=255):
    f = F(font, size); bb = f.getbbox(s)
    im = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - bb[0], 10 - bb[1]), s, font=f, fill=fill + (alpha,))
    return im

# ------------------------------------------------------------------ backdrops
@lru_cache(None)
def studio_wall():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    top = np.array((236, 236, 236), np.float32); bot = np.array((222, 223, 224), np.float32)
    u = (yy / H)[..., None]; img = top * (1 - u) + bot * u
    img *= (1 - 0.05 * ((xx - W * 0.42) / W) ** 2)[..., None]
    fl = H * 0.905                          # sweep: floor slightly brighter, soft horizon
    k = np.clip((yy - fl) / 60, 0, 1)[..., None]
    img = img * (1 - k) + np.array((232, 232, 231), np.float32) * k
    img += np.random.default_rng(1).normal(0, 1.2, (H, W, 1))
    return np.clip(img, 0, 255).astype(np.uint8)

@lru_cache(None)
def wood_wall():
    rng = np.random.default_rng(7)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32)
    rail = int(H * 0.60); base = int(H * 0.935)
    # vertical planks above the rail
    pw = 150; x = -40
    while x < W:
        w = pw + rng.integers(-20, 21)
        hue = rng.uniform(-1, 1)
        c = np.array((150 + 12 * hue, 94 + 8 * hue, 58 + 5 * hue), np.float32)
        sl = slice(max(0, x), min(W, x + w))
        xs = xx[:rail, sl]; ys = yy[:rail, sl]
        wav = np.sin((xs - x) / w * 6.28 * rng.uniform(1.5, 3) + np.sin(ys / rng.uniform(140, 260)) * rng.uniform(1.5, 3.5))
        fine = np.sin((xs - x) * rng.uniform(0.6, 1.1) + np.sin(ys / 90) * 2.5)
        shade = 1 + 0.06 * wav + 0.03 * fine
        img[:rail, sl] = c * shade[..., None]
        img[:rail, max(0, x):max(0, x) + 2] *= 0.55           # plank gaps
        x += w
    # lower wainscot: horizontal grain, a touch darker
    ys = yy[rail:base]; xs = xx[rail:base]
    wav = np.sin(ys / 9 + np.sin(xs / 210) * 3) * 0.08 + np.sin(ys / 3.1 + xs / 400) * 0.04
    img[rail:base] = np.array((128, 78, 46), np.float32) * (1 + 0.7 * wav)[..., None]
    for k in range(1, 4):
        x0 = int(W * k / 4); img[rail + 40:base - 30, x0:x0 + 3] *= 0.6
    # cream chair rail and skirting
    img[rail - 18:rail + 10] = np.array((228, 220, 204), np.float32); img[rail + 10:rail + 16] = np.array((120, 70, 34), np.float32)
    img[base:] = np.array((206, 198, 186), np.float32)
    img[base:base + 6] = np.array((235, 230, 220), np.float32)
    img += rng.normal(0, 2.0, (H, W, 1))
    # soft key light from the left, gentle falloff to the right
    img *= (1.08 - 0.22 * (xx / W))[..., None]
    img = cv2.GaussianBlur(np.clip(img, 0, 255).astype(np.uint8), (0, 0), 1.2)
    return img

@lru_cache(None)
def model_plate(which):
    bg = studio_wall() if which == 0 else wood_wall()
    fn = ["1-brown-chanderi-shirt.png", "2-denim-paisley-coord.png"][which]
    rgba = cv2.cvtColor(cv2.imread(os.path.join(A, fn), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    top_y, foot_y, cx = (0.045, 0.955, 0.54) if which == 0 else (0.05, 0.96, 0.44)
    k = (foot_y - top_y) * H / rgba.shape[0]
    rgba = cv2.resize(rgba, (int(rgba.shape[1] * k), int(rgba.shape[0] * k)), interpolation=cv2.INTER_AREA)
    mh, mw = rgba.shape[:2]; x0 = int(cx * W - mw / 2); y0 = int(top_y * H)
    out = bg.astype(np.float32)
    a = np.zeros((H, W), np.float32)
    ys, xs = slice(max(0, y0), min(H, y0 + mh)), slice(max(0, x0), min(W, x0 + mw))
    a[ys, xs] = rgba[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0, 3] / 255.0
    col = np.zeros((H, W, 3), np.float32); col[ys, xs] = rgba[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0, :3]
    # soft wall shadow (light from front-left) and contact shadow at the feet
    sh = np.roll(np.roll(a, 26, 1), 10, 0); sh = cv2.GaussianBlur(sh, (0, 0), 28) * (0.20 if which == 0 else 0.30)
    contact = np.zeros((H, W), np.float32)
    cv2.ellipse(contact, (int(cx * W) + 10, int(foot_y * H) - 6), (int(mw * 0.42), 22), 0, 0, 360, 1, -1)
    contact = cv2.GaussianBlur(contact, (0, 0), 14) * 0.38
    dark = np.clip(sh + contact, 0, 0.6)[..., None]
    out = out * (1 - dark) + np.array((40, 30, 25)) * dark
    out = out * (1 - a[..., None]) + col * a[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

# ------------------------------------------------------------------ elevator doors
@lru_cache(None)
def door_panel():
    """one brushed-steel door leaf (W/2 x H) with warm horizontal reflections like the reference."""
    w = W // 2; rng = np.random.default_rng(3)
    y = np.arange(H, dtype=np.float32)[:, None]
    base = 96 + 40 * np.exp(-((y - H * 0.25) / 260) ** 2) + 30 * np.exp(-((y - H * 0.78) / 200) ** 2)
    warm = np.exp(-((y - H * 0.565) / 34) ** 2) * 120 + np.exp(-((y - H * 0.60) / 90) ** 2) * 55
    lum = np.repeat(base, w, 1)
    img = np.stack([lum * 1.0 + warm * 1.0, lum * 0.93 + warm * 0.72, lum * 0.85 + warm * 0.52], 2)
    img += np.exp(-((y - H * 0.70) / 14) ** 2)[..., None] * 70          # thin bright band
    img += np.exp(-((y - H * 0.12) / 12) ** 2)[..., None] * 60
    streak = rng.normal(0, 1, (H, 1)).astype(np.float32)
    streak = cv2.GaussianBlur(streak, (1, 0), 1.0) * 6 + cv2.blur(rng.normal(0, 1, (H, w)).astype(np.float32), (61, 1)) * 9
    img += streak[..., None]
    x = np.arange(w, dtype=np.float32)[None, :, None]
    img *= 0.9 + 0.1 * np.cos((x / w - 0.5) * 2.2)
    img = np.clip(img, 0, 255).astype(np.uint8)
    img[:, :3] = (img[:, :3] * 0.5).astype(np.uint8); img[:, -3:] = (img[:, -3:] * 0.5).astype(np.uint8)
    return img

def doors_over(frame, t):
    p = eio((t - 1.62) / 0.83)
    if p >= 1: return frame
    d = door_panel(); w = W // 2; off = int(p * (w + 20))
    out = frame.copy()
    lx = -off
    if lx + w > 0: out[:, max(0, lx):lx + w] = d[:, max(0, -lx):]
    rx = w + off
    if rx < W: out[:, rx:] = d[:, :W - rx]
    if 0 < p:   # inner-edge shadow
        for ex in (lx + w, rx):
            if 0 < ex < W:
                s = max(0, ex - 6); out[:, s:ex + 6] = (out[:, s:ex + 6] * 0.6).astype(np.uint8)
    return out

# ------------------------------------------------------------------ text pieces
_L = Image.open(LOGO).convert("RGBA"); _L = _L.crop(_L.getbbox())
EMBLEM = _L.crop((0, 0, int(_L.width * 0.215), _L.height)); EMBLEM = EMBLEM.crop(EMBLEM.getbbox())
SMALL_LOGO = EMBLEM.resize((int(EMBLEM.width * 92 / EMBLEM.height), 92), Image.LANCZOS)
BIG_LOGO = _L.resize((640, int(_L.height * 640 / _L.width)), Image.LANCZOS)

def paste(img, sp, x, y, alpha=1.0):
    if alpha <= 0: return
    if alpha < 1:
        a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    img.alpha_composite(sp, (int(x), int(y)))

GLYPHS = "ⁿºº°º~^¬*•·°\"'"
def decode_text(s, t, t0, per=0.065, settle=0.20):
    """reference-style decode: each letter flickers through tiny symbols before landing."""
    out = ""
    for i, c in enumerate(s):
        u = t - (t0 + i * per)
        if u < 0: break
        if c == " " or u >= settle: out += c
        else: out += random.Random(int(t * 25) * 31 + i).choice(GLYPHS)
    return out

def label_model1(img, a):
    sp = text_sprite("Tops & Tunics", "cg600.ttf", 64, (52, 48, 46))
    paste(img, sp, 40, 150, a)

def label_model2(img, a):
    sp = text_sprite("co-ords", "mo700.ttf", 92, (255, 255, 255))
    paste(img, sp, 600, 150, a)

def offer_text(img, t, t_now, t_big, fade=1.0):
    now = decode_text("Now on", t, t_now)
    if now:
        sp = text_sprite(now, "inter-400-normal.woff", 46, (255, 255, 255))
        paste(img, sp, 860 - text_sprite("Now on", "inter-400-normal.woff", 46, (255, 255, 255)).width, 1150, fade)
    ba = clamp((t - t_big) / 0.36) * fade
    if ba > 0:
        sp = text_sprite("Gift Fest", "inter-800-normal.woff", 190, (255, 255, 255))
        sh = Image.new("RGBA", sp.size, (0, 0, 0, 0)); sh.putalpha(sp.split()[3].point(lambda v: v * 0.45)); sh = sh.filter(ImageFilter.GaussianBlur(14))
        paste(img, sh, W / 2 - sp.width / 2 + 40, 1226, ba)
        paste(img, sp, W / 2 - sp.width / 2 + 34, 1218, 0.35 + 0.65 * ba if ba < 1 else 1)

def rupee_line(s, size, fill):
    a, b = s.split("|"); pa = text_sprite(a, "inter-400-normal.woff", size, fill)
    r = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    pb = text_sprite(b, "inter-400-normal.woff", size, fill)
    rw = int(r.getlength("\u20b9")) + 2
    im = Image.new("RGBA", (pa.width + rw + pb.width - 20, max(pa.height, pb.height)), (0, 0, 0, 0))
    im.alpha_composite(pa, (0, 0)); ImageDraw.Draw(im).text((pa.width - 10, 10 + size * 0.02), "\u20b9", font=r, fill=fill + (255,))
    im.alpha_composite(pb, (pa.width - 10 + rw - 10, 0)); return im

def end_card(t):
    img = Image.new("RGBA", (W, H), PAPER + (255,))
    # line 1 / 2 (fade in with the white wash)
    a = clamp((t - 10.0) / 0.2)
    l1 = text_sprite("Find what speaks to", "inter-400-normal.woff", 58, INK); l2 = text_sprite("your style.", "inter-400-italic.woff", 58, INK)
    gone = t >= 16.16
    if not gone:
        paste(img, l1, W / 2 - l1.width / 2, 790, a); paste(img, l2, W / 2 - l2.width / 2, 862, a)
    # "Shop the" + "New Year" + "Gift Fest."
    small = text_sprite("Shop the", "inter-400-normal.woff", 34, INK)
    mid = text_sprite("New Year", "inter-400-normal.woff", 74, INK)
    big = text_sprite("Gift Fest.", "inter-800-normal.woff", 96, INK)
    bx = W / 2 - max(small.width + 10 + mid.width, big.width) / 2
    y1 = 960; y2 = 1030
    d = ImageDraw.Draw(img)
    erase = clamp((t - 15.92) / 0.24)     # block wipe at the end
    if t >= 10.84 and not gone:
        paste(img, small, bx, y1 + 34)
    if t >= 11.20 and not gone:
        paste(img, mid, bx + small.width + 10, y1)
    if 11.44 <= t < 11.56:
        d.rectangle((bx, y2, bx + 22, y2 + 108), fill=INK)                     # tall block cursor
    elif 11.56 <= t < 11.68:
        d.rectangle((bx, y2 - 6, bx + big.width * 0.78, y2 + 104), fill=INK)  # wipe block
    elif t >= 11.68 and not gone:
        paste(img, big, bx, y2)
        if t < 11.80: d.rectangle((bx + big.width - 2, y2 + 10, bx + big.width + 20, y2 + 104), fill=INK)
    # offer detail under the line (Kala Kari addition)
    if 11.9 <= t and not gone:
        det = rupee_line("Free lanyard on orders above |2,000  \u00b7  Till 31 Jan", 30, (110, 110, 110))
        paste(img, det, W / 2 - det.width / 2, 1170, clamp((t - 11.9) / 0.3))
    if 15.92 <= t < 16.0:
        d.rectangle((bx - 8, y2 - 4, bx + 14, y2 + 104), fill=INK)
    elif 16.0 <= t < 16.16:
        d.rectangle((bx, y1 + 20 if t < 16.08 else y2 - 4, bx + big.width * (0.35 + 0.5 * erase), y2 + 104), fill=INK)
    if t < 16.16:
        paste(img, SMALL_LOGO, W - 70 - SMALL_LOGO.width, 42)
    else:
        la = clamp((t - 16.16) / 0.14)
        paste(img, BIG_LOGO, W / 2 - BIG_LOGO.width / 2, 900, la)
        site = text_sprite("kalakaricreations.com", "mo700.ttf", 30, (117, 44, 57))
        paste(img, site, W / 2 - site.width / 2, 900 + BIG_LOGO.height + 40, clamp((t - 16.4) / 0.3))
    return np.array(img.convert("RGB"))

# ------------------------------------------------------------------ timeline
def frame(t):
    if t >= 10.16:
        return end_card(t)
    p1, p2 = model_plate(0), model_plate(1)
    if t < 5.70: base = p1
    elif t < 6.12:
        m = eio((t - 5.70) / 0.42); base = (p1 * (1 - m) + p2 * m).astype(np.uint8)
    else: base = p2
    img = Image.fromarray(base).convert("RGBA")
    if t < 6.12:
        label_model1(img, clamp((t - 2.24) / 0.36) * (1 - clamp((t - 5.70) / 0.42)))
    if t > 5.70:
        label_model2(img, clamp((t - 5.70) / 0.42))
    paste(img, SMALL_LOGO, W - 70 - SMALL_LOGO.width, 42)
    # offer text
    if t < 6.08:
        offer_text(img, t, 2.92, 3.44, fade=1 - 0.55 * clamp((t - 5.70) / 0.38))
    else:
        f = 1 - clamp((t - 9.80) / 0.12)
        offer_text(img, t, 6.08, 5.9, fade=f) if f > 0 else None
        if 9.80 <= t < 9.96:   # "Now on" lingers a moment
            sp = text_sprite("Now on", "inter-400-normal.woff", 46, (255, 255, 255)); paste(img, sp, 860 - sp.width, 1150, 1 - clamp((t - 9.9) / 0.06))
    out = np.array(img.convert("RGB"))
    out = doors_over(out, t)
    if t >= 9.96:   # wash to white, end text fading in
        k = eio((t - 9.96) / 0.2); end = end_card(t)
        out = (out * (1 - k) + end * k).astype(np.uint8)
    return out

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
