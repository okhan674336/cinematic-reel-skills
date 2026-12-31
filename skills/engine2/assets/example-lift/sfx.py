"""Sound effects for the lift reel, all made here in code and placed from the film's own cut and word times."""
import base
import json
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
TL = json.loads(base.read('timeline.json')); B = TL['beats']; D = TL['dur']; M = TL['marks']
N = int(D * SR); L = N + 3 * SR; r = np.random.default_rng(11); out = np.zeros((L, 2))
filt = lambda x, f, kind, o=2: sosfilt(butter(o, f, kind, fs=SR, output='sos'), x, axis=0)
nz = lambda n: r.standard_normal((n, 2))
two = lambda x: np.stack([x, x], 1)
nrm = lambda x: x / (np.abs(x).max() + 1e-9)


def put(x, t, g=1., pan=0.):
    i = int(t * SR); j = max(0, -i); i = max(0, i); k = min(len(x) - j, L - i)
    if k > 0:
        out[i:i + k] += x[j:j + k] * g * np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * 1.414


def env(n, *p):
    return np.interp(np.arange(n) / SR, [a for a, _ in p], [b for _, b in p])[:, None]


def bed(t0, t1, lo, hi, g, wob=.3, rate=2., a=.25):  # steady air or water between two times
    n = int((t1 - t0 + .3) * SR); x = filt(nz(n), [lo, hi], 'band', 1); x /= x.std(); w = filt(nz(n), rate, 'low', 1); w /= w.std()
    put(x * np.clip(1 + wob * w, .2, 2) * env(n, (0, 0), (a, 1), (t1 - t0, 1), (t1 - t0 + .3, 0)) * .08, t0, g)


def boom(t, g=1., f=46):
    n = int(1.4 * SR); s = np.arange(n) / SR; x = np.sin(2 * np.pi * (f * s + 30 * (1 - np.exp(-s * 18)) / 18)) * np.exp(-s * 3.8); put(two(x) + filt(nz(n), 1500, 'low') * np.exp(-s * 26)[:, None] * .6, t, g * .6)


def clang(t, g=1., pan=0., f=1., d=1.):  # heavy steel touching steel
    n = int(1.6 * SR); s = np.arange(n) / SR; x = np.zeros(n)
    for q, a, k in ((187, 1, 6), (331, .8, 7), (529, .7, 6), (874, .5, 8), (1390, .4, 9), (2270, .25, 13), (3510, .14, 18)):
        x += a * np.sin(2 * np.pi * q * f * s + r.uniform(0, 6)) * np.exp(-s * k * d)
    put(nrm(two(x) + filt(nz(n), [900, 6000], 'band', 1) * np.exp(-s * 40)[:, None] * 2) * .6, t, g, pan)


def whoosh(t, d=.7, g=1., up=True):
    n = int(d * SR); u = np.linspace(0, 1, n); x = nz(n); a, b = filt(x, [250, 1100], 'band', 1), filt(x, [1100, 5200], 'band', 1); q = np.sin(np.pi * u)[:, None]
    p = (u if up else 1 - u) * 1.2 - .6; put(nrm((a * (1 - q) + b * q) * (np.sin(np.pi * u ** 1.3) ** 1.7)[:, None] * np.stack([np.cos((p + 1) * np.pi / 4), np.sin((p + 1) * np.pi / 4)], 1)), t - d * .6, g * .3)


def weld(t0, t1, g=1., pan=0.):  # electric arc: a 100 Hz buzz inside a dense crackle
    n = int((t1 - t0) * SR)
    if n < 2000:
        return
    s = np.arange(n) / SR; x = filt(nz(n), [1800, 9000], 'band', 1); x /= x.std(); c = np.abs(filt(nz(n), 260, 'low', 1)); c /= c.mean(); gate = .55 + .45 * np.sign(np.sin(2 * np.pi * 100 * s))[:, None]
    pops = np.zeros(n); at = r.integers(0, n - 400, int((t1 - t0) * 45)); pops[at] = r.uniform(.4, 1, len(at)); pops = np.convolve(pops, np.exp(-np.arange(300) / 45))[:n] * r.standard_normal(n)
    put((x * c * gate * .07 + two(pops) * .3) * env(n, (0, 0), (.04, 1), (t1 - t0 - .06, 1), (t1 - t0, 0)), t0, g, pan)


