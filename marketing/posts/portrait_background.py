"""Calm a busy background behind a person, like a camera's portrait mode.

- removes a small distracting reflection (inpaint box)
- blurs the background with depth: strong on the glass, easing down to the
  floor at her feet, so she still stands on a real floor
- quiets the glass reflections a touch and adds matching grain
The person (and so the product colours) is copied back untouched.

Usage: python3 portrait_background.py photo.jpg mask.png out.jpg
"""
import sys
import numpy as np
import cv2

GLASS_END, LEDGE_END, FEET_Y = 972, 1134, 1278      # rows in the 1080x1350 photo
REFLECTION_BOX = (620, 115, 715, 220)              # photographer's head in the glass


def main(photo, mask_path, out):
    im = cv2.imread(photo)
    H, W = im.shape[:2]
    a = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255

    # background plate: fill the person (dilated) and the reflection, then blur from it
    hole = (cv2.dilate((a > 0.05).astype(np.uint8), np.ones((25, 25), np.uint8)))
    x0, y0, x1, y1 = REFLECTION_BOX
    hole[y0:y1, x0:x1] = 1
    small = cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    hs = cv2.resize(hole, (W // 2, H // 2), interpolation=cv2.INTER_NEAREST)
    plate = cv2.inpaint(small, hs, 9, cv2.INPAINT_TELEA)
    plate = cv2.resize(plate, (W, H), interpolation=cv2.INTER_CUBIC)
    plate = np.where(hole[..., None] > 0, plate, im).astype(np.float32)

    # depth blur: sigma per row
    y = np.arange(H, dtype=np.float32)
    sig = np.interp(y, [0, GLASS_END, LEDGE_END, FEET_Y, H], [9, 8, 4, 1.6, 1.6])
    levels = [1.6, 3, 5, 7, 9]
    stack = [cv2.GaussianBlur(plate, (0, 0), s) for s in levels]
    bg = np.zeros_like(plate)
    for r in range(H):
        s = sig[r]
        i = np.searchsorted(levels, s) - 1
        i = int(np.clip(i, 0, len(levels) - 2))
        t = (s - levels[i]) / (levels[i + 1] - levels[i])
        t = float(np.clip(t, 0, 1))
        bg[r] = stack[i][r] * (1 - t) + stack[i + 1][r] * t

    # quiet the glass: a little less contrast and brightness above the ledge
    q = np.interp(y, [0, GLASS_END, LEDGE_END], [1, 1, 0])[:, None, None]
    mean = cv2.GaussianBlur(bg, (0, 0), 40)
    bg = bg - q * (0.18 * (bg - mean) + 0.05 * bg)

    # matching grain so the softened areas don't look plasticky
    rng = np.random.default_rng(3)
    g = rng.normal(0, 2.2, (H, W, 1)).astype(np.float32)
    bg = bg + g

    # put her back exactly as she was
    af = cv2.GaussianBlur(a, (0, 0), 0.7)[..., None]
    outim = bg * (1 - af) + im.astype(np.float32) * af
    cv2.imwrite(out, np.clip(outim, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])


if __name__ == "__main__":
    main(*sys.argv[1:4])
