"""Join stills already made by still.py side by side, for a closer look. usage: pick.py OUT.jpg T1 T2 ..."""
import base
import sys
from PIL import Image

T = sys.argv[2:]
out = Image.new('RGB', (620 * len(T), 1102))
for i, t in enumerate(T):
    out.paste(Image.open(f's_{float(t)}.jpg').convert('RGB').resize((620, 1102), Image.LANCZOS), (i * 620, 0))
out.save(sys.argv[1], quality=92)
