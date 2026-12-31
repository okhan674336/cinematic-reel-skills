# composited stills for review: draftcomp.py [ids] [ps]
import json,base64,sys,cv2,numpy as np
from still import *
TL=json.load(open('timeline.json')); ids=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1] else [s['id'] for s in TL['shots']]; qs=[float(a) for a in (sys.argv[2] if len(sys.argv)>2 else '.85').split(',')]
with sync_playwright() as p:
    b,pg=open_page(p,1080); pg.evaluate('c=>setCues(c)',TL['local']); c=b.new_page(); c.on('pageerror',lambda e:print('ERR',e)); c.goto('http://localhost:8123/comp.html'); c.wait_for_function('window.ready===1'); out=[]
    for s in TL['shots']:
        if s['id'] not in ids: continue
        for q in qs:
            f=s['a']+int(q*(s['b']-s['a']-1)); m=pg.evaluate(f"renderShot({s['id']},{s['a']},{s['b']},{f})")
            c.evaluate('u=>load(u)',pg.evaluate('grab(.93)')); c.evaluate('([f,m])=>frame(f,m)',[f,m]); im=cv2.imdecode(np.frombuffer(base64.b64decode(c.evaluate('grab()').split(',')[1]),np.uint8),1)
            cv2.imwrite(f"stills/c{s['id']}_{q}.jpg",im); out.append(cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA))
    n=6; out+=[np.zeros_like(out[0])]*((-len(out))%n); rows=[np.hstack(out[i:i+n]) for i in range(0,len(out),n)]
    for i in range(0,len(rows),3): cv2.imwrite(f'stills/dc{i//3}.jpg',np.vstack(rows[i:i+3]))
    b.close()
