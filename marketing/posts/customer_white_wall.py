"""Place a cut-out customer photo on a minimal white wall (4:5 Instagram post).

Usage: python3 customer_white_wall.py photo.jpg mask.png out.jpg
The mask is a BiRefNet (rembg 'birefnet-general') only_mask output.
"""
import sys
import numpy as np
import cv2
from PIL import Image, ImageFilter

W, H = 1080, 1350
FLOOR_Y = 1130                         # where the wall meets the floor
FEET_Y = 1268                          # where her soles rest


def backdrop(rng):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    # warm white wall, gently brighter on the left like window light
    wall = np.zeros((H, W, 3), np.float32)
    base = np.array([246, 243, 238], np.float32)
    light = 1.0 + 0.025 * (1 - x / W) - 0.03 * (y / FLOOR_Y)
    wall[:] = base
    wall *= light[..., None]
    # soft plaster texture
    n = rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32)
    n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 2), (W, H))
    wall += n[..., None] * 1.6
    # floor: pale warm grey, darker towards the wall line
    f = np.clip((y - FLOOR_Y) / (H - FLOOR_Y), 0, 1)
    floor = np.array([226, 221, 214], np.float32) * (0.97 + 0.05 * f)[..., None]
    floor = floor + n[..., None] * 1.0
    img = np.where((y >= FLOOR_Y)[..., None], floor, wall)
    # soft skirting shadow where wall meets floor
    edge = np.exp(-((y - FLOOR_Y) ** 2) / (2 * 6 ** 2)) * 10
    img -= edge[..., None]
    return img


def main(photo, mask_path, out):
    rng = np.random.default_rng(7)
    im = Image.open(photo).convert("RGB")
    m = Image.open(mask_path).convert("L")
    a = np.asarray(m)
    ys, xs = np.where(a > 128)
    top, bot, l, r = ys.min(), ys.max(), xs.min(), xs.max()
    box = (max(0, l - 40), max(0, top - 40), min(im.width, r + 40), bot + 2)
    person = im.crop(box)
    pm = m.crop(box)
    scale = (FEET_Y - 175) / person.height      # leave headroom
    size = (round(person.width * scale), round(person.height * scale))
    person = person.resize(size, Image.LANCZOS)
    pm = pm.resize(size, Image.LANCZOS)
    px = (W - size[0]) // 2 + 10
    py = FEET_Y - size[1]

    canvas = backdrop(rng)

    # soft cast shadow on the wall (offset right) and contact shadow on the floor
    sh = np.zeros((H, W), np.float32)
    pa = np.asarray(pm, np.float32) / 255
    x0, y0 = px + 38, py + 10
    sh[max(0, y0):y0 + size[1], x0:x0 + size[0]] = pa[: H - y0, : W - x0][: sh[max(0, y0):y0 + size[1], x0:x0 + size[0]].shape[0], : sh[max(0, y0):y0 + size[1], x0:x0 + size[0]].shape[1]]
    sh[FLOOR_Y:] = 0
    sh = cv2.GaussianBlur(sh, (0, 0), 26) * 0.13
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx = px + size[0] / 2
    # contact shadows that follow each foot: the lowest part of her silhouette,
    # nudged down and blurred, plus a faint wide pool under the whole figure
    full = np.zeros((H, W), np.float32)
    ph, pw = pa.shape
    full[py:py + ph, px:px + pw] = pa[: H - py, : W - px]
    low = np.zeros_like(full)
    for x in range(px, px + pw):
        col = np.where(full[:, x] > 0.5)[0]
        if len(col) and col[-1] > FEET_Y - 100:
            low[col[-1] - 6:col[-1] + 3, x] = 1
    contact = cv2.GaussianBlur(np.roll(low, 4, 0), (0, 0), 7) * 0.9
    contact += np.exp(-(((xx - cx) / (size[0] * 0.36)) ** 2 + ((yy - FEET_Y + 25) / 40) ** 2)) * 0.10
    contact *= (1 - full)
    canvas *= (1 - np.clip(sh + contact, 0, 0.5))[..., None]

    bg = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
    # slightly soften the matte edge so hair blends with the new wall
    pm = pm.filter(ImageFilter.GaussianBlur(0.8))
    bg.paste(person, (px, py), pm)
    bg.save(out, quality=95)


if __name__ == "__main__":
    main(*sys.argv[1:4])
