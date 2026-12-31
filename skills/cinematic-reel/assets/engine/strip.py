# contact sheet of shots: strip.py ids ps [seconds]
import sys,base64,cv2,numpy as np
from still import *
ids=[int(x) for x in sys.argv[1].split(',')]; ps=[float(x) for x in (sys.argv[2] if len(sys.argv)>2 else '.05,.95').split(',')]; D=int(float(sys.argv[3])*30) if len(sys.argv)>3 else 75
with sync_playwright() as p:
    b,pg=open_page(p,540); cols=[]
    for i in ids:
        r=[]
        for q in ps:
            m=pg.evaluate(f'renderShot({i},0,{D},{int(q*(D-1))})'); d=pg.evaluate('grab(.9)')
            im=cv2.resize(cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1),(330,587),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{i} {q}',(8,24),0,.7,(0,0,255),2)
            for k,v in m.items():
                if k!='_d': cv2.circle(im,(int(v[0]*330),int(v[1]*587)),4,(0,0,255),-1)
            r.append(im)
        cols.append(np.vstack(r))
    cv2.imwrite('stills/strip.jpg',np.hstack(cols)); b.close()
