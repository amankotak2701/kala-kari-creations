#!/usr/bin/env python3
"""4-slide 4:5 carousel for the Maroon Hand-Block Print Cotton Sleeveless Long Kurti, in the layout of the
pink-top carousel (posts/pink_dreaming_carousel.py).

1. The look full-frame; "The maroon you've been" on a rose highlight box and a large white script "dreaming of".
2. White page: a short story about the piece in a clean sans with bold and bold-italic highlights; a fashion
   illustration of the look on the right (made from the photo cut-out with a painterly filter); a close-up photo
   bottom left; three colour swatches; an italic line bottom right.
3. The look with feature labels in small white type around it.
4. A second look with a soft line top left, a rose highlight banner "The Block Print Edit, by Kala Kari.", "shop now!",
   and the welcome offer and website.

Usage:
    python3 maroon_dreaming_carousel.py <photo-dir> <cutout.png> <out-dir>
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1350
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
RUPEE = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
PINK = (168, 40, 74)          # a deep rose that sits with the maroon kurti
INK = (28, 24, 26)


def font(fam, w, size, style="normal"):
    return ImageFont.truetype(os.path.join(FONTS, f"fontsource-{fam}", "package", "files",
                                           f"{fam}-latin-{w}-{style}.woff2"), size)


def load(path):
    """The photo with the generator's sparkle mark inpainted."""
    a = cv2.imread(path)
    h, w = a.shape[:2]
    m = np.zeros((h, w), np.uint8)
    r = int(w * 0.05)
    cx, cy = int(w * 0.935), int(h * (0.962 if h / w > 1.6 else 0.945))
    m[cy - r:cy + r, cx - r:cx + r] = 255
    return Image.fromarray(cv2.cvtColor(cv2.inpaint(a, m, 21, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))


def cover(im, w, h, fx=0.5, fy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = int((im.width - w) * fx), int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def soft_shade(im, top=0.0, bottom=0.0):
    """A gentle darkening at the top and/or bottom so white type reads (never across the outfit)."""
    a = np.asarray(im, np.float32)
    y = np.linspace(0, 1, im.height)[:, None, None]
    k = 1 - top * np.clip((0.32 - y) / 0.32, 0, 1) - bottom * np.clip((y - 0.68) / 0.32, 0, 1)
    return Image.fromarray(np.clip(a * k, 0, 255).astype(np.uint8))


def highlight(d, x, y, parts, size, anchor="m", fill=PINK):
    """Text runs (text, bold-italic?) on a flat pink box, like the reference's tag."""
    f, fb = font("poppins", 500, size), font("poppins", 700, size, "italic")
    widths = [d.textlength(t, font=fb if b else f) for t, b in parts]
    tw = sum(widths)
    x0 = x - tw / 2 - 18 if anchor == "m" else x
    d.rectangle((x0, y - size * 0.72, x0 + tw + 36, y + size * 0.72), fill=fill + (230,))
    xx = x0 + 18
    for (t, b), w in zip(parts, widths):
        d.text((xx, y), t, font=fb if b else f, fill=(255, 255, 255, 255), anchor="lm")
        xx += w


def slide1(src):
    """The title sits low over the lane (her face is near the top of the photo), on a soft bottom shade."""
    im = soft_shade(cover(load(os.path.join(src, "p1.jpg")), W, H, 0.5, 0.0), bottom=0.5).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    highlight(d, W / 2, 1068, [("The ", False), ("maroon", True), (" you've been", False)], 46)
    fs = font("great-vibes", 400, 172)
    d.text((W / 2 + 6, 1196), "dreaming of", font=fs, fill=(60, 25, 35, 120), anchor="mm")
    d.text((W / 2, 1190), "dreaming of", font=fs, fill=(255, 255, 255, 255), anchor="mm")
    im.alpha_composite(lay)
    return im.convert("RGB")


def illustrate(cut, h):
    """A painterly fashion-illustration take on the cut-out: flattened colour, soft ink outlines."""
    fig = Image.open(cut).convert("RGBA")
    fig = fig.resize((round(fig.width * h / fig.height), h), Image.LANCZOS)
    rgb = cv2.cvtColor(np.asarray(fig.convert("RGB")), cv2.COLOR_RGB2BGR)
    # faceless, like a fashion croquis: inside the head band, fill the skin area flat
    alpha = np.asarray(fig.getchannel("A"))
    rows = np.where(alpha.max(1) > 128)[0]
    top = rows[0]
    band = slice(top, top + int(h * 0.13))
    hsv = cv2.cvtColor(rgb, cv2.COLOR_BGR2HSV)
    skin = ((hsv[..., 0] < 25) & (hsv[..., 1] > 40) & (hsv[..., 1] < 180) & (hsv[..., 2] > 110)).astype(np.uint8)
    skin[: band.start] = 0
    skin[band.stop:] = 0
    n_, lab, st, _ = cv2.connectedComponentsWithStats(skin, 8)
    if n_ > 1:
        face = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
        hull = cv2.convexHull(cv2.findNonZero(face))
        fm = np.zeros_like(face)
        cv2.fillConvexPoly(fm, hull, 1)
        tone = np.median(rgb[face > 0], 0)
        rgb[fm > 0] = tone
        rgb = np.where(cv2.GaussianBlur(fm.astype(np.float32), (0, 0), 3)[..., None] > 0.05,
                       cv2.GaussianBlur(rgb, (0, 0), 2), rgb)
    # watercolour-like flattening (cv2.stylization blacks out this photo's light print, so use bilateral passes)
    paint = np.ascontiguousarray(rgb)
    for _ in range(4):
        paint = cv2.bilateralFilter(paint, 9, 45, 9)
    paint = (np.round(paint.astype(np.float32) / 24) * 24).clip(0, 255).astype(np.uint8)
    paint = cv2.bilateralFilter(paint, 7, 30, 7)
    edges = cv2.Canny(cv2.cvtColor(rgb, cv2.COLOR_BGR2GRAY), 110, 220)
    edges[top:top + int(h * 0.13)] = cv2.Canny(cv2.cvtColor(rgb, cv2.COLOR_BGR2GRAY), 120, 240)[top:top + int(h * 0.13)]
    edges = cv2.GaussianBlur(edges, (3, 3), 0).astype(np.float32)[..., None] / 255
    paint = paint.astype(np.float32) * (1 - 0.12 * edges)
    out = Image.fromarray(cv2.cvtColor(np.clip(paint, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")
    out.putalpha(fig.getchannel("A"))
    return out


def slide2(src, cut):
    im = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(im)
    f, fb, fbi = font("poppins", 400, 29), font("poppins", 700, 29), font("poppins", 700, 29, "italic")
    paras = [
        [("Inspired by the block-printing traditions of Rajasthan, our ", f), ("Maroon Hand-Block Print Long Kurti", fbi),
         (" brings an old-world print into your everyday wardrobe.", f)],
        [("Soft ", f), ("breathable cotton", fb), (" with large ", f), ("ivory paisley medallions", fb), (", a ", f),
         ("shirt collar", fb), (" and ", f), ("full button placket", fb), (", and an ", f), ("A-line flare", fb),
         (" that falls to the ankle. A waist tie cinches the fit, and ", f), ("matching sleeves", fb),
         (" are included for when you want them.", f)],
    ]
    x0, x1, y = 70, 560, 120
    for para in paras:
        words = []
        for text, ff in para:
            for k, wd in enumerate(text.split(" ")):
                words.append((wd, ff, k > 0 or text.startswith(" ")))
        line, lw = [], 0
        for wd, ff, sp in words:
            if not wd:
                continue
            ww = d.textlength(wd, font=ff) + d.textlength(" ", font=f)
            if lw + ww > x1 - x0 and line:
                xx = x0
                for t, f2 in line:
                    d.text((xx, y), t, font=f2, fill=INK + (255,))
                    xx += d.textlength(t, font=f2) + d.textlength(" ", font=f)
                y += 39
                line, lw = [], 0
            line.append((wd, ff))
            lw += ww
        xx = x0
        for t, f2 in line:
            d.text((xx, y), t, font=f2, fill=INK + (255,))
            xx += d.textlength(t, font=f2) + d.textlength(" ", font=f)
        y += 39 + 34
    # the illustration on the right
    ill = illustrate(cut, 1020)
    im.alpha_composite(ill, (int(W - 60 - ill.width * 0.92), 90))
    # close-up photo, bottom left
    det = cover(Image.open(os.path.join(src, "closeup.jpg")).convert("RGB"), 340, 420, 0.5, 0.5)
    im.paste(det, (70, 740))
    # swatches
    for k, c in enumerate(((140, 26, 56), (196, 92, 118), (242, 230, 212))):
        d.ellipse((470, 790 + k * 100, 540, 860 + k * 100), fill=c + (255,))
    d.text((W - 80, 1218), "An old-world print,", font=font("poppins", 400, 30, "italic"), fill=INK + (255,),
           anchor="ra")
    d.text((W - 80, 1258), "made for the everyday.", font=font("poppins", 400, 30, "italic"), fill=INK + (255,),
           anchor="ra")
    return im.convert("RGB")


def grade(im):
    """A soft, warm editorial grade with a gentle vignette."""
    a = np.asarray(im, np.float32)
    a = a * np.array([1.02, 1.0, 0.97]) + 4
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.22 * (((x - W / 2) / (W * 0.75)) ** 2 + ((y - H * 0.45) / (H * 0.75)) ** 2)
    return Image.fromarray(np.clip(a * v[..., None], 0, 255).astype(np.uint8))


# (feature point, label anchor, side, title, line) on the twirl photo
CALLOUTS = [((555, 280), (1020, 210), "R", "SHIRT COLLAR", "classic and crisp"),
            ((455, 620), (60, 540), "L", "FULL BUTTON PLACKET", "easy front opening"),
            ((588, 556), (1020, 470), "R", "WAIST TIE", "cinch it your way"),
            ((565, 905), (1020, 800), "R", "HAND-BLOCK PRINT", "ivory paisley motifs"),
            ((420, 1130), (60, 1050), "L", "ANKLE-LENGTH A-LINE", "with detachable sleeves")]


def callouts():
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fc, fi = font("jost", 500, 26), font("cormorant-garamond", 500, 34, "italic")
    for (fx, fy), (lx, ly), side, title, line in CALLOUTS:
        # label block
        tw = sum(d.textlength(c, font=fc) + 3 for c in title) - 3
        x0 = lx if side == "L" else lx - tw
        xx = x0
        for c in title:
            d.text((xx, ly), c, font=fc, fill=(255, 255, 255, 255), anchor="ls")
            xx += d.textlength(c, font=fc) + 3
        d.text((lx, ly + 54), line, font=fi, fill=(255, 236, 226, 255), anchor="ls" if side == "L" else "rs")
        # leader: from under the label, along, then down/up to the feature
        lw = max(tw, d.textlength(line, font=fi))
        ux = lx + lw + 14 if side == "L" else lx - lw - 14
        d.line([(lx, ly + 70), (ux, ly + 70), (fx, fy)], fill=(255, 255, 255, 230), width=2)   # under the label
        d.ellipse((fx - 9, fy - 9, fx + 9, fy + 9), outline=(255, 255, 255, 255), width=3)
        d.ellipse((fx - 3, fy - 3, fx + 3, fy + 3), fill=(255, 255, 255, 255))
    # a small header
    fh = font("jost", 500, 22)
    t = "HAND-BLOCK PRINTED"
    xx = 60
    for c in t:
        d.text((xx, 120), c, font=fh, fill=(255, 255, 255, 230), anchor="ls")
        xx += d.textlength(c, font=fh) + 6
    d.line([(60, 136), (xx - 6, 136)], fill=(255, 255, 255, 160), width=1)
    shadow = Image.new("RGBA", (W, H), (30, 15, 20, 0))
    shadow.putalpha(lay.getchannel("A").filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.55)))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(shadow, (0, 2))
    out.alpha_composite(lay)
    return out


def slide3(src):
    im = grade(cover(load(os.path.join(src, "p2.jpg")), W, H, 0.5, 0.35)).convert("RGBA")
    im.alpha_composite(callouts())
    return im.convert("RGB")


def slide4(src):
    im = soft_shade(cover(load(os.path.join(src, "p4.jpg")), W, H, 0.5, 0.3), top=0.35, bottom=0.55).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    fl = font("poppins", 400, 34)
    for k, t in enumerate(("A little old-world charm,", "a lot of everyday love.")):
        d.text((72, 150 + 44 * k), t, font=fl, fill=(30, 20, 20, 120))
        d.text((70, 148 + 44 * k), t, font=fl, fill=(255, 255, 255, 255))
    f = font("poppins", 500, 44)
    t = "The Block Print Edit, by Kala Kari."
    tw = d.textlength(t, font=f)
    x1 = W - 70
    d.rectangle((x1 - tw - 32, 1040, x1, 1106), fill=PINK + (235,))
    d.text((x1 - 16, 1073), t, font=f, fill=(255, 255, 255, 255), anchor="rm")
    d.text((x1, 1150), "shop now!", font=font("poppins", 400, 42), fill=(255, 255, 255, 255), anchor="rm")
    fo = font("poppins", 500, 26)
    fr = ImageFont.truetype(RUPEE, 21)
    parts = [("New here? FLAT 10% OFF · code WELCOME10 · above ", fo), ("₹", fr), ("999", fo)]
    tw = sum(d.textlength(s, font=ff) for s, ff in parts)
    x = x1 - tw
    for s, ff in parts:
        d.text((x, 1222), s, font=ff, fill=(255, 236, 226, 255), anchor="lm")
        x += d.textlength(s, font=ff)
    d.text((x1, 1268), "kalakaricreations.com", font=font("poppins", 500, 28), fill=(255, 255, 255, 255),
           anchor="rm")
    im.alpha_composite(lay)
    return im.convert("RGB")


def main():
    src, cut, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    for i, f in enumerate((lambda: slide1(src), lambda: slide2(src, cut), lambda: slide3(src), lambda: slide4(src)), 1):
        f().save(os.path.join(out, f"slide-{i}.jpg"), quality=94)
    print(out)


if __name__ == "__main__":
    main()
