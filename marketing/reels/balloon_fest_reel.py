"""'Gift Fest is now live' hot-air-balloon reel (9:16, 22 s).

Kala Kari balloons carrying GIFT FEST bags over six landmarks (Gemini scenes in assets/balloon-fest/),
cut exactly where the reference reel cuts, on its music. In each scene the main balloon is cut out
(<scene>.mask.png) and floats toward the camera a little faster than the slow background push-in,
so it feels alive. Then a white "GIFT FEST is now live" card and the Kala Kari logo reveal.

Music: music/balloon-fest.wav (the reference reel's track, 22.08 s).
Usage: python3 balloon_fest_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves still frames instead.
"""
import json, math, os, subprocess, sys
from functools import lru_cache
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ASSETS = os.path.join(HERE, "assets", "balloon-fest")
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
MUSIC = os.path.join(HERE, "music", "balloon-fest.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
RUPEE_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-gift-fest-balloons.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 22.08
ROSE = (172, 34, 76); MAROON = (117, 44, 57); GOLDT = (150, 112, 52); PAPER = (253, 251, 249)

# scene file, start, end (reference cut times)
SCENES = [("1-sealink", 0.00, 2.47), ("2-india-gate", 2.47, 5.13), ("3-taj-mahal", 5.13, 7.93),
          ("4-victoria-memorial", 7.93, 10.80), ("5-beach", 10.80, 13.47), ("6-hawa-mahal", 13.47, 16.97)]
T_CARD, T_LOGO = 16.97, 19.55

def clamp(x, a=0.0, c=1.0): return max(a, min(c, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)

# ------------------------------------------------------------------ scene layers
# Per scene: main balloon drift (fraction of frame width/height over the scene), its scale change,
# and the wind for the small balloons (+1 drifts right, -1 left). Matched to how the reference moves.
MOTION = {"1-sealink": (0.13, 0.03, 1.06, +1), "2-india-gate": (-0.07, 0.015, 1.04, -1),
          "3-taj-mahal": (0.07, 0.035, 0.95, +1), "4-victoria-memorial": (-0.12, 0.02, 1.04, -1),
          "5-beach": (0.012, 0.06, 1.10, +1), "6-hawa-mahal": (0.045, -0.03, 1.04, +1)}

@lru_cache(None)
def scene(name):
    """clean plate (every balloon removed, LaMa fill), main balloon RGBA, small balloon sprites."""
    img = cv2.cvtColor(cv2.imread(os.path.join(ASSETS, name + ".jpg")), cv2.COLOR_BGR2RGB)
    plate = cv2.cvtColor(cv2.imread(os.path.join(ASSETS, name + ".plate.jpg")), cv2.COLOR_BGR2RGB)
    m = cv2.imread(os.path.join(ASSETS, name + ".mask.png"), 0)
    ys, xs = np.nonzero(m > 128)
    x0, y0, x1, y1 = max(0, xs.min() - 8), max(0, ys.min() - 8), min(m.shape[1], xs.max() + 9), min(m.shape[0], ys.max() + 9)
    main = (np.dstack([img, m])[y0:y1, x0:x1].copy(), (x0, y0))
    anchor = (float(xs.mean()), float(ys.min() + (ys.max() - ys.min()) * 0.28))
    smalls = []
    rng = np.random.default_rng(sum(map(ord, name)))
    wind = MOTION[name][3]
    for k, info in enumerate(json.load(open(os.path.join(ASSETS, name + ".smalls.json"))), 1):
        spr = cv2.cvtColor(cv2.imread(os.path.join(ASSETS, "%s.small%d.png" % (name, k)), cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
        near = clamp(info["h"] / 260.0, 0.25, 1.0)                 # bigger (nearer) balloons drift farther
        vx = wind * rng.uniform(0.035, 0.09) * near * (1 if rng.random() > 0.15 else -0.6)
        vy = -rng.uniform(0.008, 0.035) * near
        smalls.append((spr, tuple(info["box"][:2]), vx, vy, rng.uniform(0, 6.28), rng.uniform(2.0, 3.4)))
    return plate, main, anchor, smalls

def paste_warp(out, rgba, M):
    """alpha-composite an RGBA sprite into out (float HxWx3) with affine M (sprite px -> frame px)."""
    h, w = rgba.shape[:2]
    pts = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], np.float32) @ M.T
    bx0, by0 = int(max(0, math.floor(pts[:, 0].min()))), int(max(0, math.floor(pts[:, 1].min())))
    bx1, by1 = int(min(W, math.ceil(pts[:, 0].max()) + 1)), int(min(H, math.ceil(pts[:, 1].max()) + 1))
    if bx1 <= bx0 or by1 <= by0: return
    M2 = M.copy(); M2[0, 2] -= bx0; M2[1, 2] -= by0
    lay = cv2.warpAffine(rgba, M2, (bx1 - bx0, by1 - by0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    a = lay[..., 3:4] / 255.0
    reg = out[by0:by1, bx0:bx1]
    out[by0:by1, bx0:bx1] = reg * (1 - a) + lay[..., :3] * a

def scene_frame(name, u, t):
    plate, (mrgba, (mx0, my0)), (ax, ay), smalls = scene(name)
    sh, sw = plate.shape[:2]
    k = W / sw
    zb = 1.015 + 0.05 * u                                     # slow camera push-in
    cx = sw / 2 + (ax - sw / 2) * 0.10 * u; cy = sh / 2 + (ay - sh / 2) * 0.08 * u
    half_w, half_h = sw / (2 * zb), sh / (2 * zb)
    cx = clamp(cx, half_w, sw - half_w); cy = clamp(cy, half_h, sh - half_h)
    s = k * zb
    out = cv2.warpAffine(plate, np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]]), (W, H),
                         flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    def cam(px, py): return W / 2 + s * (px - cx), H / 2 + s * (py - cy)
    # small balloons drift with the wind, each on its own path, with a gentle bob
    for spr, (bx, by), vx, vy, ph, per in smalls:
        ox = vx * sw * u + 2.5 * math.sin(t * 6.283 / per + ph)
        oy = vy * sh * u + 3.0 * math.sin(t * 6.283 / (per * 1.3) + ph * 0.7)
        X, Y = cam(bx + ox, by + oy)
        paste_warp(out, spr, np.float32([[s, 0, X], [0, s, Y]]))
    # main balloon: drifts across the sky, nearing or receding, bobbing slightly
    dxf, dyf, sc_end, _ = MOTION[name]
    sb = 1.0 + (sc_end - 1.0) * u
    dx = dxf * sw * u + 5 * math.sin(t * 6.283 / 3.1)
    dy = dyf * sh * u + 6 * math.sin(t * 6.283 / 2.4)
    # sprite px p -> source: anchor + sb*(p + origin - anchor) + drift -> camera
    X0, Y0 = cam(ax + sb * (mx0 - ax) + dx, ay + sb * (my0 - ay) + dy)
    paste_warp(out, mrgba, np.float32([[s * sb, 0, X0], [0, s * sb, Y0]]))
    return out

# ------------------------------------------------------------------ text
@lru_cache(None)
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n) if "/" not in n else n, s)

