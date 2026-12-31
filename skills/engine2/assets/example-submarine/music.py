"""Score for the submarine reel: an original piece in D minor, made entirely in code (no recordings, no samples, no downloads).
Low string pulse, brass-like chords, bell, taiko and an anvil that belongs to the shipyard. Every section starts on a cut or a spoken word."""
import base
import json
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
TL = json.loads(base.read('timeline.json')); B = TL['beats'] + [TL['dur']]; D = TL['dur']; M = TL['marks']
N = int(D * SR); L = N + 4 * SR
r = np.random.default_rng(7)
bus = {k: np.zeros((L, 2)) for k in ('low', 'pad', 'brass', 'bell', 'drum')}
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
filt = lambda x, f, kind, o=2: sosfilt(butter(o, f, kind, fs=SR, output='sos'), x, axis=0)


def put(b, x, t, g=1., pan=0.):
    i = int(t * SR); j = max(0, -i); i = max(0, i); k = min(len(x) - j, L - i)
    if k > 0:
        if x.ndim == 1:
            x = np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) * 1.414
        bus[b][i:i + k] += x[j:j + k] * g


def saws(f, n, voices=5, spread=.0035, vib=0.):
    """Several slightly mistuned saw waves: the thickness of a string or brass section. Harmonics stop below 9 kHz, so nothing turns harsh."""
    s = np.arange(n) / SR; out = np.zeros((n, 2)); H = max(1, min(26, int(9000 / f)))
    for v in range(voices):
        d = f * (1 + spread * (v / (voices - 1) * 2 - 1 if voices > 1 else 0)); ph = 2 * np.pi * d * s + r.uniform(0, 6.28) + vib * np.sin(2 * np.pi * (4.9 + .2 * v) * s + v)
        x = sum(np.sin(h * ph) / h for h in range(1, H + 1)); p = v / max(1, voices - 1) * 1.4 - .7
        out[:, 0] += x * np.cos((p + 1) * np.pi / 4); out[:, 1] += x * np.sin((p + 1) * np.pi / 4)
    return out / voices


def ramp(n, a, rel, hold=1.):
    s = np.arange(n) / SR; T = n / SR
    return (np.clip(s / a, 0, 1) * np.clip((T - s) / rel, 0, 1) * hold)[:, None]


def spic(t, m, v=.7):  # short bowed low string
    n = int(.34 * SR); s = np.arange(n) / SR; x = saws(hz(m), n, 4, .003); x = filt(x, 500 + 2300 * v, 'low'); bow = filt(r.standard_normal((n, 2)), [900, 3800], 'band') * .05
    put('low', (x * np.exp(-s * 11)[:, None] + bow * np.exp(-s * 45)[:, None]) * np.clip(s / .006, 0, 1)[:, None], t + r.normal(0, .003), v * .8)


def pad(t0, t1, notes, g=.3, cut=1400, a=.5, rel=.7):
    n = int((t1 - t0 + rel) * SR)
    for m in notes:
        put('pad', filt(saws(hz(m), n, 5, .004, .05), cut, 'low') * ramp(n, a, rel), t0, g / len(notes) ** .5)


def brass(t0, d, notes, g=.6, a=.05):  # brightness opens as the note swells, as a real horn does
    n = int((d + .35) * SR); s = np.arange(n) / SR
    for m in notes:
        x = saws(hz(m), n, 3, .0022, .03); lo = filt(x, 600, 'low'); hi = filt(x, 2600, 'low'); o = np.clip(s / (a + .12), 0, 1)[:, None] * np.exp(-s * .9)[:, None]
        put('brass', (lo * (1 - o) + hi * o) * ramp(n, a, .32), t0, g / len(notes) ** .5)


def taiko(t, g=1., f=54):
    n = int(1.3 * SR); s = np.arange(n) / SR; x = np.sin(2 * np.pi * (f * s + 34 * (1 - np.exp(-s * 26)) / 26)) * np.exp(-s * 4.6); skin = filt(r.standard_normal(n), [180, 1500], 'band') * np.exp(-s * 34)
    put('drum', x + skin * .9, t, g * .9, r.uniform(-.15, .15))


def anvil(t, g=.3, pan=.3):  # struck steel, uneven partials
    n = int(1.5 * SR); s = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * s + p) * np.exp(-s * d) for f, a, d, p in ((612, .7, 5, 0), (1130, 1, 4, 1), (1847, .8, 5, 2), (2790, .6, 7, .5), (4120, .35, 10, 3), (5630, .2, 14, 1.4)))
    put('bell', x * np.clip(s / .001, 0, 1), t, g * .3, pan)


def bell(t, m, g=.4, pan=0.):
    n = int(3 * SR); s = np.arange(n) / SR; f = hz(m)
    put('bell', sum(a * np.sin(2 * np.pi * f * q * s) * np.exp(-s * d) for q, a, d in ((1, 1, 1.5), (2.0, .5, 2.2), (3.01, .28, 3.4), (4.2, .14, 5))) * np.clip(s / .004, 0, 1), t, g * .32, pan)


