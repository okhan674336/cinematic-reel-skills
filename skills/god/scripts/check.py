#!/usr/bin/env python3
"""Measure a finished picture or video.
  check.py picture.png          contrast, crushed shadow, burned highlight, colour strength, sharpness, thumb.jpg
  check.py film.mp4 [--reel]    also black, frozen, silent parts, loudness, size, frame rate, colour tags, sheet.jpg
STOP = fix before delivery. LOOK = judge by eye. Numbers never replace looking at the picture.
Needs Pillow and numpy; video also needs ffmpeg and ffprobe."""
import sys, subprocess, json, re, pathlib, tempfile
import numpy as np
from PIL import Image, ImageFilter
sys.stdout.reconfigure(encoding="utf-8")
bad = 0
def say(k, name, val, tip=""):
    global bad; bad += k == "STOP"; print(f"{k:5}{name:22}{val}" + (f"   {tip}" if tip and k != "ok" else ""))

def picture(im, label=""):
    im = im.convert("RGB"); s = im.copy(); s.thumbnail((720, 720)); a = np.asarray(s, np.float32) / 255
    y = a @ [.2126, .7152, .0722]; mx, mn = a.max(2), a.min(2)
    black, white = (y < .012).mean() * 100, (mn > .985).mean() * 100
    p5, p50, p95 = np.percentile(y, [5, 50, 95]); sat = ((mx - mn) / (mx + 1e-4))[y > .08]
    vivid = (sat > .92).mean() * 100 if sat.size else 0
    glare = (np.asarray(Image.fromarray((y * 255).astype("uint8")).filter(ImageFilter.BoxBlur(18)), np.float32) / 255 > .93).mean() * 100
    g = np.asarray(im.convert("L"), np.float32); lap = np.abs(4*g[1:-1,1:-1]-g[:-2,1:-1]-g[2:,1:-1]-g[1:-1,:-2]-g[1:-1,2:]); sharp = np.percentile(lap, 98)
    # empty = share of tiles with almost no detail
    h, w = y.shape; t = 40; tiles = [y[i:i+t, j:j+t].std() for i in range(0, h - t, t) for j in range(0, w - t, t)]; empty = np.mean(np.array(tiles) < .006) * 100
    if label: print(label)
    say("LOOK" if black > 12 else "ok", "dead black", f"{black:.1f}% of frame", "shadows may have lost all shape; space and night can be higher")
    say("STOP" if white > 6 else "LOOK" if white > 1.5 else "ok", "burned white", f"{white:.1f}%", "lower the light or soften the highlight curve")
    say("LOOK" if glare > 4 else "ok", "glare areas", f"{glare:.1f}%", "large bright areas tire the eyes")
    say("LOOK" if p95 - p5 < .35 else "ok", "contrast", f"{p95-p5:.2f} (dark {p5:.2f}, middle {p50:.2f}, bright {p95:.2f})", "looks flat; deepen shadow or shape the key light")
    say("LOOK" if vivid > 18 else "ok", "over-strong colour", f"{vivid:.1f}%", "real surfaces are more muted")
    say("LOOK" if sharp < 6 else "ok", "fine detail", f"{sharp:.0f}", "soft or empty; check focus and texture")
    say("LOOK" if empty > 35 else "ok", "empty tiles", f"{empty:.0f}%", "is the background filled, or is this a planned empty space?")

def run(*c): return subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace")

