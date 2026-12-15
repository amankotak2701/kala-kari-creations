"""Put a 4:5 photo in a soft ivory gallery frame with a gold keyline and caption.

Usage: python3 frame_photo.py photo.jpg fonts_dir out.jpg [logo.png]
With a logo, the footer becomes: logo on the left, title and website on the right.
"""
import os
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
PX, PY, PW = 80, 56, 920
PX_L, PY_L, PW_L = 100, 50, 880                  # smaller print when a logo footer is used
PH = PW * 5 // 4                                   # 1150
IVORY = (247, 241, 232)
GOLD = (176, 141, 87)
MAROON = (110, 31, 43)
TAUPE = (138, 111, 85)


def main(photo, fonts, out, logo=None):
    px, py, pw = (PX_L, PY_L, PW_L) if logo else (PX, PY, PW)
    ph_h = pw * 5 // 4
    rng = np.random.default_rng(5)
    paper = np.full((H, W, 3), IVORY, np.float32)
    n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2)
    paper += n[..., None] * 2.0
    canvas = Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8)).convert("RGBA")

    # soft shadow under the print
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rectangle([px + 4, py + 10, px + pw + 4, py + ph_h + 12], fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    canvas = Image.alpha_composite(canvas, Image.merge("RGBA", [Image.new("L", (W, H), 60)] * 3 + [sh]))

    ph = Image.open(photo).convert("RGB").resize((pw, ph_h), Image.LANCZOS)
    canvas.paste(ph, (px, py))
    d = ImageDraw.Draw(canvas)
    g = 12
    d.rectangle([px - g, py - g, px + pw + g - 1, py + ph_h + g - 1], outline=GOLD, width=2)

    f1 = ImageFont.truetype(os.path.join(fonts, "pf700i.ttf"), 44 if not logo else 40)
    f2 = ImageFont.truetype(os.path.join(fonts, "in300.ttf"), 21)
    if not logo:
        y1 = py + ph_h + 46
        d.text((W / 2, y1), "Customer Love", font=f1, fill=MAROON, anchor="mm")
        d.text((W / 2, y1 + 50), "@kalakaricreations27", font=f2, fill=TAUPE, anchor="mm")
        tw = d.textlength("Customer Love", font=f1)
        for sx in (-1, 1):
            x_in = W / 2 + sx * (tw / 2 + 22)
            d.line([(x_in, y1 + 2), (x_in + sx * 70, y1 + 2)], fill=GOLD, width=2)
    else:
        top = py + ph_h + g
        mid = (top + H) / 2
        lg = Image.open(logo).convert("RGBA")
        lh = 80
        lg = lg.resize((round(lg.width * lh / lg.height), lh), Image.LANCZOS)
        canvas.alpha_composite(lg, (px - 6, round(mid - lh / 2)))
        # thin gold divider between logo and text
        xr = px + pw
        d.text((xr, mid - 16), "Customer Love", font=f1, fill=MAROON, anchor="rm")
        d.text((xr, mid + 26), "www.kalakaricreations.com", font=f2, fill=TAUPE, anchor="rm")
        tw = max(d.textlength("Customer Love", font=f1), d.textlength("www.kalakaricreations.com", font=f2))
        xd = xr - tw - 26
        d.line([(xd, mid - 34), (xd, mid + 38)], fill=GOLD, width=2)
    canvas.convert("RGB").save(out, quality=95)


if __name__ == "__main__":
    main(*sys.argv[1:5])
