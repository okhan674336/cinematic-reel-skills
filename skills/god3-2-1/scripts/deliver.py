#!/usr/bin/env python3
"""Join drawn frames with the sound, and make a copy that reaches his phone. New in god3.2.1. Needs ffmpeg.
  deliver.py join FRAMEDIR SOUND.wav OUT.mp4 --frames 1789 [--fps 30] [--crf 19]     the file to post, -14 LUFS
  deliver.py phone FILM.mp4 OUT.mp4 [--mb 28]     copy under 28 MB for watching; the app sends at most 30 MB
Frames are named 00000.jpg, 00001.jpg ... Nothing is joined while one is missing. An existing file is never overwritten: give a new name."""
import sys, re, json, argparse, pathlib, subprocess as sp, tempfile
sys.stdout.reconfigure(encoding="utf-8")
def run(c, **k):
    r = sp.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace", **k)
    if r.returncode: raise SystemExit("STOP  " + (r.stderr.strip()[-700:] or "ffmpeg failed"))
    return r

def join(o):
    d = pathlib.Path(o.a); gap = [i for i in range(o.frames) if not (d / f"{i:05d}.jpg").is_file()]
    if gap: raise SystemExit(f"STOP  {len(gap)} frames missing, the first is {gap[0]}. See draw.py status")
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-i", o.b, "-af", "loudnorm=I=-14:TP=-2:LRA=11:print_format=json", "-f", "null", "-"]).stderr; m = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', e)[-1])
    af = "loudnorm=I=-14:TP=-2:LRA=11:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}:linear=true,aresample=48000".format(**m)
    run(["ffmpeg", "-n", "-v", "error", "-framerate", str(o.fps), "-i", str(d / "%05d.jpg"), "-i", o.b, "-frames:v", str(o.frames), "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", str(o.crf), "-preset", "veryfast", "-maxrate", "15M", "-bufsize", "25M", "-profile:v", "high", "-g", str(o.fps * 2), "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-af", af, "-t", f"{o.frames / o.fps:.3f}", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", o.out])
    print(o.out, f"{pathlib.Path(o.out).stat().st_size / 1e6:.1f} MB. Next: check.py {pathlib.Path(o.out).name} --reel, then deliver.py phone")

def phone(o):
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", o.a]).stdout); k = int(o.mb * 8e6 / dur * .965 - 128e3)
    if k < 6e5: print("LOOK  the film is long for this size; the picture will be soft")
    with tempfile.TemporaryDirectory() as t:
        c = ["ffmpeg", "-n", "-v", "error", "-i", str(pathlib.Path(o.a).resolve()), "-c:v", "libx264", "-preset", "fast", "-b:v", str(k), "-passlogfile", str(pathlib.Path(t) / "p"), "-pix_fmt", "yuv420p"]
        run(c + ["-pass", "1", "-an", "-f", "mp4", str(pathlib.Path(t) / "x.mp4")]); run(c + ["-pass", "2", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(pathlib.Path(o.b).resolve())])
    s = pathlib.Path(o.b).stat().st_size / 1e6; print(("ok    " if s <= 30 else "STOP  ") + f"{o.b} {s:.1f} MB. For watching only; the big file is the one to post")

if __name__ == "__main__":
    p = argparse.ArgumentParser(usage=__doc__); p.add_argument("do", choices=["join", "phone"]); p.add_argument("a"); p.add_argument("b"); p.add_argument("out", nargs="?"); p.add_argument("--frames", type=int); p.add_argument("--fps", type=int, default=30); p.add_argument("--crf", type=int, default=19); p.add_argument("--mb", type=float, default=28); o = p.parse_args(); t = o.out if o.do == "join" else o.b
    if o.do == "join" and not (o.out and o.frames): raise SystemExit("usage: deliver.py join FRAMEDIR SOUND.wav OUT.mp4 --frames N")
    if pathlib.Path(t).exists(): raise SystemExit(f"STOP  {t} exists already. Give a new name; finished work is not overwritten.")
    (join if o.do == "join" else phone)(o)
