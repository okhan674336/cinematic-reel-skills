"""One render worker, started by render.py. usage: rend.py WORKER WORKERS"""
import base
import base64, os, sys, time
from pw import page, FILM

os.makedirs('fr', exist_ok=True)
P, Q = int(sys.argv[1]), int(sys.argv[2])
with page(FILM, raf=False) as pg:
    N = round(pg.evaluate('film.DUR') * 30)
    t0, k = time.time(), 0
    for i in range(N):
        f = f'fr/{i:04d}.jpg'
        if (i // 40) % Q != P or os.path.exists(f):
            continue
        b = pg.evaluate("t=>{film.render(t);if(document.getElementById('c').getContext('webgl2').isContextLost())throw Error('the graphics chip was reset');return film.OC.toDataURL('image/jpeg',.95)}", i / 30)
        with open(f + '.t', 'wb') as out:
            out.write(base64.b64decode(b.split(',')[1]))
        os.replace(f + '.t', f)  # a frame only gets its real name when it is complete
        k += 1
        if k % 20 == 0:
            print(i, N, round((time.time() - t0) / k, 2), 's a frame', flush=True)
print('DONE', P, flush=True)
