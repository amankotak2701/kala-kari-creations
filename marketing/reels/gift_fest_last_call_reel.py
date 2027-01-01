"""Gift Fest 'last call' receipt-printer reel (9:16, 7.43 s) for posting on 30 Jan 2027 (fest ends 31 Jan).

  0.30  a long paper slip starts unrolling from a wall-mounted printer on a maroon wall
  0.7+  lines appear as the paper passes: logo, "THE NEW YEAR / GIFT FEST", "FREE LANYARD on orders above Rs 2,000",
        "+ WELCOME10 10% off above Rs 799"
  2.9   camera follows the slip down, "ENDS TOMORROW" ribbon
  3.85  a maroon rubber stamp drops and stamps "LAST CHANCE / ENDS 31 JAN" (hit 4.10, on the music's beat)
  6.15  maroon end card with the Kala Kari logo.
Music: music/gift-fest-last-call.m4a (the reference's audio).
Usage: python3 gift_fest_last_call_reel.py OUT.mp4     KK_PREVIEW="t1,t2" saves stills instead.
"""
import math, os, subprocess, sys
from functools import lru_cache
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
LOGO = os.path.join(ROOT, "brand", "logo", "kalakari-logo-horizontal.png")
MUSIC = os.path.join(HERE, "music", "gift-fest-last-call.m4a")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-gift-fest-last-call.mp4")

W, H, FPS, DUR = 1080, 1920, 30, 7.43
RED = (150, 26, 44); INK = (52, 34, 38); PAPER = (247, 244, 237); IVORY = (248, 240, 226); GOLD = (232, 204, 150)
HIT = 4.10; END = 6.15

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def ei(x): x = clamp(x); return x ** 3
def lerp(a, b, u): return a + (b - a) * u

@lru_cache(None)
def F(n, s): return ImageFont.truetype(n if n.startswith("/") else os.path.join(FONTS, n), s)

@lru_cache(None)
def logo(color, width):
    L = Image.open(LOGO).convert("RGBA"); L = L.crop(L.getbbox())
    L = L.resize((width, int(L.height * width / L.width)), Image.LANCZOS)
    out = Image.new("RGBA", L.size, color + (0,)); out.putalpha(L.split()[3]); return out

# ------------------------------------------------------------------ wall
@lru_cache(None)
def wall():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.array((122, 30, 48), np.float32); dark = np.array((62, 12, 24), np.float32)
    r = np.sqrt(((xx - W * 0.35) / W) ** 2 + ((yy - H * 0.22) / H) ** 2)
    k = np.clip(r / 0.95, 0, 1)[..., None] ** 1.2
    img = base * (1 - k) + dark * k
    # soft window-blind light bands falling diagonally
    d = (xx * 0.62 + yy * 0.78)
    band = (np.sin(d / 95.0) > 0.35).astype(np.float32)
    band = cv2.GaussianBlur(band, (0, 0), 22) * np.clip(1.2 - yy / H, 0, 1)
    img *= (1 + 0.16 * band)[..., None]
    img += cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8)[..., None] * 3.5
    return np.clip(img, 0, 255).astype(np.float32)

# ------------------------------------------------------------------ printer (world coords, cam shifts y)
PX0, PX1, PY0, PY1 = 170, 910, 140, 530
SLOT_Y = 452; PAP_X0, PAP_W = 240, 600

