import sys,base64,time
from pw import page,FILM
import cv2,numpy as np
ts=[float(x) for x in sys.argv[1].split(',')];n=int(sys.argv[2]) if len(sys.argv)>2 else 6;im=[]
with page(FILM,raf=False) as pg:
    for t in ts:
        a=time.time();r=pg.evaluate("t=>{const k=film.render(t);return[k,film.OC.toDataURL('image/jpeg',.93)]}",t);b=base64.b64decode(r[1].split(',')[1]);open(f's_{t}.jpg','wb').write(b);im.append(cv2.resize(cv2.imdecode(np.frombuffer(b,np.uint8),1),(432,768),interpolation=cv2.INTER_AREA));print(t,r[0],round(time.time()-a,1),flush=True)
while len(im)%n:im.append(im[0]*0)
cv2.imwrite('m.jpg',np.vstack([np.hstack(im[k:k+n]) for k in range(0,len(im),n)]))
