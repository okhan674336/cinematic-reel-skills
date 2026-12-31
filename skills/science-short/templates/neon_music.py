"""TEMPLATE score + SFX. Instruments/synths are reusable; rewrite the cue section (everything that reads
m[...] / mk(...) scene marks) for the new Short. Reads timeline.json, writes music.wav + sfx.wav."""
"""Score + sound effects for Short 03 (neon synth + water), timed to timeline.json. Writes music.wav and sfx.wav (44.1 kHz stereo)."""
import json, os, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100
TL = json.load(open(os.path.join(HERE, "timeline.json")))
SC = {s["id"]: s for s in TL["scenes"]}
DUR = TL["total"]
N = int(DUR * SR) + SR
rng = np.random.default_rng(11)
BPM = 110
BEAT = 60 / BPM
BAR = 4 * BEAT


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if hi:
        g *= 1 / np.sqrt(1 + (f / hi) ** 4)
    if lo:
        g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 4)
    return np.fft.irfft(X * g, len(x))


class Bus:
    def __init__(self):
        self.L = np.zeros(N)
        self.R = np.zeros(N)

    def add(self, sig, t, g=1.0, pan=0.0):
        i0 = int(t * SR)
        if i0 < 0:
            sig = sig[-i0:]
            i0 = 0
        if i0 >= N or len(sig) == 0:
            return
        sig = sig[: N - i0]
        self.L[i0:i0 + len(sig)] += sig * g * np.sqrt(0.5 * (1 - pan))
        self.R[i0:i0 + len(sig)] += sig * g * np.sqrt(0.5 * (1 + pan))


music, sfx = Bus(), Bus()


# ---------------------------------------------------------------- instruments
def ks_pluck(freq, dur=0.7, bright=0.6, buzz=0.25):
    """Karplus-Strong plucked string with a little sitar-like buzz."""
    n = int(dur * SR)
    p = max(2, int(SR / freq))
    buf = rng.uniform(-1, 1, p) * 0.9
    out = np.empty(n)
    idx = 0
    prev = 0.0
    for i in range(n):
        v = buf[idx]
        out[i] = v
        nv = bright * v + (1 - bright) * 0.5 * (v + prev)
        prev = v
        buf[idx] = 0.996 * nv
        idx = (idx + 1) % p
    out = out + buzz * np.tanh(out * 4) * np.exp(-np.arange(n) / SR / 0.15)
    env = np.minimum(1, np.arange(n) / (0.002 * SR))
    return out * env


def saw(freq, n, det=0.0):
    ph = (np.arange(n) * freq * 2 ** (det / 12) / SR) % 1.0
    return 2 * ph - 1


def kick():
    n = int(0.42 * SR)
    t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    click = fft_filter(rng.standard_normal(n), lo=2000) * np.exp(-t / 0.004) * 0.3
    return (np.sin(ph) * np.exp(-t / 0.18) + click) * 0.95


def snare():
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.05)
    noise = fft_filter(rng.standard_normal(n), lo=1500, hi=9000) * np.exp(-t / 0.09)
    return body * 0.5 + noise * 0.7


def clap():
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    env = np.zeros(n)
    for k, off in enumerate([0, 0.011, 0.022]):
        i = int(off * SR)
        env[i:] += np.exp(-(t[: n - i]) / (0.012 if k < 2 else 0.08))
    return fft_filter(rng.standard_normal(n), lo=900, hi=6000) * env * 0.6


def hat(open_=False):
    n = int((0.18 if open_ else 0.05) * SR)
    t = np.arange(n) / SR
    return fft_filter(rng.standard_normal(n), lo=7000) * np.exp(-t / (0.06 if open_ else 0.014))


def sub(freq, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.005) * np.exp(-t / 0.35)
    return np.sin(2 * np.pi * freq * t) * env + 0.25 * np.tanh(3 * np.sin(2 * np.pi * freq * t)) * env