@lru_cache(None)
def printer():
    w, h = PX1 - PX0, PY1 - PY0
    pad = 60
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # rounded body: cylinder top (radius 140) + box
    R = 150; rx = 46
    m = np.ones((h, w), np.float32)
    top = yy < R
    m[top] = (((yy[top] - R) / R) ** 2 + 0 <= 1).astype(np.float32)
    # rounded side corners
    for cx in (rx, w - rx):
        for cy in (h - rx,):
            q = ((xx - cx) ** 2 + (yy - cy) ** 2 > rx ** 2) & (np.abs(xx - cx) <= rx) & (yy > cy) & ((xx < rx) | (xx > w - rx))
            m[q] = 0
    m = cv2.GaussianBlur(m, (0, 0), 1.0)
    # shading: cylinder normal for top part, flat front below
    ny = np.where(yy < R, (yy - R) / R, 0.0)
    nz = np.sqrt(np.clip(1 - ny ** 2, 0, 1))
    side = (xx - w / 2) / (w / 2)
    lam = 0.55 + 0.45 * (nz * 0.8 - ny * 0.5) - 0.18 * side ** 6 - 0.06 * side
    spec = np.exp(-((yy - R * 0.38) / 16) ** 2) * 0.22 * (1 - side ** 8)
    front = yy > R + 6
    lam = np.where(front, 0.86 - 0.10 * (yy - R) / (h - R) - 0.15 * side ** 6 - 0.05 * side, lam)
    col = np.array((236, 233, 228), np.float32)
    rgb = col[None, None] * lam[..., None] + 255 * spec[..., None]
    # seam between top cylinder and front
    seam = np.exp(-((yy - (R + 4)) / 2.0) ** 2)
    rgb *= (1 - 0.12 * seam)[..., None]
    # slot (dark) with lower lip highlight
    sy = SLOT_Y - PY0; sx0, sx1 = PAP_X0 - PX0 - 26, PAP_X0 - PX0 + PAP_W + 26
    slot = (np.abs(yy - sy) < 9) & (xx > sx0) & (xx < sx1)
    slot_f = cv2.GaussianBlur(slot.astype(np.float32), (0, 0), 1.6)
    rgb = rgb * (1 - 0.82 * slot_f[..., None])
    lip = np.exp(-((yy - (sy + 14)) / 3.0) ** 2) * ((xx > sx0) & (xx < sx1))
    rgb += 30 * lip[..., None]
    rgb += np.random.default_rng(9).normal(0, 1.2, rgb.shape[:2])[..., None]
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), m * 255]).astype(np.uint8), "RGBA")
    # embossed brand on the front
    d = ImageDraw.Draw(im)
    d.text((w / 2 + 1, h - 50 + 1), "KALA KARI", font=F("cinzel600.ttf", 26), fill=(255, 255, 255, 120), anchor="mm")
    d.text((w / 2, h - 50), "KALA KARI", font=F("cinzel600.ttf", 26), fill=(176, 170, 164, 200), anchor="mm")
    # shadow on wall
    big = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); big.alpha_composite(im, (pad, pad))
    sh = Image.new("RGBA", big.size, (25, 4, 10, 0)); sh.putalpha(big.split()[3].filter(ImageFilter.GaussianBlur(26)).point(lambda v: v * 0.55))
    return im, sh, pad

@lru_cache(None)
def slot_lip():
    """thin strip of printer front drawn over the paper just below the slot"""
    im, _, _ = printer()
    sy = SLOT_Y - PY0
    return im.crop((0, sy + 6, im.width, sy + 20))

# ------------------------------------------------------------------ paper content
def rupee_text(d, xc, y, parts, anchor_font_size, fill):
    """parts: list of (text, font). draws centred at xc, baseline-ish middle y"""
    widths = [f.getlength(t) for t, f in parts]; x = xc - sum(widths) / 2
    for (t, f), wd in zip(parts, widths):
        d.text((x, y), t, font=f, fill=fill, anchor="lm"); x += wd

def dashed(d, y, w, pad=40):
    x = pad
    while x < w - pad: d.line((x, y, min(x + 10, w - pad), y), fill=(150, 132, 132, 255), width=2); x += 17

