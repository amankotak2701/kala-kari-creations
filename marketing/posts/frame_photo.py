"""Put a 4:5 photo in a soft ivory gallery frame with a gold keyline and caption.

Usage: python3 frame_photo.py photo.jpg fonts_dir out.jpg
"""
import os
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
PX, PY, PW = 80, 56, 920
PH = PW * 5 // 4                                   # 1150
IVORY = (247, 241, 232)
GOLD = (176, 141, 87)
MAROON = (110, 31, 43)
TAUPE = (138, 111, 85)


def main(photo, fonts, out):
    rng = np.random.default_rng(5)
    paper = np.full((H, W, 3), IVORY, np.float32)
    n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2)
    paper += n[..., None] * 2.0
    canvas = Image.fromarray(np.clip(paper, 0, 255).astype(np.uint8)).convert("RGBA")

    # soft shadow under the print
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rectangle([PX + 4, PY + 10, PX + PW + 4, PY + PH + 12], fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    canvas = Image.alpha_composite(canvas, Image.merge("RGBA", [Image.new("L", (W, H), 60)] * 3 + [sh]))

    ph = Image.open(photo).convert("RGB").resize((PW, PH), Image.LANCZOS)
    canvas.paste(ph, (PX, PY))
    d = ImageDraw.Draw(canvas)
    g = 12
    d.rectangle([PX - g, PY - g, PX + PW + g - 1, PY + PH + g - 1], outline=GOLD, width=2)

    f1 = ImageFont.truetype(os.path.join(fonts, "pf700i.ttf"), 44)
    f2 = ImageFont.truetype(os.path.join(fonts, "in300.ttf"), 21)
    y1 = PY + PH + 46
    d.text((W / 2, y1), "Customer Love", font=f1, fill=MAROON, anchor="mm")
    d.text((W / 2, y1 + 50), "@kalakaricreations27", font=f2, fill=TAUPE, anchor="mm")
    # small gold rules either side of the title
    tw = d.textlength("Customer Love", font=f1)
    for sx in (-1, 1):
        x_in = W / 2 + sx * (tw / 2 + 22)
        d.line([(x_in, y1 + 2), (x_in + sx * 70, y1 + 2)], fill=GOLD, width=2)
    canvas.convert("RGB").save(out, quality=95)


if __name__ == "__main__":
    main(*sys.argv[1:4])