def impact(dur=1.8, low=38):
    n = int(dur * SR)
    t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (low + 40 * np.exp(-t / 0.06)) * t) * np.exp(-t / 0.5)
    crack = fft_filter(rng.standard_normal(n), hi=4000) * np.exp(-t / 0.12) * 0.5
    return boom + crack


def whoosh(dur=0.7, up=True):
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    out = np.zeros(n)
    seg = n // 10
    for i in range(10):
        sl = slice(i * seg, (i + 1) * seg if i < 9 else n)
        fc = (500 + 450 * i) if up else (5000 - 450 * i)
        out[sl] = fft_filter(noise[sl], lo=fc * 0.5, hi=fc * 1.6)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return out * env


def riser(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 200 + 1400 * (t / dur) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    return (whoosh(dur) * 0.8 + tone) * (t / dur) ** 1.5


def chime(freq, dur=1.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * freq * m * t) * np.exp(-t / (0.5 / m)) / m for m in (1, 2.76, 5.4)) * 0.5


def tick():
    n = int(0.02 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-t / 0.004)


def stamp_thud():
    a = impact(0.9, 55) * 0.8
    w = whoosh(0.25, up=False) * 0.4
    a[: len(w)] += w
    return a



def splash_sfx(size=1.0):
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    burst = fft_filter(rng.standard_normal(n), lo=400, hi=7000) * np.exp(-t / (0.12 * size))
    plop_f = 180 * size ** -0.5 * (1 + 2.5 * np.exp(-t / 0.02))
    plop = np.sin(2 * np.pi * np.cumsum(plop_f) / SR) * np.exp(-t / 0.08)
    out = burst * 0.7 + plop * 0.8
    for k in range(10):
        i = int(rng.uniform(0.05, 0.6) * SR)
        f = rng.uniform(600, 1600)
        m = int(0.06 * SR)
        tt = np.arange(m) / SR
        drop = np.sin(2 * np.pi * (f + 900 * tt / 0.06) * tt) * np.exp(-tt / 0.02) * 0.25
        out[i:i + m] += drop[: n - i]
    return out


def bubble_sfx():
    n = int(0.1 * SR)
    t = np.arange(n) / SR
    f = 400 + rng.uniform(0, 500) + 1400 * t / 0.1
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.035)


def horn(dur=1.6, f=98):
    n = int(dur * SR)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5 * t)
    s = sum(saw(f * k * 1.0, n) * (1 / k) for k in (1, 1.5))
    s = fft_filter(s * vib, hi=900)
    env = np.minimum(1, t / 0.12) * np.clip((dur - t) / 0.35, 0, 1)
    return s * env * 0.6


