#!/usr/bin/env python3
"""See and test every frame of a film.
  frames.py film.mp4 [--dir OUT]                      sheets with every frame, and a list of cuts, jumps, flicker, repeats
  frames.py film.mp4 --from 120 --to 150 --big        larger pictures of a run of frames
  frames.py film.mp4 --from 120 --to 150 --zoom X,Y,W,H   one area enlarged (pixels of the film)
Frame numbers start at 0. Look at every sheet; the list only points to likely places. Needs ffmpeg, numpy, Pillow."""
import sys, subprocess, json, argparse, pathlib
import numpy as np
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding="utf-8")

def main():
    p = argparse.ArgumentParser(usage=__doc__); p.add_argument("film"); p.add_argument("--dir"); p.add_argument("--from", dest="a", type=int, default=0); p.add_argument("--to", dest="b", type=int); p.add_argument("--big", action="store_true"); p.add_argument("--zoom"); o = p.parse_args()
    f = pathlib.Path(o.film); v = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", str(f)], capture_output=True, text=True).stdout)["streams"][0]
    n, d = map(int, v["r_frame_rate"].split("/")); fps = n / d; W, H = v["width"], v["height"]; D = pathlib.Path(o.dir or f.with_name(f.stem + "_frames")); D.mkdir(parents=True, exist_ok=True)
    zoom = list(map(int, o.zoom.split(","))) if o.zoom else None; cw, ch = (zoom[2], zoom[3]) if zoom else (W, H)
    long = 420 if zoom or o.big else 200; k = long / max(cw, ch); tw, th = max(2, round(cw * k)), max(2, round(ch * k))
    vf = f"select='gte(n,{o.a})" + (f"*lte(n,{o.b})" if o.b is not None else "") + "'," + (f"crop={cw}:{ch}:{zoom[0]}:{zoom[1]}," if zoom else "") + f"scale={tw}:{th}:flags=area"
    P = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(f), "-vf", vf, "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    cols = max(1, 1680 // (tw + 4)); rows = max(1, 1500 // (th + 18)); per = cols * rows; sheet = None; i = 0; ns = 0; prev = None; dif = []; lum = []; names = []
    tag = f"zoom_{o.a}-{o.b}_" + "x".join(map(str, zoom)) if zoom else f"big_{o.a}-{o.b}" if o.big else f"run_{o.a}-{o.b}" if o.a or o.b is not None else "sheet"
    def save():
        nonlocal ns; q = D / f"{tag}_{ns:03d}.jpg"; sheet.save(q, quality=88); names.append(q); ns += 1
    while True:
        b = P.stdout.read(tw * th * 3)
        if len(b) < tw * th * 3: break
        a = np.frombuffer(b, np.uint8).reshape(th, tw, 3); s = i % per
        if s == 0:
            if sheet: save()
            sheet = Image.new("RGB", (cols * (tw + 4), rows * (th + 18)), (18, 18, 18)); dr = ImageDraw.Draw(sheet)
        x, y = s % cols * (tw + 4), s // cols * (th + 18); sheet.paste(Image.fromarray(a), (x, y + 14)); dr.text((x + 2, y + 1), f"{o.a + i}  {(o.a + i) / fps:.2f}s", fill=(255, 220, 120))
        g = a.astype(np.float32).mean(2); lum.append(g.mean()); dif.append(0 if prev is None else np.abs(g - prev).mean()); prev = g; i += 1
    if not i: sys.exit("No frames in that range.")
    save(); dif, lum = np.array(dif), np.array(lum); print(f"{i} frames, {len(names)} sheets in {D}")
    if zoom or i < 4: return
    F = lambda L: ", ".join(f"{o.a + int(x)} ({(o.a + int(x)) / fps:.2f}s)" for x in L[:40]) or "none"
    med = np.array([np.median(np.r_[dif[max(1, j - 6):j], dif[j + 1:j + 7]]) if i > 2 else 0 for j in range(i)])
    cut = [j for j in range(1, i) if dif[j] > max(9, 4 * med[j] + 4)]; near = set(c + e for c in cut for e in (-1, 0, 1))
    jump = [j for j in range(2, i - 1) if j not in near and dif[j] > max(1.6, 2.6 * med[j] + .5)]
    rep = [j for j in range(1, i) if dif[j] < .012 and med[j] > .25]
    flick = [j for j in range(1, i - 1) if j not in near and (lum[j] - lum[j - 1]) * (lum[j] - lum[j + 1]) > 0 and min(abs(lum[j] - lum[j - 1]), abs(lum[j] - lum[j + 1])) > 2.2]
    one = [j for j in range(1, i - 1) if j in cut and j + 1 in cut]
    print("cuts            :", F(cut)); print("single odd frame:", F(one), "  STOP unless planned" if one else ""); print("sudden jumps    :", F(jump), "  something may pop or slide" if jump else ""); print("repeated frames :", F(rep), "  movement stutters" if rep else ""); print("flicker         :", F(flick), "  light or texture blinks" if flick else "")
    print("Now open every sheet and look. Enlarge hands, text and contacts with --zoom.")
if __name__ == "__main__": main()
