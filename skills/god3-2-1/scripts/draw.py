#!/usr/bin/env python3
"""Look after a folder of drawn frames while a long drawing runs, and test them. New in god3.2.1, made during the train reel.
  draw.py status DIR TOTAL                 how many are done, which are missing, speed, time left, is it still running
  draw.py test DIR [FROM TO] [--fps 30]    repeats, jumps, one-frame light changes, black frames; TO is not included
  draw.py sheet DIR OUT.jpg [FROM TO] [--step 5] [--cols 12] [--cell 150]
  draw.py crops DIR OUT.jpg "430:300,900,400,400; 1412:200,700,500,500"   pieces at FULL size, frame:x,y,w,h
Frames are pictures with the frame number as name: 00430.jpg. A jump at a planned cut is right; everything else is looked at.
The list only points to places. Needs numpy and Pillow, no ffmpeg."""
import sys, re, time, argparse, pathlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")

def frames(d):
    d = pathlib.Path(d)
    if not d.is_dir(): raise SystemExit(f"{d} is not a folder")
    F = {int(m[1]): p for p in d.iterdir() if (m := re.fullmatch(r"\D*(\d+)\.(jpe?g|png)", p.name, re.I))}
    if not F: raise SystemExit(f"no numbered pictures in {d}")
    return dict(sorted(F.items()))

def runs(L):
    o = []
    for i in L:
        if o and i == o[-1][1] + 1: o[-1][1] = i
        else: o.append([i, i])
    return [f"{a}" if a == b else f"{a} to {b}" for a, b in o]

def status(d, total):
    F = frames(d); miss = [i for i in range(total) if i not in F]; T = sorted(p.stat().st_mtime for p in F.values()); age = time.time() - T[-1]
    near = T[-min(len(T), 40):]; gap = float(np.median(np.diff(near))) if len(near) > 3 else 0
    print(f"{total - len(miss)} of {total} drawn, {len(miss)} missing" + (": " + ", ".join(runs(miss)[:8]) if miss else ""))
    small = np.median([p.stat().st_size for p in F.values()]) * .12; odd = [i for i, p in F.items() if p.stat().st_size < small]
    if odd: print("very small files, perhaps black or cut off:", runs(odd)[:10])
    if not miss: print("All frames are there. Next: draw.py test"); return
    print(f"newest frame {age:.0f} s ago, about {gap:.1f} s a frame, about {len(miss) * gap / 60:.0f} minutes left")
    if gap and age > max(60, 8 * gap): print("LOOK  nothing new for a long time: the drawing has probably stopped. Check that no other drawing runs, then start it again; finished frames stay.")

def small(p):
    im = Image.open(p); im.draft("RGB", (270, 480)); im = im.convert("RGB"); w = 54; return np.asarray(im.resize((w, max(2, round(w * im.height / im.width)))), np.float32)

def test(d, a, b, fps):
    F = frames(d); L = [i for i in F if (a is None or i >= a) and (b is None or i < b)]
    with ThreadPoolExecutor(4) as ex: S = dict(zip(L, ex.map(lambda i: small(F[i]), L)))
    gap = [i for i in range(L[0], L[-1] + 1) if i not in S]; dif = [(i, float(np.abs(S[i] - S[i - 1]).mean())) for i in L if i - 1 in S]; br = {i: float(S[i].mean()) for i in L}
    at = lambda i: f"{i} ({i / fps:.2f} s)"; jump = []
    for k, (i, x) in enumerate(dif):
        N = [dif[j][1] for j in (k - 2, k - 1, k + 1, k + 2) if 0 <= j < len(dif)]; n = float(np.median(N)) if N else 0
        if x > 6 and x > 2.6 * n + 2: jump.append(at(i))
    same = [i for i, x in dif if x < .05]; light = [at(i) for i in L[1:-1] if i - 1 in br and i + 1 in br and (br[i] - br[i - 1]) * (br[i] - br[i + 1]) > 9]; black = [i for i in L if br[i] < 3]
    print(f"{len(L)} frames tested")
    for name, x, tip in (("missing", runs(gap), "draw them"), ("black", runs(black), "draw again"), ("repeated", runs(same), "a planned freeze still has small life; otherwise a fault"), ("jumps", jump, "right only at a planned cut"), ("light changes in one frame", light, "lamp or sparks, or a fault?")):
        print(("LOOK  " if x else "ok    ") + f"{name}: " + (", ".join(x[:24]) + (" ..." if len(x) > 24 else "") + f"   [{tip}]" if x else "none"))

