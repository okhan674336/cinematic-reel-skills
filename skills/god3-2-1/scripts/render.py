#!/usr/bin/env python3
"""Make a photo-real still from a scene file, with code only.
  render.py demo out.png [--size 1080x1350] [--spp 160]
  render.py scene.h out.png --size 540x960 --spp 24 [--exposure 0.3] [--grain 0.5] [--no-clean] [--threads N]
Preview small first (--size 270x338 --spp 8). Prints the time so a long run can be planned.
Needs gcc (or clang) and Python with numpy and Pillow."""
import sys, os, time, argparse, pathlib, subprocess, tempfile, shutil
import numpy as np
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent / "assets" / "render"

def blur(a, r):
    """Fast wide blur: three box passes at quarter size."""
    h, w = a.shape[:2]; s = np.stack([np.asarray(Image.fromarray(a[..., c]).resize((max(1, w // 4), max(1, h // 4)), Image.BOX)) for c in range(3)], -1)
    k = max(1, int(r / 4))
    for _ in range(3):
        for ax in (0, 1):
            p = np.concatenate([np.repeat(np.take(s, [0], ax), k + 1, ax), s, np.repeat(np.take(s, [-1], ax), k, ax)], ax); c = np.cumsum(p, ax, dtype=np.float64); n = s.shape[ax]
            s = ((np.take(c, range(2 * k + 1, 2 * k + 1 + n), ax) - np.take(c, range(0, n), ax)) / (2 * k + 1)).astype(np.float32)
    return np.stack([np.asarray(Image.fromarray(s[..., c]).resize((w, h), Image.BICUBIC)) for c in range(3)], -1)

def clean(col, alb, nrm, passes=3, sig=.55):
    """Remove path tracing noise but keep texture: smooth light only, stop at edges in colour, normal and brightness."""
    lit = np.log1p(col / alb)
    for i in range(passes):
        st = 2 ** i; acc = lit * 1.0; wt = np.ones(lit.shape[:2] + (1,), np.float32); L = lit.mean(2, keepdims=True)
        for dy, dx in [(0, st), (0, -st), (st, 0), (-st, 0), (st, st), (st, -st), (-st, st), (-st, -st)]:
            q = np.roll(lit, (dy, dx), (0, 1)); w = np.exp(-((np.roll(nrm, (dy, dx), (0, 1)) - nrm) ** 2).sum(2, keepdims=True) * 28 - ((np.roll(alb, (dy, dx), (0, 1)) - alb) ** 2).sum(2, keepdims=True) * 60 - np.abs(np.roll(L, (dy, dx), (0, 1)) - L) / (sig * .5 ** i * .35)) * (.75 if dx == 0 or dy == 0 else .5)
            acc += q * w; wt += w
        lit = acc / wt
    return np.expm1(lit) * alb

def finish(c, exposure, grain, seed=1):
    h, w = c.shape[:2]; c = c * 2 ** exposure; m = max(h, w)
    hot = np.maximum(c - 1.6, 0); hot = hot / (1 + hot * .25); c = c + .07 * blur(hot, m * .018) + .03 * blur(hot, m * .06)      # bloom from truly bright parts only
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); r2 = (((xx - w / 2) / m) ** 2 + ((yy - h / 2) / m) ** 2) * 4; c = c * (1 - .20 * r2[..., None])
    x = c * .62; l = x @ np.array([.2126, .7152, .0722], np.float32); x = l[..., None] + (x - l[..., None]) * .94
    y = np.clip((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0, 1)      # filmic curve: soft shoulder and toe
    y = np.where(y <= .0031308, 12.92 * y, 1.055 * np.maximum(y, 1e-6) ** (1 / 2.4) - .055)
    s = max(1, round(m * .0004)); y[..., 0] = np.where(r2 > .35, np.roll(y[..., 0], s, 1), y[..., 0]) if m > 1500 else y[..., 0]
    rng = np.random.default_rng(seed); g = rng.normal(0, 1, (h, w)).astype(np.float32); g = (g + np.roll(g, 1, 0) + np.roll(g, 1, 1)) / 1.7; lum = y.mean(2); y = y + (g * .017 * grain * (1.15 - lum))[..., None]
    return (np.clip(y, 0, 1) * 255 + .5).astype(np.uint8)

def main():
    p = argparse.ArgumentParser(usage=__doc__); p.add_argument("scene"); p.add_argument("out"); p.add_argument("--size", default="540x675"); p.add_argument("--spp", type=int, default=32)
    p.add_argument("--exposure", type=float, default=0); p.add_argument("--grain", type=float, default=1); p.add_argument("--no-clean", action="store_true"); p.add_argument("--threads", type=int, default=os.cpu_count() or 2); p.add_argument("--keep", help="save the raw light so finish can be changed without rendering again"); p.add_argument("--raw", help="reuse a file made with --keep")
    a = p.parse_args(); W, H = map(int, a.size.lower().split("x")); sc = R / "scene_demo.h" if a.scene == "demo" else pathlib.Path(a.scene).resolve()
    if a.raw: d = np.load(a.raw)
    else:
        cc = shutil.which("gcc") or shutil.which("clang")
        if not cc: sys.exit("A C compiler (gcc or clang) is needed.")
        with tempfile.TemporaryDirectory() as t:
            exe, raw = f"{t}/god", f"{t}/o.raw"; r = subprocess.run([cc, "-O3", "-march=native", "-ffast-math", "-pthread", f'-DSCENE="{sc.as_posix()}"', str(R / "render.c"), "-o", exe, "-lm"], capture_output=True, text=True)
            if r.returncode: sys.exit("The scene did not compile:\n" + r.stderr[:3000])
            t0 = time.time(); subprocess.run([exe, str(W), str(H), str(a.spp), str(a.threads), raw], check=True); s = time.time() - t0
            d = np.fromfile(raw, np.float32).reshape(H, W, 9)
        print(f"{s:.0f} s for {W}x{H} at {a.spp} samples. A 1080x1350 picture at 160 samples would take about {s * 1080 * 1350 * 160 / (W * H * a.spp) / 60:.0f} minutes here.")
        if a.keep: np.save(a.keep, d.astype(np.float16) if False else d)
    c = d[..., :3]
    if not a.no_clean: c = clean(c, np.maximum(d[..., 3:6], .01), d[..., 6:9])
    Image.fromarray(finish(c.astype(np.float32), a.exposure, a.grain)).save(a.out); print("saved", a.out)
if __name__ == "__main__": main()
