#!/usr/bin/env python3
"""12 s 9:16 "swipe to defrost" reel, in the style of the reference carousel: a frosted, pebbled glass pane with
ice-fern crystals over a hidden picture, which melts away in four swipes to reveal the Kala Kari website.

Timeline (30 fps):
  0-2 s      fully frosted; "swipe to defrost" in the middle
  2-8.5 s    four swipes, each a soft left-to-right wipe: less blur, less fog, fewer ferns, more droplets
  8.5-12 s   clear: the website in a browser window, a product page on a phone, two looks as stickers,
             "shopping handcrafted has never been easier", the welcome offer and the website
Snow falls throughout. The music is an original soft winter track (music-box arpeggios, a warm pad and sleigh
bells), with an icy shimmer on each swipe and a sparkle on the reveal.

Usage:
    python3 defrost_reveal_reel.py <assets-dir> <product-photos-dir> <out.mp4> [--preview dir f1,f2,...]
<assets-dir> holds desktop.png and mobile.png (website screenshots).
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile
import wave

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import music as M  # noqa: E402

W, H, FPS = 1080, 1920, 30
N = 360
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/-home-user-kala-kari-creations/"
                       "b594b16c-4df2-59b6-99e4-9ab0ec789fa6/scratchpad/fonts")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BLUSH = (243, 214, 220)
MAROON = (128, 36, 52)
STEPS = [(60, 0.30), (120, 0.55), (180, 0.80), (240, 1.0)]    # (frame the swipe starts, defrost level after it)
SWIPE = 16                                                    # frames per swipe
OFFER_AT = 268
STICKERS = ["shaadi-rules/cutouts/1-dusty-pink-chanderi.png", "moods-of-shaadi/cutouts/pj1.png"]


def font(fam, w, size, style="normal"):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-{style}.woff2"), size)


def noise(h, w, seed, scale):
    rng = np.random.default_rng(seed)
    g = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    return cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)


# ---------------- the clear picture ----------------

def background():
    """Soft blush with snowy white drifts along the top and bottom, like the reference's last slide."""
    a = np.ones((H, W, 3), np.float32) * np.array(BLUSH, np.float32)
    y = np.linspace(0, 1, H)[:, None]
    n = noise(H, W, 3, 60) * 0.6 + noise(H, W, 4, 16) * 0.4
    drift = np.clip((0.16 - y) / 0.16 + (n - 0.5) * 0.9, 0, 1) + np.clip((y - 0.86) / 0.14 + (n - 0.5) * 0.9, 0, 1)
    drift = cv2.GaussianBlur(np.clip(drift, 0, 1).astype(np.float32), (0, 0), 10)[..., None]
    a = a * (1 - drift * 0.85) + 255 * drift * 0.85
    return a


def rounded(im, r):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), radius=r, fill=255)
    out = im.convert("RGBA")
    out.putalpha(m)
    return out


def shadow_of(im, blur=18, alpha=0.28, off=(10, 16)):
    sh = Image.new("RGBA", (im.width + 80, im.height + 80), (90, 40, 50, 0))
    a = Image.new("L", sh.size, 0)
    a.paste(im.getchannel("A"), (40, 40))
    sh.putalpha(a.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * alpha)))
    return sh, (off[0] - 40, off[1] - 40)


def unmark_site(path, box):
    """The live product photo still carries the generator's sparkle; inpaint it inside box (x0, y0, x1, y1)."""
    a = cv2.imread(path)
    m = np.zeros(a.shape[:2], np.uint8)
    x0, y0, x1, y1 = box
    m[y0:y1, x0:x1] = 255
    return Image.fromarray(cv2.cvtColor(cv2.inpaint(a, m, 15, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))


def sticker(path, h):
    fig = Image.open(path).convert("RGBA")
    fig = fig.resize((round(fig.width * h / fig.height), h), Image.LANCZOS)
    pad = 14
    big = Image.new("RGBA", (fig.width + 2 * pad, fig.height + 2 * pad), (0, 0, 0, 0))
    big.alpha_composite(fig, (pad, pad))
    a = big.getchannel("A").point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.MaxFilter(17))
    white = Image.new("RGBA", big.size, (255, 255, 255, 0))
    white.putalpha(a.filter(ImageFilter.GaussianBlur(1.2)))
    white.alpha_composite(big)
    return white


