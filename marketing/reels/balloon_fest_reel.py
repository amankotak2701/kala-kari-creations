"""'Gift Fest is now live' hot-air-balloon reel (9:16, 22 s).

Kala Kari hot-air balloons, each carrying a kraft gift bag that says GIFT FEST, float over Indian landmarks.
The scenes cut on the music, then a white card ("GIFT FEST is now live") and the Kala Kari logo reveal.
Scene photos: marketing/reels/assets/balloon-fest/<name>.jpg (see SCENES).
Music: music/balloon-fest.wav (the reference reel's track).
Usage: python3 balloon_fest_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves still frames instead.
"""
import math, os, subprocess, sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ASSETS = os.path.join(HERE, "assets", "balloon-fest")
LOGO_DIR = os.path.join(ROOT, "brand", "logo")
MUSIC = os.path.join(HERE, "music", "balloon-fest.wav")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-gift-fest-balloons.mp4")

W, H, FPS = 1080, 1920, 30
DUR = 22.08
MAROON = (117, 44, 57); ROSE = (196, 38, 88); CREAM = (250, 244, 234); GOLD = (214, 172, 92)

@lru_cache(None)
def F(n, s): return ImageFont.truetype(os.path.join(FONTS, n), s)
def clamp(x, a=0.0, c=1.0): return max(a, min(c, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return x * x * (3 - 2 * x)

def paste_c(img, sp, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if alpha <= 0.003 or scale <= 0.01: return
    if abs(scale - 1) > 1e-3:
        sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))), Image.BICUBIC)
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = np.array(sp); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); sp = Image.fromarray(a)
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

# ------------------------------------------------------------------ balloon sprite
def _env_halfwidth(v):
    """envelope half-width (0..1) at height v (0 = crown, 1 = mouth)."""
    if v < 0.62:   # round top: an ellipse
        y = (v - 0.62) / 0.62
        return math.sqrt(max(0.0, 1 - y * y))
    u = (v - 0.62) / 0.38   # taper to the mouth
    return 1 - 0.80 * (u ** 1.15)