def tick(t, g=1., f=2300, pan=0.):
    n = int(.05 * SR); s = np.arange(n) / SR; put(two(np.sin(2 * np.pi * f * s) * np.exp(-s * 120) + .3 * r.standard_normal(n) * np.exp(-s * 500)), t, g * .12, pan)


def motor(t0, t1, f0, f1, g=1.):  # winch or cart drive
    n = int((t1 - t0) * SR); u = np.linspace(0, 1, n); ph = np.cumsum(f0 + (f1 - f0) * u) / SR * 2 * np.pi; x = sum(np.sin(ph * h + h) / h ** 1.1 for h in (1, 2, 3, 5, 8, 13)); x = filt(two(x) + filt(nz(n), [300, 2400], 'band', 1) * 1.1, 2600, 'low')
    put(x * env(n, (0, 0), (.12, 1), (t1 - t0 - .15, 1), (t1 - t0, 0)) * .06, t0, g)


def groan(t, d=1.6, g=1., f=74):  # a hull taking load
    n = int(d * SR); s = np.arange(n) / SR; ph = np.cumsum(f * (1 + .12 * np.sin(2 * np.pi * .7 * s) + .03 * np.sin(2 * np.pi * 9 * s))) / SR * 2 * np.pi
    x = sum(np.sin(ph * h + h * h) * a for h, a in ((1, 1), (2.02, .7), (3.05, .5), (4.9, .3), (7.1, .15))); put(two(x) * (np.sin(np.pi * s / d) ** 1.4)[:, None] * .22, t, g)


def ping(t, g=1.):  # sonar, with two echoes
    n = int(1.6 * SR); s = np.arange(n) / SR; x = np.sin(2 * np.pi * 1180 * s) * np.exp(-s * 4.2) * np.clip(s / .008, 0, 1)
    for k, (dt, a) in enumerate(((0, 1), (.42, .3), (.84, .12))):
        put(two(x), t + dt, g * .16 * a, (0, .5, -.5)[k])


def hiss(t0, t1, g=1., lo=3000):  # air through a small gap
    n = int((t1 - t0) * SR); x = filt(nz(n), [lo, 12000], 'band', 1); x /= x.std(); put(x * env(n, (0, 0), (.08, 1), (t1 - t0 - .2, .8), (t1 - t0, 0)) * .09, t0, g)
def crowd(t0, t1, g=1., bright=1.):  # many people talking in a big room: bands of noise that swell on their own
    n = int((t1 - t0 + .3) * SR); x = np.zeros((n, 2))
    for f, w in ((260, .9), (480, 1), (820, .7), (1400, .4 * bright), (2300, .18 * bright)):
        e = np.abs(filt(nz(n), 3.2, 'low', 1)); e /= e.mean(); x += filt(nz(n), [f * .8, f * 1.25], 'band', 1) * e * w
    put(x / x.std() * env(n, (0, 0), (.2, 1), (t1 - t0, 1), (t1 - t0 + .3, 0)) * .05, t0, g)


def gasp(t, g=1.):
    n = int(.9 * SR); s = np.arange(n) / SR; x = np.zeros((n, 2))
    for f in (520, 900, 1500, 2600):
        x += filt(nz(n), [f * .85, f * 1.2], 'band', 1)
    put(x / x.std() * ((s / .16).clip(0, 1) ** 1.5 * np.exp(-np.clip(s - .16, 0, 9) * 5))[:, None] * .16, t, g)


def claps(t0, t1, g=1., rate=60):
    for t in r.uniform(t0, t1, int((t1 - t0) * rate)):
        n = int(.05 * SR); s = np.arange(n) / SR; f = r.uniform(900, 2300); a = min(1, (t - t0) / .3) * min(1, (t1 - t) / .4 + .1)
        put(filt(nz(n), [f * .7, f * 1.5], 'band', 1) * np.exp(-s * 95)[:, None] * 2.2, t, g * .16 * a * r.uniform(.4, 1), r.uniform(-.9, .9))


