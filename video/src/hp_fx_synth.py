# Sound-effects + light percussion layer for "If You're Happy and You Know It".
# Locked to the measured start ("If you're" pickup) of each of the 32 sung lines
# (template-matched on the Demucs vocal stem; the singer adds a ~0.2 s pause before
# verses 2-4, so a single beat grid drifts). Beat = 0.4615 s (~130 BPM);
# actions land on beats 6 and 7 after the pickup.
# Verses: 0 clap, 1 stomp, 2 hooray, 3 all three. Line n%4==2 ("show it") has no action.
# Output: hp/fx.wav (stereo, 44.1 kHz), mixed later under the separated vocals + music.
import numpy as np, soundfile as sf, sys
sr = 44100; T = 129.8; n = int(T * sr)
L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(7)
HPP = [6.971,10.629,14.323,18.016,21.690,25.398,29.091,32.780,36.643,40.332,44.035,47.743,51.412,55.105,58.804,62.507,66.430,70.129,73.832,77.516,81.199,84.892,88.596,92.279,96.203,99.886,103.599,107.283,110.971,114.655,118.363,122.031,125.723]
P = .4615
def hpT(n, b): return HPP[n] + b * P
def add(sig, t0, pan=0., gain=1.):
    i = int(t0 * sr)
    if i < 0 or i >= n: return
    j = min(n, i + len(sig)); s = sig[:j - i] * gain
    L[i:j] += s * np.sqrt((1 - pan) / 2); R[i:j] += s * np.sqrt((1 + pan) / 2)
def tt(d): return np.arange(int(d * sr)) / sr
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr)
    X *= np.exp(-0.5 * (np.log(np.maximum(f, 1) / np.sqrt(lo * hi)) / (np.log(hi / lo) / 2)) ** 2)
    return np.fft.irfft(X, len(x))
def norm(x): return x / (np.abs(x).max() + 1e-9)

def clap1(c=1300):
    t = tt(.22); x = rng.normal(0, 1, len(t))
    e = np.zeros(len(t))
    for d in (0, .009, .019):                      # three micro-flams = real hand clap
        e += np.exp(-np.maximum(0, t - d) * 180) * (t >= d)
    e += .35 * np.exp(-np.maximum(0, t - .02) * 28) * (t >= .02)
    return norm(band(x * e, c * .55, c * 2.2))
def group_clap(t0, gain=1.):
    for k, (pan, c, d) in enumerate([(-.45, 1150, 0), (0, 1500, .011), (.45, 1300, .021)]):
        add(clap1(c), t0 + d, pan, gain * (.9 if k == 1 else .65))
def stomp1():
    t = tt(.45); f = 48 + 70 * np.exp(-t * 30)
    thump = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 9)
    floor = band(rng.normal(0, 1, len(t)), 60, 450) * np.exp(-t * 35)
    knock = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 45)
    return norm(thump + .5 * norm(floor) + .3 * knock)
def group_stomp(t0, gain=1.):
    add(stomp1(), t0, -.2, gain); add(stomp1(), t0 + .014, .2, gain * .8)
def popper():
    t = tt(.25); x = band(rng.normal(0, 1, len(t)), 1500, 9000) * np.exp(-t * 40)
    body = band(rng.normal(0, 1, len(t)), 150, 900) * np.exp(-t * 60)
    return norm(norm(x) + .6 * norm(body))
def whistle(d=.42, f0=650, f1=1500):
    t = tt(d); f = f0 * (f1 / f0) ** (t / d) * (1 + .012 * np.sin(2 * np.pi * 9 * t))
    env = np.minimum(1, t / .03) * np.minimum(1, (d - t) / .06)
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * env
def sparkle(d=.9, k=26):
    out = np.zeros(int(d * sr))
    for _ in range(k):
        st = rng.uniform(0, d * .6); fr = rng.uniform(3500, 7500); tl = tt(.18)
        s = np.sin(2 * np.pi * fr * tl) * np.exp(-tl * 30); i = int(st * sr); j = min(len(out), i + len(s))
        out[i:j] += s[:j - i] * rng.uniform(.3, 1)
    return norm(out)
def hooray(t0, gain=1.):
    add(popper(), t0, -.3, gain * .7); add(popper(), t0 + .03, .35, gain * .55)
    add(whistle(), t0 - .05, 0, gain * .28); add(sparkle(), t0 + .05, .2, gain * .35)
def whoosh(d=.5):
    t = tt(d); x = rng.normal(0, 1, len(t)); out = np.zeros(len(t)); seg = 2048
    for i in range(0, len(t) - seg, seg // 2):
        c = 400 * (12 ** (i / len(t)))
        out[i:i + seg] += band(x[i:i + seg] * np.hanning(seg), c * .6, c * 1.8)
    return norm(out) * np.sin(np.pi * t / d) ** 2
def bubble():
    t = tt(.12); f = 900 * np.exp(-t * 12) + 250
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 30)
def chime(m, d=1.6):
    t = tt(d); f = 440 * 2 ** ((m - 69) / 12)
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 8)) * np.exp(-t * 3) * np.minimum(1, t / .002)
def kick():
    t = tt(.25); f = 52 + 85 * np.exp(-t * 40)
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 14)
def shaker():
    t = tt(.07); x = np.diff(np.r_[0, np.diff(np.r_[0, rng.normal(0, 1, len(t))])])
    return x / 4 * np.exp(-t * 65)

# ---- light percussion bed: kick on beats 1 & 3 of each bar, shaker on every 8th
for ln in range(32):
    lb = (HPP[ln + 1] - HPP[ln]) / 8 if ln % 8 != 7 else P
    for k in range(8):
        tb = HPP[ln] + k * lb
        if k % 2 == 1: add(kick(), tb, 0, .22)
        add(shaker(), tb, .35, .10); add(shaker(), tb + lb / 2, .35, .16)

# ---- action sound effects
for ln in range(32):
    if ln % 4 == 2: continue
    v = ln // 8; b6 = hpT(ln, 6); b7 = hpT(ln, 7)
    if v == 0: group_clap(b6); group_clap(b7)
    elif v == 1: group_stomp(b6); group_stomp(b7)
    elif v == 2: hooray(b6)
    else: group_clap(b6); group_stomp(b6 + P / 2, .9); hooray(b7)

# ---- verse-change whooshes (match the white flash), intro bubble pop, end card
for vs in range(1, 4): add(whoosh(), HPP[vs * 8] - .25 - .35, 0, .25)
add(bubble(), 1.5, 0, .35)
END = 125.75
for i, m in enumerate([72, 76, 79, 84]): add(chime(m), END + .05 + i * .11, (i - 1.5) * .2, .22)
add(bubble(), END + .3, 0, .3)

mix = np.stack([L, R], 1); mix /= np.abs(mix).max() * 1.05
sf.write(sys.argv[1] if len(sys.argv) > 1 else 'hp/fx.wav', mix, sr)
print('ok')
