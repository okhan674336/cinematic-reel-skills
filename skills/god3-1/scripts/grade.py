#!/usr/bin/env python3
"""Colour grading for reels and Shorts, shot by shot.
  grade.py measure film.mp4                                levels and colour of every shot, and jumps between neighbours
  grade.py looks   film.mp4|picture [--at S] [--out f.jpg]  one frame in every look
  grade.py plan    film.mp4 [--look signature] [--strength .55] [--out grade.csv]
  grade.py apply   film.mp4 grade.csv out.mp4 [--crf 15] [--grain 2]
  grade.py phone   film.mp4|picture [--at S] [--out f.jpg]  small, in sunlight, night mode, grey
  grade.py cube    LOOK [--strength .6] out.cube            the look as a LUT for other editors
LOOKS: natural signature industrial golden night space history medical underwater monsoon none
Needs ffmpeg, numpy, Pillow. Grade the picture before captions are added."""
import sys, csv, json, argparse, pathlib, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding="utf-8")
#            contrast  sat   black  white  shadow tint (r,g,b)     highlight tint          mid
LOOKS = dict(none      =(1.00, 1.00, 0,     1.00, (0, 0, 0),              (0, 0, 0),              0),
             natural   =(1.06, 1.00, .010,  .970, (0, 0, .004),           (.006, .002, -.004),    0),
             signature =(1.28, 1.02, .012,  .940, (-.016, -.002, .020),   (.024, .006, -.022),    .010),
             industrial=(1.26, .84,  .014,  .930, (-.020, .002, .024),    (.030, .010, -.026),    0),
             golden    =(1.12, 1.04, .018,  .940, (.014, .002, -.012),    (.044, .016, -.044),    .012),
             night     =(1.14, .86,  .016,  .930, (-.022, -.002, .032),   (.022, .006, -.016),    .018),
             space     =(1.36, .82,  .004,  .950, (-.004, 0, .006),       (-.008, 0, .010),       -.010),
             history   =(.96,  .78,  .036,  .930, (.018, .006, -.012),    (.030, .016, -.030),    0),
             medical   =(1.06, .92,  .016,  .950, (-.010, .004, .012),    (0, .002, .002),        .012),
             underwater=(.98,  .90,  .022,  .920, (-.036, .008, .026),    (-.030, .014, .018),    0),
             monsoon   =(1.10, .82,  .018,  .915, (-.014, .010, .002),    (-.010, .004, .002),    0))

