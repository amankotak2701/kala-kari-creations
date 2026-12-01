#!/usr/bin/env python3
"""15 s 9:16 "Welcome Offer: LIVE NOW!" ad, built on the reference "End of Season Sale" reel. The reference audio is
kept.

The reference: a deep-maroon background with a halftone sunburst; the brand logo at the top and "LIVE NOW!" in
spaced capitals; a full-length model in the middle that changes every 15 frames on the beat (15 looks, then the
first 13 again); fixed type over the model: an offer on the left and right, a huge serif "SALE" split by a band with
"END OF SEASON", and "Website Exclusive | website" under it; then a closing card with the logo and website.

Ours: the Kala Kari gold logo, "LIVE NOW!", FLAT 10% OFF / ON YOUR FIRST ORDER, a huge "OFFER" split by
"W E L C O M E", the code, minimum order and website; 15 looks across 3-piece suits, 2-piece, tunics, tops, the
shrug, co-ords and a dress (no pants). The closing card holds the stacked gold logo and the website.

Usage:
    python3 welcome_live_now_reel.py <product-photos-dir> <ref.mp4> <out.mp4> [--preview dir f1,f2,...]
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO_DIR = os.path.join(HERE, "..", "..", "brand", "logo")
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/-home-user-kala-kari-creations/"
                       "b594b16c-4df2-59b6-99e4-9ab0ec789fa6/scratchpad/fonts")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BASE = (98, 0, 18)
DOT = (122, 10, 42)
WHITE = (255, 252, 248, 255)

# the looks in order (paths under product-photos/): light and dark alternate, as in the reference
LOOKS = ["shaadi-rules/cutouts/1-dusty-pink-chanderi.png",          # 3-piece
         "shaadi-rules/cutouts/2-beige-chanderi.png",               # 3-piece
         "bridesmaid-coords/cutouts/5-indigo-floral.png",           # co-ord
         "garden-daydream/cutouts/rb1.png",                         # 3-piece (royal blue leheriya)
         "everyday-favourite/cutouts/3-offwhite-black-lotus-tunic.png",   # tunic
         "shaadi-rules/cutouts/3-maroon-striped-jaipuri.png",       # 3-piece
         "everyday-favourite/cutouts/1-pink-jaipuri-short-top.png",  # top
         "everyday-favourite-2/cutouts/3-kutchi-patchwork-long-shrug.png",  # shrug
         "bridesmaid-coords/cutouts/3-mustard-folk-art.png",        # co-ord
         "shaadi-rules/cutouts/4-indigo-dabu.png",                  # 3-piece
         "everyday-favourite/cutouts/4-coffee-pintuck-tunic.png",   # tunic
         "welcome-grid/cutouts/03-light-grey-chambray-dress.png",   # dress
         "bridesmaid-coords/cutouts/7-black-collared.png",          # 2-piece
         "everyday-favourite-2/cutouts/1-denim-balloon-sleeve-top.png",   # top
         "bridesmaid-coords/cutouts/2-denim-paisley.png"]           # co-ord
SEG = 15                     # frames per look (the reference cuts every half second)
END_FROM = 421               # the closing card, as in the reference


def font(fam, w, size, style="normal"):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-{style}.woff2"), size)


def background():
    """Deep maroon with a halftone sunburst: dots on a grid whose size swells along rays from the centre."""
    im = Image.new("RGB", (W, H), BASE)
    d = ImageDraw.Draw(im)
    cx, cy = W * 0.5, H * 0.52
    step = 19
    for y in range(0, H + step, step):
        for x in range(0, W + step, step):
            ang = math.atan2(y - cy, x - cx)
            ray = 0.5 + 0.5 * math.cos(ang * 16)                  # 16 rays
            r = 1.0 + 6.2 * ray ** 1.6 * min(1, math.hypot(x - cx, y - cy) / 320)
            if r > 1.3:
                d.ellipse((x - r, y - r, x + r, y + r), fill=DOT)
    return im.filter(ImageFilter.GaussianBlur(0.9))


def spaced(d, x, y, text, f, fill, track, anchor="m"):
    w = sum(d.textlength(c, font=f) + track for c in text) - track
    x = x - w / 2 if anchor == "m" else (x - w if anchor == "r" else x)
    for c in text:
        d.text((x, y), c, font=f, fill=fill, anchor="lm")
        x += d.textlength(c, font=f) + track


def type_layer():
    """Everything that sits in front of the model."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fo = font("lato", 900, 46)
    d.text((116, 828), "FLAT 10%", font=fo, fill=WHITE, anchor="lm")
    d.text((116, 912), "OFF", font=fo, fill=WHITE, anchor="lm")
    d.text((W - 110, 828), "ON YOUR", font=fo, fill=WHITE, anchor="rm")
    d.text((W - 110, 912), "FIRST ORDER", font=fo, fill=WHITE, anchor="rm")
    # the huge word, split by a horizontal band that holds the small spaced line
    big = Image.new("L", (W, H), 0)
    fb = font("cormorant-garamond", 600, 330)
    ImageDraw.Draw(big).text((W / 2, 1140), "OFFER", font=fb, fill=255, anchor="mm")
    bb = big.getbbox()
    if bb[2] - bb[0] > 860:                                       # fit the reference's width
        s = 860 / (bb[2] - bb[0])
        small = big.crop(bb).resize((int((bb[2] - bb[0]) * s), int((bb[3] - bb[1]) * s)), Image.LANCZOS)
        big = Image.new("L", (W, H), 0)
        big.paste(small, (int(W / 2 - small.width / 2), int(1140 - small.height / 2)))
    bb = big.getbbox()                                            # the band runs below the F's middle bar
    band_y0 = int(bb[1] + (bb[3] - bb[1]) * 0.60)
    band_y1 = band_y0 + 52
    a = np.asarray(big).copy()
    a[band_y0:band_y1] = 0
    white = Image.new("RGBA", (W, H), WHITE)
    lay.paste(white, (0, 0), Image.fromarray(a))
    spaced(d, W / 2, (band_y0 + band_y1) / 2, "WELCOME", font("lato", 400, 34), WHITE, 22)
    # code / minimum order / website, like "Website Exclusive | www..."
    f1 = font("lato", 700, 44)
    fr = ImageFont.truetype(RUPEE, 36)
    parts = [("Code WELCOME10  |  Orders above ", f1), ("₹", fr), ("999", f1)]
    tw = sum(d.textlength(t, font=f) for t, f in parts)
    x = W / 2 - tw / 2
    for t, f in parts:
        d.text((x, 1338), t, font=f, fill=(255, 250, 246, 235), anchor="lm")
        x += d.textlength(t, font=f)
    d.text((W / 2, 1404), "www.kalakaricreations.com", font=f1, fill=(255, 250, 246, 235), anchor="mm")
    # a faint shadow behind all the type so it reads over light outfits
    sh = Image.new("RGBA", (W, H), (40, 0, 8, 0))
    sh.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * 0.45)))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(sh, (0, 3))
    out.alpha_composite(lay)
    return out


