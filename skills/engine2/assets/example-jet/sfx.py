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
T1=M['test.15']-.05;BL=M['test.17']-.03;C1=B[5]+.02;ST=M['answer.3'];HK=M['hook.5']
def bang(t,g=1): # explosive bolt: sharp crack, thump, air
    k=int(1.2*SR);s=np.arange(k)/SR;x=hp(nz(k),500,1)*np.exp(-s*38)[:,None]*.9+lp(nz(k),900,2)*np.exp(-s*7)[:,None]*1.6;put(nrm(x)*.95,t,g);boom(t,g,48)
def clang(t,g=1,pan=0): # composite blade against the case: dull, short, with a metal ring behind it
    k=int(.9*SR);s=np.arange(k)/SR;x=np.zeros(k)
    for f,d,a in((143,9,1),(231,11,.8),(388,14,.6),(702,18,.4),(1190,22,.3),(2130,30,.2)):x+=a*np.sin(2*np.pi*f*s+r.uniform(0,6))*np.exp(-s*d)
    z=bp(nz(k),700,5200,1)*np.exp(-s*26)[:,None];put(nrm(np.stack([x,np.roll(x,60)],1)*.5+z*2)*.7,t,g,pan)
def rattle(t0,d,g=1,n=26): # broken pieces running round inside the case
    for i in range(n):
        u=(i+r.uniform(0,.8))/n;t=t0+d*u**1.25;k=int(.07*SR);s=np.arange(k)/SR;f=r.uniform(900,3800);x=(np.sin(2*np.pi*f*s)*.6+.6*r.standard_normal(k))*np.exp(-s*r.uniform(60,130));put(np.stack([x,x],1),t,g*.16*(1-u*.8),float(np.sin(u*24)))
def thump(t,g=1):
    k=int(.22*SR);s=np.arange(k)/SR;x=np.sin(2*np.pi*(46*s+9*(1-np.exp(-s*40))/40*6))*np.exp(-s*17)+.25*lp(nz(k),500,1)[:,0]*np.exp(-s*40);put(np.stack([x,x],1),t,g*.6)
def air(t0,t1,g=1,c=1400):flow(t0,t1,g,c)
# hook: fan at speed, the blade goes, pieces
whine(0,HK+.3,[(0,.8),(HK,1),(HK+.3,.6)],.7);air(0,HK,.6,1100);boom(0,.7);bang(HK,1.05);clang(HK+.09,.9,.4);rattle(HK+.12,1.7,1.1);whine(HK+.25,B[1]+.1,[(HK+.25,.6),(B[1],.35)],.5)
for t in np.arange(HK+.35,B[1]-.1,.16):thump(t,.38)
# meet: a passing airliner, then eighteen blades counted
whoosh(B[1]-.05,1.5,1.0,240,1900,(-.7,.7));air(B[1],M['meet.8'],.55,800);whine(B[1],B[2],[(B[1],.25),(B[2],.4)],.35);tick(M['meet.1'],1)
for i in range(18):tick(M['meet.9']+i*.05,.7,1700+i*45)
thump(M['meet.13'],.6)
# speed: the engine winds up
whine(B[2],B[3],[(B[2],.2),(B[2]+1.6,.8),(B[3],1)],1.0);air(B[2],B[3],.7,1500);whoosh(M['speed.6']-.1,.8,.8,300,3000);whoosh(M['speed.12']-.1,.9,1.0,400,3600)
for i in range(12):tick(M['speed.7']+i*.06,.7,1800+i*60)
# pull: studio quiet, tension
whoosh(B[3],.7,.7,2000,240);boom(B[3]+.1,.6,40);cut(M['pull.7']-.05,.35);boom(M['pull.12']-.05,.9,38);cut(M['pull.12'],.3)
for t in(M['pull.13'],M['pull.14']):crack(t,.5)
# test: the charge, the countdown, nothing, the blast
whoosh(B[4],.6,.6);whine(B[4],T1,[(B[4],.35),(T1-1,.8),(T1,1)],.6);tick(M['test.12'],1.2,1500);tick(M['test.12']+.12,1.2,1500)
for i in range(4):tick(T1+.08+i*max(.14,(BL-T1-.1)/4),1.1,1250)
bang(BL,1.35);clang(BL+.1,.8,.3);rattle(BL+.2,max(.6,B[5]-BL-.3),.9,14)
# catch: impact, flexing case, everything stays in
clang(C1,1.3,.2);boom(C1,1.0,50);whoosh(C1+.1,.8,.8,900,260,(.4,-.6));rattle(C1+.15,3.6,1.2,40);crack(M['catch.6'],.8)
cc=M['catch.6'];k=int(1.3*SR);s=np.arange(k)/SR;x=np.sin(2*np.pi*(70*s+16*np.sin(2*np.pi*3.1*s)/19))*np.exp(-s*2.4);put(np.stack([x,x],1),cc,.5);whoosh(M['catch.11']-.1,.8,.7);cut(M['catch.14'],.4)
# shake: one blade short, 65 jolts a second felt as hammering
whine(B[5],B[7],[(B[5],.95),(B[6],.85),(B[7],.55)],.6)
t=B[6]+.1
while t<B[7]-.05:thump(t,1.0);clang(t+.01,.10);t+=.115
roar(B[6],B[7],.16,240,.1,.2,3)
# fifteen seconds: one tick a second of the picture's clock
whine(B[7],B[8],[(B[7],.5),(B[8],.12)],.5);nt=15
for i in range(nt):tick(B[7]+.15+(B[8]-B[7]-.5)*i/nt,1.1,2300 if i%5 else 1700)
for t in np.arange(B[7]+.1,B[8]-.5,.3):thump(t,.35)
# answer: stamp, then sky
boom(ST,1.0,60);clang(ST,.6);whoosh(M['answer.6'],1.8,1.0,240,1700,(-.6,.7));air(M['answer.6'],B[9],.5,800)
# loop: wind up again into the first frame
whine(B[9],D,[(B[9],.35),(D,.8)],.8);air(B[9],D,.6,1100)
w=out[:N].copy();w=hp(w,28);w/=np.abs(w).max()*1.02;sf.write('sfx.wav',w.astype('float32'),SR,subtype='FLOAT')
print([round(20*np.log10(np.sqrt((w[int(a*SR):int((a+.96)*SR)]**2).mean())+1e-9)) for a in np.arange(0,D-.9,.96)])
