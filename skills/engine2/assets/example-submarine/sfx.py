"""Sound effects for the submarine reel, all made here in code and placed from the film's own cut and word times."""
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


hall_ = lambda a, b, g=1.: (bed(a, b, 60, 420, .55 * g, .25, 1.5), bed(a, b, 500, 2200, .13 * g, .4, .8))
m = M
# 1 the hall, five pieces rolling apart
hall_(0, B[1]); boom(0, .8); clang(.02, .35, -.3); weld(.5, 1.5, .25, .5)
motor(m['hook.6'] - .1, m['hook.6'] + .7, 60, 95, .9)
for i in range(5):
    tick(m['hook.6'] + i * .13, 1.2, 1500 + 160 * i, i * .3 - .6)
clang(m['hook.6'] + .66, .5, .3, .8); whoosh(m['hook.9'] - .06, .6, .9)
# 2 at sea, then back in the hall under the bow
bed(B[1], m['meet.9'] - .1, 180, 1700, 1.15, .6, .5); bed(B[1], m['meet.9'] - .1, 40, 160, .9, .4, .4); whoosh(B[1], .8, .8); whoosh(m['meet.5'] - .1, .7, .7, False)
for i in range(9):
    tick(m['meet.5'] + i * .075, .7, 1500 + 90 * i)
hall_(m['meet.9'] - .1, B[2]); boom(m['meet.9'], .9, 38); clang(m['meet.9'] + .9, .22, .6)
# 3 down
bed(B[2], m['press.12'] - .12, 30, 190, 1.7, .3, .7); bed(B[2], B[2] + 1.6, 300, 2600, .8, .7, 6, .05); boom(B[2], .8, 34); ping(B[2] + .5, 1.1); ping(m['press.6'], .7); groan(B[2] + 1.3, 1.7, .9); groan(m['press.9'], 1.5, 1.2, 58)
whoosh(m['press.6'] - .1, .6, .5)
for i in range(3):
    t = m['press.12'] - .12 + .28 + i * .24
    boom(t, 1.1, 40 + 4 * i); clang(t, .55, .3 * (i - 1), .6 + .1 * i)
# 4 plate, press, ring
hall_(B[3], m['ring.12'] - .1); motor(B[3] + .1, B[3] + 1.6, 48, 40, 1.1); tick(B[3] + .15, .8, 1900, -.4)
clang(B[3] + 1.6, .4, .1, .7); whoosh(m['ring.5'] - .12, .4, .5)
n0 = m['ring.5'] - .1; motor(n0, n0 + .9, 85, 52, 1.2); boom(n0 + .3, 1.15, 44); clang(n0 + .3, .8, 0, .62); groan(n0 + .35, .8, 1.1, 96)
whoosh(m['ring.8'] - .1, .5, .6); clang(m['ring.8'] + .5, .7, .1, .9); weld(m['ring.8'] + .55, m['ring.12'] - .12, .8, .35)
whoosh(m['ring.12'] - .1, .5, .5, False); groan(m['ring.12'] + .1, 1.0, .9, 66); groan(m['ring.15'], 1.0, 1.4, 88); boom(m['ring.17'], .9, 42); clang(m['ring.17'], .45, 0, .5, .7)
# 5 ribs
hall_(B[4], B[5])
n = 15
for i in range(n):
    t = B[4] + .2 + i * 2.3 / 14.6
    if t < m['frame.7'] - .1:
        clang(t, .2 + .1 * (i % 3 == 0), .5 * (-1) ** i, 1.25 + .03 * i, 2.)
weld(B[4] + .2, m['frame.7'] - .15, .5, -.35)
motor(m['frame.7'] - .1, m['frame.7'] + .9, 55, 42, 1.); clang(m['frame.9'] + .1, .8, 0, .75); weld(m['frame.9'] + .15, m['frame.13'] + .2, .7, .3)
# 6 the refusal, then the slide
boom(m['slide.2'] - .03, .8, 40); whoosh(B[5], .6, .6); tick(m['slide.3'], 1, 1300, .4); tick(m['slide.6'], 1, 1100, -.4)
q = m['slide.7'] - .1; hall_(q, B[6]); motor(q, q + .85, 120, 70, 1.); clang(q + .86, .7, 0, .7); groan(q + .9, .8, .6, 110); boom(m['slide.11'], .85, 50); tick(m['slide.11'], 1.4, 500)
motor(m['slide.13'] - .08, B[6] - .1, 44, 62, 1.35)
for t in np.arange(m['slide.13'], B[6] - .3, .27):
    clang(t, .1, .5 * np.sin(t * 5), 1.5, 2.6)
whoosh(m['slide.19'] - .1, .6, .7); clang(B[6] - .16, .75, 0, .6)
# 7 five into one
hall_(B[6], B[7]); motor(B[6], B[6] + 1.1, 50, 38, 1.1); boom(m['join.3'] - .1, 1.2, 40); clang(m['join.3'] - .12, .9, 0, .55); weld(m['join.3'] - .08, m['join.4'] - .1, 1., .1); weld(m['join.3'], m['join.4'] - .12, .6, -.6)
whoosh(m['join.4'] - .1, .6, .7)
for i in range(12):
    tick(m['join.5'] + i * .06, .6, 1600 + 70 * i, .4 * (-1) ** i)
whoosh(m['join.8'] - .08, .6, .7, False)
for i in range(8):
    tick(m['join.9'] + i * .09, .6, 1500 + 80 * i, -.4 * (-1) ** i)
bed(m['join.9'], B[7] - .1, 500, 1500, .45, .6, 9)
# 8 X-ray, pump, leak
hall_(B[7], B[8], .7); motor(m['test.2'] - .12, m['test.4'] - .1, 180, 190, .55); tick(m['test.2'] - .1, 1.3, 900); tick(m['test.3'], .8, 2600)
motor(m['test.4'] + .1, m['test.12'] - .1, 58, 74, 1.); hiss(m['test.8'], m['test.12'] - .1, .55, 1800); whoosh(m['test.8'] - .08, .6, .5)
hiss(m['test.12'] - .1, B[8] - .05, 1.1, 3600); tick(m['test.12'], 1.4, 2900); tick(m['test.12'] + .55, 1.1, 2900)
# 9 the order, then the repair cut
hall_(B[8], B[9]); motor(m['answer.1'] - .2, m['answer.1'] + .95, 46, 60, 1.2); clang(m['answer.1'] + .95, .6, .2, .7)
motor(m['answer.4'] - .1, m['answer.4'] + .85, 50, 36, 1.2); boom(m['answer.7'], 1.1, 40); clang(m['answer.7'], .9, 0, .55); weld(m['answer.7'], m['answer.8'] - .1, .7)
weld(m['answer.9'] - .15, m['answer.13'] - .12, .85, .2); clang(m['answer.13'] - .1, .85, .2, .8); motor(m['answer.13'], B[9] - .05, 70, 95, .9)
# 10 back to five pieces
hall_(B[9], D); whoosh(B[9], .7, .6); motor(B[9] + .35, D - .3, 42, 66, 1.1); clang(D - .38, .4, -.2, .8)
w = filt(out[:N], 28, 'high'); w = np.tanh(w / np.percentile(np.abs(w), 99.95) * 1.2); w /= np.abs(w).max() * 1.02
sf.write('sfx.wav', w.astype('float32'), SR, subtype='FLOAT')
print('level each second', [round(20 * np.log10(np.sqrt((w[int(a * SR):int((a + .96) * SR)] ** 2).mean()) + 1e-9)) for a in np.arange(0, D - .9, .96)])
