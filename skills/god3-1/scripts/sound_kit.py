#!/usr/bin/env python3
"""Sounds that steer attention, made in code, free to use. 48 kHz stereo WAV.
  sound_kit.py list
  sound_kit.py make NAME OUT.wav [--len 0.5] [--dir left|right|in|out] [--seed 3] [--level -8]
  sound_kit.py track cues.csv OUT.wav --len 58     cues.csv: time,name,len,dir,level   time = where the PEAK must land (the cut, the hit)
  sound_kit.py silence IN.wav OUT.wav 12.40 0.45   real silence that starts at 12.40 s and lasts 0.45 s, with clean edges
Mix under the voice. Claude cannot hear: read the printed numbers and ask the user to listen once on a phone. Needs numpy, scipy."""
import sys, csv, wave
import numpy as np
from scipy.signal import butter, sosfilt
sys.stdout.reconfigure(encoding="utf-8")
SR = 48000
def bp(x, lo, hi, n=2): return sosfilt(butter(n, [max(20, lo), min(hi, 23000)], "band", fs=SR, output="sos"), x)
def lp(x, f, n=2): return sosfilt(butter(n, f, "low", fs=SR, output="sos"), x)
def hp(x, f, n=2): return sosfilt(butter(n, f, "high", fs=SR, output="sos"), x)
def sweep(x, f0, f1, width=.7, bits=32):            # moving band filter by crossfaded slices
    n = len(x); y = np.zeros(n); e = np.linspace(0, n, bits + 1).astype(int); L = n // bits
    for i in range(bits):
        f = f0 * (f1 / f0) ** ((i + .5) / bits); a, b = max(0, e[i] - L), min(n, e[i + 1] + L); s = max(0, a - 2000); q = bp(x[s:b], f * (1 - width / 2), f * (1 + width / 2))[a - s:]; c = np.arange(a, b); g = np.clip(1 - np.abs((c - (e[i] + e[i + 1]) / 2) / L), 0, 1); y[a:b] += q * g
    return y
def tone(f, n): return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / SR)
def room(x, sec=.5, wet=.25, r=None):
    n = int(sec * SR); h = r.standard_normal(n) * np.exp(-np.linspace(0, 6.5, n)); h = lp(h, 5200); h /= np.sqrt((h ** 2).sum()); m = len(x) + n; N = 1 << int(np.ceil(np.log2(m))); y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(h, N), N)[:m]; return np.pad(x, (0, n)) + wet * y
# each returns (mono, peak position 0..1 of the asked length, about)
def make(name, L, r):
    n = int(L * SR); t = np.arange(n) / SR; k = t / L; z = r.standard_normal(n)
    if name == "whoosh": x = sweep(z, 350, 3600) * np.exp(-((k - .55) / .2) ** 2); return x, .55
    if name == "suck": x = sweep(z, 300, 5200) * k ** 3.2 + .3 * tone(90 * 2 ** (k * 2), n) * k ** 3; x[-int(.004 * SR):] *= np.linspace(1, 0, int(.004 * SR)); return x, 1.
    if name == "riser": x = .5 * sweep(z, 400, 6000) * k ** 1.6 + sum(tone(110 * m * 2 ** (k * 1.0) * (1 + .003 * i), n) for i, m in enumerate((1, 1.5, 2))) * .16 * k ** 1.3 * (1 + .5 * np.sin(2 * np.pi * np.cumsum(4 + 14 * k ** 2) / SR)); return x, 1.
    if name == "fall": x = tone(520 * 2 ** (-k * 2.6), n) * (1 - k) ** 1.2 * .6 + .4 * sweep(z, 3000, 260) * (1 - k); return x, 0.
    if name == "sub": x = tone(38 + 90 * np.exp(-t * 26), n) * np.exp(-t * 5.5); x += .35 * tone(2 * (38 + 90 * np.exp(-t * 26)), n) * np.exp(-t * 9) + .5 * hp(z, 1500) * np.exp(-t * 170); return np.tanh(1.7 * x), 0.
    if name == "hit": x = tone(52 + 120 * np.exp(-t * 34), n) * np.exp(-t * 9) + .9 * bp(z, 180, 2600) * np.exp(-t * 32) + .35 * hp(z, 3500) * np.exp(-t * 110); return room(np.tanh(1.5 * x), .7, .22, r), 0.
    if name == "tick": x = bp(z, 2200, 7000) * np.exp(-t * 420) + .7 * tone(2900., n) * np.exp(-t * 260); return x, 0.
    if name == "ticks":                                   # comes faster and faster
        x = np.zeros(n + SR); a = 0.; g = .30
        while a < L - .01: q = make("tick", .06, r)[0]; i = int(a * SR); x[i:i + len(q)] += q * (.45 + .55 * a / L); a += g; g = max(.045, g * .86)
        return x[:n], 1.
    if name == "heart":
        x = np.zeros(n + SR)
        for a in np.arange(0, L, .86):
            for d, g in ((0, 1), (.27, .62)): m = int(.22 * SR); u = np.arange(m) / SR; i = int((a + d) * SR); x[i:i + m] += g * np.tanh(2 * tone(44 + 34 * np.exp(-u * 40), m) * np.exp(-u * 19) + .25 * tone(150 + 60 * np.exp(-u * 30), m) * np.exp(-u * 30))
        return x[:n], 0.
    if name == "shimmer": x = sum(tone(f * (1 + .001 * np.sin(2 * np.pi * (3 + i) * t)), n) * np.exp(-t * (2.2 + i * .5)) * np.clip((t - i * .05) / .004, 0, 1) for i, f in enumerate((1174.7, 1568., 1975.5, 2349.3, 3136.))) * .3; return room(x, .8, .4, r), 0.
    if name == "drone": f = 55.; x = (tone(f, n) + .6 * tone(f * 1.498, n) + .5 * tone(f * 2.006, n) + .3 * tone(f * 3.01, n)) * (.7 + .3 * np.sin(2 * np.pi * .23 * t)) + .15 * lp(z, 400); e = np.minimum(1, np.minimum(k, 1 - k) * 8); return x * e, .5
    if name == "servo": f = 300 + 420 * np.sin(np.pi * k) ** 2; x = np.tanh(3 * tone(f, n)) * .25 + .35 * tone(f * 2.02, n) + .2 * bp(z, 900, 3000); return x * np.sin(np.pi * k) ** .5, .5
    if name == "air": x = lp(hp(z, 160), 1900) * np.sin(np.pi * k) ** 1.4; return x, .5
    raise SystemExit("Unknown sound. " + LIST)
