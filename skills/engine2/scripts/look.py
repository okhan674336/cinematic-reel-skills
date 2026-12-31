"""Measure the look of the stills made by still.py: brightness, contrast, glare. usage: look.py T1,T2,...   (the same times as still.py)
The captions are left out as far as possible (top 27% and the progress line), but a big white number still counts as glare: look before changing a light."""
import base
import sys
import numpy as np
from PIL import Image

bad = 0
for t in sys.argv[1].split(','):
    im = Image.open(f's_{float(t)}.jpg').convert('L'); w, h = im.size
    g = np.asarray(im.crop((0, int(h * .27), w, int(h * .97))), float)
    m, sd, (p5, p95), cl = g.mean(), g.std(), np.percentile(g, [5, 95]), (g > 250).mean() * 100
    f = [n for n, c in (('dark', m < 52), ('bright', m > 125), ('flat', sd < 38), ('grey blacks', p5 > 38), ('dull', p95 < 130), ('GLARE', cl > .6)) if c]
    bad += bool(f)
    print(f'{float(t):5.1f} s  mean {m:4.0f}  contrast {sd:3.0f}  dark end {p5:3.0f}  light end {p95:4.0f}  glare {cl:.2f}%', *f)
print(bad, 'to look at')