def clear_picture(assets, photos):
    im = Image.fromarray(background().clip(0, 255).astype(np.uint8)).convert("RGBA")
    # browser window with the website
    bw = 900
    desk = Image.open(os.path.join(assets, "desktop.png")).convert("RGB")
    desk = desk.resize((bw, round(desk.height * bw / desk.width)), Image.LANCZOS)
    bar = 46
    win = Image.new("RGB", (bw, desk.height + bar), (250, 238, 241))
    d = ImageDraw.Draw(win)
    for k, c in enumerate(((236, 120, 120), (240, 196, 110), (130, 200, 130))):
        d.ellipse((18 + 22 * k, 17, 30 + 22 * k, 29), fill=c)
    d.rounded_rectangle((bw / 2 - 200, 10, bw / 2 + 200, 36), radius=13, fill=(255, 255, 255))
    d.text((bw / 2, 23), "kalakaricreations.com", font=font("jost", 400, 18), fill=(120, 96, 100), anchor="mm")
    win.paste(desk, (0, bar))
    win = rounded(win, 16)
    sh, o = shadow_of(win)
    wx, wy = (W - bw) // 2, 420
    im.alpha_composite(sh, (wx + o[0], wy + o[1]))
    im.alpha_composite(win, (wx, wy))
    # phone with the product page, overlapping the window's bottom-left
    mob = unmark_site(os.path.join(assets, "mobile.png"), (690, 1270, 775, 1360))
    pw = 250
    scr = mob.resize((pw, round(mob.height * pw / mob.width)), Image.LANCZOS).crop((0, 0, pw, 470))
    phone = Image.new("RGB", (pw + 16, 486), (40, 30, 34))
    phone.paste(scr, (8, 8))
    phone = rounded(phone, 30)
    sh, o = shadow_of(phone)
    px, py = 40, wy + win.height - 250
    im.alpha_composite(sh, (px + o[0], py + o[1]))
    im.alpha_composite(phone, (px, py))
    # two looks as stickers, bottom-right
    for k, (p, h, x, y, rot) in enumerate(((STICKERS[0], 400, 790, wy + win.height - 280, -5),
                                           (STICKERS[1], 380, 965, wy + win.height - 250, 6))):
        st = sticker(os.path.join(photos, p), h).rotate(rot, resample=Image.BICUBIC, expand=True)
        sh, o = shadow_of(st, 10, 0.25, (6, 10))
        im.alpha_composite(sh, (x - st.width // 2 + o[0], y + o[1]))
        im.alpha_composite(st, (x - st.width // 2, y))
    # the line under it
    d = ImageDraw.Draw(im)
    f = font("cormorant-garamond", 600, 66, "italic")
    d.text((W / 2, 1372), "shopping handcrafted", font=f, fill=MAROON + (255,), anchor="mm")
    d.text((W / 2, 1444), "has never been easier", font=f, fill=MAROON + (255,), anchor="mm")
    return im


def offer_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((150, 1500, W - 150, 1642), radius=26, fill=(255, 250, 251, 235),
                        outline=MAROON + (255,), width=2)
    d.text((W / 2, 1546), "NEW HERE?  FLAT 10% OFF", font=font("cinzel", 600, 40), fill=MAROON + (255,), anchor="mm")
    fj = font("jost", 500, 32)
    fr = ImageFont.truetype(RUPEE, 26)
    parts = [("code WELCOME10  ·  first order above ", fj), ("₹", fr), ("999", fj)]
    tw = sum(d.textlength(t, font=f) for t, f in parts)
    x = W / 2 - tw / 2
    for t, f in parts:
        d.text((x, 1604), t, font=f, fill=(110, 60, 70, 255), anchor="lm")
        x += d.textlength(t, font=f)
    d.text((W / 2, 1700), "www.kalakaricreations.com", font=font("jost", 500, 38), fill=MAROON + (255,), anchor="mm")
    d.text((W / 2, 1758), "now live …", font=font("jost", 400, 30), fill=(150, 90, 100, 255), anchor="mm")
    return lay


# ---------------- frost ----------------

def fern(d, x, y, ang, L, depth, rng, w):
    if depth == 0 or L < 6:
        return
    x2, y2 = x + L * math.cos(ang), y + L * math.sin(ang)
    d.line([(x, y), (x2, y2)], fill=255, width=max(1, w))
    n = int(L / 9)
    for k in range(1, n):
        t = k / n
        bx, by = x + (x2 - x) * t, y + (y2 - y) * t
        for s in (-1, 1):
            a2 = ang + s * rng.uniform(0.7, 1.0)
            l2 = L * 0.33 * (1 - t) * rng.uniform(0.7, 1.1)
            ex, ey = bx + l2 * math.cos(a2), by + l2 * math.sin(a2)
            d.line([(bx, by), (ex, ey)], fill=200, width=1)
            if depth > 1 and rng.random() < 0.25:
                fern(d, bx, by, a2, l2 * 1.1, depth - 1, rng, max(1, w - 1))


def frost_ferns():
    """Ice-fern crystals, denser towards the edges, as an alpha mask."""
    rng = np.random.default_rng(12)
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for _ in range(34):
        side = rng.integers(4)
        x = [rng.uniform(0, W), W, rng.uniform(0, W), 0][side]
        y = [0, rng.uniform(0, H), H, rng.uniform(0, H)][side]
        x += rng.normal(0, 120)
        y += rng.normal(0, 120)
        ang = math.atan2(H / 2 - y, W / 2 - x) + rng.normal(0, 0.7)
        fern(d, x, y, ang, rng.uniform(260, 620), 3, rng, 2)
    for _ in range(12):                                         # a few in the middle
        x, y = rng.uniform(150, W - 150), rng.uniform(300, H - 300)
        fern(d, x, y, rng.uniform(0, 2 * math.pi), rng.uniform(160, 340), 2, rng, 1)
    glow = m.filter(ImageFilter.GaussianBlur(4))
    a = np.maximum(np.asarray(m, np.float32), np.asarray(glow, np.float32) * 1.6) / 255
    return np.clip(a, 0, 1)


def pebbled():
    """The glass's pebbled texture as a light/dark shading map."""
    n = noise(H, W, 7, 6) * 0.6 + noise(H, W, 8, 3) * 0.4
    gx = cv2.Sobel(n, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(n, cv2.CV_32F, 0, 1, ksize=3)
    return np.clip((gx + gy) * 6, -1, 1)


def frosted(clear, level, fernm, peb):
    """The clear picture behind frost at defrost level 0..1."""
    r = 70 * (1 - level) ** 1.2
    small = cv2.resize(clear, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    if r > 0.5:
        small = cv2.GaussianBlur(small, (0, 0), r / 4)
    b = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR) if r > 0.5 else clear.copy()
    fog = 0.62 * (1 - level) ** 1.1
    b = b * (1 - fog) + np.array([247, 222, 230], np.float32) * fog
    tex = 22 * (1 - level)
    b = b + peb[..., None] * tex
    fa = fernm[..., None] * (0.95 * (1 - level) ** 0.8)
    b = b * (1 - fa) + 255 * fa
    return b


def droplets(level, n, seed=5):
    """Melt-water droplets, more as the frost melts; a few slide down."""
    rng = np.random.default_rng(seed)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    count = int(10 + 70 * level * (1 - level) * 4) if level < 1 else 0
    for k in range(count):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        r = rng.uniform(4, 11)
        if k % 7 == 0:
            y += (n % 120) * 1.4
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 50), outline=(255, 255, 255, 140), width=2)
        d.ellipse((x - r * 0.4, y - r * 0.5, x - r * 0.05, y - r * 0.15), fill=(255, 255, 255, 200))
    return lay


SNOW = [(np.random.default_rng(k).uniform(0, W), np.random.default_rng(k + 99).uniform(0, H),
         np.random.default_rng(k + 7).uniform(2, 6), np.random.default_rng(k + 3).uniform(1.2, 3.2)) for k in range(90)]


def snow_layer(n):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for x, y, r, v in SNOW:
        yy = (y + n * v * 2) % H
        xx = x + 18 * math.sin(n / 24 + x)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 255, 255, 210))
    return lay.filter(ImageFilter.GaussianBlur(0.8))


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


# ---------------- music ----------------

def music(path, seconds):
    SR, beat = M.SR, 60 / 84
    n = int((seconds + 3) * SR)
    box, pad, bells, fx = np.zeros(n), np.zeros(n), np.zeros(n), np.zeros(n)
    C4 = 261.63
    hz = lambda s: C4 * 2 ** (s / 12)
    chords = [[0, 4, 7, 12], [-3, 4, 9, 12], [-7, 5, 9, 12], [-5, 2, 7, 11]]   # C Am F G
    t, k = 0.0, 0
    while t < seconds + 1:
        ch = chords[k % 4]
        for j, st in enumerate([0, 1, 2, 3, 2, 1, 2, 3]):                   # music-box arpeggio
            M.add(box, M.bell(hz(ch[st] + 12), 1.8) * (0.8 if j == 0 else 0.55), t + j * beat / 2)
        for s in ch[:3]:
            M.add(pad, M.pad_note(hz(s - 12), beat * 4 + 1.5), t)
        t += beat * 4
        k += 1
    rng = np.random.default_rng(3)
    t = beat * 4                                                            # soft sleigh bells on the off-beats
    while t < seconds:
        m = int(0.12 * SR)
        tt = np.arange(m) / SR
        jingle = sum(np.sin(2 * np.pi * f * tt) for f in (5200, 6300, 7400, 8800)) * np.exp(-tt / 0.03)
        jingle += rng.normal(0, 0.4, m) * np.exp(-tt / 0.02)
        M.add(bells, jingle * 0.05, t + beat / 2)
        t += beat
    for f0, _ in STEPS:                                                     # icy shimmer on each swipe
        t0 = f0 / FPS
        m = int(0.7 * SR)
        tt = np.arange(m) / SR
        x = rng.normal(0, 1, m)
        x = np.convolve(x, np.ones(6) / 6, mode="same") * np.sin(np.pi * tt / 0.7) ** 2 * 0.25
        x += sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.25) for f in (2637, 3136, 3951)) * 0.06
        M.add(fx, x, t0)
    t0 = STEPS[-1][0] / FPS + SWIPE / FPS                                    # sparkle on the reveal
    for j, f in enumerate((2093, 2637, 3136, 4186, 5274)):
        M.add(fx, M.bell(f, 1.2) * 0.12, t0 + 0.06 * j)
    mix = 0.42 * box + 0.35 * M.lowpass(pad, 1500) + bells + 0.9 * fx
    mix = M.reverb(mix, seconds=2.6, mix=0.32, seed=2)[: int(seconds * SR)]
    mix *= M.env(len(mix), 0.4, 2.0)
    mix *= 10 ** (-3 / 20) / (np.max(np.abs(mix)) + 1e-9)
    dly = int(0.012 * SR)
    right = np.concatenate([np.zeros(dly), mix[:-dly]]) * 0.95 + mix * 0.05
    pcm = (np.stack([mix, right], 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def main():
    args = sys.argv[1:]
    preview = None
    if "--preview" in args:
        k = args.index("--preview")
        preview, args = args[k + 1:k + 3], args[:k]
    assets, photos, out = args
    clear_im = clear_picture(assets, photos)
    clear = np.asarray(clear_im.convert("RGB"), np.float32)
    fernm, peb = frost_ferns(), pebbled()
    levels = [0.0] + [lv for _, lv in STEPS]
    plates = {lv: frosted(clear, lv, fernm, peb) for lv in levels}
    offer = offer_layer()
    title = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(title)
    td.text((W / 2 + 2, 963), "swipe to defrost", font=font("poppins", 600, 74), fill=(160, 110, 120, 90), anchor="mm")
    td.text((W / 2, 960), "swipe to defrost", font=font("poppins", 600, 74), fill=(255, 255, 255, 255), anchor="mm")
    xx = np.linspace(0, 1, W)[None, :]

    def frame(n):
        lv_prev, img = 0.0, plates[0.0]
        for f0, lv in STEPS:
            if n >= f0 + SWIPE:
                lv_prev, img = lv, plates[lv]
            elif n >= f0:                                       # a soft wipe from left to right
                p = ease((n - f0) / SWIPE)
                edge = -0.25 + 1.5 * p
                mask = np.clip((edge - xx) / 0.25, 0, 1)[..., None]
                img = plates[lv_prev] * (1 - mask) + plates[lv] * mask
                break
        pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
        if n < STEPS[0][0] + SWIPE // 2:
            a = 1.0 if n < STEPS[0][0] else max(0.0, 1 - (n - STEPS[0][0]) / (SWIPE / 2))
            pil.alpha_composite(title if a >= 1 else Image.fromarray(
                (np.asarray(title, np.float32) * [1, 1, 1, a]).astype(np.uint8)))
        lvl = lv_prev
        pil.alpha_composite(droplets(lvl, n))
        if n >= OFFER_AT:
            a = ease((n - OFFER_AT) / 12)
            lay = offer if a >= 1 else Image.fromarray((np.asarray(offer, np.float32) * [1, 1, 1, a]).astype(np.uint8))
            pil.alpha_composite(lay, (0, int(18 * (1 - a))))
        pil.alpha_composite(snow_layer(n))
        return pil.convert("RGB")

    if preview:
        d, fs = preview
        for n in map(int, fs.split(",")):
            frame(n).resize((360, 640), Image.LANCZOS).save(os.path.join(d, f"df_{n:03d}.png"))
        return
    tmp = tempfile.mkdtemp()
    try:
        for n in range(N):
            frame(n).save(os.path.join(tmp, f"{n:04d}.png"), compress_level=1)
        wav = os.path.join(tmp, "music.wav")
        music(wav, N / FPS)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i",
                        os.path.join(tmp, "%04d.png"), "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                        "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", out], check=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(out)


if __name__ == "__main__":
    main()
