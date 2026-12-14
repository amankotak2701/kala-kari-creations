import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = os.path.dirname(os.path.abspath(__file__))
SP = os.path.dirname(S)
W, H, FPS = 1280, 720, 24
OUT = os.path.join(S, 'frames'); os.makedirs(OUT, exist_ok=True)

F_HEAD = ImageFont.truetype(os.path.join(S, 'fonts/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCu170w-.ttf'), 22)  # Montserrat SemiBold
F_CAP = ImageFont.truetype(os.path.join(S, 'fonts/aFT07PxzY382XsXX63LUYJSPUqb0pL6OQqxrZLnVbvZedvJtj-V7tIaZKMN4sQ.ttf'), 29)  # Bodoni Moda Italic
F_SMALL = ImageFont.truetype(os.path.join(S, 'fonts/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCtZ6Ew-.ttf'), 12)  # Montserrat Medium
INK = (24, 16, 12); GOLD = (176, 141, 87); MUTED = (120, 104, 88)

# ivory background with the same soft vignette as the film
bg = Image.new('RGB', (W, H))
px = bg.load()
for y in range(H):
    for x in range(W):
        d = math.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2)) / math.sqrt(2)
        k = d ** 1.6
        px[x, y] = tuple(int(c0 + (c1 - c0) * k) for c0, c1 in zip((245, 239, 232), (219, 213, 206)))
noise = Image.effect_noise((W, H), 6).convert('RGB')
bg = Image.blend(bg, Image.merge('RGB', [noise.split()[0]] * 3), 0.025)
dark = Image.open(os.path.join(S, 'dark.png')).convert('RGB')

def card(path, w, h, focus=0.15):
    im = Image.open(path).convert('RGB')
    r = w / h
    if im.width / im.height > r:
        nw = int(im.height * r); x0 = (im.width - nw) // 2
        im = im.crop((x0, 0, x0 + nw, im.height))
    else:
        nh = int(im.width / r); y0 = int((im.height - nh) * focus)
        im = im.crop((0, y0, im.width, y0 + nh))
    return im.resize((w, h), Image.LANCZOS)

def ease(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

def spaced(draw, cx, y, text, font, fill, track):
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + track * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill); x += w + track

def text_layer(heading, caption, sub, t_head, t_cap):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = int(255 * ease(t_head))
    spaced(d, W / 2, 56 - 8 * (1 - ease(t_head)), heading, F_HEAD, INK + (a,), 9)
    rw = int(94 * ease(t_head))
    d.rectangle((W / 2 - rw / 2, 99, W / 2 + rw / 2, 100), fill=GOLD + (a,))
    ac = int(255 * ease(t_cap))
    cw = d.textlength(caption, font=F_CAP)
    d.text((W / 2 - cw / 2, 546 + 6 * (1 - ease(t_cap))), caption, font=F_CAP, fill=INK + (ac,))
    if sub:
        spaced(d, W / 2, 600 + 6 * (1 - ease(t_cap)), sub, F_SMALL, MUTED + (int(ac * .9),), 4)
    return lay

def scene(t, cards, positions, heading, caption, sub, cw, ch, zoom_from=1.0):
    frame = bg.copy()
    sh = Image.new('L', (W, H), 0); sd = ImageDraw.Draw(sh)
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for i, (im, (x, y)) in enumerate(zip(cards, positions)):
        p = ease((t - 0.35 - i * 0.16) / 0.7)
        if p <= 0: continue
        dy = int(22 * (1 - p))
        a = int(255 * p)
        tile = im.copy(); tile.putalpha(a)
        layer.alpha_composite(tile, (x, y + dy))
        sd.rectangle((x + 3, y + dy + 8, x + cw + 3, y + dy + ch + 8), fill=int(60 * p))
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    frame = Image.composite(Image.new('RGB', (W, H), (150, 135, 120)), frame, sh.point(lambda v: int(v * .55)))
    frame = frame.convert('RGBA'); frame.alpha_composite(layer)
    frame.alpha_composite(text_layer(heading, caption, sub, (t - 0.05) / 0.6, (t - 1.1) / 0.7))
    return frame.convert('RGB')

