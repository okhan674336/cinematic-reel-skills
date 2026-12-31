"""Contact sheet of the rendered frames, plus the first and last frame for the loop check. usage: sheet.py [step=38] [columns=12]"""
import base
import glob, sys
from PIL import Image

F = sorted(glob.glob('fr/*.jpg'))
st = int(sys.argv[1]) if len(sys.argv) > 1 else 38
n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
P = F[::st] + [F[0], F[-1]]
out = Image.new('RGB', (216 * n, 384 * -(-len(P) // n)))
for i, f in enumerate(P):
    im = Image.open(f)
    im.draft('RGB', (432, 768))
    out.paste(im.convert('RGB').resize((216, 384), Image.LANCZOS), (i % n * 216, i // n * 384))
out.save('sheet.jpg', quality=88)
print(len(F), 'frames -> sheet.jpg')