@lru_cache(None)
def content():
    """returns list of (layer RGBA full-size, y_top, y_bottom, kind) and total length"""
    w = PAP_W; layers = []
    def layer(draw_fn, y0, y1, kind="text"):
        im = Image.new("RGBA", (w, LEN), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(im), im); layers.append((im, y0, y1, kind))
    c = w / 2
    layer(lambda d, im: im.alpha_composite(logo(RED, 300), (int(c - 150), 70)), 60, 190)
    layer(lambda d, im: dashed(d, 240, w), 235, 245, "rule")
    layer(lambda d, im: d.text((c, 300), "THE NEW YEAR", font=F("cinzel600.ttf", 40), fill=INK, anchor="mm"), 280, 320)
    layer(lambda d, im: d.text((c, 420), "GIFT", font=F("pf700i.ttf", 170), fill=RED, anchor="mm"), 350, 490)
    layer(lambda d, im: d.text((c, 580), "FEST", font=F("pf700i.ttf", 170), fill=RED, anchor="mm"), 510, 650)
    layer(lambda d, im: dashed(d, 690, w), 685, 695, "rule")
    layer(lambda d, im: d.text((c, 755), "FREE", font=F("cinzel600.ttf", 52), fill=INK, anchor="mm"), 730, 780)
    layer(lambda d, im: d.text((c, 860), "LANYARD", font=F("pf700i.ttf", 100), fill=RED, anchor="mm"), 800, 920)
    layer(lambda d, im: rupee_text(d, c, 965, [("on orders above ", F("cg700.ttf", 44)), ("\u20b9", F(DEJAVU, 38)), ("2,000", F("cg700.ttf", 44))], 44, INK), 945, 985)
    layer(lambda d, im: dashed(d, 1030, w), 1025, 1035, "rule")
    layer(lambda d, im: d.text((c, 1100), "+ EXTRA 10% OFF", font=F("pf700.ttf", 66), fill=INK, anchor="mm"), 1065, 1135)
    layer(lambda d, im: rupee_text(d, c, 1170, [("code WELCOME10 \u00b7 above ", F("cg700.ttf", 40)), ("\u20b9", F(DEJAVU, 34)), ("799", F("cg700.ttf", 40))], 40, INK), 1150, 1190)
    layer(lambda d, im: dashed(d, 1235, w), 1230, 1240, "rule")
    def ribbon(d, im):
        d.rectangle((44, 1285, w - 44, 1395), fill=RED)
        d.text((c, 1342), "ENDS TOMORROW", font=F("pf700i.ttf", 48), fill=IVORY, anchor="mm")
    layer(ribbon, 1285, 1395, "ribbon")
    layer(lambda d, im: dashed(d, 1445, w), 1440, 1450, "rule")
    layer(lambda d, im: d.text((c, 1870), "kalakaricreations.com", font=F("cg600i.ttf", 38), fill=INK, anchor="mm"), 1850, 1890)
    return layers

LEN = 1960
STAMP_C = (PAP_W / 2, 1650)

@lru_cache(None)
def stamp_ink():
    sw, sh_ = 470, 280
    im = Image.new("L", (sw, sh_), 0); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, sw - 6, sh_ - 6), 22, outline=255, width=10)
    d.rounded_rectangle((24, 24, sw - 24, sh_ - 24), 14, outline=255, width=4)
    d.text((sw / 2, 100), "LAST CHANCE", font=F("pf700.ttf", 54), fill=255, anchor="mm")
    d.text((sw / 2, 188), "ENDS 31 JAN", font=F("mo800.ttf", 44), fill=255, anchor="mm")
    a = np.array(im).astype(np.float32) / 255
    rng = np.random.default_rng(11)
    grain = cv2.GaussianBlur(rng.random((sh_, sw)).astype(np.float32), (0, 0), 1.2)
    blot = cv2.GaussianBlur(rng.random((sh_, sw)).astype(np.float32), (0, 0), 14)
    blot = (blot - blot.min()) / (blot.max() - blot.min())
    a = a * np.clip(0.55 + 0.6 * blot, 0, 1) * (grain > 0.36)
    a = cv2.GaussianBlur(a, (0, 0), 0.6)
    out = Image.new("RGBA", (sw, sh_), (168, 24, 40, 0)); out.putalpha(Image.fromarray((a * 235).astype(np.uint8)))
    return out.rotate(-6, resample=Image.BICUBIC, expand=True)

@lru_cache(None)
def paper_base():
    rng = np.random.default_rng(4)
    g = cv2.GaussianBlur(rng.normal(0, 1, (LEN, PAP_W)).astype(np.float32), (0, 0), 0.9) * 2.6
    fib = cv2.GaussianBlur(rng.normal(0, 1, (LEN, PAP_W)).astype(np.float32), (0, 0), 6) * 2.0
    a = np.array(PAPER, np.float32)[None, None] + (g + fib)[..., None]
    xx = np.arange(PAP_W, dtype=np.float32)
    a *= (1 - 0.05 * ((xx - PAP_W / 2) / (PAP_W / 2)) ** 2)[None, :, None]   # slight cup across the width
    return np.clip(a, 0, 255)

def paper_len(t):
    if t < 0.30: return 0
    if t < 3.5: return lerp(0, 1560, 1 - (1 - (t - 0.30) / 3.2) ** 1.6)
    return lerp(1560, LEN, eo((t - 3.5) / 0.55))