def video(p, reel):
    m = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", p).stdout or "{}")
    v = next((s for s in m.get("streams", []) if s["codec_type"] == "video"), None); au = next((s for s in m.get("streams", []) if s["codec_type"] == "audio"), None)
    if not v: say("STOP", "file", "no picture track"); return
    n, d = map(int, v["r_frame_rate"].split("/")); fps = n / d; dur = float(m["format"]["duration"])
    say("STOP" if reel and (v["width"], v["height"]) != (1080, 1920) else "ok", "size", f"{v['width']} x {v['height']}", "a reel is 1080 x 1920")
    say("ok" if v["r_frame_rate"] == v["avg_frame_rate"] else "LOOK", "frame rate", f"{fps:.3f}", "changing frame rate; make it constant")
    say("ok" if v.get("pix_fmt") == "yuv420p" else "LOOK", "pixel format", v.get("pix_fmt", "?"), "use yuv420p for phones")
    say("ok" if v.get("color_space") == "bt709" else "LOOK", "colour tag", v.get("color_space", "missing"), "tag the file as bt709")
    say("LOOK" if reel and dur > 60 else "ok", "length", f"{dur:.2f} s")
    e = run("ffmpeg", "-hide_banner", "-i", p, "-vf", "blackdetect=d=0.1:pix_th=0.06,freezedetect=n=0.0008:d=0.7", "-an", "-f", "null", "-").stderr
    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e); fz = re.findall(r"freeze_start: ([\d.]+)", e)
    say("LOOK" if bl else "ok", "black parts", ", ".join(f"{a}-{b}s" for a, b in bl) or "none", "planned fades are fine")
    say("LOOK" if fz else "ok", "frozen parts", ", ".join(x + "s" for x in fz) or "none", "a still picture needs small movement")
    if not au: say("STOP", "sound", "no sound track")
    else:
        e = run("ffmpeg", "-hide_banner", "-i", p, "-vn", "-af", "ebur128=peak=true,silencedetect=n=-50dB:d=1.2", "-f", "null", "-").stderr
        s = e[e.rfind("Summary:"):]; I = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", s); pk = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", s)
        I, pk = float(I[1]) if I else -99, float(pk[1]) if pk else -99
        say("STOP" if I < -40 else "LOOK" if not -15.5 <= I <= -12.5 else "ok", "loudness", f"{I} LUFS", "online target is -14")
        say("STOP" if pk > 0 else "LOOK" if pk > -.9 else "ok", "true peak", f"{pk} dBTP", "keep at or below -1")
        si = re.findall(r"silence_start: (-?[\d.]+)", e); say("LOOK" if si else "ok", "silence", ", ".join(x + "s" for x in si) or "none", "is it planned?")
        say("ok" if au.get("sample_rate") == "48000" else "LOOK", "sample rate", au.get("sample_rate"), "use 48000")
    with tempfile.TemporaryDirectory() as t:
        ts = [0] + [dur * k / 12 for k in range(1, 12)]; fr = []
        for i, x in enumerate(ts):
            f = f"{t}/{i}.png"; run("ffmpeg", "-v", "error", "-y", "-ss", f"{x:.3f}", "-i", p, "-frames:v", "1", f)
            if pathlib.Path(f).exists(): fr.append((x, Image.open(f).convert("RGB")))
        if not fr: say("STOP", "frames", "cannot be read"); return
        w = 300; h = round(w * fr[0][1].height / fr[0][1].width); sh = Image.new("RGB", (w * 6, h * 2))
        for i, (x, f) in enumerate(fr): sh.paste(f.resize((w, h)), (i % 6 * w, i // 6 * h))
        o = pathlib.Path(p).with_name(pathlib.Path(p).stem + "_sheet.jpg"); sh.save(o, quality=90)
        for x, f in (fr[0], fr[len(fr) // 2]): picture(f, f"\nframe at {x:.1f} s")
        print("\nlook at:", o)

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--reel"]
    if not a or not pathlib.Path(a[0]).exists(): print(__doc__); sys.exit(1)
    if pathlib.Path(a[0]).suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".bmp"):
        im = Image.open(a[0]); print(im.size); picture(im); t = im.convert("RGB"); t.thumbnail((160, 160)); o = pathlib.Path(a[0]).with_name(pathlib.Path(a[0]).stem + "_thumb.jpg"); t.save(o); print("does it read this small?", o)
    else: video(a[0], "--reel" in sys.argv)
    print(f"\n{bad} STOP" if bad else "\nNo STOP. Now look at it yourself, at full size."); sys.exit(1 if bad else 0)