# Scene A: the latest drop (7 new pieces)
A_files = [
    'ajrakhkurti/green-indigo-ajrakh-handblock-print-cotton-long-kurti-front-1-kala-kari.jpg',
    'whitechikan/white-pink-lucknowi-chikankari-mul-cotton-long-kurti-front-1-kala-kari.jpg',
    'coffee3pc/coffee-brown-jaipuri-handblock-print-cotton-3-piece-suit-set-1-kala-kari.jpg',
    'blackcoord/black-cotton-lace-trim-co-ord-set-rooftop-2-kala-kari.jpg',
    'greenshirt/green-bandhani-leheriya-print-chanderi-long-shirt-1-kala-kari.jpg',
    'maroonkurti/maroon-hand-block-print-cotton-sleeveless-long-kurti-1-kala-kari.jpg',
    'brownshirt/brown-hand-printed-chanderi-shirt-full-2-kala-kari.jpg',
]
aw, ah, ag = 164, 300, 14
ax0 = (W - (7 * aw + 6 * ag)) // 2
A_cards = [card(os.path.join(SP, f), aw, ah, 0.08) for f in A_files]
A_pos = [(ax0 + i * (aw + ag), 140 + (14 if i % 2 else 0)) for i in range(7)]

# Scene B: handmade phone lanyards (4)
B_files = [
    'lanyard1/ivory-hand-braided-cotton-phone-lanyard-worn-crossbody-1-kala-kari.jpg',
    'lanyard2/pearl-rainbow-clay-flower-beaded-phone-lanyard-worn-crossbody-1-kala-kari.jpg',
    'lanyard3/taupe-white-braided-phone-lanyard-jute-flower-worn-around-neck-1-kala-kari.jpg',
    'lanyard4/ivory-faux-pearl-phone-lanyard-silver-clasp-worn-crossbody-1-kala-kari.jpg',
]
bw, bh, bgap = 214, 310, 22
bx0 = (W - (4 * bw + 3 * bgap)) // 2
B_cards = [card(os.path.join(SP, f), bw, bh, 0.2) for f in B_files]
B_pos = [(bx0 + i * (bw + bgap), 136 + (14 if i % 2 else 0)) for i in range(4)]

A_LEN, XF, B_LEN, FADE = 4.0, 0.5, 3.3333333, 0.6   # B_LEN includes the crossfade-in
TOTAL = A_LEN + B_LEN - XF                      # 6.9 s
N = round(TOTAL * FPS)
for n in range(N):
    t = n / FPS
    if t < A_LEN - XF:
        fr = scene(t, A_cards, A_pos, 'THE LATEST DROP', 'Just landed: new kurtis, shirts & sets, made by hand.', 'AJRAKH · CHIKANKARI · JAIPURI · CHANDERI', aw, ah)
    else:
        tb = t - (A_LEN - XF)
        fb = scene(tb + 0.25, B_cards, B_pos, 'NEW · PHONE LANYARDS', 'Handmade phone lanyards, to wear crossbody or long.', 'HAND-BRAIDED · BEADED · FAUX PEARL', bw, bh)
        if tb < XF:
            fa = scene(t, A_cards, A_pos, 'THE LATEST DROP', 'Just landed: new kurtis, shirts & sets, made by hand.', 'AJRAKH · CHIKANKARI · JAIPURI · CHANDERI', aw, ah)
            fr = Image.blend(fa, fb, ease(tb / XF))
        else:
            fr = fb
        if t > TOTAL - FADE:
            fr = Image.blend(fr, dark, ease((t - (TOTAL - FADE)) / FADE))
    fr.save(os.path.join(OUT, f'f{n:04d}.png'))
print('frames', N, N / FPS)