def chop(t, g=1.):  # axe into thick rope
    n = int(.4 * SR); s = np.arange(n) / SR; x = np.sin(2 * np.pi * (95 * s + 60 * (1 - np.exp(-s * 40)) / 40)) * np.exp(-s * 17); put(two(x) * .8 + filt(nz(n), [500, 5000], 'band', 1) * np.exp(-s * 55)[:, None] * 1.5, t, g * .6); clang(t, .16 * g, .2, 2.3, 2.2)


def snap(t, g=1., f=1., pan=0.):  # a loaded rope letting go: crack, then a whip and a falling string note
    n = int(.8 * SR); s = np.arange(n) / SR; put(filt(nz(n), [900, 9000], 'band', 1) * np.exp(-s * 70)[:, None] * 2.6, t, g * .6, pan)
    ph = np.cumsum((210 * f) * np.exp(-s * 2.2) + 50) / SR * 2 * np.pi; put(two(sum(np.sin(ph * h) / h for h in (1, 2, 3, 5, 7)) * np.exp(-s * 7)), t, g * .22, pan); whoosh(t + .22, .35, .7 * g)


def creak(t, d=.7, g=1., f=130):  # wood or rope under load: a slipping, uneven rattle
    n = int(d * SR); s = np.arange(n) / SR; ph = np.cumsum(f * (1 + .5 * np.sin(2 * np.pi * 1.3 * s) + .2 * filt(r.standard_normal(n), 30, 'low') * 8)) / SR; x = (ph % 1 < .12).astype(float) - .12; put(filt(two(x), [350, 2600], 'band', 1) * (np.sin(np.pi * s / d))[:, None], t, g * .5)


def wood(t, g=1., f=1., pan=0.):  # crate or barrel hitting boards
    n = int(.5 * SR); s = np.arange(n) / SR; x = sum(a * np.sin(2 * np.pi * q * f * s) * np.exp(-s * k) for q, a, k in ((118, 1, 13), (243, .7, 18), (411, .45, 24), (690, .25, 34))); put(two(x) + filt(nz(n), [300, 3500], 'band', 1) * np.exp(-s * 45)[:, None] * 1.2, t, g * .45, pan)


def spring_(t, g=1., f=92, d=1.1):  # leaf spring let go
    n = int(d * SR); s = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .10 * np.sin(2 * np.pi * 13 * s) * np.exp(-s * 4))) / SR; put(two(sum(np.sin(ph * h) / h ** .8 for h in (1, 2.76, 5.4, 8.9)) * np.exp(-s * 5)), t, g * .22)


def whirr(t0, t1, r0, r1, g=1.):  # a wheel turning: teeth passing, faster and faster
    n = int((t1 - t0) * SR); u = np.linspace(0, 1, n); ph = np.cumsum(r0 + (r1 - r0) * u ** 1.5) / SR; x = np.exp(-(ph % 1) * 9) * np.sin(2 * np.pi * 1500 * np.arange(n) / SR); put((two(x) * .5 + filt(nz(n), [200, 1400], 'band', 1) * (.25 + .5 * u[:, None])) * env(n, (0, 0), (.06, 1), (t1 - t0 - .04, 1), (t1 - t0, 0)), t0, g * .3)


def screech(t0, t1, g=1.):  # steel jaws dragged along a steel rail
    n = int((t1 - t0) * SR); s = np.arange(n) / SR; x = np.zeros((n, 2))
    for f, a in ((1240, 1), (1890, .8), (2710, .5), (3650, .3)):
        w = f * (1 + .012 * filt(r.standard_normal(n), 40, 'low') * 6 - .10 * s / (t1 - t0)); x += two(np.sin(np.cumsum(w) / SR * 2 * np.pi)) * a
    e = np.abs(filt(nz(n), 60, 'low', 1)); e /= e.mean(); y = filt(nz(n), [1500, 7000], 'band', 1); y /= y.std()
    put((x * .16 + y * .55) * e * env(n, (0, 0), (.03, 1), (t1 - t0 - .3, .7), (t1 - t0, 0)), t0, g * .26)


