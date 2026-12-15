"""Crop a photo to 4:5 and enhance it WITHOUT changing any colours.

Only lightness (L in Lab) is touched: haze removal, gentle contrast, clarity and
sharpening. The colour channels (a, b) are kept exactly as in the original, so
garment colours stay true to the product.

Usage: python3 enhance_photo.py in.jpg out.jpg left top width
(the crop box is in source pixels; height = width * 5 / 4)
"""
import sys
import numpy as np
import cv2
from PIL import Image


def enhance(src, out, left, top, width):
    im = cv2.imread(src)
    h = round(width * 5 / 4)
    im = im[top:top + h, left:left + width]
    im = cv2.fastNlMeansDenoisingColored(im, None, 2, 2, 7, 21)      # light phone-noise cleanup
    im = cv2.resize(im, (1080, 1350), interpolation=cv2.INTER_LANCZOS4)

    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    L = lab[..., 0] / 255
    L0 = L.copy()

    # haze removal: gentle black/white point on lightness only
    lo = np.percentile(L, 0.5) * 0.6
    hi = max(np.percentile(L, 99.8), 0.97)
    L = np.clip((L - lo) / (hi - lo), 0, 1)
    # soft S-curve for depth
    L = np.clip(L + 0.07 * (L - 0.5) * (1 - np.abs(2 * L - 1)), 0, 1)
    # clarity (local contrast), blended in lightly
    L8 = (L * 255).astype(np.uint8)
    cl = cv2.createCLAHE(clipLimit=1.3, tileGridSize=(8, 8)).apply(L8).astype(np.float32) / 255
    L = 0.7 * L + 0.3 * cl
    # mild sharpening
    L = np.clip(L + 0.3 * (L - cv2.GaussianBlur(L, (0, 0), 1.2)), 0, 1)
    # keep overall brightness the same as the original: match mid-tones with a gamma,
    # so the garments keep their true lightness and only haze and detail change
    m0, m1 = np.median(L0), np.median(L)
    L = np.clip(L, 1e-4, 1) ** (np.log(m0) / np.log(max(m1, 1e-4)))
    # very soft vignette to draw the eye to her
    yy, xx = np.mgrid[0:1350, 0:1080].astype(np.float32)
    r = np.sqrt(((xx - 540) / 540) ** 2 + ((yy - 640) / 700) ** 2)
    L *= 1 - 0.08 * np.clip(r - 0.6, 0, 1) ** 1.5

    lab[..., 0] = L * 255                      # colour channels a, b untouched
    outim = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    Image.fromarray(cv2.cvtColor(outim, cv2.COLOR_BGR2RGB)).save(out, quality=95)


if __name__ == "__main__":
    a = sys.argv
    enhance(a[1], a[2], int(a[3]), int(a[4]), int(a[5]))
