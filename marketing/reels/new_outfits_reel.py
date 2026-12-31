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

# ------------------------------------------------------------------ rooms
def _noise(shape, seed, sig):
    return cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, shape).astype(np.float32), (0, 0), sig)

@lru_cache(None)
def studio_room(hz):
    """warm off-white cyclorama: wall curves softly into the floor at hz."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    wall_top = np.array((232, 229, 224), np.float32); wall_low = np.array((224, 220, 214), np.float32)
    u = np.clip(yy / hz, 0, 1)[..., None]
    wall = wall_top * (1 - u) + wall_low * u
    # floor: slightly darker at the cove, brightening toward the camera
    v = np.clip((yy - hz) / (H - hz), 0, 1)[..., None]
    floor = np.array((214, 209, 202), np.float32) * (1 - v) + np.array((232, 228, 222), np.float32) * v
    k = np.clip((yy - (hz - 70)) / 140, 0, 1); k = (k * k * (3 - 2 * k))[..., None]   # soft cove, no hard line
    img = wall * (1 - k) + floor * k
    img -= 7 * np.exp(-((yy - hz) / 55) ** 2)[..., None]                               # cove shading
    img *= (1 - 0.10 * ((xx - W * 0.55) / W) ** 2 - 0.05 * (yy / H) ** 2)[..., None]   # gentle key falloff
    img += _noise((H, W), 1, 0.8)[..., None] * 1.6
    return np.clip(img, 0, 255).astype(np.uint8)

@lru_cache(None)
def wood_room(hz):
    """warm vertical wood panelling, cream skirting, light oak floor in perspective from hz."""
    rng = np.random.default_rng(7)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32)
    sk = 34                                   # skirting height
    top = hz - sk
    x = -60
    while x < W:
        w = 168 + int(rng.integers(-18, 19)); hue = rng.uniform(-1, 1)
        c = np.array((146 + 10 * hue, 90 + 7 * hue, 55 + 5 * hue), np.float32)
        x0, x1 = max(0, x), min(W, x + w)
        xs = xx[:top, x0:x1] - x; ys = yy[:top, x0:x1]
        f1, f2 = rng.uniform(1.4, 2.6), rng.uniform(150, 260)
        grain = np.sin(xs / w * 6.283 * f1 + np.sin(ys / f2 + hue * 3) * 2.2) * 0.045 \
              + np.sin(xs * 0.9 + np.sin(ys / 70) * 2.0) * 0.018
        img[:top, x0:x1] = c * (1 + grain)[..., None]
        img[:top, x0:x0 + 3] *= 0.62                       # v-groove
        img[:top, x0 + 3:x0 + 5] *= 1.06
        x += w
    img[:top] *= (1 + _noise((top, W), 3, 18)[..., None] * 0.05)
    img[top:hz] = np.array((226, 218, 204), np.float32)    # skirting
    img[top:top + 3] = np.array((240, 234, 222), np.float32); img[hz - 3:hz] = np.array((150, 140, 126), np.float32)
    # matte warm microcement floor with a faint, blurred reflection of the panelling
    fh = H - hz
    yy_f = yy[hz:]; d = np.clip((yy_f - hz) / fh, 0, 1)
    floor = np.array((206, 190, 170), np.float32) * (0.88 + 0.12 * d)[..., None]
    mott = _noise((fh, W), 11, 40) * 0.035 + _noise((fh, W), 12, 9) * 0.015 + _noise((fh, W), 13, 1.2) * 0.012
    floor *= (1 + mott)[..., None]
    refl = img[max(0, top - fh):top][::-1]
    if refl.shape[0] < fh: refl = np.vstack([refl, np.repeat(refl[-1:], fh - refl.shape[0], 0)])
    refl = cv2.GaussianBlur(refl, (0, 0), 16)
    rk = (0.10 * np.exp(-d * 4))[..., None]
    floor = floor * (1 - rk) + refl * rk
    img[hz:] = floor
    img[hz:hz + 22] *= np.linspace(0.78, 1, 22)[:, None, None]   # occlusion where floor meets skirting
    img *= (1.06 - 0.16 * (xx / W))[..., None]                   # window light from the left
    img += _noise((H, W), 9, 0.7)[..., None] * 1.8
    return np.clip(img, 0, 255).astype(np.uint8)

@lru_cache(None)
def model_plate(which):
    if which == 1:   # real photo scene (consistent light, no compositing)
        return np.array(Image.open(os.path.join(A, "2-denim-paisley-coord-scene.jpg")).convert("RGB"))
    fn = ["1-brown-chanderi-shirt.png", "2-denim-paisley-coord.png"][which]
    rgba = cv2.cvtColor(cv2.imread(os.path.join(A, fn), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
    al = rgba[..., 3]; rows = np.where(al.max(1) > 128)[0]
    rgba = rgba[rows.min():rows.max() + 1]                     # tight crop: bottom row = soles
    top_y, sole_y, cx = (0.05, 0.925, 0.54) if which == 0 else (0.055, 0.93, 0.45)
    k = (sole_y - top_y) * H / rgba.shape[0]
    rgba = cv2.resize(rgba, (int(rgba.shape[1] * k), int(rgba.shape[0] * k)), interpolation=cv2.INTER_AREA)
    mh, mw = rgba.shape[:2]; x0 = int(cx * W - mw / 2); y0 = int(top_y * H); sole = y0 + mh
    hz = sole - (215 if which == 0 else 250)                    # floor line well behind the feet
    bg = (studio_room(hz) if which == 0 else wood_room(hz)).astype(np.float32)

    a = np.zeros((H, W), np.float32); col = np.zeros((H, W, 3), np.float32)
    ys, xs = slice(max(0, y0), min(H, sole)), slice(max(0, x0), min(W, x0 + mw))
    sub = rgba[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
    a[ys, xs] = sub[..., 3] / 255.0; col[ys, xs] = sub[..., :3]

    yy = np.arange(H, dtype=np.float32)[:, None]
    feet = a * (yy > sole - mh * 0.06)                           # just the feet / sandals
    # 1) contact occlusion right under the soles
    c1 = cv2.GaussianBlur(np.roll(feet, 3, 0), (0, 0), 4) * (0.85 if which == 0 else 0.95)
    c2 = cv2.GaussianBlur(np.roll(feet, 6, 0), (0, 0), 12) * 0.45
    # 2) soft cast shadow on the floor: feet-to-knee silhouette flattened back and to the right
    leg = a * (yy > sole - mh * 0.30)
    lh = int(mh * 0.30); band = leg[sole - lh:sole]
    flat = cv2.resize(band[::-1], (W, max(2, int(lh * 0.16))), interpolation=cv2.INTER_AREA)
    cast = np.zeros((H, W), np.float32); fh = flat.shape[0]
    cast[sole - fh:sole] = flat[::-1]
    M = np.float32([[1, 0.9, 0], [0, 1, 0]]); M[0, 2] = -0.9 * sole           # shear: shadow falls to the right
    cast = cv2.warpAffine(cast, M, (W, H))
    cast = cv2.GaussianBlur(cast, (0, 0), 14) * 0.32
    # 3) broad ambient pool under the figure
    pool = np.zeros((H, W), np.float32)
    cv2.ellipse(pool, (int(cx * W) + 12, sole - 4), (int(mw * 0.36), 16), 0, 0, 360, 1, -1)
    pool = cv2.GaussianBlur(pool, (0, 0), 22) * (0.22 if which == 0 else 0.30)
    floor_only = np.clip((yy - (hz - 40)) / 80, 0, 1)
    dark = np.clip(c1 + c2 + (cast + pool) * floor_only, 0, 0.82)
    # 4) faint shadow on the wall behind (person standing ~1 m from it), wall only
    wall_sh = cv2.GaussianBlur(np.roll(np.roll(a, 34, 1), -6, 0), (0, 0), 40) * (0.10 if which == 0 else 0.16) * (1 - floor_only)
    dark = np.clip(dark + wall_sh, 0, 0.85)[..., None]
    tint = np.array((58, 44, 34), np.float32)                     # warm shadow colour, matches the sunlit photos
    out = bg * (1 - dark) + tint * dark
    # light wrap: let the background glow just touch the model's edge so she sits in the room
    edge = np.clip(cv2.GaussianBlur(a, (0, 0), 3) - a, 0, 1)
    out = out * (1 - a[..., None]) + col * a[..., None]
    glow = cv2.GaussianBlur(bg, (0, 0), 6)
    out = out * (1 - edge[..., None] * 0.25) + glow * edge[..., None] * 0.25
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
    sh = Image.new("RGBA", sp.size, (0, 0, 0, 0)); sh.putalpha(sp.split()[3].point(lambda v: v * 0.35)); sh = sh.filter(ImageFilter.GaussianBlur(9))
    paste(img, sh, 603, 154, a); paste(img, sp, 600, 150, a)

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