def font(n):
    try: return ImageFont.load_default(n)
    except TypeError: return ImageFont.load_default()

def label(D, x, y, t, n=18): D.text((x + 5, y + 3), t, fill=(255, 235, 0), font=font(n), stroke_width=2, stroke_fill=(0, 0, 0))

def sheet(d, out, a, b, step, cols, cell, fps):
    F = frames(d); L = [i for i in F if (a is None or i >= a) and (b is None or i < b)]; L = [i for k, i in enumerate(L) if k % step == 0]
    im = Image.open(F[L[0]]); h = round(cell * im.height / im.width); S = Image.new("RGB", (cols * cell, -(-len(L) // cols) * h)); D = ImageDraw.Draw(S)
    for k, i in enumerate(L):
        im = Image.open(F[i]); im.draft("RGB", (cell * 2, h * 2)); S.paste(im.convert("RGB").resize((cell, h), Image.LANCZOS), (k % cols * cell, k // cols * h)); label(D, k % cols * cell, k // cols * h, f"{i} {i / fps:.2f}", 13)
    S.save(out, quality=88); print(len(L), "frames ->", out)

def crops(d, out, spec):
    F = frames(d); C = []
    for s in filter(None, (x.strip() for x in spec.split(";"))):
        m = re.fullmatch(r"(\d+)\s*:\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", s)
        if not m: raise SystemExit(f"cannot read '{s}'. Write frame:x,y,w,h")
        i, x, y, w, h = map(int, m.groups())
        if i not in F: raise SystemExit(f"frame {i} is not drawn yet")
        im = Image.open(F[i]).convert("RGB"); C.append((i, im.crop((x, y, x + w, y + h)), im.width))
    W = max(c[1].width for c in C); H = max(c[1].height for c in C); cols = max(1, min(len(C), 2000 // (W + 6))); S = Image.new("RGB", (cols * (W + 6), -(-len(C) // cols) * (H + 6)), (20, 20, 20)); D = ImageDraw.Draw(S)
    for k, (i, c, _) in enumerate(C): S.paste(c, (k % cols * (W + 6), k // cols * (H + 6))); label(D, k % cols * (W + 6), k // cols * (H + 6), str(i), 20)
    S.save(out, quality=94); wide = {c[2] for c in C}; print(len(C), "pieces at full size ->", out)
    if min(wide) < 1080: print(f"LOOK  frames are {min(wide)} wide. Thin lines, grain, sparks and skin faults show only at the final size of 1080.")

def main():
    p = argparse.ArgumentParser(usage=__doc__); p.add_argument("do", choices=["status", "test", "sheet", "crops"]); p.add_argument("dir"); p.add_argument("rest", nargs="*")
    for n, v in (("fps", 30), ("step", 5), ("cols", 12), ("cell", 150)): p.add_argument("--" + n, type=int, default=v)
    o = p.parse_args(); r = o.rest; num = lambda L: [int(x) for x in L] + [None] * (2 - len(L))
    if o.do == "status":
        if len(r) != 1: raise SystemExit("usage: draw.py status DIR TOTAL")
        status(o.dir, int(r[0]))
    elif o.do == "test": test(o.dir, *num(r)[:2], o.fps)
    elif not r: raise SystemExit(f"usage: draw.py {o.do} DIR OUT.jpg ...")
    elif o.do == "sheet": sheet(o.dir, r[0], *num(r[1:])[:2], o.step, o.cols, o.cell, o.fps)
    else: crops(o.dir, r[0], " ".join(r[1:]))
if __name__ == "__main__": main()