def head_layer():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    logo = Image.open(os.path.join(LOGO_DIR, "kalakari-logo-horizontal-gold-flat.png")).convert("RGBA")
    logo = logo.resize((360, int(360 * logo.height / logo.width)), Image.LANCZOS)
    lay.alpha_composite(logo, (int(W / 2 - logo.width / 2), int(175 - logo.height / 2)))
    spaced(ImageDraw.Draw(lay), W / 2, 335, "LIVE NOW!", font("lato", 700, 44), WHITE, 20)
    return lay


def end_card(bg):
    im = bg.copy().convert("RGBA")
    logo = Image.open(os.path.join(LOGO_DIR, "kalakari-logo-stacked-gold-flat.png")).convert("RGBA")
    logo = logo.resize((400, int(400 * logo.height / logo.width)), Image.LANCZOS)
    im.alpha_composite(logo, (int(W / 2 - logo.width / 2), int(900 - logo.height / 2)))
    d = ImageDraw.Draw(im)
    d.text((W / 2, 1205), "www.kalakaricreations.com", font=font("lato", 400, 40), fill=(214, 184, 120, 255),
           anchor="mm")
    return im.convert("RGB")


def model(path):
    """The look as a full-length figure standing in the centre, head at y 440 and feet at y 1690."""
    fig = Image.open(path).convert("RGBA")
    h = 1250
    w = round(fig.width * h / fig.height)
    if w > 980:                                                   # very wide (twirling) looks: fit the width
        w, h = 980, round(fig.height * 980 / fig.width)
    fig = fig.resize((w, h), Image.LANCZOS)
    a = fig.getchannel("A").point(lambda v: 0 if v < 24 else v).filter(ImageFilter.GaussianBlur(0.6))
    fig.putalpha(a)
    return fig, (int(W / 2 - w / 2), int(1690 - h))


def main():
    args = sys.argv[1:]
    preview = None
    if "--preview" in args:
        k = args.index("--preview")
        preview, args = args[k + 1:k + 3], args[:k]
    src, ref, out = args
    nframes = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0",
                                  "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", ref],
                                 capture_output=True, text=True).stdout.strip())
    bg = background()
    head, typ = head_layer(), type_layer()
    looks = []
    for p in LOOKS:
        im = bg.copy().convert("RGBA")
        im.alpha_composite(head)
        fig, xy = model(os.path.join(src, p))
        sh = Image.new("RGBA", fig.size, (30, 0, 6, 0))            # soft drop shadow on the backdrop
        sh.putalpha(fig.getchannel("A").filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.35)))
        im.alpha_composite(sh, (xy[0] + 14, xy[1] + 10))
        im.alpha_composite(fig, xy)
        im.alpha_composite(typ)
        looks.append(im.convert("RGB"))
    end = end_card(bg)

    def frame(n):
        if n >= END_FROM:
            return end
        return looks[((n - 1) // SEG) % len(looks)]

    if preview:
        d, fs = preview
        for n in map(int, fs.split(",")):
            frame(n).resize((540, 960), Image.LANCZOS).save(os.path.join(d, f"wl_{n:03d}.png"))
        return
    tmp = tempfile.mkdtemp()
    try:
        cache = {}
        for n in range(1, nframes + 1):                           # hard cuts: write each distinct frame once
            img = frame(n)
            p = os.path.join(tmp, f"{n:04d}.png")
            if id(img) in cache:
                os.link(cache[id(img)], p)
            else:
                img.save(p, compress_level=1)
                cache[id(img)] = p
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", "30", "-i", os.path.join(tmp, "%04d.png"),
                        "-i", ref, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                        out], check=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(out)


if __name__ == "__main__":
    main()
