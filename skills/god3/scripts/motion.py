#!/usr/bin/env python3
"""Measure what the camera and the cuts really do in a finished video. Stills cannot show this.
  motion.py film.mp4                 report: shot lengths, moves, speed at start, middle and end of shots, what happens over each cut
  motion.py film.mp4 --csv out.csv   one line per shot as well
  motion.py film.mp4 --cuts          only the cut times in seconds
Speed is in percent of picture width per frame at 30 frames a second. It comes from the picture itself, so a large
moving subject counts as movement too. LOOK = judge by eye. Needs numpy, opencv-python and ffmpeg."""
import sys, subprocess, csv
from collections import Counter
import numpy as np, cv2
sys.stdout.reconfigure(encoding="utf-8")
W, H = 180, 320
def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split(",")[0]
    a, b = map(float, r.split("/")); return a / b
class Flash:
    """Counts opposing changes of 10% or more in relative brightness, darker side under 80%, over a quarter of the picture."""
    def __init__(s): v = np.arange(256) / 255.; s.L = np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4).astype(np.float32); s.lo = None; s.E = []; s.i = 0
    def add(s, g):
        x = s.L[cv2.resize(g, (54, 96), interpolation=cv2.INTER_AREA)]
        if s.lo is None: s.lo, s.hi, s.d = x.copy(), x.copy(), np.zeros(x.shape, np.int8)
        s.lo = np.minimum(s.lo, x); s.hi = np.maximum(s.hi, x); u = (x - s.lo >= .1) & (s.lo < .8) & (s.d <= 0); d = (s.hi - x >= .1) & (x < .8) & (s.d >= 0)
        for m, v in ((u, 1), (d, -1)): s.d[m] = v; s.hi[m] = x[m]; s.lo[m] = x[m]
        a, b = u.mean(), d.mean()
        if max(a, b) >= .25: s.E.append((s.i, 1 if a > b else -1))
        s.i += 1
def measure(p):
    """one row per frame after the first: difference, x, y, zoom, turn, trust, brightness"""
    q = subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, bufsize=10**7)
    prev, out, lum = None, [], []; fl = Flash()
    while True:
        b = q.stdout.read(W * H)
        if len(b) < W * H: break
        g = np.frombuffer(b, np.uint8).reshape(H, W); lum.append(float(g.mean())); fl.add(g)
        if prev is not None:
            A, B = prev[55:265], g[55:265]; r = [0.] * 5; pts = cv2.goodFeaturesToTrack(A, 120, .01, 6)   # middle band: captions and app area left out
            if pts is not None and len(pts) > 8:
                nx, st, _ = cv2.calcOpticalFlowPyrLK(A, B, pts, None, winSize=(21, 21), maxLevel=3); k = st.ravel() == 1
                if k.sum() > 8:
                    M, inl = cv2.estimateAffinePartial2D(pts[k], nx[k], ransacReprojThreshold=1.5)
                    if M is not None:
                        s = np.hypot(M[0, 0], M[1, 0]); c = np.array([W / 2, 105, 1.]); t = M @ c - c[:2]
                        r = [t[0] / W * 100, t[1] / W * 100, (s - 1) * 100, np.degrees(np.arctan2(M[1, 0], M[0, 0])), inl.mean()]
            out.append([float(cv2.absdiff(g, prev).mean())] + [float(x) for x in r])
        prev = g
    return np.array(out), np.array(lum), fl.E
def cuts(a):
    d = a[:, 0]; n = len(d); med = [np.median(d[max(0, i - 8):i + 9]) for i in range(n)]
    return [i + 1 for i in range(3, n - 3) if d[i] > 14 and d[i] > 2.6 * med[i] and d[i] == d[max(0, i - 3):i + 4].max()]   # frame number of the first frame of the new shot
