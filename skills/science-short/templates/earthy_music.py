"""TEMPLATE score + SFX. Instruments/synths are reusable; rewrite the cue section (everything that reads
m[...] / mk(...) scene marks) for the new Short. Reads timeline.json, writes music.wav + sfx.wav."""
"""Score + sound effects for Short 02 (warm: drone, plucks, tabla-ish), timed to timeline.json. Writes music.wav and sfx.wav (44.1 kHz stereo)."""
import json, os, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100
TL = json.load(open(os.path.join(HERE, "timeline.json")))
SC = {s["id"]: s for s in TL["scenes"]}
DUR = TL["total"]
N = int(DUR * SR) + SR
rng = np.random.default_rng(11)
BPM = 100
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



def tanpura(freq, dur=4.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    jaw = 0.5 + 0.5 * np.clip(t / 1.2, 0, 1) * np.exp(-t / 3.0)
    out = np.zeros(n)
    for k in range(1, 14):
        w = (1 / k) * (1 if k < 4 else jaw * 1.6)
        out += w * np.sin(2 * np.pi * freq * k * t + k * 0.3)
    env = np.minimum(1, t / 0.01) * np.exp(-t / 2.2)
    return out * env * 0.25


def tabla(freq=210, dur=0.4, bend=1.35, tone=0.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = freq * (1 + (bend - 1) * np.exp(-t / 0.025))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.22 * tone + 0.04))
    click = fft_filter(rng.standard_normal(n), lo=2500) * np.exp(-t / 0.003) * 0.25
    return body + click


def shaker():
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.02) * np.exp(-t / 0.03)
    return fft_filter(rng.standard_normal(n), lo=5000, hi=11000) * env


def sparkle_sfx(dur=1.0, base=2000):
    out = np.zeros(int(dur * SR))
    for k in range(9):
        c = chime(base * (1 + 0.5 * rng.uniform()), 0.5)
        i = int(rng.uniform(0, dur - 0.5) * SR)
        out[i:i + len(c)] += c * rng.uniform(0.3, 0.8)
    return out


def wind(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = fft_filter(rng.standard_normal(n), lo=200, hi=1400)
    return x * (0.6 + 0.4 * np.sin(2 * np.pi * 0.35 * t)) * np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.6)


def bubble():
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    f = 300 + 900 * t / 0.12
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.04)


m = {s["id"]: s for s in TL["scenes"]}
mk = lambda sid, name, default=0.0: m[sid]["start"] + m[sid].get("marks", {}).get(name, default)
t_stamp = mk("hook", "stamp", 2.0)
t_space0, t_space1 = m["space"]["start"], m["space"]["end"]
t_end = TL["total"]

CHORDS = [[62, 65, 69], [58, 62, 65], [53, 57, 60, 65], [60, 64, 67]]  # Dm Bb F C
ROOTS = [38, 34, 41, 36]
RIFF = [74, 77, 79, 81, None, 79, 77, 74, 72, 74, None, 77, 79, 77, 74, 72]  # D minor pentatonic


def in_break(t):
    return (t_space0 + 0.1 <= t < t_space1 - 0.05) or (t_end - 0.05 <= t)


# drone (tanpura) all the way through: Pa Sa Sa Sa(low)
cyc = [midi(45), midi(50), midi(50), midi(38)]
t, k = 0.0, 0
dr = {}
while t < t_end:
    f = cyc[k % 4]
    if f not in dr:
        dr[f] = tanpura(f)
    music.add(dr[f], t, 0.10, [-0.3, 0.1, 0.3, -0.1][k % 4])
    t += 1.15
    k += 1

# warm pad (filtered saws), softly pumped after the stamp
nb = int(np.ceil(DUR / BAR)) + 1
pad = np.zeros(N)
for b in range(nb):
    ch = CHORDS[b % 4]
    i0 = int(b * BAR * SR)
    n = int((BAR + 0.4) * SR)
    if i0 >= N:
        break
    tt_ = np.arange(n) / SR
    env = np.minimum(1, tt_ / 0.1) * np.clip((BAR + 0.4 - tt_) / 0.4, 0, 1)
    s = sum(saw(midi(nn), n, d) for nn in ch for d in (-0.07, 0.07)) / (2 * len(ch))
    m2 = min(n, N - i0)
    pad[i0:i0 + m2] += (s * env)[:m2]
pad = fft_filter(pad, hi=1200)
pad /= np.max(np.abs(pad)) + 1e-9
tt = np.arange(N) / SR
pump = 1 - 0.6 * np.exp(-((tt % BEAT) / 0.1))
pad *= np.where(tt >= t_stamp, pump, 1.0)
pad *= np.where((tt >= t_space0) & (tt < t_space1), 0.55, 1.0)
music.add(pad, 0, 0.13, -0.2)
music.add(np.roll(pad, int(0.012 * SR)), 0, 0.13, 0.2)

# santoor-like plucks
step = BEAT / 2
k, t = 0, 0.0
cache = {}
while t < t_end:
    note = RIFF[k % 16]
    if note is not None and not in_break(t):
        if note not in cache:
            cache[note] = ks_pluck(midi(note), 0.55, bright=0.75, buzz=0.12)
        music.add(cache[note], t, 0.19 if t < t_stamp else 0.16, -0.3 if k % 2 else 0.3)
        if t >= t_stamp and k % 2 == 0:
            if note + 12 not in cache:
                cache[note + 12] = ks_pluck(midi(note + 12), 0.35, bright=0.85, buzz=0.05)
            music.add(cache[note + 12], t + 0.012, 0.05, 0.45)
    k += 1
    t += step