@lru_cache(None)
def text_img(s, font, size, fill, track=0):
    f = F(font, size); fr = F(RUPEE_FONT, int(size * 0.86)); asc, desc = f.getmetrics()
    w = int(sum((fr if c == "₹" else f).getlength(c) + track for c in s)) + 80
    im = Image.new("RGBA", (w, asc + desc + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 40
    for c in s:
        ff = fr if c == "₹" else f
        d.text((x, 40 + asc), c, font=ff, fill=fill + (255,), anchor="ls"); x += ff.getlength(c) + track
    return im.crop(im.getbbox())

def put(img, sp, cx, cy, scale=1.0, alpha=1.0, blur=0.0):
    if alpha <= 0.003: return
    if abs(scale - 1) > 1e-3: sp = sp.resize((int(sp.width * scale), int(sp.height * scale)), Image.LANCZOS)
    if blur > 0.3:
        pad = int(blur * 3); big = Image.new("RGBA", (sp.width + 2 * pad, sp.height + 2 * pad), (0, 0, 0, 0))
        big.alpha_composite(sp, (pad, pad)); sp = big.filter(ImageFilter.GaussianBlur(blur))
    if alpha < 1:
        a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

def card_frame(t):
    img = Image.new("RGBA", (W, H), PAPER + (255,)); u = t - T_CARD
    fade = 1 - ease_io((t - 19.22) / 0.22)
    put(img, text_img("GIFT FEST", "pf600.ttf", 196, ROSE), 540, 880, 1.07 - 0.07 * ease_out(u / 0.45),
        clamp(u / 0.25) * fade, 22 * (1 - ease_out(u / 0.4)))
    put(img, text_img("IS NOW LIVE!", "mo700.ttf", 34, ROSE, 8), 540, 1010, 1, clamp((u - 0.25) / 0.2) * fade)
    put(img, text_img("Free lanyard on orders above ₹2,000", "cg600i.ttf", 54, MAROON), 540, 1110, 1,
        clamp((u - 0.7) / 0.3) * fade, 8 * (1 - ease_out((u - 0.7) / 0.3)))
    put(img, text_img("TILL 31 JANUARY", "mo700.ttf", 26, GOLDT, 7), 540, 1180, 1, clamp((u - 1.0) / 0.3) * fade)
    return img

# ------------------------------------------------------------------ logo reveal
_L = Image.open(LOGO).convert("RGBA")
EMB = _L.crop((14, 13, 186, 287)); WORD = _L.crop((245, 13, 1000, 287))
LW = 900 / 986                                   # final logo scale (whole logo 900 px wide)
EMB_FX = 540 - 450 + (14 - 14 + 172 / 2) * LW    # final emblem centre x
WORD_X0 = 540 - 450 + (245 - 14) * LW            # final wordmark left x
LOGO_Y = 930

def logo_frame(t):
    img = Image.new("RGBA", (W, H), PAPER + (255,)); u = t - T_LOGO
    # emblem appears big, drawn upward, then settles into the lockup
    big = 2.55; p = ease_io((u - 0.75) / 0.55)
    sc = big + (LW - big) * p
    x = 540 + (EMB_FX - 540) * p
    e = EMB.resize((int(EMB.width * sc), int(EMB.height * sc)), Image.LANCZOS)
    rev = ease_out(u / 0.65)                      # bottom-to-top reveal, soft edge
    a = np.array(e).astype(np.float32); hh = a.shape[0]
    edge = hh * (1 - rev * 1.15)
    ramp = np.clip((np.arange(hh)[:, None] - edge) / (hh * 0.15), 0, 1)
    a[..., 3] *= ramp; e = Image.fromarray(a.astype(np.uint8))
    put(img, e, x, LOGO_Y, 1, clamp(u / 0.15), 6 * (1 - ease_out(u / 0.5)))
    # wordmark wipes in left to right
    wp = ease_out((u - 1.05) / 0.6)
    if wp > 0:
        wd = WORD.resize((int(WORD.width * LW), int(WORD.height * LW)), Image.LANCZOS)
        a = np.array(wd).astype(np.float32); ww = a.shape[1]
        edge = ww * wp * 1.2
        ramp = np.clip((edge - np.arange(ww)[None, :]) / (ww * 0.2), 0, 1)
        a[..., 3] *= ramp
        img.alpha_composite(Image.fromarray(a.astype(np.uint8)), (int(WORD_X0), int(LOGO_Y - wd.height / 2)))
    put(img, text_img("kalakaricreations.com", "mo700.ttf", 34, MAROON, 4), 540, 1130, 1, clamp((u - 1.7) / 0.3))
    return img

# ------------------------------------------------------------------ finish
_rng = np.random.default_rng(3)
GRAIN = _rng.normal(0, 3.0, (H, W, 1)).astype(np.float32)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIGN = (1 - 0.16 * (((_xx - W / 2) / (W * 0.75)) ** 2 + ((_yy - H / 2) / (H * 0.75)) ** 2))[..., None].astype(np.float32)

def frame(t):
    for name, t0, t1 in SCENES:
        if t0 <= t < t1:
            out = scene_frame(name, (t - t0) / (t1 - t0), t) * VIGN + GRAIN
            return np.clip(out, 0, 255).astype(np.uint8)
    img = card_frame(t) if t < T_LOGO else logo_frame(t)
    return np.array(img.convert("RGB"))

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
