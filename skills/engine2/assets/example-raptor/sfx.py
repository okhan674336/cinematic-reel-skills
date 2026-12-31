"""Sound effects, all synthesised here and placed from the film's own cut and word times."""
import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;TL=json.load(open('timeline.json',encoding='utf-8'));B=TL['beats'];D=TL['dur'];M=TL['marks'];N=int(D*SR);L=N+3*SR;r=np.random.default_rng(11)
out=np.zeros((L,2))
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x,axis=0)
def lp(x,a,o=2):return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x,axis=0)
def hp(x,a,o=2):return sosfilt(butter(o,a,'high',fs=SR,output='sos'),x,axis=0)
nz=lambda n:r.standard_normal((n,2))
def env(n,p):t=np.arange(n)/SR;return np.interp(t,[a for a,_ in p],[b for _,b in p])[:,None]
def put(x,t,g=1,pan=0):
    i=int(t*SR);j=max(0,-i);i=max(0,i);k=min(len(x)-j,L-i)
    if k>0:out[i:i+k]+=x[j:j+k]*g*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414
def nrm(x):return x/(np.abs(x).max()+1e-9)
# rocket: low rumble, mid roar and the tearing crackle of a big engine
n=int(16*SR);rum=lp(nz(n),95,3);rum/=rum.std();mid=bp(nz(n),140,1400,1);mid/=mid.std();hi=bp(nz(n),1400,7000,1);hi/=hi.std()
cr=np.maximum(0,lp(nz(n),420,2));cr/=cr.std();cr=np.sign(cr)*cr**2.2;ck=hi*cr/ (np.abs(cr).mean()+1e-9);ck=np.clip(ck,-9,9);ck/=ck.std();mod=1+.28*lp(nz(n),7,1)/lp(nz(n),7,1).std()
ROAR=(rum*.8+mid*.55*mod+ck*.5+hi*.12);ROAR/=ROAR.std();ROAR=np.tanh(ROAR*.45)
def roar(t0,t1,g=1,muf=None,a=.12,rel=.25,off=0):
    k=int((t1-t0+rel)*SR);x=ROAR[int(off*SR):int(off*SR)+k].copy()
    if muf:x=lp(x,muf,2)*1.5
    put(x*env(k,[(0,0),(a,1),(t1-t0,.85),(t1-t0+rel,0)]),t0,g)
def boom(t,g=1,f=52):
    k=int(1.5*SR);s=np.arange(k)/SR;x=np.sin(2*np.pi*(f*s+26*(1-np.exp(-s*16))/16*2.2))*np.exp(-s*3.4);c=lp(nz(k),1800,1)[:,0]*np.exp(-s*24)*.7;put(np.stack([x+c,x+c],1)*env(k,[(0,0),(.003,1),(1.5,1)]),t,g*.62)
def whoosh(t,d=.7,g=1,f0=300,f1=3200,pan=(-.5,.5)):
    k=int(d*SR);x=nz(k);o=np.zeros_like(x);S=24
    for i in range(S):
        a=int(i*k/S);b=min(k,int((i+2)*k/S));c=f0*(f1/f0)**np.sin(np.pi*min(1,(i+.5)/S*.9));seg=bp(x[max(0,a-2000):b],c*.62,min(c*1.6,20000),1)[-(b-a):];o[a:b]+=seg*np.hanning(b-a)[:,None]
    u=np.linspace(0,1,k);p=pan[0]+(pan[1]-pan[0])*u;o*=(np.sin(np.pi*u**1.35)**1.6)[:,None]*np.stack([np.cos((p+1)*np.pi/4),np.sin((p+1)*np.pi/4)],1);put(nrm(o),t-d*.62,g*.3)
def hiss(t0,t1,g=1,lo=2600,hi_=11000):
    k=int((t1-t0+.5)*SR);x=bp(nz(k),lo,hi_,1);x/=x.std();m=lp(nz(k),3,1);m=1+.4*m/m.std();put(x*m*env(k,[(0,0),(.35,1),(t1-t0,.8),(t1-t0+.5,0)])*.12,t0,g)
def flow(t0,t1,g=1,c=700):
    k=int((t1-t0+.3)*SR);x=bp(nz(k),c*.4,c*2.4,1);x/=x.std();b=lp(nz(k),22,2);b=np.abs(b/b.std());put(x*(.6+.25*b)*env(k,[(0,0),(.3,1),(t1-t0,.9),(t1-t0+.3,0)])*.085,t0,g)
def crack(t,g=1): # ice settling
    for i in range(r.integers(3,6)):
        k=int(.05*SR);s=np.arange(k)/SR;f=r.uniform(1800,5200);x=(np.sin(2*np.pi*f*s)+.5*r.standard_normal(k))*np.exp(-s*r.uniform(90,220));put(np.stack([x,x],1),t+r.uniform(0,.35),g*.16*r.uniform(.4,1),r.uniform(-.6,.6))
def tick(t,g=1,f=2400):
    k=int(.045*SR);s=np.arange(k)/SR;x=np.sin(2*np.pi*f*s)*np.exp(-s*130)+.4*r.standard_normal(k)*np.exp(-s*500);put(np.stack([x,x],1),t,g*.11)
def whine(t0,t1,p,g=1): # turbopump, p=[(time,speed 0..1)]
    k=int((t1-t0)*SR);t=np.arange(k)/SR+t0;s=np.interp(t,[a for a,_ in p],[b for _,b in p]);f=90+s*430+3*np.sin(t*31);ph=np.cumsum(f)/SR*2*np.pi;x=np.zeros((k,2))
    for h,a,d in((1,.5,0),(2,.34,.4),(3.01,.3,1),(5,.2,.7),(7.02,.16,2),(11,.09,1.3)):x[:,0]+=a*np.sin(ph*h+d);x[:,1]+=a*np.sin(ph*h*1.0015+d*1.7)
    a=bp(nz(k),900,5200,1);a/=a.std();x=lp(x+a*.22,5200,1);put(x*(s**.8)[:,None]*env(k,[(0,0),(.3,1),(t1-t0-.25,1),(t1-t0,0)])*.075,t0,g)