def ding(t, g=1., f=1175):
    n = int(1.4 * SR); s = np.arange(n) / SR; put(two(sum(a * np.sin(2 * np.pi * f * q * s) * np.exp(-s * k) for q, a, k in ((1, 1, 4), (2.0, .4, 6), (3.0, .2, 9)))), t, g * .16)


def wind(t0, t1, g=1.):
    n = int((t1 - t0) * SR); u = np.linspace(0, 1, n)[:, None]; x = filt(nz(n), [250, 900], 'band', 1) * (1 - u) + filt(nz(n), [700, 3200], 'band', 1) * u; put(x / x.std() * (.25 + .75 * u) * env(n, (0, 0), (.05, 1), (t1 - t0 - .05, 1), (t1 - t0, 0)) * .12, t0, g)


m = M; room = lambda a, b, g=1.: (crowd(a, b, .55 * g), bed(a, b, 60, 380, .35 * g, .25, 1.2)); mall_ = lambda a, b, g=1.: (crowd(a, b, .5 * g, .7), bed(a, b, 90, 600, .4 * g, .2, .8))
# 1 the axe
cut = m['hook.6'] - .34; c2 = m['hook.3'] - .06 + .16
room(0, B[1], .9); whoosh(.24, .4, 1.1); chop(.36, 1.15); creak(.55, .7, .8, 95); whoosh(c2 - .06, .35, 1.); chop(c2, 1.15); creak(c2 + .15, max(.3, cut - c2 - .1), 1., 120)
snap(cut, 1.35, .7); boom(cut + .38, 1.0, 44); clang(cut + .38, .7, -.4, .8); clang(cut + .40, .7, .4, .86); gasp(cut + .16, 1.2); creak(m['hook.8'] - .1, .8, .5, 80)
# 2 New York 1854, then a lift of today
room(B[1], m['meet.10'] - .06, 1.2); whoosh(B[1], .7, .7); boom(m['meet.1'], .6, 50); whoosh(m['meet.6'] - .06, .5, .5); mall_(m['meet.10'] - .06, B[2]); ding(m['meet.10'] + .1, 1.); motor(m['meet.10'] + .3, B[2] - .1, 70, 96, .6)
# 3 the old hoist
bed(B[2], B[3], 60, 500, .6, .3, .6); creak(B[2] + .1, max(.4, m['danger.4'] - B[2] - .2), 1.2, 85); snap(m['danger.4'] - .02, 1.3, .6); hit_ = m['danger.5'] - .02 + (np.sqrt(2 * 6.13 / 9.81) / .86 - .30) / .92
wind(m['danger.5'] - .05, hit_, 1.1); boom(hit_, 1.4, 36)
for i in range(9):
    wood(hit_ + (0 if i < 2 else r.uniform(.08, .95)), 1.1 if i < 2 else r.uniform(.3, .7), r.uniform(.8, 1.5), r.uniform(-.7, .7))
bed(hit_, B[3] - .05, 400, 3000, .7, .7, 3., .05)
# 4 the spring
room(B[3], B[4], .8); creak(m['spring.4'] - .1, .7, .7, 105); snap(m['spring.8'] - .05, .8, .55); spring_(m['spring.11'] - .1, 1.1); whoosh(m['spring.12'] - .05, .5, .5); spring_(m['spring.15'] - .28, .8, 120, .5); clang(m['spring.15'] - .02, 1.1, .3, .75); boom(m['spring.15'] - .02, .8, 52)
# 5 it holds, again and again
dr = m['proof.1'] - .18; room(B[4], B[5], 1.); whoosh(dr - .08, .35, .9); snap(dr, 1., .75); clang(dr + .21, 1.1, -.3, .7); boom(dr + .21, 1.1, 44); gasp(dr + .1, .7); claps(m['proof.3'] - .2, B[5] - .1, 1.2, 75)
for k, o in (('proof.6', .10), ('proof.8', .08), ('proof.9', .26)):
    t = m[k] + o; whoosh(t - .04, .25, .8); chop(t, .9); snap(t + .01, .7, .9); clang(t + .21, .7, r.uniform(-.5, .5), .85)