def swell(t1, d=1.4, g=.4):  # noise rising into a cut
    n = int(d * SR); u = np.linspace(0, 1, n); x = r.standard_normal((n, 2)); x = filt(x, [400, 1500], 'band') * (1 - u)[:, None] + filt(x, [1500, 8000], 'band') * u[:, None]
    put('pad', x * (u ** 3)[:, None], t1 - d, g)


def hit(t, notes=(38, 45, 50, 53, 57), g=1., d=.7):
    brass(t, d, notes, .75 * g, .02); taiko(t, 1.05 * g, 46); spic(t, 26 + 12, .95); anvil(t, .5 * g)


def pulse(t0, t1, roots, step, v0, v1, pattern=(0, 0, 12, 0, 7, 0, 12, 3)):
    """Even quavers; `roots` are shared out equally over the stretch, and each root lasts long enough to be heard."""
    n = max(1, round((t1 - t0) / step)); st = (t1 - t0) / n
    for i in range(n):
        u = i / n; m = roots[min(len(roots) - 1, int(u * len(roots)))]
        spic(t0 + i * st, m + pattern[i % len(pattern)], (v0 + (v1 - v0) * u) * (1.18 if i % 4 == 0 else .88))
    return st


Dm, Bb, F, C, Gm, A = (50, 53, 57, 62), (46, 53, 58, 62), (48, 53, 57, 65), (48, 52, 55, 64), (43, 50, 58, 62), (45, 49, 52, 61)


def spread(t0, t1, chords, g, cut):
    w = (t1 - t0) / len(chords)
    for i, c in enumerate(chords):
        pad(t0 + i * w, t0 + (i + 1) * w, c, g, cut, .25, .5)


# 1 hook: three hits on the words that carry the question
hit(0, g=.9); pad(.1, B[1], (38, 45, 53), .3, 900); hit(M['hook.6'] - .04, (38, 45, 50, 57, 62), .8); swell(M['hook.11'], 1.1, .3); hit(M['hook.11'] - .02, (37, 45, 49, 52, 57), 1.0, .5)
for i in range(5):
    anvil(M['hook.6'] + i * .13, .3, i * .25 - .5)
# 2 the real boat: wide and proud
spread(B[1], B[2], (Dm, Bb, F, C), .55, 1700); brass(M['meet.1'], 1.2, (50, 57, 62), .5, .15); pulse(B[1], B[2], (38, 34, 41, 36), .29, .32, .5); bell(M['meet.1'], 74, .5); taiko(M['meet.5'], .6); taiko(M['meet.9'], .9); swell(B[2], 1.2, .35)
# 3 the dive: the pulse stops, the floor drops away
pad(B[2], B[3] - .1, (26, 33, 38), .85, 420, .8, .4); pad(B[2] + .8, M['press.12'], (50, 51), .22, 900, 1.4, .3)
for i, t in enumerate((B[2] + .15, M['press.5'], M['press.9'])):
    bell(t, 62 - 1 * i, .55, .4 * (i - 1)); taiko(t, .55, 40)
for i in range(3):
    taiko(M['press.12'] - .12 + .26 + i * .24, 1.15, 42 + 3 * i); anvil(M['press.12'] + .14 + i * .24, .45, .3 * (i - 1))
brass(M['press.14'], .9, (38, 44, 50), .6, .05); swell(B[3], .8, .35)
# 4 work begins: steady machine rhythm
st = pulse(B[3], M['ring.12'] - .1, (38, 38, 34, 36), .235, .45, .68)
spread(B[3], M['ring.12'] - .1, (Dm, Dm, Bb, C), .4, 1500)
for i in range(0, int((M['ring.12'] - .1 - B[3]) / st), 4):
    taiko(B[3] + i * st, .55); anvil(B[3] + (i + 2) * st, .16, -.4)
hit(M['ring.5'], (38, 45, 50), .7, .4)
pad(M['ring.12'] - .1, B[4], (38, 44, 50, 56), .5, 1000, .3, .25); hit(M['ring.17'], (38, 44, 50, 56), .75, .4)
# 5 ribs and the first finished piece: the tune appears in the bell
st = pulse(B[4], B[5], (34, 41, 36, 38), .235, .5, .68); spread(B[4], B[5], (Bb, F, C, Dm), .45, 1700)
for i, m in enumerate((74, 77, 76, 72, 74)):
    bell(B[4] + .1 + i * (B[5] - B[4]) / 5.2, m, .42, .3 * (-1) ** i)
for i in range(0, int((B[5] - B[4]) / st), 4):
    taiko(B[4] + i * st, .6); anvil(B[4] + (i + 2) * st, .15, .4)