@lru_cache(None)
def balloon(size=600, label=True, bag=True):
    """RGBA sprite of a hot-air balloon with a hanging GIFT FEST bag; size = envelope width."""
    S = 2  # supersample
    R = size * S / 2
    env_h = int(size * S * 1.18)
    Wd = int(size * S * 1.15); Hd = int(env_h + size * S * (1.05 if bag else 0.42))
    cx = Wd / 2; top = int(size * S * 0.04)
    yy, xx = np.mgrid[0:env_h, 0:Wd].astype(np.float32)
    v = yy / env_h
    hw = np.array([_env_halfwidth(float(t)) for t in np.linspace(0, 1, env_h)], np.float32)[:, None] * R
    inside = np.abs(xx - cx) <= hw
    nx = np.clip((xx - cx) / np.maximum(hw, 1), -1, 1)      # -1..1 across the envelope
    # gores: 12 panels across the visible half -> stripes in asin space
    ang = np.arcsin(nx)
    gore = np.cos(ang * 7.0) ** 2
    # base colour with lighting from upper left
    light = 0.55 + 0.45 * np.cos(ang + 0.55) * (1 - 0.35 * v)
    light += 0.10 * (1 - gore) * 0
    seam = np.abs(np.sin(ang * 7.0)) < 0.06
    hseam = (np.abs(((v * 9.0) % 1.0) - 0.5) > 0.47) & (v > 0.08)
    col = np.zeros((env_h, Wd, 4), np.float32)
    base = np.array(ROSE, np.float32); deep = np.array((128, 18, 52), np.float32)
    mix = np.clip(1 - light, 0, 1)[..., None]
    rgb = base * (1 - mix) + deep * mix
    rgb *= (0.92 + 0.08 * gore)[..., None]
    rgb[seam] *= 0.80; rgb[hseam & inside] *= 0.88
    # specular highlight
    hl = np.exp(-(((nx + 0.42) / 0.20) ** 2) - (((v - 0.30) / 0.22) ** 2))
    rgb += (255 - rgb) * (0.38 * hl)[..., None]
    col[..., :3] = np.clip(rgb, 0, 255); col[..., 3] = inside * 255
    env = Image.fromarray(col.astype(np.uint8), "RGBA")
    # soften the edge
    a = env.getchannel("A").filter(ImageFilter.GaussianBlur(1.2)); env.putalpha(a)
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0))
    im.alpha_composite(env, (0, top))
    d = ImageDraw.Draw(im)
    if label:   # "KALA KARI" wrapped around the envelope (horizontal squeeze toward the edges)
        f = F("cinzel600.ttf", int(R * 0.33))
        t = Image.new("RGBA", (int(R * 2.2), int(R * 0.6)), (0, 0, 0, 0))
        ImageDraw.Draw(t).text((t.width / 2, t.height / 2), "KALA KARI", font=f, fill=(255, 246, 236, 255), anchor="mm")
        t = t.crop(t.getbbox())
        tw = int(R * 1.50); t = t.resize((tw, int(t.height * tw / t.width)), Image.LANCZOS)
        src = np.array(t); out = np.zeros_like(src)
        for x in range(tw):     # map output column to source column via sin (cylinder wrap)
            u = (x / (tw - 1)) * 2 - 1
            sx = int(((math.asin(u * 0.92) / math.asin(0.92)) * 0.5 + 0.5) * (tw - 1))
            out[:, x] = src[:, sx]
        t = Image.fromarray(out)
        ty = top + int(env_h * 0.40)
        im.alpha_composite(t, (int(cx - tw / 2), ty))
        # small gold rule under the word
        d.line([(cx - R * 0.42, ty + t.height + R * 0.10), (cx + R * 0.42, ty + t.height + R * 0.10)], fill=GOLD + (255,), width=int(S * 3))
    # mouth / skirt
    mouth_y = top + env_h - 2; mhw = R * 0.20
    skirt = [(cx - mhw, mouth_y), (cx + mhw, mouth_y), (cx + mhw * 0.78, mouth_y + R * 0.20), (cx - mhw * 0.78, mouth_y + R * 0.20)]
    d.polygon(skirt, fill=(232, 214, 190, 255)); d.line(skirt[2:] , fill=(180, 150, 120, 255), width=S * 2)
    # ropes and basket
    by = mouth_y + R * 0.46; bw = R * 0.30; bh = R * 0.24
    for k in (-1, -0.35, 0.35, 1):
        d.line([(cx + k * mhw * 0.78, mouth_y + R * 0.20), (cx + k * bw * 0.48, by)], fill=(120, 90, 70, 255), width=S * 2)
    d.rounded_rectangle((cx - bw / 2, by, cx + bw / 2, by + bh), radius=S * 6, fill=(168, 118, 70, 255))
    for i in range(1, 5):   # wicker
        yv = by + bh * i / 5; d.line([(cx - bw / 2 + 3, yv), (cx + bw / 2 - 3, yv)], fill=(132, 88, 48, 255), width=S)
    for i in range(1, 8):
        xv = cx - bw / 2 + bw * i / 8; d.line([(xv, by + 2), (xv, by + bh - 2)], fill=(146, 100, 58, 160), width=S)
    d.rounded_rectangle((cx - bw / 2 - 4, by - 6, cx + bw / 2 + 4, by + 6), radius=S * 4, fill=(110, 72, 42, 255))
    if bag:     # kraft gift bag hanging on two cords
        gy = by + bh + R * 0.34; gw = R * 0.62; gh = R * 0.72
        for k in (-1, 1):
            d.line([(cx + k * bw * 0.3, by + bh), (cx + k * gw * 0.22, gy - R * 0.10)], fill=(90, 70, 55, 255), width=S * 2)
        d.arc((cx - gw * 0.22, gy - R * 0.17, cx + gw * 0.22, gy + R * 0.12), 180, 360, fill=(120, 84, 52, 255), width=S * 4)
        bagbox = (cx - gw / 2, gy, cx + gw / 2, gy + gh)
        d.rectangle(bagbox, fill=(214, 182, 140, 255))
        d.polygon([(cx + gw / 2, gy), (cx + gw / 2 + gw * 0.10, gy + gh * 0.04), (cx + gw / 2 + gw * 0.10, gy + gh * 0.98), (cx + gw / 2, gy + gh)], fill=(178, 146, 106, 255))
        d.line([(cx - gw / 2, gy + gh * 0.08), (cx + gw / 2, gy + gh * 0.08)], fill=(196, 162, 120, 255), width=S * 2)
        if label:
            for wtxt, fy, fs in (("GIFT", 0.36, 0.30), ("FEST", 0.66, 0.30)):
                d.text((cx, gy + gh * fy), wtxt, font=F("cg700.ttf", int(gw * fs)), fill=MAROON + (255,), anchor="mm")
    im = im.crop(im.getbbox())
    return im.resize((im.width // S, im.height // S), Image.LANCZOS)

if __name__ == "__main__" and os.environ.get("KK_SPRITE"):
    sky = Image.new("RGBA", (900, 1100), (150, 190, 230, 255))
    paste_c(sky, balloon(520), 450, 560)
    paste_c(sky, balloon(160, label=True), 140, 200)
    sky.convert("RGB").save(os.environ["KK_SPRITE"]); sys.exit()
