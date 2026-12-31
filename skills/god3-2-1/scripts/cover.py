#!/usr/bin/env python3
"""Title on a clean cover picture, and a sheet that shows it where people really see it. New in god3.2.1.
  cover.py PICTURE.jpg "WHITE LINE" "YELLOW LINE" OUT.jpg [--font Poppins-Bold.ttf] [--brand YOUR BRAND] [--dark .42] [--y 385 570]
  cover.py look A.jpg B.jpg ... SHEET.jpg      several ideas side by side: full, 3:4 grid crop, thumb size
The picture is one drawn for the cover (own camera, at least 1080 x 1920), not a frame that happened to be there.
Guide 32, section 6. Needs numpy and Pillow."""
import sys, argparse, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.stdout.reconfigure(encoding="utf-8"); W, H = 1080, 1920; GRID = (0, 240, 1080, 1680)   # 3:4 crop of the Instagram profile grid

def find(name):
    for p in [name, "Poppins-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"]:
        if p and pathlib.Path(p).is_file():
            if name and p != name: print(f"LOOK  font {name} not found, used {p}")
            return p
    raise SystemExit("No bold font found. Give one with --font")

def make(o):
    f = find(o.font); F = lambda s: ImageFont.truetype(f, s); src = Image.open(o.picture).convert("RGB")
    if src.width < W or abs(src.width / src.height - W / H) > .01: print(f"LOOK  the picture is {src.width} x {src.height}. Draw it at 1080 x 1920 for a sharp cover")
    a = np.asarray(src.resize((W, H), Image.LANCZOS), np.float32); y = np.arange(H)[:, None, None]
    P = Image.fromarray(np.clip(a * (1 - o.dark * np.clip((o.y[1] + 230 - y) / 460, 0, 1) ** .9), 0, 255).astype(np.uint8)).convert("RGBA"); B = []
    def txt(s, yy, sz, c, st=5):
        while F(sz).getlength(s) > 960: sz -= 2
        l = Image.new("RGBA", P.size); ImageDraw.Draw(l).text((W / 2, yy), s, font=F(sz), fill=(0, 0, 0, 235), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0, 235)); P.alpha_composite(l.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(P); d.text((W / 2, yy), s, font=F(sz), fill=c, anchor="mm", stroke_width=st, stroke_fill=(8, 10, 14)); B.append((s, d.textbbox((W / 2, yy), s, font=F(sz), anchor="mm", stroke_width=st), sz))
    txt(o.white, o.y[0], 170, "#ffffff"); txt(o.yellow, o.y[1], 190, "#FFD714"); bad = 0
    if o.brand: txt(o.brand, 1850, 44, "#ffffff", 4)
    P.convert("RGB").save(o.out, quality=94)
    for s, q, sz in B[:2]:
        ok = q[0] >= 40 and q[2] <= 1040 and q[1] >= GRID[1] + 20 and q[3] <= GRID[3] - 20 and sz >= 90; bad += not ok; print(("ok    " if ok else "STOP  ") + f"{s}: size {sz}, box {[round(v) for v in q]}" + ("" if ok else "  cut in the profile grid, or too small to read: shorter words"))
    if len((o.white + " " + o.yellow).split()) > 4: print("LOOK  more than four words")
    print("->", o.out); return bad

def look(A):
    *I, out = A; S = Image.new("RGB", (len(I) * 420 + 20, 1130), (18, 18, 18)); d = ImageDraw.Draw(S)
    for k, p in enumerate(I):
        im = Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS); g = im.crop(GRID); x = 10 + k * 420; S.paste(im.resize((405, 720), Image.LANCZOS), (x, 10)); S.paste(g.resize((240, 320), Image.LANCZOS), (x, 745)); S.paste(g.resize((110, 147), Image.LANCZOS), (x + 255, 745)); S.paste(g.resize((110, 147), Image.LANCZOS).convert("L"), (x + 255, 905)); d.text((x, 1080), pathlib.Path(p).stem, fill=(255, 235, 0))
    S.save(out, quality=92); print("full, grid, thumb, thumb in grey ->", out)

if __name__ == "__main__":
    if sys.argv[1:2] == ["look"] and len(sys.argv) > 3: look(sys.argv[2:]); sys.exit()
    p = argparse.ArgumentParser(usage=__doc__)
    for n in ("picture", "white", "yellow", "out"): p.add_argument(n)
    p.add_argument("--font", default=""); p.add_argument("--brand", default="YOUR BRAND"); p.add_argument("--dark", type=float, default=.42); p.add_argument("--y", type=int, nargs=2, default=[385, 570]); sys.exit(1 if make(p.parse_args()) else 0)
