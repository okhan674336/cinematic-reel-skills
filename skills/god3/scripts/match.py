#!/usr/bin/env python3
"""Compare a made picture with a photo of the real thing.
  match.py REAL.jpg MADE.png [--out compare.jpg] [--points points.csv]
points.csv lines: name,real_x,real_y,made_x,made_y   (pixels of the same mark in both pictures, at least 4)
Use the same viewpoint and lens for both. With points it aligns the two and gives the proportion error."""
import sys, csv, argparse, pathlib
import numpy as np
from PIL import Image, ImageFilter, ImageOps
sys.stdout.reconfigure(encoding="utf-8")

def lab(a):
    a = np.asarray(a, np.float64) / 255; a = np.where(a > .04045, ((a + .055) / 1.055) ** 2.4, a / 12.92)
    x = a @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / [.95047, 1, 1.08883]
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

def main():
    p = argparse.ArgumentParser(usage=__doc__); p.add_argument("real"); p.add_argument("made"); p.add_argument("--out", default="compare.jpg"); p.add_argument("--points"); a = p.parse_args()
    R, M = [ImageOps.exif_transpose(Image.open(f)).convert("RGB") for f in (a.real, a.made)]; W, H = R.size
    if a.points:
        rows = [r for r in csv.reader(open(a.points, encoding="utf-8")) if len(r) >= 5 and r[1].strip().replace(".", "").isdigit()]
        if len(rows) < 4: sys.exit("Give at least 4 marks.")
        P = np.array([[float(v) for v in r[1:5]] for r in rows]); r, m = P[:, :2], P[:, 2:]
        # move, turn and scale only: a real shape error cannot hide in a stretch
        z, w = r[:, 0] + 1j * r[:, 1], m[:, 0] + 1j * m[:, 1]; k = np.vdot(w - w.mean(), z - z.mean()) / np.vdot(w - w.mean(), w - w.mean()); t = z.mean() - k * w.mean()
        size = max(np.ptp(r[:, 0]), np.ptp(r[:, 1])); e = np.abs(k * w + t - z) / size * 100
        print(f"PROPORTIONS after moving, turning and scaling (percent of subject size {size:.0f} px)")
        for n, v in sorted(zip([x[0] for x in rows], e), key=lambda q: -q[1]): print(f"  {'ok  ' if v <= 2 else 'LOOK' if v <= 5 else 'STOP'} {n}: {v:.1f}%")
        print(f"  average {e.mean():.1f}%, worst {e.max():.1f}%. Aim: main parts within 2%, small parts within 5%.")
        q = 1 / k; o = -t * q; M = M.transform((W, H), Image.AFFINE, (q.real, -q.imag, o.real, q.imag, q.real, o.imag), Image.BICUBIC, fillcolor=(128, 128, 128))
    else:
        M = ImageOps.pad(M, (W, H), color=(128, 128, 128)); print("No points given: only placed side by side. Add --points to measure proportions.")
    s = 640 / max(W, H); S = (round(W * s), round(H * s)); r, m = R.resize(S), M.resize(S)
    c = 6; print("MAIN COLOURS, by area (difference under 10 looks the same in similar light)")
    pal = lambda im: sorted(im.resize((160, 160)).quantize(c, kmeans=3).convert("RGB").getcolors(99999), reverse=True)[:c]
    pm = pal(m)
    for n, q in pal(r):
        d, b = min((float(np.linalg.norm(lab(np.array(q)) - lab(np.array(x)))), x) for _, x in pm); print(f"  real #{'%02x%02x%02x' % q} ({n / 256:.0f}%)  nearest made #{'%02x%02x%02x' % b}  difference {d:.0f}{'' if d < 10 else '   LOOK' if d < 25 else '   far'}")
    def ed(im):
        e = np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(1.0)), np.float32); gy, gx = np.gradient(e); g = np.hypot(gx, gy); g[:4] = g[-4:] = 0; g[:, :4] = g[:, -4:] = 0
        return np.asarray(Image.fromarray(np.clip(g / (np.percentile(g, 99) + 1e-3) * 220, 0, 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)), np.float32)
    er, em = ed(r), ed(m); ol = np.zeros((S[1], S[0], 3), np.uint8); ol[..., 0] = er; ol[..., 1] = ol[..., 2] = em
    out = Image.new("RGB", (S[0] * 2 + 8, S[1] * 2 + 8), (20, 20, 20)); out.paste(r, (0, 0)); out.paste(m, (S[0] + 8, 0)); out.paste(Image.blend(r, m, .5), (0, S[1] + 8)); out.paste(Image.fromarray(ol), (S[0] + 8, S[1] + 8)); out.save(a.out, quality=92)
    print(f"saved {a.out}: real | made, then mixed | outlines (red = only in real, cyan = only in made, white = agree)\nNow count the identity marks yourself. This tool cannot count windows, blades or fingers, or judge a face.")
if __name__ == "__main__": main()