def ss(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def luma(c): return c @ np.array([.2126, .7152, .0722])

def tone(x, k):
    """S-curve round .42 that never clips: contrast comes from shadow and middle, not from burnt white."""
    p = .42; x = np.clip(x, 0, 1); lo, hi = p * (x / p) ** k, 1 - (1 - p) * ((1 - x) / (1 - p)) ** (1 + (k - 1) * .55)
    return np.where(x < p, lo, hi)

def grade(c, look="none", strength=.55, exposure=0., contrast=1., warm=0., tint=0., sat=1., black=0.):
    """c: display RGB 0..1. Order: exposure, balance, contrast, colour strength, look, soft ends. Skin is protected."""
    c = np.clip(np.asarray(c, np.float64), 0, 1); lin = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    y0 = luma(lin)[..., None]; lin = lin * 2. ** exposure * np.array([1 + .22 * warm + .10 * tint, 1 - .02 * warm - .10 * tint, 1 - .24 * warm + .08 * tint])
    y1 = luma(lin)[..., None]; lin = lin * (y0 * 2. ** exposure / np.maximum(y1, 1e-6))              # balance changes colour, not brightness
    top = lin.max(-1, keepdims=True); lin = np.where(top > .8, lin * (.8 + .2 * (1 - np.exp(-(top - .8) / .2))) / np.maximum(top, 1e-6), lin)
    x = np.where(lin <= .0031308, 12.92 * lin, 1.055 * np.maximum(lin, 1e-9) ** (1 / 2.4) - .055)
    x = np.clip((x - black) / (1 - black), 0, 1)
    k, s, bl, wh, sh, hi, mid = LOOKS[look]
    k, s, m = 1 + (k - 1) * strength, 1 + (s - 1) * strength, mid * strength
    y = luma(x)[..., None]; y2 = tone(y, contrast * k) + m * 4 * y * (1 - y); f = np.maximum(y2, 1e-4) / np.maximum(y, 1e-4); x = y2 + (x * f - y2) * np.clip(f, .3, 3) ** -.35      # contrast must not also raise colour strength
    mx, mn = x.max(-1, keepdims=True), x.min(-1, keepdims=True); ch = mx - mn; q = sat * s
    x = y2 + (x - y2) * np.where(q > 1, 1 + (q - 1) * (1 - ss(.25, .7, ch)), q)                          # strong colours are not pushed further
    r, g, b = x[..., 0:1], x[..., 1:2], x[..., 2:3]; hue = np.degrees(np.arctan2(np.sqrt(3) * (g - b), 2 * r - g - b)); sk = ss(0, 12, hue) * (1 - ss(38, 55, hue)) * ss(.04, .10, ch) * (1 - ss(.50, .68, ch))
    split = np.array(sh) * (1 - ss(.10, .55, y2)) * ss(0, .10, y2) + np.array(hi) * ss(.45, .9, y2)
    x = x + split * 3.0 * strength * (1 - .6 * sk)
    x = (bl * strength) + x * (1 - bl * strength); lim = 1 - (1 - wh) * strength; t = lim - .16; top = x.max(-1, keepdims=True)
    return np.clip(np.where(top > t, x * (t + (lim - t) * (1 - np.exp(-(top - t) / (lim - t)))) / np.maximum(top, 1e-6), x), 0, 1)

def cube(path, n=33, **k):
    v = np.linspace(0, 1, n); b, g, r = np.meshgrid(v, v, v, indexing="ij"); o = grade(np.stack([r, g, b], -1), **k).reshape(-1, 3)
    pathlib.Path(path).write_text(f'TITLE "god {k.get("look")}"\nLUT_3D_SIZE {n}\n' + "\n".join("%.6f %.6f %.6f" % tuple(p) for p in o) + "\n")

def info(f):
    v = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,color_space,color_transfer:format=duration", "-of", "json", str(f)], capture_output=True, text=True).stdout)
    s = v["streams"][0]; a, b = map(int, s["r_frame_rate"].split("/")); return s["width"], s["height"], a / b, float(v.get("format", {}).get("duration", 0)), s

def frame(f, at):
    if pathlib.Path(f).suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"): return Image.open(f).convert("RGB")
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(f), "-frames:v", "1", "-vf", "scale=in_color_matrix=bt709", f"{t}/a.png"], check=True); return Image.open(f"{t}/a.png").convert("RGB")

def stats(x):
    """Levels of a list of pixels (0..1). The greyest part tells the colour balance."""
    y = luma(x); mid = (y > .12) & (y < .85); z = x[mid] if mid.sum() > 50 else x; ch = x.max(1) - x.min(1); cz = z.max(1) - z.min(1); g = z[cz <= np.percentile(cz, 40)]
    return dict(avg=y.mean() * 100, p2=np.percentile(y, 2) * 100, p98=np.percentile(y, 98) * 100, con=(np.percentile(y, 90) - np.percentile(y, 10)) * 100, sat=(ch / (x.max(1) + .05)).mean() * 100, warm=float((g[:, 0] - g[:, 2]).mean() * 100), tint=float(((g[:, 0] + g[:, 2]) / 2 - g[:, 1]).mean() * 100), white=float((x.min(1) > .95).mean() * 100))

def row_args(r):
    return dict(look=r["look"] or "none", strength=float(r["strength"] or 0), **{q: float(r.get(q) or d) for q, d in dict(exposure=0, contrast=1, warm=0, tint=0, sat=1, black=0).items()})

