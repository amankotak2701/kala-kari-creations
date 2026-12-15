"""Crop a photo to 4:5 and give it a gentle, natural enhancement.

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
    f = im.astype(np.float32) / 255

    # remove the hazy grey cast: set black and white points from the image itself
    # (one black and white point for all channels, so colours don't shift)
    lum = f.mean(2)
    lo = np.percentile(lum, 0.5) * 0.9
    hi = np.percentile(lum, 99.7)
    f = np.clip((f - lo) / (hi - lo), 0, 1)
    f = np.clip(f ** 0.92, 0, 1)                                    # lift mid-tones slightly
    # gentle warmth (the original is slightly cool and blue from the glass)
    f[..., 2] *= 1.04; f[..., 1] *= 1.01; f[..., 0] *= 0.95
    # soft S-curve for depth
    f = np.clip(f + 0.10 * (f - 0.5) * (1 - np.abs(2 * f - 1)), 0, 1)

    # local contrast (clarity) on lightness only
    lab = cv2.cvtColor((np.clip(f, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2LAB)
    clahe = cv2.createCLAHE(clipLimit=1.4, tileGridSize=(8, 8))
    L = lab[..., 0]
    lab[..., 0] = cv2.addWeighted(L, 0.6, clahe.apply(L), 0.4, 0)
    f = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR).astype(np.float32) / 255

    # vibrance: lift muted colours more than already-strong ones (keeps skin natural)
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    s = hsv[..., 1]
    hsv[..., 1] = np.clip(s + 0.18 * s * (1 - s), 0, 1)
    f = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    # mild sharpening
    blur = cv2.GaussianBlur(f, (0, 0), 1.2)
    f = np.clip(f + 0.25 * (f - blur), 0, 1)

    # very soft vignette to draw the eye to her
    yy, xx = np.mgrid[0:1350, 0:1080].astype(np.float32)
    r = np.sqrt(((xx - 540) / 540) ** 2 + ((yy - 640) / 700) ** 2)
    f *= (1 - 0.10 * np.clip(r - 0.55, 0, 1) ** 1.5)[..., None]

    Image.fromarray(cv2.cvtColor((np.clip(f, 0, 1) * 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).save(out, quality=95)


if __name__ == "__main__":
    a = sys.argv
    enhance(a[1], a[2], int(a[3]), int(a[4]), int(a[5]))
