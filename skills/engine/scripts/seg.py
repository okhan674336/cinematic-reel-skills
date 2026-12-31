"""python3 seg.py PART PARTS OUT a-b a-b ... : draws only these stretches of the film, for a motion preview"""
import sys,base64,os
from pw import page,FILM
P,Q,O=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];os.makedirs(O,exist_ok=True)
F=[i for s in sys.argv[4:] for a,b in [s.split('-')] for i in range(round(float(a)*30),round(float(b)*30))]
with page(FILM,raf=False) as pg:
    for k,i in enumerate(F):
        if (k//15)%Q!=P or k<int(os.environ.get("K0",0)) or k>int(os.environ.get("K1",9999)):continue
        b=pg.evaluate("t=>{film.render(t);return film.OC.toDataURL('image/jpeg',.95)}",i/30);open(f'{O}/{k:04d}.jpg','wb').write(base64.b64decode(b.split(',')[1]))