def write_plan(S, out, look, strength, hero=None):
    """One line a shot. Careful first values toward the hero shot; very different shots are left alone."""
    guess = hero is None
    if guess: m = np.median([s["avg"] for s in S]); hero = min(range(len(S)), key=lambda i: abs(S[i]["avg"] - m) - .3 * S[i]["con"])
    H = S[hero]; print(f"\nhero shot: {hero + 1}" + ("  (a guess: write hero in the note of another shot and plan again)" if guess else ""))
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow("start end exposure black contrast warm tint sat look strength note".split())
        for i, s in enumerate(S):
            far = abs(s["avg"] - H["avg"]) > 16 or abs(s["warm"] - H["warm"]) > 22; k = 0 if i == hero or far else .7
            ex = float(np.clip(np.log2((H["avg"] / 100) ** 2.2 / max(s["avg"] / 100, .02) ** 2.2) * k, -.6, .6)); co = float(np.clip((H["con"] / max(s["con"], 8)) ** (.5 * k), .9, 1.12)); wa = float(np.clip((H["warm"] - s["warm"]) / 100 * 8 * k, -.5, .5)); ti = float(np.clip((H["tint"] - s["tint"]) / 100 * 15 * k, -.4, .4)); sa = float(np.clip((H["sat"] / max(s["sat"], 5)) ** (.4 * k), .88, 1.1)); bl = float(np.clip((s["p2"] - 7) / 100 * .7, 0, .08))
            w.writerow([f"{s['a']:.4f}", f"{s['b']:.4f}", f"{ex:.2f}", f"{bl:.3f}", f"{co:.2f}", f"{wa:.2f}", f"{ti:.2f}", f"{sa:.2f}", look, strength, "hero" if i == hero else "different place or light: set by eye" if far else ""])
    print("saved", out, " Look at each shot and change it by hand before applying.")