INFO = dict(whoosh="camera or object rushing past; peak on the cut", suck="air pulled in before a cut; ends exactly at the peak", riser="pressure grows to the answer; ends at the peak", fall="something fails or drops", sub="deep weight under a big number or title", hit="contact, landing, stamp", tick="one small count or click", ticks="countdown that gets faster; ends at the peak", heart="body tension; use once", shimmer="the answer lands, small wonder", drone="uneasy bed under a mystery", servo="machine part moving", air="soft pass between places")
LIST = "Sounds: " + ", ".join(INFO)
def render(name, L, d="", seed=1, level=-8.):
    x, pk = make(name, L, np.random.default_rng(seed)); n0 = int(L * SR); x = hp(x, 28); m = np.abs(x).max() or 1; x = x / m * 10 ** (level / 20); e = min(240, len(x) // 4); x[-e:] *= np.linspace(1, 0, e); k = np.arange(len(x)) / max(1, n0)
    p = dict(left=.75 - 1.5 * k, right=-.75 + 1.5 * k).get(d, np.zeros(len(x))); p = np.clip(p, -.8, .8)       # left = moves towards the left
    if d == "in": x = x * np.clip(.35 + .65 * k, 0, 1)
    if d == "out": x = x * np.clip(1.1 - .75 * k, 0, 1)
    return np.stack([x * np.sqrt((1 - p) / 2) * 1.4142, x * np.sqrt((1 + p) / 2) * 1.4142], 1), int(pk * n0)
def save(p, x):
    pk = np.abs(x).max()
    if pk > .98: x = x * .98 / pk
    with wave.open(p, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
    print(f"saved {p}  {len(x) / SR:.2f} s, peak {20 * np.log10(max(1e-6, min(pk, .98))):.1f} dB")
def arg(a, k, d): return a[a.index(k) + 1] if k in a else d
def main(a):
    if a[:1] == ["list"]: [print(f"  {k:9}{v}") for k, v in INFO.items()]
    elif a[:1] == ["make"] and len(a) > 2: x, p = render(a[1], float(arg(a, "--len", .5)), arg(a, "--dir", ""), int(arg(a, "--seed", 1)), float(arg(a, "--level", -8))); save(a[2], x); print(f"put the peak at {p / SR:.3f} s of this file on the cut or hit")
    elif a[:1] == ["track"] and len(a) > 2:
        T = np.zeros((int(float(arg(a, "--len", 58)) * SR), 2))
        for i, r in enumerate(csv.DictReader(open(a[1], encoding="utf-8-sig"))):
            x, p = render(r["name"].strip(), float(r.get("len") or .5), (r.get("dir") or "").strip(), i + 1, float(r.get("level") or -12)); s = int(float(r["time"]) * SR) - p; u = max(0, -s); s = max(0, s); e = min(len(T), s + len(x) - u)
            if e > s: T[s:e] += x[u:u + e - s]
        save(a[2], T)
    elif a[:1] == ["silence"] and len(a) == 5:
        w = wave.open(a[1]); assert w.getsampwidth() == 2, "16-bit WAV please"; c, sr = w.getnchannels(), w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, c).astype(float); s, e = int(float(a[3]) * sr), int((float(a[3]) + float(a[4])) * sr); f = int(.006 * sr); g = np.ones(len(x)); g[s:e] = 0; g[max(0, s - f):s] = np.linspace(1, 0, s - max(0, s - f)); q = g[e:e + f]; g[e:e + f] = np.linspace(0, 1, len(q)); o = wave.open(a[2], "wb"); o.setnchannels(c); o.setsampwidth(2); o.setframerate(sr); o.writeframes((x * g[:, None]).astype("<i2").tobytes()); print("saved", a[2])
    else: print(__doc__)
if __name__ == "__main__":
    try: main(sys.argv[1:])
    except BrokenPipeError: sys.stderr.close()
