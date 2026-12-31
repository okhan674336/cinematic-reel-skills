"""Score for the lift reel: an original piece in G minor, made entirely in code (no recordings, no samples, no downloads).
A clock-like tick and plucked strings for 1854, a rising chase for the fall, struck steel for the catch. Every section starts on a cut or a spoken word."""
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


Gm, Eb, Bb_, D7, Cm, F_ = (43, 50, 55, 58), (39, 46, 51, 55), (46, 50, 53, 58), (38, 45, 54, 60), (36, 43, 51, 55), (41, 48, 53, 57)


def spread(t0, t1, chords, g, cut):
    w = (t1 - t0) / len(chords)
    for i, c in enumerate(chords):
        pad(t0 + i * w, t0 + (i + 1) * w, c, g, cut, .25, .5)


def pluck(t, m, g=.5, pan=0.):  # a plucked string: bright start, quick fade
    n = int(1.1 * SR); s = np.arange(n) / SR; f = hz(m)
    put('bell', sum(np.sin(2 * np.pi * f * h * s * (1 + .0004 * h * h)) * np.exp(-s * (3 + 2.2 * h)) / h for h in range(1, 9)) * np.clip(s / .003, 0, 1), t, g * .5, pan)


def tick(t, g=.3, hi=True):  # the clock on the wall of the hall
    n = int(.06 * SR); s = np.arange(n) / SR
    put('bell', np.sin(2 * np.pi * (2350 if hi else 1750) * s) * np.exp(-s * 95) + filt(r.standard_normal(n), 3500, 'high') * np.exp(-s * 260) * .3, t, g * .4, .25 if hi else -.25)


def tune(t0, t1, notes, g=.4):
    w = (t1 - t0) / len(notes)
    for i, m in enumerate(notes):
        if m:
            pluck(t0 + i * w, m, g, .35 * (-1) ** i)


m_ = M
# 1 hook: axe, axe, rope gone, held breath, question
cut = m_['hook.6'] - .34
hit(0, (31, 43, 50, 55), .75, .5); taiko(.36, 1.0, 44); pad(.1, cut, (43, 50, 58), .32, 850); taiko(m_['hook.3'] + .10, 1.0, 44); pulse(m_['hook.0'], cut - .1, (43, 43, 44), .24, .35, .6, (0, 0, 12, 0))
swell(cut, 1.0, .35); hit(cut, (31, 43, 49, 55, 58), 1.1, .55); hit(m_['hook.8'] - .03, (38, 45, 51, 54), .95, .45)
# 2 New York, 1854: plucked tune over the clock
spread(B[1], B[2], (Gm, Eb, Bb_, D7), .42, 1500); tune(B[1], m_['meet.10'] - .1, (67, 70, 74, 72, 70, 67, 66, 67, 70, 74, 79, 78), .5)
for i, t in enumerate(np.arange(B[1], B[2] - .1, .29)):
    tick(t, .30, i % 2 == 0)
    if i % 4 == 0:
        spic(t, (43, 39, 46, 38)[min(3, int((t - B[1]) / (B[2] - B[1]) * 4))], .5)
hit(m_['meet.7'] - .02, (43, 50, 55, 58, 62), .6, .7); brass(m_['meet.10'], 1.3, (46, 53, 58, 62), .5, .15); swell(B[2], 1.0, .35)
# 3 the old danger: low strings creep, the floor goes
pad(B[2], m_['danger.4'], (31, 38, 43), .6, 520, .5, .2); pulse(B[2], m_['danger.4'] - .15, (31, 32), .27, .3, .55, (0, 0, 1, 0)); hit(m_['danger.4'] - .02, (37, 43, 49, 55), .85, .35)
for i in range(9):
    spic(m_['danger.5'] + i * .13, 62 - i * 3, .75)
cr = m_['danger.5'] + 1.0; hit(cr, (31, 38, 44, 50), 1.1, .7); pad(cr, B[3], (31, 38, 44), .5, 700, .1, .5)
# 4 his trick: curious, one step per part
pulse(B[3], m_['spring.6'] - .1, (43, 46), .25, .4, .55, (0, 7, 12, 7)); tune(B[3], m_['spring.6'], (67, 0, 70, 0, 74, 0, 79, 0), .45); hit(m_['spring.4'] - .02, (43, 50, 58, 62), .5, .4)
pad(m_['spring.6'] - .1, m_['spring.15'], (44, 50, 56), .4, 1000, .3, .2)
for i, t in enumerate(np.arange(m_['spring.6'], m_['spring.12'], .32)):
    tick(t, .34, i % 2 == 0)