def shots(a, c):
    b = [0] + c + [len(a) + 1]; R = []
    for s, e in zip(b[:-1], b[1:]):
        x = a[s + 1:e - 2]
        if len(x) < 6: continue
        ok = x[:, 5] > .35; x = x[ok] if ok.sum() > 4 else x; sp = np.hypot(x[:, 1], x[:, 2]) + abs(x[:, 3]); k = max(3, len(x) // 5)
        v = x[:, 1:5].mean(0); pan = np.hypot(v[0], v[1])
        kind = "still" if sp.mean() < .12 else "closer" if v[2] > .12 and v[2] > pan * .5 else "away" if v[2] < -.12 and -v[2] > pan * .5 else "slide"
        R.append(dict(a=s, b=e, kind=kind, mean=sp.mean(), first=sp[:k].mean(), mid=sp[k:-k].mean() if len(x) > 2 * k else sp.mean(), last=sp[-k:].mean(), v0=x[:k, 1:4].mean(0), v1=x[-k:, 1:4].mean(0), turn=abs(v[3])))
    return R
def main():
    if len(sys.argv) < 2: print(__doc__); return
    p = sys.argv[1]; fps = probe(p); a, lum, F = measure(p); c = cuts(a); z = fps / 30
    if "--cuts" in sys.argv: print(" ".join(f"{x / fps:.3f}" for x in c)); return
    R = shots(a, c); f = lambda k: np.median([r[k] for r in R]) * z; L = np.array([(r["b"] - r["a"]) / fps for r in R]); K = Counter(r["kind"] for r in R)
    say = lambda k, n, v, t="": print(f"{k:5}{n:26}{v}" + (f"   {t}" if t and k != "ok" else ""))
    print(f"{p}\n{len(R)} shots, {len(a) / fps:.1f} s")
    say("LOOK" if L.std() < .35 * L.mean() else "ok", "shot length", f"middle {np.median(L):.2f} s, shortest {L.min():.2f}, longest {L.max():.2f}, spread {L.std():.2f}", "all shots are about equally long; add one long and some very short")
    top = K.most_common(1)[0]; run = m = 1
    for x, y in zip(R[:-1], R[1:]): run = run + 1 if x["kind"] == y["kind"] else 1; m = max(m, run)
    say("LOOK" if top[1] > .5 * len(R) or m > 3 else "ok", "kinds of move", ", ".join(f"{k} {v}" for k, v in K.most_common()) + f"; longest run of one kind {m}", "one kind of move rules the film")
    say("LOOK" if f("last") < .75 * f("mid") else "ok", "speed inside a shot", f"start {f('first'):.2f}, middle {f('mid'):.2f}, end {f('last'):.2f}", "the camera brakes before the cut, so each cut stops the film; keep it moving out of the shot")
    say("LOOK" if f("first") < .8 * f("mid") else "ok", "first moment of a shot", f"{f('first') / max(f('mid'), 1e-6) * 100:.0f}% of middle speed", "new shots start slowly; start them already moving")
    n = g = 0; bad = []
    for x, y in zip(R[:-1], R[1:]):
        u, v = x["v1"], y["v0"]; lu, lv = np.linalg.norm(u), np.linalg.norm(v)
        if lu > .15 and lv > .15:
            n += 1; q = u @ v / lu / lv; g += q > .6
            if q < -.5: bad.append(f"{y['a'] / fps:.2f}")
    say("LOOK" if n and g / n < .55 else "ok", "movement carried over cut", f"{g} of {n} moving cuts go on in the same direction", "")
    if bad: say("LOOK", "movement thrown back", ", ".join(bad) + " s", "the new shot moves against the old one; fine for a shock, tiring as a habit")
    pk = max(R, key=lambda r: r["mean"]); say("ok", "fastest shot", f"{pk['a'] / fps:.2f} to {pk['b'] / fps:.2f} s, {pk['mean'] * z:.1f}")
    sp = sorted(r["mean"] for r in R); r_ = sp[int(.9 * (len(sp) - 1))] / max(sp[int(.2 * (len(sp) - 1))], .02); say("LOOK" if r_ < 6 else "ok", "fast against calm", f"{r_:.0f} times", "little difference between calm and fast; the fast parts will not feel fast")
    best = (0, 0.)
    for s0, _ in F:
        n_ = l = 0
        for i, g_ in F:
            if s0 <= i < s0 + fps and g_ != l: n_ += 1; l = g_
        best = max(best, (n_ // 2, -s0 / fps))
    say("STOP" if best[0] > 3 else "ok", "strong flashes", f"at most {best[0]} in one second" + (f", near {-best[1]:.1f} s" if best[0] else ""), "more than three a second can harm viewers. This is a helper, not a medical test")
    d = np.diff(lum); fk = [i for i in range(3, len(d)) if all(abs(d[i - k]) > 12 and d[i - k] * d[i - k - 1] < 0 for k in range(3))]
    if fk: say("LOOK", "fast flicker", f"near {fk[0] / fps:.1f} s", "brightness jumps up and down in single frames; is it meant?")
    if "--csv" in sys.argv:
        with open(sys.argv[sys.argv.index("--csv") + 1], "w", newline="", encoding="utf-8") as h:
            w = csv.writer(h); w.writerow("start,end,seconds,move,speed,first,middle,last".split(","))
            for r in R: w.writerow([f"{r['a'] / fps:.2f}", f"{r['b'] / fps:.2f}", f"{(r['b'] - r['a']) / fps:.2f}", r["kind"]] + [f"{r[k] * z:.2f}" for k in ("mean", "first", "mid", "last")])
if __name__ == "__main__": main()
