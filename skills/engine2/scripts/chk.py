import base
import numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfiltfilt
m,sr=sf.read(sys.argv[1]);vo=sf.read(base.tmp('vo.wav'))[0];b=butter(3,[300,4000],'band',fs=sr,output='sos')
V=sosfiltfilt(b,vo.mean(1));B=sosfiltfilt(b,m[:len(vo)].mean(1));w=int(.5*sr);r=[]
for i in range(0,len(V)-w,w):
    a=V[i:i+w];c=B[i:i+w]
    if np.sqrt((a**2).mean())<.02:continue
    g=(a@c)/(a@a);n=c-g*a;r.append((round(10*np.log10(((g*a)**2).mean()/(n**2).mean()),1),i/sr,round(20*np.log10(np.sqrt((a**2).mean())),0)))
x=np.array([q[0] for q in r]);print('median',np.median(x),'p10',np.percentile(x,10).round(1),'lowest',sorted(r)[:9])