hit(M['frame.12'], (38, 50, 57, 62), .55, .5)
# 6 the trick: hold back, a refusal, then the way in opens up
hit(M['slide.2'] - .03, (43, 50, 55, 58), .85, .5); pulse(M['slide.3'], M['slide.11'] - .1, (43, 45), .29, .3, .55); pad(B[5], M['slide.11'], (43, 50, 58), .38, 1100)
hit(M['slide.11'], (45, 51, 57), .8, .35); swell(M['slide.14'], 1.0, .35)
st = pulse(M['slide.13'], B[6], (34, 41, 36, 38), .22, .5, .85); spread(M['slide.13'], B[6], (Bb, F, C, C), .58, 2200); brass(M['slide.14'], 1.2, (46, 53, 58, 65), .55, .12); brass(M['slide.19'], .8, (48, 55, 60, 64), .5, .08)
for i in range(0, int((B[6] - M['slide.13']) / st), 4):
    taiko(M['slide.13'] + i * st, .75)
swell(M['join.3'], 1.3, .5)
# 7 five become one: the fullest moment
hit(B[6], (38, 45, 50, 57), .6, .5); hit(M['join.3'] - .02, (38, 45, 50, 57, 62, 65), 1.15, 1.0)
st = pulse(M['join.3'], B[7], (38, 34, 41, 36), .22, .75, .9); spread(M['join.3'], B[7], (Dm, Bb, F, C), .62, 2600)
for i in range(0, int((B[7] - M['join.3']) / st), 2):
    taiko(M['join.3'] + i * st, .75 if i % 4 == 0 else .4); anvil(M['join.3'] + (i + 1) * st, .13, .5)
brass(M['join.5'], 1.0, (46, 53, 58), .5, .1); brass(M['join.9'], .9, (48, 55, 60, 64), .5, .1)
# 8 the tests: quiet, listening for a leak
pad(B[7], B[8], (38, 45, 52), .42, 1000, .3, .4)
for i, t in enumerate(np.arange(B[7] + .1, M['test.12'] - .3, .58)):
    bell(t, (74, 69, 76, 69)[i % 4], .26, .5 * (-1) ** i); spic(t, 38, .3)
pad(M['test.8'], M['test.12'], (62, 63), .16, 1600, 1.0, .1); hit(M['test.12'] - .03, (38, 44, 50, 56), .8, .35)
# 9 the answer: the tune again, in the brass
st = pulse(B[8], M['answer.8'], (34, 36, 38, 38), .225, .6, .85); spread(B[8], M['answer.8'], (Bb, C, Dm, Dm), .58, 2300)
for t, d, c in ((M['answer.2'], .8, (46, 53, 58, 65)), (M['answer.4'], .7, (48, 55, 60, 64))):
    brass(t, d, c, .6, .07); taiko(t, .85)
hit(M['answer.7'], (38, 45, 50, 57, 62), 1.05, .6)
pad(M['answer.8'], B[9], (43, 50, 58), .42, 1200, .3, .4); pulse(M['answer.8'], B[9], (43, 45), .29, .4, .6); hit(M['answer.13'], (45, 49, 57), .65, .4)
# 10 back to the start: rises and stops exactly where the first hit falls
pad(B[9], D, (45, 52, 57, 61), .5, 1700, .3, .05); pulse(B[9], D - .1, (45, 45), .22, .45, .9); swell(D, 1.9, .6)
for i in range(6):
    taiko(D - 1.5 * (.78 ** i) + .33, .35 + .09 * i)


def hall(x, sec=2.0):
    n = int(sec * SR); s = np.arange(n) / SR; ir = r.standard_normal((n, 2)) * np.exp(-s * 6.9 / sec)[:, None]; ir[:int(.018 * SR)] = 0; ir = filt(filt(ir, 220, 'high'), 5200, 'low'); ir /= np.sqrt((ir ** 2).sum(0))
    return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)


if __name__ == '__main__':
    lev = dict(low=.95, pad=.75, brass=.85, bell=.8, drum=.95); send = dict(low=.18, pad=.4, brass=.5, bell=.7, drum=.35)
    for k, b in bus.items():
        print(k, round(20 * np.log10(np.sqrt((b[:N] ** 2).mean()) + 1e-9), 1))
    m = sum(bus[k] * lev[k] for k in bus) + hall(sum(bus[k] * send[k] for k in bus)) * .55
    tail = m[N:].copy(); m = m[:N]; q = min(len(tail), 2 * SR); m[:q] += tail[:q] * np.linspace(.5, 0, q)[:, None]  # the last notes ring on under the first second, so the loop has no hole
    m = filt(m, 32, 'high'); m = np.tanh(m / np.percentile(np.abs(m), 99.9) * 1.1); m /= np.abs(m).max() * 1.02
    sf.write('music.wav', m.astype('float32'), SR, subtype='FLOAT')
    print('level each second', [round(20 * np.log10(np.sqrt((m[int(a * SR):int((a + .96) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, D - .9, .96)])