def cut(t,g=1): # metal being opened
    k=int(1.0*SR);s=np.arange(k)/SR;x=np.zeros(k)
    for f in(523,811,1187,1733,2411,3307,4460):x+=np.sin(2*np.pi*f*s+r.uniform(0,6))*np.exp(-s*(2.4+f/900))*(420/f)**.35
    z=bp(nz(k),2200,9000,1);z/=z.std();put(np.stack([x,np.roll(x,90)],1)*.09+z*env(k,[(0,0),(.06,.12),(.7,.05),(1,0)])*.5,t,g)
def shimmer(t,d,g=1):
    k=int(d*SR);s=np.arange(k)/SR;x=np.zeros((k,2))
    for i in range(26):f=r.choice([784,1175,1568,2349,3136,4699])*r.uniform(.997,1.003);a=r.uniform(0,d*.6);e=np.clip((s-a)/.08,0,1)*np.exp(-np.maximum(0,s-a)*3.2);x[:,i%2]+=np.sin(2*np.pi*f*s)*e
    put(x*.02,t,g)
F0=M['hook.6']-.05;IG=M['meet.12'];FE=M['full.8']-.06;ME=M['melt.11']-.05;W9=M['wall.9']-.05;W18=M['wall.18']-.03;A6=M['answer.6']-.05;b1,b2=M['burners.7'],M['burners.9']+.24
# hook: already firing, then everything thins to frost
roar(-.1,F0,.62,None,.02,.12);roar(F0,B[1],.13,420,.1,.3,4);boom(0,.6);hiss(F0-.05,B[1]-.1,.75);crack(F0+.12,1);crack(M['hook.7']+.05,1.1);crack(M['hook.9'],.8)
# meet and ignition
whoosh(B[1],.9,.9);whoosh(M['meet.7']-.1,.6,.5,250,1800,(.5,-.4))
for i in range(6):tick(M['meet.8']+i*.055,.7,1900)
boom(IG,1.15,46);roar(IG,B[2],.72,None,.05,.2,6)
for i in range(11):tick(M['meet.13']+.0+i*.06,.8,2100+i*40)
# thirst: into the pipes
whoosh(B[2],.8,1,1600,260,(.3,-.3));flow(B[2],B[3],.9,620);tick(M['thirst.10']-.1,1,1700);hiss(M['thirst.10']-.1,B[3]-.2,.35)
for i in range(8):tick(M['thirst.3']+i*.05,.6,2000)
# pumps
cut(B[3]+.1,1);whoosh(B[3]+.25,.8,.6);whine(B[3],B[6],[(B[3],0),(B[3]+1.4,.55),(B[4],.62),(B[4]+.3,.35),(b1,.6),(b2,.85),(FE,1),(B[6],.9)],.85);flow(B[3]+.4,B[4],.75,900);whoosh(M['pumps.5']-.06,.5,.5);whoosh(M['pumps.9']-.06,.5,.5,300,2600,(.5,-.5));hiss(M['pumps.13']-.06,B[4]-.2,.45);crack(M['pumps.15'],.7)
# burners
whoosh(B[4],.6,.5,900,300)
for t,g in((b1,.8),(b2,1.0)):boom(t,g,64);whoosh(t+.12,.55,.7,200,2200)
roar(b1,B[5],.2,900,.08,.3,2);roar(b2,B[5],.2,1500,.08,.3,9)
# full flow: pull back to the whole engine
flow(B[5],FE,.6,1100);roar(B[5],FE,.2,700,.4,.1,1);whoosh(FE,1.0,1.1,220,3600);boom(FE,1.1,44);roar(FE,B[6],.62,None,.06,.12,5)
# melt: muffled inside, open outside
roar(B[6],ME,.3,330,.25,.1,3);boom(B[6],.45,38);boom(ME,.7,50);roar(ME,B[7],.72,None,.03,.12,8)
# wall
whoosh(B[7],1.1,.8,2600,280);roar(B[7],W9,.16,260,.3,.3,2);flow(B[7]+.4,W9,.8,1500);whoosh(M['wall.5']-.05,.8,.7,300,3400)
for i in range(5):tick(M['wall.6']+i*.11,.8,2600+i*180)
cut(W9,.7);shimmer(W9,3.2,1);flow(W9+.3,W18,.7,1300);whine(W18-.1,B[8],[(W18-.1,.3),(W18+.7,.9),(B[8],1)],.6);whoosh(W18,.7,.8)
# answer: fire inside, ice outside
boom(B[8],.9,46);roar(B[8],A6,.34,1300,.06,.1,7);boom(A6,.8,48);whoosh(A6,.9,.9);roar(A6,B[9]+1.0,.66,None,.04,1.2,4);hiss(A6+.5,D,.6)
for k in('answer.8','answer.10','loop.2','loop.4'):crack(M[k],.8)
roar(B[9]+.4,D+.05,.4,None,.5,.05,10);whoosh(B[9],.9,.7,2200,300);
w=out[:N].copy();w=hp(w,28);w/=np.abs(w).max()*1.02;sf.write('sfx.wav',w.astype('float32'),SR,subtype='FLOAT')
print([round(20*np.log10(np.sqrt((w[int(a*SR):int((a+.96)*SR)]**2).mean())+1e-9)) for a in np.arange(0,D-.9,.96)])
