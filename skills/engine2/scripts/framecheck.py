"""Check every rendered frame, and lay out the pictures a person must look at. usage: framecheck.py   (after render.py says ALL DONE)
Stops on missing, black or frozen frames. "look" lines are jumps that are not at a cut: a flash you planned, or a fault.
Makes: opening.jpg (0, 0.5, 1, 2, 3 s), closing.jpg (five moments of the last shot, then frame 0) and review_1.jpg ... (start, middle, end of every shot).
Numbers do not see everything. On the submarine reel white streaks sat in the closing shot, and only closing.jpg showed them."""
import base
import glob, json, os, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
from pw import page, FILM

N = round(json.loads(base.read('timeline.json'))['dur'] * 30)
name = lambda i: f'fr/{min(N - 1, max(0, int(i))):04d}.jpg'
gone = [i for i in range(N) if not os.path.exists(f'fr/{i:04d}.jpg')]
if gone:
    sys.exit(f'{len(gone)} frames are missing (first: {gone[0]}). Run render.py until ALL DONE.')


def small(i):
    im = Image.open(name(i))
    im.draft('RGB', (270, 480))
    return np.asarray(im.convert('RGB').resize((135, 240))).astype(np.int16)


def strip(out, frames, w, cols):
    h = w * 16 // 9
    s = Image.new('RGB', (w * cols, h * -(-len(frames) // cols)))
    for k, i in enumerate(frames):
        im = Image.open(name(i))
        im.draft('RGB', (w * 2, h * 2))
        s.paste(im.convert('RGB').resize((w, h), Image.LANCZOS), (k % cols * w, k // cols * h))
    s.save(out, quality=88)


with page(FILM, raf=False) as pg:
    cuts = [round(t * 30) for t in pg.evaluate('()=>film.SH.map(s=>s.t)')]
with ThreadPoolExecutor(3) as pool:
    A = list(pool.map(small, range(N)))
d = np.array([np.abs(a - b).mean() for a, b in zip(A, A[1:])])  # d[i]: from frame i to i+1
e = np.array([np.abs(np.delete(a - b, np.s_[34:62], 0)).mean() for a, b in zip(A, A[1:])])  # the same without the caption strip, which changes with every phrase
light = np.array([a.mean() for a in A])
black = np.where(light < 3)[0].tolist()
still, run = [], 0
for i, x in enumerate(d):
    run = run + 1 if x < .05 else 0
    if run == 12:
        still.append(round((i - 11) / 30, 1))
near = lambda i: any(abs(i + 1 - c) <= 1 for c in cuts)
jumps = [i for i in range(2, len(d) - 2) if not near(i) and e[i] > 2 and e[i] > 3 * max(e[i - 2], e[i - 1], e[i + 1], e[i + 2])]
calm = np.array([x for i, x in enumerate(d) if not near(i)])
print(f'{N} frames, {len(cuts)} shots; brightness {light.min():.0f} to {light.max():.0f} of 255')
print('black frames:', black or 'none', '| frozen from second:', still or 'none')
for i in jumps:
    print(f'look {(i + 1) / 30:5.2f} s  jump of {e[i]:.1f} away from any cut')
gap, step = np.abs(A[0] - A[-1]).mean(), max(2, np.median(np.r_[d[:5], d[-5:]]))
print(f'loop: last to first frame {gap:.1f} of 255, a normal step there {step:.1f}', '-> LOOK, the loop may jump' if gap > 1.6 * step + 1 else '-> smooth')
first = np.array([x for i, x in enumerate(d[:60]) if not near(i)])
print(f'opening: movement {first.mean():.1f} in the first 2 s, {np.median(calm):.1f} in the whole film',
      '-> WEAK, the first 2 seconds move less than the rest' if first.mean() < .8 * np.median(calm) else '')
end = N - 1 - cuts[-1]
strip('opening.jpg', [0, 15, 30, 60, 90], 432, 5)
strip('closing.jpg', [cuts[-1] + end * q for q in (.05, .3, .55, .8, 1)] + [0], 432, 6)
for old in glob.glob('review_*.jpg'):
    os.remove(old)
E = cuts[1:] + [N]
R = [f for a, b in zip(cuts, E) for f in (a + 1, (a + b) // 2, b - 2)]
for k in range(0, len(R), 36):
    strip(f'review_{k // 36 + 1}.jpg', R[k:k + 36], 270, 9)
print('now look at opening.jpg, closing.jpg and review_*.jpg')
sys.exit(bool(black or still))
