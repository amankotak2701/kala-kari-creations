"""Gift Fest "departures board" reel (9:16, 10 s).

Recreates the merchant's reference reel (a split-flap airport departures board) frame-for-frame:
same layout, colours, flip timing and music, with the Kala Kari offer on the board.
Timing measured from the reference: each row starts flipping at a fixed time, each tile one
frame after its left neighbour, and every tile flips for 17 frames (a new random letter each frame).

Music: music/gift-fest-departures.m4a (the reference's own audio).
Usage: python3 gift_fest_departures_reel.py OUT.mp4    KK_PREVIEW="t1,t2" saves stills instead.
"""
import os, random, subprocess, sys
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("KK_FONTS", "/tmp/claude-0/s/859702147752/scratchpad/fonts")
MUSIC = os.path.join(HERE, "music", "gift-fest-departures.m4a")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "kalakari-reel-gift-fest-departures.mp4")
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

S = 1.5                                  # reference is 720x1280; we render 1080x1920
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BG = (8, 8, 8); CELL = (25, 25, 25); SPLIT = (9, 9, 9)
WHITE = (250, 250, 248); RED = (238, 64, 52); YELLOW = (246, 204, 48); LABEL = (150, 150, 150)
RULE = (220, 52, 44); HDR2 = (192, 192, 192); DISC = (137, 137, 137)
X0, PITCH, CW, CH, NCOL = 43, 41.4, 38, 56, 14
FLIP_FRAMES = 17

# (label, y_label, [(row_y, [(start_time, text, colour), ...]), ...])  - reference geometry in 720 px
BOARD = [
    ("FLIGHT", 265, [(280, [(0.30, "FREE LANYARD", WHITE)]),
                     (342, [(0.70, "ON \u20b92,000+", RED)])]),
    ("NOW", 439, [(454, [(1.40, "GIFT FEST", WHITE)]),
                  (515, [(1.80, "NOW BOARDING", YELLOW)])]),
    ("OFFER", 612, [(627, [(2.60, "EXTRA 10% OFF", WHITE), (3.60, "WELCOME10*", YELLOW)])]),
    ("BOARDING", 724, [(740, [(6.80, "GATE", WHITE)]),
                       (801, [(7.10, "KALA KARI", WHITE)]),
                       (862, [(7.40, "CREATIONS.COM", WHITE)])]),
]
HEADER_RIGHT = "GIFT FEST"
FOOTER = "Now boarding at kalakaricreations.com"
FOOT_T = 7.90
DISCLAIMER = ["*Free lanyard on orders above \u20b92,000. Till 31 Jan.",
              "WELCOME10: 10% off on orders above \u20b9799."]

def sc(v): return int(round(v * S))

@lru_cache(None)
def F(name, size): return ImageFont.truetype(name if "/" in name else os.path.join(FONTS, name), size)

def draw_tracked(d, x, y, s, font, fill, track, anchor_right=False):
    w = sum(font.getlength(c) + track for c in s) - track
    if anchor_right: x -= w
    for c in s:
        d.text((x, y), c, font=font, fill=fill); x += font.getlength(c) + track

def mixed_text(d, x, y, s, size, fill):
    """body text with the rupee sign from DejaVu (the UI fonts have no glyph for it)."""
    f = F("in500.ttf", size); fr = F(DEJAVU, int(size * 0.9))
    w = sum((fr if c == "\u20b9" else f).getlength(c) for c in s); x -= w / 2
    for c in s:
        ff = fr if c == "\u20b9" else f
        d.text((x, y + (size * 0.06 if c == "\u20b9" else 0)), c, font=ff, fill=fill); x += ff.getlength(c)

@lru_cache(None)
def glyph(c, col):
    """one flap character, centred in a cell-sized RGBA tile."""
    w, h = sc(CW), sc(CH); im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    if c == " ": return im
    f = F(DEJAVU, sc(34)) if c == "\u20b9" else F("mo700.ttf", sc(38))
    d = ImageDraw.Draw(im); bb = d.textbbox((0, 0), c, font=f)
    cap = F("mo700.ttf", sc(38)).getbbox("H")
    y = (h - (cap[3] - cap[1])) / 2 - cap[1]
    if c == "\u20b9": y = (h - (bb[3] - bb[1])) / 2 - bb[1]
    d.text(((w - (bb[2] - bb[0])) / 2 - bb[0], y), c, font=f, fill=col + (255,))
    return im

