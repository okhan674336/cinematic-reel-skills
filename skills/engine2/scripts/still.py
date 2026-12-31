"""Stills of the finished picture, and one sheet of all of them. usage: still.py T1,T2,... [columns=6]   -> s_T.jpg and m.jpg"""
import base
import base64, io, sys, time
from PIL import Image
from pw import page, FILM

ts = [float(x) for x in sys.argv[1].split(',')]
n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
sheet = Image.new('RGB', (432 * min(n, len(ts)), 768 * -(-len(ts) // n)))
with page(FILM, raf=False) as pg:
    for i, t in enumerate(ts):
        a = time.time()
        tris, d = pg.evaluate("t=>{const k=film.render(t);return[k,film.OC.toDataURL('image/jpeg',.93)]}", t)
        b = base64.b64decode(d.split(',')[1])
        with open(f's_{t}.jpg', 'wb') as f:
            f.write(b)
        sheet.paste(Image.open(io.BytesIO(b)).convert('RGB').resize((432, 768), Image.LANCZOS), (i % n * 432, i // n * 768))
        print(t, tris, round(time.time() - a, 1), flush=True)
sheet.save('m.jpg', quality=90)