def paper_image(t, L):
    a = paper_base()[:L].copy()
    for im, y0, y1, kind in content():
        if L < y1 - 10: continue
        u = clamp((L - y1) / 70)
        lay = np.array(im.crop((0, 0, PAP_W, L))).astype(np.float32)
        al = lay[..., 3:4] / 255 * u
        if kind == "ribbon":
            wipe = eio((L - y1) / 110); cut = int(PAP_W * wipe)
            al[:, cut:] = 0; al = al / max(u, 1e-3) * (1 if wipe > 0 else 0)
        a = a * (1 - al) + lay[..., :3] * al
    if t >= HIT:
        sp = stamp_ink(); x0 = int(STAMP_C[0] - sp.width / 2); y0 = int(STAMP_C[1] - sp.height / 2)
        if y0 + sp.height <= L:
            s = np.array(sp).astype(np.float32); al = s[..., 3:4] / 255
            reg = a[y0:y0 + sp.height, x0:x0 + sp.width]
            a[y0:y0 + sp.height, x0:x0 + sp.width] = reg * (1 - al) + (reg * s[..., :3] / 255) * al * 0.35 + s[..., :3] * al * 0.65
    return a

def paper_warp(a, t):
    L = a.shape[0]
    yy = np.arange(L, dtype=np.float32)
    f = (yy / max(L, 1)) ** 2
    sway = math.sin(t * 2.3) * 7 * (1 - 0.6 * clamp((t - 4.2) / 1.5))
    dx = f * sway + np.sin(yy / 160 + t * 1.7) * 3 * (yy / max(L, 1))
    shade = 1 + 0.045 * np.cos(yy / 150 + t * 1.7 + 0.6) * np.clip(yy / 250, 0, 1)
    shade *= 1 - 0.14 * np.exp(-yy / 18)                    # shadow of the slot right under the printer
    # curled leading edge: bottom rows darker, lip drawn after
    curl = np.clip((yy - (L - 60)) / 60, 0, 1) ** 2
    shade *= 1 - 0.16 * curl
    mx = (np.arange(PAP_W + 40, dtype=np.float32)[None, :] - 20) - dx[:, None]
    my = np.repeat(yy[:, None], PAP_W + 40, 1)
    rgb = cv2.remap((a * shade[:, None, None]).astype(np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    al = cv2.remap(np.ones((L, PAP_W), np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    return rgb, al, dx

# ------------------------------------------------------------------ stamp tool
@lru_cache(None)
def stamp_tool():
    w, h = 520, 560; ss = 2
    im = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    S = lambda *v: [x * ss for x in v]
    # rubber block + base
    d.rounded_rectangle(S(20, 430, 500, 520), 14 * ss, fill=(120, 18, 34, 255))
    d.rectangle(S(34, 512, 486, 540), fill=(70, 10, 20, 255))
    # neck
    d.rounded_rectangle(S(215, 250, 305, 440), 20 * ss, fill=(140, 26, 42, 255))
    # knob
    d.ellipse(S(140, 40, 380, 280), fill=(150, 30, 48, 255))
    im = im.resize((w, h), Image.LANCZOS)
    a = np.array(im).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # lighting: highlight upper left on knob, vertical gradient on block, side shading
    knob = np.exp(-(((xx - 225) / 60) ** 2 + ((yy - 110) / 50) ** 2)) * 90
    neck = np.exp(-((xx - 240) / 14) ** 2) * ((yy > 250) & (yy < 440)) * 50
    blk = np.exp(-((yy - 445) / 8) ** 2) * ((yy > 430) & (yy < 520)) * 60
    side = -40 * ((xx - 260) / 260) ** 2
    a[..., :3] = np.clip(a[..., :3] + (knob + neck + blk + side)[..., None], 0, 255)
    im = Image.fromarray(a.astype(np.uint8))
    return im

# ------------------------------------------------------------------ frame
def cam(t):
    return lerp(0, 850, eio((t - 2.9) / 1.0))

def zoom(t):
    return lerp(1.0, 1.32, eio((t - 2.9) / 1.2)) + 0.03 * clamp((t - 4.4) / 1.7)

def world_frame(t):
    img = wall().copy()
    cy = cam(t)
    pim, psh, pad = printer()
    # printer shadow
    def comp(im_rgba, x, y, arr):
        x, y = int(round(x)), int(round(y))
        h, w = im_rgba.shape[:2]
        x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
        if x1 <= x0 or y1 <= y0: return
        sub = im_rgba[y0 - y:y1 - y, x0 - x:x1 - x]; al = sub[..., 3:4] / 255
        arr[y0:y1, x0:x1] = arr[y0:y1, x0:x1] * (1 - al) + sub[..., :3] * al
    comp(np.array(psh).astype(np.float32), PX0 - pad + 16, PY0 - pad + 28 - cy, img)
    comp(np.array(pim).astype(np.float32), PX0, PY0 - cy, img)
    L = int(paper_len(t))
    if L > 2:
        a = paper_image(t, L)
        rgb, al, dx = paper_warp(a, t)
        x = PAP_X0 - 20; y = SLOT_Y + 2 - cy
        # paper shadow on the wall
        sh = cv2.GaussianBlur(al, (0, 0), 14) * 0.50
        shadow = np.zeros(rgb.shape[:2] + (4,), np.float32); shadow[..., 0:3] = (30, 4, 12); shadow[..., 3] = sh * 255
        comp(shadow, x + 16, y + 26, img)
        comp(np.dstack([rgb, al * 255]), x, y, img)
        # curled lip under the leading edge
        lip_y = y + L - 4; lx = PAP_X0 + dx[-1]
        lip = Image.new("RGBA", (PAP_W + 20, 40), (0, 0, 0, 0)); ld = ImageDraw.Draw(lip)
        ld.ellipse((4, 0, PAP_W + 14, 30), fill=(212, 205, 194, 255)); ld.rectangle((4, 0, PAP_W + 14, 12), fill=(0, 0, 0, 0))
        comp(np.array(lip.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32), lx - 8, lip_y, img)
        # printer lip over the paper top
        comp(np.array(slot_lip()).astype(np.float32), PX0, SLOT_Y + 6 - cy, img)
    # stamp tool
    if 3.80 <= t < 4.55:
        tool = np.array(stamp_tool()).astype(np.float32)
        rest_y = SLOT_Y + 2 - cy + STAMP_C[1] - tool.shape[0] + 30
        if t < HIT: yoff = lerp(-900, 0, ei((t - 3.80) / (HIT - 3.80)))
        else: yoff = lerp(0, -1100, ei((t - HIT - 0.12) / 0.33)) if t > HIT + 0.12 else 0
        tx = PAP_X0 + STAMP_C[0] - tool.shape[1] / 2
        # tool shadow grows as it nears the paper
        near = clamp(1 + yoff / 500)
        sh = np.zeros_like(tool); sh[..., :3] = (20, 3, 8); sh[..., 3] = cv2.GaussianBlur(tool[..., 3], (0, 0), 20) * 0.5 * near
        comp(sh, tx + 30 * (1 - near) + 14, rest_y + yoff + 40 + 60 * (1 - near), img)
        comp(tool, tx, rest_y + yoff, img)
    return img

def frame(t):
    if t >= END - 0.0: return end_card(t)
    img = world_frame(t)
    z = zoom(t)
    shake = 0
    if HIT <= t < HIT + 0.22: shake = math.sin((t - HIT) * 90) * 14 * (1 - (t - HIT) / 0.22)
    cx, cy = W / 2, H / 2 + shake
    M = np.float32([[z, 0, W / 2 - cx * z], [0, z, H / 2 - cy * z]])
    img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if END - 0.18 <= t: img = img * (1 - (t - (END - 0.18)) / 0.18)
    g = np.random.default_rng(int(t * FPS)).normal(0, 2.2, (H, W)).astype(np.float32)
    return np.clip(img + g[..., None], 0, 255).astype(np.uint8)

@lru_cache(None)
def end_bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.47) / H) ** 2)
    k = np.clip(r / 0.8, 0, 1)[..., None] ** 1.3
    return np.array((117, 44, 57), np.float32) * (1 - k) + np.array((60, 18, 28), np.float32) * k

def end_card(t):
    u = t - END
    img = Image.fromarray(end_bg().astype(np.uint8)).convert("RGBA")
    a1 = eio(u / 0.45); a2 = eio((u - 0.35) / 0.45)
    L = logo(IVORY, 620); Lm = np.array(L); Lm[..., 3] = (Lm[..., 3] * a1).astype(np.uint8)
    s = 0.96 + 0.04 * eo(u / 0.6)
    Li = Image.fromarray(Lm).resize((int(L.width * s), int(L.height * s)), Image.LANCZOS)
    img.alpha_composite(Li, (int(W / 2 - Li.width / 2), int(860 - Li.height / 2)))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((W / 2, 1070), "GIFT FEST ENDS 31 JAN", font=F("cinzel600.ttf", 46), fill=GOLD + (int(255 * a2),), anchor="mm")
    d.text((W / 2, 1140), "shop now at kalakaricreations.com", font=F("cg600i.ttf", 44), fill=IVORY + (int(255 * a2),), anchor="mm")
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
