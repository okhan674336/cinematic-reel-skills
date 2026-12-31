# resumable world render: frames/<id>/<local frame>.jpg + anchors; a shot is reused only if its a,b and code hash match
import json,sys,os,base64,hashlib,time,re
from still import *
TL=json.load(open('timeline.json')); w=int(sys.argv[1]); n=int(sys.argv[2]); src=open('shots.js').read(); shared=re.sub(r'(?m)^ \d+:.*$','',src); base=hashlib.md5((shared+open('world.js').read()+open('stage.js').read()+open('kit.js').read()+json.dumps(TL['local'])).encode()).hexdigest()
shots=sorted(TL['shots'],key=lambda s:s['a']-s['b'])
with sync_playwright() as p:
    b,pg=open_page(p,1080); pg.evaluate('c=>setCues(c)',TL['local'])
    for s in shots:
        d=f"frames/{s['id']}"; line=re.search(rf"^ {s['id']}:.*$",src,re.M).group(0); key=hashlib.md5(f"{base}{line}{s['b']-s['a']}{s['a']}".encode()).hexdigest()
        if os.path.exists(d+'/done') and open(d+'/done').read()==key: continue
        lock=f"frames/lock_{s['id']}_{key}"
        try: os.close(os.open(lock,os.O_CREAT|os.O_EXCL))
        except FileExistsError: continue
        os.makedirs(d,exist_ok=True); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; A=[];t=time.time()
        for f in range(s['a'],s['b']):
            A.append(pg.evaluate(f"renderShot({s['id']},{s['a']},{s['b']},{f})")); open(f"{d}/{f-s['a']:04d}.jpg",'wb').write(base64.b64decode(pg.evaluate('grab(.94)').split(',')[1]))
        json.dump(A,open(d+'/anchors.json','w')); open(d+'/done','w').write(key); os.remove(lock); print(s['id'],s['b']-s['a'],round((time.time()-t)/(s['b']-s['a']),2),'s/f',flush=True)
    b.close()