# 6 today
mall_(B[5], B[6], 1.1); motor(B[5] + .1, m['modern.9'] - .06, 82, 104, .7); whoosh(m['modern.4'] - .08, .6, .7); whoosh(m['modern.6'] - .05, .45, .5)
for i in range(4):
    tick(m['modern.7'] + i * .13, 1.2, 1500 + 200 * i, i * .4 - .6)
motor(m['modern.9'] - .06, B[6] - .1, 58, 62, 1.1); boom(m['modern.11'], .7, 48)
# 7 four ropes, the governor
sn = [m['governor.1'] - .03, m['governor.2'] - .03, m['governor.3'] - .03, m['governor.3'] + .16]; mall_(B[6], sn[0], .6)
for i, t in enumerate(sn):
    snap(t, 1.2 + .1 * i, 1. + .12 * i, .5 * (i - 1.5) / 1.5); boom(t, .7 + .12 * i, 50 - 3 * i)
g5, g8, g11, g16 = (m['governor.5'] - .05, m['governor.8'] - .05, m['governor.11'] - .06, m['governor.16'] - .05); lk = m['governor.20'] - .02
gasp(sn[3] + .1, 1.1); wind(m['governor.4'] - .04, g5, 1.4); whirr(g5, g8, 12, 16, .9); whirr(g8, g11, 16, 26, 1.1); wind(g11, g16, 1.5); whirr(g11, g16, 24, 34, .5); whirr(g16, lk, 14, 11, 1.2)
for i, t in enumerate(np.linspace(m['governor.12'], m['governor.15'], 8)):
    tick(t, 1.1, 1200 + 130 * i)
clang(lk, 1.5, 0, .85); boom(lk, 1.2, 46); clang(lk + .08, .5, .3, 1.5)
# 8 the jaws
bed(B[7], m['jaws.9'], 40, 240, 1.1, .3, .8); creak(m['jaws.0'], .8, .9, 70); motor(m['jaws.0'], m['jaws.0'] + .7, 40, 58, .7); clang(m['jaws.0'] + .75, .6, .3, 1.1); whoosh(m['jaws.3'] - .05, .5, .5); jw = m['jaws.10'] - .03
clang(jw, 1.4, 0, .6); boom(jw, 1.2, 42); screech(jw, m['jaws.13'] - .1, .7); screech(m['jaws.13'] - .1, m['jaws.14'] + .1, 1.25); weld(m['jaws.13'] - .1, m['jaws.14'] + .05, .7, .2); wind(jw, m['jaws.14'], .5)
groan(m['jaws.14'] - .05, .8, 1., 70); boom(m['jaws.16'], .8, 44); mall_(m['jaws.14'] + .1, B[8], .7)
# 9 the answer
mall_(B[8], B[9], .8); creak(B[8] + .2, .9, .5, 150); clang(m['answer.5'] - .02, .8, 0, 1.3, .7); ding(m['answer.5'], .8, 784); whoosh(m['answer.8'] - .08, .5, .5)
for i in range(5):
    tick(m['answer.9'] + i * .2, .8, 1700, .4 * (-1) ** i)
whoosh(m['answer.12'] - .06, .5, .5); creak(m['answer.12'], m['answer.17'] - m['answer.12'] + .3, 1.2, 60); whirr(m['answer.12'], B[9] - .1, 9, 7, .8); clang(m['answer.15'], .7, .1, .5, 1.4)
# 10 back to the axe
room(B[9], D, .9); whoosh(B[9], .6, .6); creak(B[9] + .4, 1., .6, 90); whoosh(D - .02, .5, .5)
w = filt(out[:N], 28, 'high'); w = np.tanh(w / np.percentile(np.abs(w), 99.95) * 1.2); w /= np.abs(w).max() * 1.02
sf.write('sfx.wav', w.astype('float32'), SR, subtype='FLOAT')
print('level each second', [round(20 * np.log10(np.sqrt((w[int(a * SR):int((a + .96) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, D - .9, .96)])