bell(m_['spring.11'], 74, .5); taiko(m_['spring.11'] - .02, .7, 50); swell(m_['spring.15'], 1.1, .45); hit(m_['spring.15'] - .02, (43, 50, 55, 59, 62), 1.1, .5); anvil(m_['spring.15'], .7)
# 5 it holds: bright, the crowd
st = pulse(B[4], B[5], (43, 39, 46, 41), .21, .6, .85); spread(B[4], B[5], ((43, 50, 55, 59), Eb, Bb_, F_), .6, 2400); brass(m_['proof.1'], 1.1, (43, 50, 55, 59, 62), .6, .06)
for i in range(0, int((B[5] - B[4]) / st), 4):
    taiko(B[4] + i * st, .75)
for k in ('proof.6', 'proof.8', 'proof.9'):
    taiko(m_[k] + (.1 if k != 'proof.9' else .26), 1.0, 46)
brass(m_['proof.8'], .9, (41, 48, 53, 57, 65), .55, .06); swell(B[5], 1.0, .3)
# 6 today: clean and modern, a steady motor
st = pulse(B[5], B[6], (43, 43, 39, 41), .235, .45, .7, (0, 12, 7, 12, 0, 12, 7, 15)); spread(B[5], B[6], (Gm, Gm, Eb, F_), .45, 1900)
for i in range(0, int((B[6] - B[5]) / st), 4):
    taiko(B[5] + i * st, .55); anvil(B[5] + (i + 2) * st, .10, -.4)
hit(m_['modern.7'] - .02, (43, 50, 58), .6, .4); hit(m_['modern.11'] - .02, (41, 48, 53, 57, 65), .9, .6)
# 7 four ropes: everything stops, four blows, then the chase
snaps = [m_['governor.1'] - .03, m_['governor.2'] - .03, m_['governor.3'] - .03, m_['governor.3'] + .16]
pad(B[6], snaps[0], (43, 44), .2, 900, .1, .05)
for i, t in enumerate(snaps):
    taiko(t, 1.15, 40 + 3 * i); anvil(t, .5, .3 * (i - 1.5)); brass(t, .22, (38 + i, 44 + i, 50 + i), .5, .02)
t0, t1 = m_['governor.4'], m_['governor.20'] - .02; st = pulse(t0, t1 - .12, (43, 44, 46, 47, 49, 50), .175, .5, 1.0, (0, 0, 12, 0, 1, 0, 12, 0)); spread(t0, t1 - .1, (Gm, (44, 51, 56), (46, 53, 58), (47, 53, 59), (49, 55, 61), D7), .55, 2300)
for i in range(0, int((t1 - t0) / st), 4):
    taiko(t0 + i * st, .6 + .4 * i * st / (t1 - t0))
hit(m_['governor.7'] - .02, (43, 50, 55, 58), .8, .4); swell(t1, 1.5, .6)
hit(t1, (31, 38, 43, 50, 55), 1.25, .5); anvil(t1, 1.0)
# 8 the jaws: suspended, then steel on steel, then rest
pad(t1 + .2, m_['jaws.9'], (38, 45, 51), .5, 900, .3, .1); pulse(B[7], m_['jaws.9'] - .1, (38, 38, 39), .25, .35, .7, (0, 0, 12, 0)); hit(m_['jaws.5'] - .02, (38, 45, 50, 54), .7, .35); hit(m_['jaws.8'] - .02, (39, 46, 51, 55), .7, .35)
hit(m_['jaws.9'] - .02, (31, 38, 45, 50, 54), 1.15, .6); pulse(m_['jaws.13'] - .1, m_['jaws.14'], (38, 41), .12, .8, 1.0, (0, 0, 0, 0)); swell(m_['jaws.14'] + .1, .8, .4)
hit(m_['jaws.16'] - .02, (43, 50, 55, 59, 62), 1.0, .9)
# 9 the answer: the 1854 tune comes back, in the brass
st = pulse(B[8], m_['answer.8'], (43, 39, 46, 43), .225, .55, .8); spread(B[8], m_['answer.8'], (Gm, Eb, Bb_, (43, 50, 55, 59)), .55, 2200)
brass(m_['answer.3'], .8, (43, 50, 58, 62), .5, .07); hit(m_['answer.5'] - .02, (43, 50, 55, 59, 67), 1.05, .8)
pad(m_['answer.8'], B[9], (36, 43, 51), .45, 1100, .3, .3); pulse(m_['answer.8'], B[9] - .1, (36, 38), .28, .4, .6); hit(m_['answer.15'] - .02, (38, 44, 50, 57), .85, .5)
# 10 back to the axe: rises and stops where the first hit falls
pad(B[9], D, (38, 45, 54, 60), .5, 1600, .3, .05); tune(B[9], D - .1, (67, 70, 74, 72, 70, 78), .4); pulse(B[9], D - .1, (38, 38), .22, .4, .85); swell(D, 1.8, .55)
for i in range(6):
    taiko(D - 1.5 * (.78 ** i) + .33, .35 + .08 * i)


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
