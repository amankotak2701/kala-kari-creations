#!/usr/bin/env python3
"""9 s 9:16 "The Welcome Offer is live" reel, built on the reference reel (a woman flips a wall switch from OFF to ON,
a poster appears on the wall, she walks off; then the wall is back to OFF). The reference footage and music (vocals
removed) are kept; their poster is replaced with a Kala Kari poster, and sound effects are added: a switch click as she flips it,
a soft whoosh and shimmer as the poster appears, and a click when it switches back off.

The poster (deep maroon, in the reference's layout): the logo; "OFFER / IS LIVE." in heavy capitals; a line about
the offer; a pill with the code; the website; and in place of their laptop and phone, two photo cards of the
Cream Jamdani Silk Deer Motif 3-Piece Suit (the look, and the yoke close-up) on a dark shelf.

While she walks in front of the poster, rembg finds her outline in each frame so she stays in front of ours.

Usage:
    python3 now_live_reel.py <photo-dir> <ref.mp4> <out.mp4> [--preview dir f1,f2,...]
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/-home-user-kala-kari-creations/"
                       "b594b16c-4df2-59b6-99e4-9ab0ec789fa6/scratchpad/fonts")
LOGO = os.path.join(HERE, "..", "..", "brand", "logo", "kalakari-logo-horizontal-inverse.png")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# the reference's music with its vocals removed (separated with Demucs htdemucs, two stems); used instead of the
# reference audio when present
INSTRUMENTAL = os.path.join(HERE, "music", "offer-is-live-instrumental.wav")
FPS = 24
POSTER = (71, 318, 659, 1163)          # the poster inside its thin frame, in the 720x1280 reference
ON_FROM, ON_TO = 102, 200              # frames (1-based) with the poster on the wall
PERSON_TO = 147                        # after this frame she has left the poster
K = 2                                  # the poster is drawn at 2x and scaled down
CREAM = (246, 236, 222)
ROSE = (214, 160, 156)
GOLD = (214, 176, 108)


def font(fam, w, size, style="normal"):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-{style}.woff2"), size)


def unmark(im):
    import cv2
    a = cv2.cvtColor(np.asarray(im.convert("RGB")), cv2.COLOR_RGB2BGR)
    h, w = a.shape[:2]
    m = np.zeros((h, w), np.uint8)
    r = int(w * 0.05)
    cx, cy = int(w * 0.935), int(h * 0.945)
    m[cy - r:cy + r, cx - r:cx + r] = 255
    return Image.fromarray(cv2.cvtColor(cv2.inpaint(a, m, 21, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))


def cover(im, w, h, fx=0.5, fy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = int((im.width - w) * fx), int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def card(photo, w, h, fx, fy, radius, bezel=10):
    """A photo in a rounded dark-bezel card with a soft shadow (standing in for the reference's laptop and phone)."""
    out = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    sh = Image.new("RGBA", (w, h), (10, 0, 2, 255))
    sh.putalpha(m.filter(ImageFilter.GaussianBlur(1)))
    shadow = Image.new("RGBA", out.size, (0, 0, 0, 0))
    shadow.paste(sh, (34, 40))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    shadow.putalpha(shadow.getchannel("A").point(lambda v: int(v * 0.7)))
    out.alpha_composite(shadow)
    frame = Image.new("RGBA", (w, h), (24, 10, 12, 255))
    frame.putalpha(m)
    out.alpha_composite(frame, (20, 20))
    pw, ph = w - 2 * bezel, h - 2 * bezel
    pm = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(pm).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=max(4, radius - bezel), fill=255)
    p = cover(photo, pw, ph, fx, fy).convert("RGBA")
    p.putalpha(pm)
    out.alpha_composite(p, (20 + bezel, 20 + bezel))
    return out


