import sys,base64,os,time
from pw import page,FILM
os.makedirs('fr',exist_ok=True);P=int(sys.argv[1]);Q=int(sys.argv[2])
with page(FILM,raf=False) as pg:
    D=pg.evaluate("film.DUR");N=round(D*30);t0=time.time();k=0
    for i in range(N):
        if (i//40)%Q!=P:continue
        f=f'fr/{i:04d}.jpg'
        if os.path.exists(f):continue
        b=pg.evaluate("t=>{film.render(t);return film.OC.toDataURL('image/jpeg',.95)}",i/30);open(f+'.t','wb').write(base64.b64decode(b.split(',')[1]));os.rename(f+'.t',f);k+=1
        if k%20==0:print(i,N,round((time.time()-t0)/k,2),flush=True)
print('DONE',P,flush=True)
