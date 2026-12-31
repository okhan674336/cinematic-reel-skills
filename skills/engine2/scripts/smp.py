"""Small sampler over the VSCO 2 Community Edition recordings (CC0)."""
import base
import numpy as np,soundfile as sf,glob,re,os
SR=48000;R=os.environ.get('VSCO',os.path.dirname(os.getcwd())+'/vsco/')
NN={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def load(p):
    x,sr=sf.read(p,dtype='float32',always_2d=True)
    if x.shape[1]==1:x=np.repeat(x,2,1)
    e=np.abs(x).max(1);pk=e.max()+1e-9;on=int(np.argmax(e>pk*.03));x=x[max(0,on-int(.004*sr)):]
    if sr!=SR:
        n=int(len(x)*SR/sr);t=np.arange(n)*sr/SR;x=np.stack([np.interp(t,np.arange(len(x)),x[:,c]) for c in(0,1)],1).astype('float32')
    return x
def f0(x):
    m=x.mean(1);a=int(.12*SR);s=m[a:a+16384] if len(m)>a+16384 else m[:16384]
    if len(s)<4096:return 0
    s=s-s.mean();s=s*np.hanning(len(s));F=np.fft.rfft(s,65536);ac=np.fft.irfft(np.abs(F)**2);ac/=ac[0]+1e-12;lo,hi=int(SR/1500),int(SR/28);d=ac[lo:hi];mx=d[int(0):].max()
    for i in range(1,len(d)-1):
        if d[i]>.86*mx and d[i]>=d[i-1] and d[i]>=d[i+1]:return SR/(i+lo)
    return 0
class Inst:
    def __init__(s,d,pan=0,gain=1,only=''):
        s.z={};s.pan=pan;s.gain=gain;s.rr=0;s.d=d;off=[]
        for p in sorted(glob.glob(R+d+'/*.wav')):
            m=re.search(r'_([A-G]#?)(\d)_(?:v(\d)|mf|mp|f|ff|p)',os.path.basename(p))
            if not m or only and only not in p:continue
            s.z.setdefault((NN[m[1]]+12*int(m[2]),int(m[3] or 1)),[]).append(p)
        ks=sorted(s.z);s.c={}
        for k in ks[::max(1,len(ks)//7)]:
            f=f0(s.get(s.z[k][0]))
            if f:off.append(69+12*np.log2(f/440)-k[0])
        o=np.median(off);s.off=int(round(o/12)*12);s.dev=[round(float(v-s.off),2) for v in off]
        s.notes=sorted({k[0] for k in ks})
    def get(s,p):
        if p not in s.c:
            x=load(p);s.c[p]=x/(np.sqrt((x[:int(.6*SR)]**2).mean())+1e-6)*.08
        return s.c[p]
    def note(s,buf,t,midi,dur,vel=.7,g=1,att=.004,rel=.18,sw=None):
        n=min(s.notes,key=lambda a:abs(a+s.off-midi)+(.1 if a+s.off>midi else 0));vs=sorted(v for a,v in s.z if a==n);v=vs[min(len(vs)-1,int(vel*len(vs)))]
        L=s.z[(n,v)];s.rr+=1;x=s.get(L[s.rr%len(L)]);r=2**((midi-n-s.off)/12);N=int((dur+rel)*SR);need=int(N*r)+4
        if len(x)<need and dur>.7: # carry a held note on with a soft overlap
            a=int(len(x)*.35);b=int(len(x)*.72);X=b-a;fx=int(X*.3);out=x[:b].copy()
            while len(out)<need:
                seg=x[a:b].copy();w=np.linspace(0,1,fx)[:,None];out[-fx:]=out[-fx:]*np.sqrt(1-w)+seg[:fx]*np.sqrt(w);out=np.concatenate([out,seg[fx:]])
            x=out
        q=np.arange(N)*r;q=q[q<len(x)-1];ii=q.astype(int);fr=(q-ii)[:,None].astype('float32');y=x[ii]*(1-fr)+x[ii+1]*fr
        M=len(y);e=np.ones(M,'float32');A=min(M,int(att*SR));e[:A]*=np.linspace(0,1,A)**.7;R_=min(M,int(rel*SR));e[-R_:]*=np.linspace(1,0,R_)**1.6
        if sw is not None:e*=np.interp(np.linspace(0,1,M),np.linspace(0,1,len(sw)),sw).astype('float32')
        mm=y.mean(1);w=.55;l=mm*(1-w)+y[:,0]*w;rr=mm*(1-w)+y[:,1]*w;gl,gr=np.cos((s.pan+1)*np.pi/4)*1.414,np.sin((s.pan+1)*np.pi/4)*1.414
        i=int(t*SR);j=0
        if i<0:j=-i;i=0
        K=min(M-j,len(buf)-i)
        if K<=0:return
        k=(.25+vel*.95)*g*s.gain*e[j:j+K];buf[i:i+K,0]+=l[j:j+K]*k*gl;buf[i:i+K,1]+=rr[j:j+K]*k*gr
_c={}
def one(buf,rel,t,g=1,pan=0,rate=1,cut=None,fade=.1,norm=.5,align=None):
    p=R+rel
    if p not in _c:x=load(p);_c[p]=x/np.abs(x).max()
    x=_c[p]
    if rate!=1:q=np.arange(int(len(x)/rate)-1)*rate;x=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in(0,1)],1).astype('float32')
    if align=='peak':pk=int(np.argmax(np.convolve(np.abs(x).max(1),np.ones(2400)/2400,'same')));t-=pk/SR
    i=int(t*SR);j=max(0,-i);i=max(0,i)
    if cut:x=x[:j+int(cut*SR)].copy();f=min(len(x),int(fade*SR));x[-f:]*=np.linspace(1,0,f)[:,None]
    K=min(len(x)-j,len(buf)-i)
    if K>0:buf[i:i+K]+=x[j:j+K]*norm*g*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414
def hall(x,sec=2.4,pre=.022,seed=5,lp=5200):
    from scipy.signal import fftconvolve,butter,sosfilt
    r=np.random.default_rng(seed);n=int(sec*SR);t=np.arange(n)/SR;o=[]
    for c in(0,1):
        w=r.standard_normal(n);dark=sosfilt(butter(1,900,'low',fs=SR,output='sos'),w)*2.6;h=(w*np.exp(-t*6.9/(sec*.42))*.6+dark*np.exp(-t*6.9/sec))*np.minimum(1,t/.018);h=sosfilt(butter(2,[110,lp],'band',fs=SR,output='sos'),h);h/=np.sqrt((h**2).sum());h=np.concatenate([np.zeros(int(pre*SR)),h]);o.append(fftconvolve(x[:,c]*.8+x[:,1-c]*.2,h)[:len(x)])
    return np.stack(o,1)