def pour(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = fft_filter(rng.standard_normal(n), lo=900, hi=5000)
    gl = 0.6 + 0.4 * np.sin(2 * np.pi * 9 * t + 3 * np.sin(2 * np.pi * 1.3 * t))
    return x * gl * np.minimum(1, t / 0.15) * np.clip((dur - t) / 0.2, 0, 1)


def groan(dur=2.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 70 - 25 * t / dur
    s = fft_filter(saw(1, n) * 0 + np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.tanh(4 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)), hi=600)
    return s * np.sin(np.pi * np.clip(t / dur, 0, 1)) * 0.8


def clink():
    a = chime(2900, 0.5) * 0.8
    b = chime(4300, 0.3) * 0.4
    a[: len(b)] += b
    return a


m = {s["id"]: s for s in TL["scenes"]}
mk = lambda sid, name, default=0.0: m[sid]["start"] + m[sid].get("marks", {}).get(name, default)
t_drop = mk("hook", "ship", 3.1)
t_fl0, t_fl1 = m["flood"]["start"], m["flood"]["start"] + m["flood"]["marks"].get("dooba", 3.5)
t_end = TL["total"]

CHORDS = [[64, 67, 71], [60, 64, 67], [67, 71, 74], [62, 66, 69]]  # Em C G D
ROOTS = [40, 36, 43, 38]


def in_break(t):
    return (t_fl0 + 0.3 <= t < t_fl1 + 0.2) or (t_end - 0.05 <= t)


# supersaw pad (bright, pumped after the drop)
nb = int(np.ceil(DUR / BAR)) + 1
pad = np.zeros(N)
for b in range(nb):
    ch = CHORDS[b % 4]
    i0 = int(b * BAR * SR)
    n = int((BAR + 0.4) * SR)
    if i0 >= N:
        break
    tt_ = np.arange(n) / SR
    env = np.minimum(1, tt_ / 0.05) * np.clip((BAR + 0.4 - tt_) / 0.4, 0, 1)
    s = sum(saw(midi(nn), n, d) for nn in ch for d in (-0.12, 0.0, 0.12)) / (3 * len(ch))
    m2 = min(n, N - i0)
    pad[i0:i0 + m2] += (s * env)[:m2]
pad = fft_filter(pad, hi=2600)
pad /= np.max(np.abs(pad)) + 1e-9
tt = np.arange(N) / SR
pump = 1 - 0.8 * np.exp(-((tt % BEAT) / 0.08))
pad *= np.where(tt >= t_drop, pump, 0.7)
pad *= np.where((tt >= t_fl0 + 0.3) & (tt < t_fl1 + 0.2), 0.35, 1.0)
music.add(pad, 0, 0.12, -0.25)
music.add(np.roll(pad, int(0.011 * SR)), 0, 0.12, 0.25)

# 16th-note neon arp
step = BEAT / 4
k, t = 0, 0.0
cache = {}
while t < t_end:
    ch = CHORDS[int(t // BAR) % 4]
    seq = [ch[0], ch[1], ch[2], ch[1] + 12 if False else ch[0] + 12]
    note = seq[k % 4] + 12
    if not in_break(t):
        if note not in cache:
            cache[note] = ks_pluck(midi(note), 0.28, bright=0.9, buzz=0.05)
        g = 0.10 if t < t_drop else 0.13
        music.add(cache[note], t, g, 0.35 if k % 2 else -0.35)
    k += 1
    t += step

# drums + sub from the drop
K, S, C, HC, HO = kick(), snare(), clap(), hat(), hat(True)
t = np.ceil(t_drop / BEAT) * BEAT
while t < t_end:
    bi = int(round(t / BEAT))
    if not in_break(t):
        music.add(K, t, 0.6)
        if bi % 2 == 1:
            music.add(S, t, 0.26)
            music.add(C, t, 0.22, 0.1)
        music.add(HC, t + BEAT / 2, 0.07, 0.35)
        music.add(HC, t + BEAT / 4, 0.03, -0.35)
        if bi % 4 == 3:
            music.add(HO, t + BEAT / 2, 0.05, -0.3)
        root = ROOTS[int(t // BAR) % 4]
        music.add(sub(midi(root + 12), BEAT * 0.45), t + BEAT / 2, 0.30)
    t += BEAT
# low drone during the flood break
nd = int((t_fl1 - t_fl0) * SR)
tdr = np.arange(nd) / SR
drone = fft_filter(np.sin(2 * np.pi * midi(28) * tdr) + 0.5 * saw(midi(40), nd), hi=500) * np.minimum(1, tdr / 0.4)
music.add(drone, t_fl0 + 0.2, 0.18)

# ---------------------------------------------------------------- sound effects
sfx.add(whoosh(0.4, up=False), 0.15, 0.25)
sfx.add(splash_sfx(0.6), 0.47, 0.45, -0.4)
sfx.add(clink(), 1.6, 0.12, -0.4)
sfx.add(whoosh(0.7, up=False), t_drop, 0.3, 0.3)
sfx.add(splash_sfx(1.4), t_drop + 0.55, 0.6, 0.2)
sfx.add(horn(1.6), t_drop + 0.9, 0.35, 0.2)
sfx.add(stamp_thud(), mk("hook", "kaise", 6.6), 0.6)
sfx.add(whoosh(0.5), m["push"]["start"] - 0.2, 0.2)
for j in range(10):
    sfx.add(bubble_sfx(), m["push"]["start"] + 0.4 + j * 0.35, 0.08, rng.uniform(-0.5, 0.5))
sfx.add(riser(0.8), mk("push", "upar", 3.5) - 0.8, 0.18)
sfx.add(impact(1.0, 55), mk("push", "upar", 3.5), 0.45)
sfx.add(whoosh(0.5), m["archimedes"]["start"] - 0.2, 0.2)
sfx.add(pour(2.5), m["archimedes"]["start"] + 0.8, 0.12, 0.5)
sfx.add(chime(midi(88), 1.0), mk("archimedes", "arch", 4.6), 0.14)
sfx.add(impact(1.1, 50), mk("archimedes", "arch", 4.6), 0.35)
sfx.add(whoosh(0.5), m["nail"]["start"] - 0.2, 0.2)
sfx.add(clink(), m["nail"]["start"] + 0.3, 0.12)
sfx.add(whoosh(0.5, up=False), mk("nail", "doob", 4.5) - 0.3, 0.25)
sfx.add(stamp_thud(), mk("nail", "doob", 4.5), 0.55)
sfx.add(whoosh(0.5), m["hollow"]["start"] - 0.2, 0.2)
sfx.add(whoosh(0.6), m["hollow"]["start"] + 0.6, 0.2, 0.3)
sfx.add(splash_sfx(1.0), mk("hollow", "pet", 3.5) + 0.1, 0.4)
sfx.add(chime(midi(84), 0.9), mk("hollow", "pet", 3.5) + 0.5, 0.12)
sfx.add(whoosh(0.5), m["balance"]["start"] - 0.2, 0.2)
for j in range(14):
    sfx.add(tick(), m["balance"]["start"] + 0.5 + j * 0.32, 0.06, 0.4)
sfx.add(chime(midi(86), 1.0), mk("balance", "jitna", 5.2), 0.14)
sfx.add(whoosh(0.5), m["average"]["start"] - 0.2, 0.2)
for j in range(12):
    sfx.add(bubble_sfx(), mk("average", "hawa", 3.3) + j * 0.16, 0.07, rng.uniform(-0.5, 0.5))
sfx.add(stamp_thud(), mk("average", "halka", 5.3), 0.5)
sfx.add(pour(2.8), t_fl0 + 0.5, 0.16, -0.3)
for j in range(16):
    sfx.add(bubble_sfx(), t_fl0 + 0.6 + j * 0.17, 0.09, rng.uniform(-0.6, 0.6))
sfx.add(groan(2.2), t_fl0 + 1.2, 0.35)
sfx.add(impact(2.0, 34), t_fl1, 0.7)
sfx.add(stamp_thud(), t_fl1 + 0.05, 0.4)
sfx.add(riser(0.9), m["cta"]["start"] - 0.9, 0.2)
c = m["cta"]["marks"].get("chips", [1.3, 3.3, 4.9])
sfx.add(splash_sfx(0.5), m["cta"]["start"] + c[0] + 0.4, 0.3)
sfx.add(chime(midi(88), 0.9), m["cta"]["start"] + c[1], 0.13)
sfx.add(pour(1.3), m["cta"]["start"] + c[1] + 0.4, 0.14)
sfx.add(stamp_thud(), m["cta"]["start"] + c[2], 0.5)
sfx.add(whoosh(0.6), m["loop"]["start"] - 0.2, 0.22)
sfx.add(horn(1.2), m["loop"]["start"] + 0.3, 0.22, 0.2)
sfx.add(chime(midi(88)), mk("loop", "loha", 1.8), 0.11)


def write(bus, name, peak):
    mixd = np.stack([bus.L, bus.R], 1)[: int(DUR * SR)]
    mixd = np.tanh(mixd * 1.1) / 1.1
    mixd *= peak / (np.max(np.abs(mixd)) + 1e-9)
    with wave.open(os.path.join(HERE, name), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mixd * 32767).astype(np.int16).tobytes())


write(music, "music.wav", 0.8)
write(sfx, "sfx.wav", 0.9)
print("music.wav + sfx.wav", round(DUR, 2), "s")