@lru_cache(None)
def static_bg():
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    draw_tracked(d, sc(43), sc(168), "DEPARTURES", F("mo800.ttf", sc(40)), (255, 255, 254), sc(2.2))
    draw_tracked(d, sc(620), sc(184), HEADER_RIGHT, F("mo700.ttf", sc(15)), HDR2, sc(2.4), anchor_right=True)
    d.rectangle((sc(43), sc(229), sc(620), sc(232)), fill=RULE)
    for label, yl, rows in BOARD:
        draw_tracked(d, sc(43), sc(yl - 6), label, F("mo700.ttf", sc(13)), LABEL, sc(3.2))
        for ry, _ in rows:
            for c in range(NCOL):
                x = sc(X0 + c * PITCH)
                d.rounded_rectangle((x, sc(ry), x + sc(CW), sc(ry) + sc(CH)), radius=sc(4), fill=CELL)
    for k, ln in enumerate(DISCLAIMER):
        mixed_text(d, W / 2, sc(972 + 16 * k), ln, sc(13), DISC)
    return im

POOL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
def rand_char(seed): return POOL[random.Random(str(seed)).randrange(len(POOL))]

def cell_state(passes, c, f):
    """returns (top_char, bottom_char, colour) for column c at frame f."""
    prev, prev_col = " ", WHITE
    for k, (t0, text, col) in enumerate(passes):
        tgt = text[c] if c < len(text) else " "
        start = int(round(t0 * FPS)) + c        # one frame per column, like the reference
        if f < start: return prev, prev, prev_col
        if tgt == " " and prev == " ":           # blank tiles never flip
            continue
        end = start + FLIP_FRAMES
        if f < end:
            n = f - start
            new = tgt if n == FLIP_FRAMES - 1 else rand_char((k, c, n))
            old = prev if n == 0 else rand_char((k, c, n - 1))
            ccol = col if n >= FLIP_FRAMES - 2 else WHITE
            return new, old, ccol
        prev, prev_col = tgt, col
    return prev, prev, prev_col

def frame(fi):
    im = static_bg().copy().convert("RGBA")
    for label, yl, rows in BOARD:
        for ry, passes in rows:
            for c in range(NCOL):
                top, bot, col = cell_state(passes, c, fi)
                if top == " " and bot == " ": continue
                x = sc(X0 + c * PITCH); y = sc(ry); h2 = sc(CH) // 2
                gt, gb = glyph(top, col), glyph(bot, col)
                im.alpha_composite(gt.crop((0, 0, gt.width, h2)), (x, y))           # new character, upper flap
                im.alpha_composite(gb.crop((0, h2, gb.width, gb.height)), (x, y + h2))  # old character, lower flap
    d = ImageDraw.Draw(im)
    for ry in [r[0] for _, _, rows in BOARD for r in rows]:   # the hinge line drawn over the letters
        for c in range(NCOL):
            x = sc(X0 + c * PITCH)
            d.rectangle((x, sc(ry + 27), x + sc(CW), sc(ry + 29) - 1), fill=SPLIT)
    if fi / FPS >= FOOT_T:
        mixed_text(d, W / 2, sc(943), FOOTER, sc(20), WHITE)
    return np.array(im.convert("RGB"))

def main():
    if os.environ.get("KK_PREVIEW"):
        for ts in os.environ["KK_PREVIEW"].split(","):
            Image.fromarray(frame(int(round(float(ts) * FPS)))).save(os.path.join(os.path.dirname(os.path.abspath(OUT)), "prev_%s.jpg" % ts), quality=90)
        return
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-i", MUSIC, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(DUR), OUT], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print("wrote", OUT)

if __name__ == "__main__":
    main()