def shots(f):
    W, H, fps, dur, _ = info(f); w = 96; h = max(2, round(H * w / W)); P = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(f), "-vf", f"scale={w}:{h}:in_color_matrix=bt709:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    A = []
    while len(b := P.stdout.read(w * h * 3)) == w * h * 3: A.append(np.frombuffer(b, np.uint8).reshape(h, w, 3))
    if not A: sys.exit("No picture could be read.")
    A = np.stack(A).astype(np.float32) / 255; d = np.r_[0, np.abs(A[1:] - A[:-1]).mean((1, 2, 3)) * 100]; cut = [0]
    for i in range(1, len(A)):
        near = np.median(np.r_[d[max(1, i - 6):i], d[i + 1:i + 7]]) if len(A) > 3 else 0
        if d[i] > max(3.5, 4 * near + 2) and i - cut[-1] >= 4: cut.append(i)
    out = []
    for a, b in zip(cut, cut[1:] + [len(A)]):
        x = A[a + (b - a) // 6: max(a + (b - a) // 6 + 1, b - (b - a) // 6)][:: max(1, (b - a) // 8)].reshape(-1, 3); out.append(dict(a=a / fps, b=b / fps, **stats(x)))
    return out

def table(S):
    print("shot  start-end s     average  black  white  contrast  strength  warm   pink   notes")
    for i, s in enumerate(S):
        n = []
        if s["white"] > 2: n.append(f"white area {s['white']:.0f}%, may hurt eyes")
        if s["p2"] < 1 and s["avg"] > 25: n.append("blacks crushed")
        if s["p2"] > 14: n.append("washed blacks")
        if s["con"] < 25: n.append("flat")
        if s["sat"] > 62: n.append("colour very strong")
        if s["avg"] < 18: n.append("dark on a phone")
        if i:
            p = S[i - 1]; e = abs(s["avg"] - p["avg"]); w = abs(s["warm"] - p["warm"])
            if e > 5: n.append(f"brightness jump {e:.0f}")
            if w > 7: n.append(f"colour jump {w:.0f}")
        print(f"{i + 1:>3}  {s['a']:6.2f}-{s['b']:6.2f}   {s['avg']:6.0f} {s['p2']:6.0f} {s['p98']:6.0f} {s['con']:8.0f} {s['sat']:9.0f} {s['warm']:+7.0f} {s['tint']:+6.0f}   {'; '.join(n)}")
    print("\nA jump is a fault only inside one scene. A cut to another place may jump on purpose.")

def sheet(cells, cols, out, w=300):
    h = round(w * cells[0][1].height / cells[0][1].width); r = -(-len(cells) // cols); o = Image.new("RGB", (cols * (w + 6), r * (h + 22)), (24, 24, 24)); d = ImageDraw.Draw(o)
    for i, (t, m) in enumerate(cells): x, y = i % cols * (w + 6), i // cols * (h + 22); o.paste(m.resize((w, h), Image.LANCZOS), (x, y + 18)); d.text((x + 4, y + 4), t, fill=(255, 220, 130))
    o.save(out, quality=92); print("saved", out)

def main():
    p = argparse.ArgumentParser(usage=__doc__); p.add_argument("cmd", choices="measure looks plan apply phone cube".split()); p.add_argument("a"); p.add_argument("rest", nargs="*")
    p.add_argument("--at", type=float, default=0); p.add_argument("--out"); p.add_argument("--look", default="signature", choices=list(LOOKS)); p.add_argument("--strength", type=float, default=.55); p.add_argument("--crf", type=int, default=15); p.add_argument("--grain", type=float, default=2); o = p.parse_args()
    if o.cmd in ("measure", "plan", "apply"):
        s = info(o.a)[4]
        if s.get("color_transfer") in ("smpte2084", "arib-std-b67"): sys.exit("This is an HDR file. Convert it to normal BT.709 first, or colours will be wrong.")
    if o.cmd == "measure": table(shots(o.a))
    elif o.cmd == "looks":
        im = frame(o.a, o.at); im.thumbnail((640, 640)); c = np.asarray(im) / 255.; sheet([(k if k != "none" else "original", Image.fromarray((grade(c, k, o.strength) * 255 + .5).astype(np.uint8))) for k in LOOKS], 6, o.out or "looks.jpg", 250)
    elif o.cmd == "phone":
        im = frame(o.a, o.at); im.thumbnail((640, 640)); c = np.asarray(im) / 255.; I = lambda x: Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8)); y = luma(c)[..., None]
        sm = Image.new("RGB", im.size, (24, 24, 24)); t = im.copy(); t.thumbnail((im.width // 4, im.height // 4)); sm.paste(t, ((im.width - t.width) // 2, (im.height - t.height) // 2))
        sheet([("normal", im), ("in sunlight", I(.20 + .80 * (c * .80))), ("night mode, dim", I(c * [.62, .50, .34])), ("grey: does the subject stand out?", I(np.repeat(y, 3, -1))), ("thumb size", sm)], 5, o.out or "phone.jpg", 280)
        print("These are only imitations. A person must still look on a real phone.")
    elif o.cmd == "cube": cube(o.rest[0] if o.rest else o.a + ".cube", look=o.a, strength=o.strength); print("saved. For normal BT.709 video, not for log footage.")
    elif o.cmd == "plan":
        S = shots(o.a); table(S); out = pathlib.Path(o.out or "grade.csv"); hero = None
        if out.exists():
            old = [r for r in csv.DictReader(open(out, encoding="utf-8"))]; hero = next((i for i, r in enumerate(old) if "hero" in (r.get("note") or "").lower() and i < len(S)), None); out.replace(out.with_suffix(".old.csv"))
        write_plan(S, out, o.look, o.strength, hero)
    elif o.cmd == "apply":
        R = list(csv.DictReader(open(o.rest[0], encoding="utf-8"))); out = o.rest[1]; F = info(o.a)[2]
        if pathlib.Path(out).resolve() == pathlib.Path(o.a).resolve(): sys.exit("Choose another name. The original is never overwritten.")
        with tempfile.TemporaryDirectory() as t:
            ch = []; made = {}
            for r in R:
                k = row_args(r); key = tuple(k.values())
                if key not in made: made[key] = f"g{len(made)}.cube"; cube(f"{t}/{made[key]}", **k)
                a, b = float(r["start"]) - .4 / F, float(r["end"]) - .4 / F; ch.append(f"lut3d=file={made[key]}:interp=tetrahedral:enable='gte(t,{a:.5f})*lt(t,{b:.5f})'")
            vf = "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=gbrp10le," + ",".join(ch) + (f",scale=out_color_matrix=bt709:out_range=tv,format=yuv420p10le,noise=c0s={o.grain * 4:.0f}:c0f=t" if o.grain else ",scale=out_color_matrix=bt709:out_range=tv") + ",format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pathlib.Path(o.a).resolve()), "-vf", vf, "-map", "0:v:0", "-map", "0:a?", "-c:v", "libx264", "-profile:v", "high", "-crf", str(o.crf), "-preset", "slow", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", str(pathlib.Path(out).resolve())], cwd=t, capture_output=True, text=True)
            if r.returncode: sys.exit(r.stderr[-1500:])
        print("saved", out, "\nAfter grading:"); table(shots(out))
if __name__ == "__main__": main()