# groove from the stamp: kick + tabla-ish + shaker + sub
K = kick()
DHA = tabla(95, 0.5, 1.6, 1.0)
NA = tabla(330, 0.25, 1.15, 0.3)
TIN = tabla(250, 0.3, 1.2, 0.5)
SH = shaker()
pattern = [(0.0, "K"), (0.0, "DHA"), (0.75, "NA"), (1.0, "TIN"), (1.5, "NA"), (2.0, "K"), (2.25, "NA"), (2.5, "DHA"), (3.0, "TIN"), (3.5, "NA")]
b0 = int(np.ceil((t_stamp - 0.01) / BAR * 4)) / 4
t = np.ceil(t_stamp / BEAT) * BEAT
bar_t = t
while bar_t < t_end:
    for off, name in pattern:
        tp = bar_t + off * BEAT
        if tp >= t_end or in_break(tp):
            continue
        if name == "K":
            music.add(K, tp, 0.55)
            root = ROOTS[int(tp // BAR) % 4]
            music.add(sub(midi(root + 12), BEAT * 0.9), tp, 0.26)
        elif name == "DHA":
            music.add(DHA, tp, 0.30, -0.1)
        elif name == "NA":
            music.add(NA, tp, 0.16, 0.25)
        elif name == "TIN":
            music.add(TIN, tp, 0.18, -0.2)
    for j in range(8):
        tp = bar_t + j * BEAT / 2
        if tp < t_end and not in_break(tp):
            music.add(SH, tp, 0.05 if j % 2 else 0.03, 0.4)
    bar_t += BAR

# ---------------------------------------------------------------- sound effects
sfx.add(impact(1.4, 42), 0.0, 0.4)
sfx.add(sparkle_sfx(1.6, 2200), 0.05, 0.16, 0.3)
sfx.add(stamp_thud(), t_stamp, 0.65)
sfx.add(whoosh(0.6), m["air"]["start"] - 0.25, 0.22)
sfx.add(riser(0.9), mk("air", "hawa", 1.8) - 0.9, 0.18)
sfx.add(impact(1.2, 48), mk("air", "hawa", 1.8), 0.45)
sfx.add(whoosh(0.5), m["journey"]["start"] - 0.2, 0.18)
jd = m["journey"]["end"] - m["journey"]["start"]
sfx.add(wind(jd), m["journey"]["start"], 0.12)
sfx.add(riser(1.3), mk("journey", "hit", 4.0) - 1.3, 0.2)
sfx.add(impact(1.4, 44), mk("journey", "hit", 4.0), 0.5)
sfx.add(whoosh(0.5), m["layers"]["start"] - 0.2, 0.18)
ld = m["layers"]["end"] - m["layers"]["start"]
for j in range(int(ld * 5)):
    sfx.add(bubble(), m["layers"]["start"] + 0.3 + j * 0.2 + rng.uniform(0, 0.1), 0.05, rng.uniform(-0.6, 0.6))
sfx.add(chime(midi(81), 0.8), mk("layers", "garam", 2.9), 0.12, -0.4)
sfx.add(chime(midi(76), 0.8), mk("layers", "thandi", 3.3), 0.12, 0.4)
sfx.add(whoosh(0.4, up=False), mk("layers", "mod", 3.8), 0.3)
sfx.add(whoosh(0.5), m["dance"]["start"] - 0.2, 0.18)
dd = m["dance"]["end"] - m["dance"]["start"]
for j in range(int(dd * 6)):
    sfx.add(tick(), m["dance"]["start"] + j / 6, 0.05, 0.3 * (1 if j % 2 else -1))
sfx.add(sparkle_sfx(0.8, 2600), mk("dance", "yahi", 4.4) - 0.1, 0.16)
sfx.add(stamp_thud(), mk("dance", "yahi", 4.4), 0.4)
sfx.add(whoosh(0.5), m["point"]["start"] - 0.2, 0.18)
sfx.add(chime(midi(88), 0.9), mk("point", "bindu", 1.5), 0.13)
sfx.add(impact(1.2, 52), mk("point", "hila", 4.6), 0.45)
sfx.add(whoosh(0.5), m["disc"]["start"] - 0.2, 0.18)
sfx.add(whoosh(0.35, up=False), mk("disc", "edge", 2.6), 0.25, -0.5)
sfx.add(whoosh(0.35, up=False), mk("disc", "edge", 2.6) + 0.25, 0.25, 0.5)
sfx.add(stamp_thud(), mk("disc", "sthir", 5.0), 0.55)
sfx.add(whoosh(1.2, up=True), t_space0 - 0.3, 0.2)
sfx.add(sparkle_sfx(1.2, 3000), t_space0 + 0.2, 0.08)
sfx.add(chime(midi(84), 1.2), mk("space", "nohawa", 1.3), 0.12)
sfx.add(riser(0.8), m["cta"]["start"] - 0.8, 0.2)
sfx.add(impact(1.4, 44), m["cta"]["start"], 0.42)
for c in m["cta"]["marks"].get("chips", []):
    sfx.add(chime(midi(86), 0.9), m["cta"]["start"] + c, 0.13, 0.3)
sfx.add(sparkle_sfx(1.5, 2400), m["cta"]["start"] + m["cta"]["marks"]["chips"][1], 0.12, 0.4)
sfx.add(whoosh(0.7), m["loop"]["start"] - 0.2, 0.22)
sfx.add(sparkle_sfx(1.4, 2200), m["loop"]["start"] + 0.3, 0.12)
sfx.add(chime(midi(88)), mk("loop", "dekho", 1.8), 0.11)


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