def poster(src):
    pw, ph = (POSTER[2] - POSTER[0]) * K, (POSTER[3] - POSTER[1]) * K
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
    base = np.array([62, 14, 24], np.float32)
    shade = 1.0 - 0.18 * (yy / ph) + 0.06 * (1 - xx / pw)
    img = base[None, None] * shade[..., None]
    # the big soft arc in the top right, like the reference's
    cx, cy, r = pw * 1.05, ph * 0.05, pw * 0.62
    arc = np.clip((r - np.hypot(xx - cx, yy - cy)) / 30, 0, 1)
    img = img * (1 - arc[..., None] * 0.35) + np.array([96, 30, 42], np.float32) * arc[..., None] * 0.35
    cx2, cy2, r2 = pw * 0.95, ph * 0.78, pw * 0.5                  # a second, darker swell behind the cards
    arc2 = np.clip((r2 - np.hypot(xx - cx2, yy - cy2)) / 40, 0, 1)
    img = img * (1 - arc2[..., None] * 0.25) + np.array([44, 8, 16], np.float32) * arc2[..., None] * 0.25
    img += np.random.default_rng(3).normal(0, 2.0, (ph, pw, 1))
    im = Image.fromarray(img.clip(0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.arc((cx - r, cy - r, cx + r, cy + r), 95, 175, fill=GOLD + (200,), width=3)
    S = lambda v: int(v * K)
    # logo
    logo = Image.open(LOGO).convert("RGBA")
    lw = S(190)
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, (S(36), S(40)))
    # headline
    fH = font("poppins", 800, S(112))
    d.text((S(36), S(118)), "OFFER", font=fH, fill=CREAM + (255,))
    d.text((S(36), S(222)), "IS LIVE", font=fH, fill=ROSE + (255,))
    x_end = S(36) + d.textlength("IS LIVE", font=fH)
    d.ellipse((x_end + S(6), S(222) + S(98), x_end + S(26), S(222) + S(118)), fill=GOLD + (255,))
    # subline
    fS = font("jost", 400, S(25))
    d.text((S(38), S(372)), "Our Welcome Offer: flat 10% off your", font=fS, fill=CREAM + (255,))
    d.text((S(38), S(405)), "first order of handcrafted ethnic wear.", font=fS, fill=CREAM + (255,))
    # pill
    fP = font("jost", 500, S(19))
    label = "CODE  WELCOME10"
    tw = sum(d.textlength(c, font=fP) + S(3) for c in label)
    d.rounded_rectangle((S(38), S(452), S(38) + tw + S(86), S(500)), radius=S(24), outline=CREAM + (255,), width=S(1.5))
    x = S(62)
    for c in label:
        d.text((x, S(476)), c, font=fP, fill=CREAM + (255,), anchor="lm")
        x += d.textlength(c, font=fP) + S(3)
    ax = x + S(18)
    d.line([(ax, S(476)), (ax + S(24), S(476))], fill=CREAM + (255,), width=S(1.5))
    d.line([(ax + S(16), S(468)), (ax + S(24), S(476)), (ax + S(16), S(484))], fill=CREAM + (255,), width=S(1.5))
    # website, spaced like the reference; then the minimum order
    fW = font("jost", 400, S(18))
    x = S(40)
    for c in "kalakaricreations.com":
        d.text((x, S(528)), c, font=fW, fill=(230, 214, 200, 255), anchor="lm")
        x += d.textlength(c, font=fW) + S(4.2)
    fR = ImageFont.truetype(RUPEE, S(13))
    fm = font("jost", 400, S(16))
    x = S(40)
    for t, f in (("on orders above ", fm), ("₹", fR), ("999", fm)):
        d.text((x, S(556)), t, font=f, fill=(196, 164, 150, 255), anchor="lm")
        x += d.textlength(t, font=f)
    # the product: the look on a big card, the yoke close-up on a small one, on a dark shelf
    d.rectangle((0, S(812), pw, ph), fill=(30, 6, 10, 255))
    d.rectangle((0, S(812), pw, S(816)), fill=(70, 22, 30, 255))
    full = unmark(Image.open(os.path.join(src, "jd1.jpg")))
    det = unmark(Image.open(os.path.join(src, "jd4.jpg")))
    big = card(full, S(312), S(226), 0.5, 0.3, S(14), S(9))
    im.alpha_composite(big, (S(30) - S(20), S(590) - S(20)))
    small = card(det, S(108), S(204), 0.42, 0.55, S(16), S(6))
    im.alpha_composite(small, (S(306) - S(20), S(604) - S(20)))
    # the name of the look, to the right of the cards
    fN = font("cormorant-garamond", 600, S(22), "italic")
    for k, t in enumerate(("Cream Jamdani", "Silk Deer Motif", "3-Piece Suit")):
        d.text((S(434), S(672) + k * S(28)), t, font=fN, fill=(226, 206, 190, 255))
    out = im.convert("RGB").resize((pw // K, ph // K), Image.LANCZOS)
    # light and texture to sit on the wall: a warm glow from the window (left), a soft vignette, fine grain
    a = np.asarray(out, np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    glow = np.exp(-((xx / w) / 0.45) ** 2) * 0.10
    a = a * (1 + glow[..., None]) + np.array([18, 10, 0]) * glow[..., None]
    a *= (1 - 0.18 * (((xx - w / 2) / w) ** 2 + ((yy - h / 2) / h) ** 2))[..., None]
    return a


def sfx(path, seconds, sr=48000):
    """Switch clicks and a soft whoosh with a shimmer, at the reference's moments."""
    n = int(seconds * sr)
    out = np.zeros(n, np.float64)
    rng = np.random.default_rng(1)

    def add(x, t):
        i = int(t * sr)
        j = min(n, i + len(x))
        out[i:j] += x[: j - i]

    def click(level):
        m = int(0.05 * sr)
        t = np.arange(m) / sr
        body = np.sin(2 * np.pi * 1800 * t) * np.exp(-t / 0.004) + 0.6 * np.sin(2 * np.pi * 620 * t) * np.exp(-t / 0.012)
        tick = rng.normal(0, 1, m) * np.exp(-t / 0.0015)
        return (body * 0.7 + tick * 0.5) * level

    def whoosh(dur=0.55, level=0.35):
        m = int(dur * sr)
        t = np.arange(m) / sr
        x = rng.normal(0, 1, m)
        # band-limit by moving average, sweeping brighter then darker
        out_ = np.convolve(x, np.ones(24) / 24, mode="same")
        env = np.sin(np.pi * t / dur) ** 2
        return out_ * env * level * 3

    def shimmer(dur=1.2, level=0.12):
        m = int(dur * sr)
        t = np.arange(m) / sr
        x = np.zeros(m)
        for k, f in enumerate((1568, 2093, 2637, 3136, 4186)):         # a bright rising arpeggio
            st = 0.05 * k
            tt = np.clip(t - st, 0, None)
            x += np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.35) * (t >= st)
        return x * level

    t_on = (ON_FROM - 1) / FPS
    add(click(0.55), t_on - 0.02)
    add(whoosh(), t_on - 0.12)
    add(shimmer(), t_on + 0.04)
    add(click(0.45), (ON_TO) / FPS - 0.02)
    out = np.clip(out, -1, 1)
    pcm = (np.stack([out, out], 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def main():
    args = sys.argv[1:]
    preview = None
    if "--preview" in args:
        k = args.index("--preview")
        preview, args = args[k + 1:k + 3], args[:k]
    src, ref, out = args
    raw = tempfile.mkdtemp()
    try:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", ref, os.path.join(raw, "%04d.png")], check=True)
        nframes = len(os.listdir(raw))
        post = poster(src)
        x0, y0, x1, y1 = POSTER
        from rembg import new_session, remove
        sess = new_session("u2net_human_seg")

        import cv2
        # clean plate: the original poster with nobody in front of it (she has left by frame 150)
        plate = np.median(np.stack([np.asarray(Image.open(os.path.join(raw, f"{k:04d}.png")).convert("RGB"),
                                               np.float32)[y0:y1, x0:x1] for k in range(160, ON_TO + 1, 4)]), 0)

        def person_alpha(f, a):
            """Her outline over the poster: rembg's mask (grown a little to keep hair edges), kept only where the
            frame really differs from the clean plate, so no stray patch of the old poster shows through."""
            full = np.asarray(remove(f, session=sess, only_mask=True), np.uint8)
            # keep only her body: the largest connected shape in the whole frame (drops stray false patches)
            n_, lab, st, _ = cv2.connectedComponentsWithStats((full > 128).astype(np.uint8), 8)
            body = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8) if n_ > 1 else full * 0
            body = body[y0:y1, x0:x1]
            r = full[y0:y1, x0:x1].astype(np.float32) / 255 * cv2.dilate(body, np.ones((15, 15), np.uint8))
            # her confident interior always stays in front (dark hair over the old dark poster barely differs)
            core = cv2.erode((r > 0.85).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
            core = cv2.GaussianBlur(core, (0, 0), 1.5)
            # at her soft edges, keep only what really differs from the clean plate
            grown = cv2.dilate((r * 255).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32) / 255
            diff = np.abs(a[y0:y1, x0:x1] - plate).max(2)
            dm = np.clip((diff - 14) / 22, 0, 1)
            dm = cv2.morphologyEx(dm, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
            dm = cv2.GaussianBlur(dm, (0, 0), 1.0)
            return np.maximum(core, grown * dm)[..., None]

        def render(n):
            f = Image.open(os.path.join(raw, f"{n:04d}.png")).convert("RGB")
            if not (ON_FROM <= n <= ON_TO):
                return f
            a = np.asarray(f, np.float32).copy()
            region = post.copy()
            # match the footage's grain on the new poster
            region += np.random.default_rng(n).normal(0, 2.2, region.shape[:2])[..., None]
            if n <= PERSON_TO:                                  # keep her in front of the poster
                alpha = person_alpha(f, a)
                region = region * (1 - alpha) + a[y0:y1, x0:x1] * alpha
            a[y0:y1, x0:x1] = region
            return Image.fromarray(a.clip(0, 255).astype(np.uint8))

        if preview:
            d, fs = preview
            for n in map(int, fs.split(",")):
                render(n).save(os.path.join(d, f"nl_{n:03d}.png"))
            return
        up = tempfile.mkdtemp()
        try:
            for n in range(1, nframes + 1):
                render(n).save(os.path.join(up, f"{n:04d}.png"), compress_level=1)
            fx = os.path.join(up, "sfx.wav")
            sfx(fx, nframes / FPS + 1)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i",
                            os.path.join(up, "%04d.png"), "-i", INSTRUMENTAL if os.path.exists(INSTRUMENTAL) else ref,
                            "-i", fx, "-filter_complex",
                            "[1:a][2:a]amix=inputs=2:normalize=0:duration=first[a]", "-map", "0:v", "-map", "[a]",
                            "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
                            "-vf", "scale=1080:1920:flags=lanczos", "-c:a", "aac", "-b:a", "192k", "-shortest",
                            "-movflags", "+faststart", out], check=True)
        finally:
            shutil.rmtree(up, ignore_errors=True)
    finally:
        shutil.rmtree(raw, ignore_errors=True)
    print(out)


if __name__ == "__main__":
    main()
