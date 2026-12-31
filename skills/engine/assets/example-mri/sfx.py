"""Sound effects, all synthesised here and placed from the film's own cut and word times."""
import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;TL=json.load(open('timeline.json'));B=TL['beats'];D=TL['dur'];M=TL['marks'];N=int(D*SR);L=N+3*SR;r=np.random.default_rng(11)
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

def tone(t0,t1,f,g=1,harm=((1,1),(2,.4),(3,.25)),a=.01,rel=.05,pan=0,f1=None): # a held hum that may slide
    k=int((t1-t0+rel)*SR);s=np.arange(k)/SR;fr=np.full(k,float(f)) if f1 is None else np.interp(s,[0,t1-t0],[f,f1]);ph=np.cumsum(fr)/SR*2*np.pi;x=sum(b*np.sin(ph*n) for n,b in harm);put(np.stack([x,x],1)*env(k,[(0,0),(a,1),(t1-t0,1),(t1-t0+rel,0)])*.1,t0,g,pan)
def zap(t0,d,g=1): # electric arc: ragged buzz at mains rhythm with sharp cracks
    k=int(d*SR);s=np.arange(k)/SR;z=hp(nz(k),1500,1);m=(np.abs(np.sin(2*np.pi*50*s))**6)*(r.random(k//400+1).repeat(400)[:k]>.35);put(z*m[:,None]*np.exp(-s*2.2/d)[:,None]*.42,t0,g)
    for _ in range(int(d*16)):t=t0+d*r.random()**1.6;n=int(.012*SR);q=np.arange(n)/SR;put(hp(nz(n),2500,1)*np.exp(-q*420)[:,None]*.5,t,g,r.uniform(-.6,.3))
def knock(t,g=1,f=430): # the scanner's knock: a short square-edged buzz in a hollow tube
    k=int(.15*SR);s=np.arange(k)/SR;x=np.sign(np.sin(2*np.pi*f*s))*.35+np.sin(2*np.pi*f*.5*s)*.7;x=lp(np.stack([x,x],1),2600,1)+lp(nz(k),700,1)*.4;put(x*env(k,[(0,0),(.004,1),(.085,.85),(.15,0)])*.42,t,g);thump(t,.55*g)
def scan(t0,t1,g=1,f=610,rate=7.64): # fast imaging: a hard buzz switching on and off
    k=int((t1-t0)*SR);s=np.arange(k)/SR;gate=lp((np.sin(2*np.pi*rate*s)>-.25).astype(float),70,1);x=np.sign(np.sin(2*np.pi*f*s+.6*np.sin(2*np.pi*47*s)))*.4+np.sin(2*np.pi*f*2.02*s)*.2+np.sin(2*np.pi*f*.5*s)*.35;x=lp(np.stack([x,np.roll(x,40)],1),3400,1);put(x*(gate[:,None])*env(k,[(0,0),(.03,1),(t1-t0-.05,1),(t1-t0,0)])*.24,t0,g)
def chirp(t,g=1): # the cold head on the roof of every scanner: a two-part gasp, about once a second
    for o,f0,f1,d in((0,900,2300,.16),(.27,2000,1000,.2)):
        k=int(d*SR);u=np.linspace(0,1,k);c=f0+(f1-f0)*u;ph=np.cumsum(c)/SR*2*np.pi;x=bp(nz(k),700,3600,1)*.5+(np.sin(ph)*.12)[:,None];put(x*(np.sin(np.pi*u)**1.4)[:,None]*.34,t+o,g,.25)
def fid(t0,d,g=1): # the returning signal, brought down to a tone we can hear
    k=int(d*SR);s=np.arange(k)/SR;x=np.sin(2*np.pi*880*s)*np.exp(-s*3.2/d*1.1)*(1+.25*np.sin(2*np.pi*14.6*s));put(np.stack([x,np.roll(x,300)],1)*env(k,[(0,0),(.01,1),(d,1)])*.16,t0,g)
def sweep(t0,d,g=1,f0=420,f1=2600): # radio pulse
    k=int(d*SR);u=np.linspace(0,1,k);ph=np.cumsum(f0*(f1/f0)**u)/SR*2*np.pi;x=np.sin(ph)*(.6+.4*np.sin(2*np.pi*22*u*d));put(np.stack([x,np.roll(x,220)],1)*(np.sin(np.pi*u)**.8)[:,None]*.13,t0,g)
OFF=M['hook.3'];IMP=M['hook.11']-.12+.62;KN=M['noise.2'];MEL=M['melt.10']-.05;QN=M['quench.8']-.06;RO=M['quench.15']-.08
# hook: arc, the room powers down, the dark, the cylinder
zap(0,1.0,1.1);boom(0,.55,58);clang(.03,.45,-.3);tone(0,OFF+.1,100,.45);tone(OFF+.1,OFF+1.0,100,.45,f1=24,rel=.1);bang(OFF+.32,.5)
for t in(1.72,2.5,3.3):tone(t,t+.09,740,.22,((1,1),(2,.3)));
tone(M['hook.4'],IMP,55,.55,((1,1),(2,.5),(3,.2)),.4,.1,f1=74);crack(M['hook.7'],.35)
whoosh(IMP-.05,.95,1.5,260,2600,(.7,0));clang(IMP,1.5,.05);boom(IMP,1.0,50);clang(IMP+.16,.55,-.2);clang(IMP+.31,.28,.2);cut(IMP+.02,.55)
# meet: the machine alive, the field opens
boom(B[1],.35,44)
for t in np.arange(B[1]+.35,M['meet.5'],1.05):chirp(t,.8)
whoosh(M['meet.5']+.1,1.2,1.0,180,1200);tone(M['meet.5'],B[2],62,.5,((1,1),(2,.6),(3,.25)),.5,.3)
for i in range(16):tick(M['meet.9']+i*.05,.65,1600+i*60)
# body: table motor, atoms, radio pulse, signal
tone(B[2],M['body.4'],180,.35,((1,1),(2,.5),(5,.2)),.12,.12,f1=214);shimmer(M['body.4'],1.0,1.0)
for i in range(9):tick(M['body.6']-.1+i*.085,.6,1200+i*110)
shimmer(M['body.7'],.9,1.2);sweep(M['body.11']-.05,.5,1.0);sweep(M['body.12'],.45,.8,600,3200);fid(M['body.15']-.1,1.05,1.3)
# noise: knocks on the picture's own beat, then the fast buzz while coil and speaker shake
for t in np.arange(KN+.143,M['noise.4']-.02,.571):knock(t,1.25)
knock(KN-.02,.9);knock(M['noise.3']+.1,.8)
scan(M['noise.4']-.05,M['noise.8']-.1,.55,560);boom(M['noise.8']-.05,.8,44)
for t in np.arange(M['noise.8'],M['noise.12']-.1,.143):thump(t,.55)
scan(M['noise.12'],B[4]-.03,.7,640,8.27)
# wire: layers slide out one after another, wire counted, current running
for i in range(6):clang(B[4]+.12+i*.13,.22,-.5+i*.2);
whoosh(B[4]+.5,1.0,1.1,240,1900);cut(B[4]+.1,.25)
for i in range(14):tick(M['wire.4']+i*.055,.7,1700+i*50)
tone(B[4],M['wire.8'],55,.5,((1,1),(2,.6),(3,.3)),.4,.1);tone(M['wire.8']-.05,B[5],110,.7,((1,1),(2,.7),(3,.4),(5,.25)),.3,.1,f1=150);flow(M['wire.8'],B[5],.7,2200)
# melt: hum and heat rise, the wire lets go
tone(B[5],MEL,100,.8,((1,1),(2,.8),(3,.5),(4,.3)),.3,.04,f1=168);hiss(M['melt.4'],MEL,.55,1800,7000);bang(MEL,.9);zap(MEL,.5,.9)
for i in range(9):t=MEL+.25+r.random()*.55;thump(t,.16);n=int(.09*SR);q=np.arange(n)/SR;put(hp(nz(n),3000,1)*np.exp(-q*45)[:,None]*.12,t,1,r.uniform(-.5,.5))
# cold: wind, bubbling liquid, ice
whoosh(B[6]+.05,.8,.6,1800,300);hiss(M['cold.3'],B[7],.38,3000,12000)
def bubbles(t0,t1,n,g=1):
    for i in range(n):
        t=t0+(t1-t0)*r.random();k=int(.07*SR);s=np.arange(k)/SR;f=r.uniform(260,900);x=np.sin(2*np.pi*(f*s+f*3.2*s*s))*np.exp(-s*46);put(np.stack([x,x],1),t,g*.13*r.uniform(.4,1),r.uniform(-.7,.7))
bubbles(M['cold.3'],M['cold.13'],46);[crack(t,.9) for t in(M['cold.8'],M['cold.9'],M['cold.11'],M['cold.12'])];boom(M['cold.8']-.03,.5,40);tick(M['cold.15'],1,1500);tick(M['cold.16'],1.1,2100);chirp(M['cold.13']+.1,.5)
# zero: the hum of resistance falls away to a clean ringing tone
tone(B[7],M['zero.4'],220,.55,((1,1),(2,.6),(3,.4)),.05,.04,f1=70);boom(M['zero.4'],.55,60);shimmer(M['zero.4'],1.6,1.6);tone(M['zero.4'],B[8],208,.32,((1,1),(2,.35),(4,.15)),.3,.4)
whoosh(M['zero.5']+.3,1.3,.7,260,1500,(-.7,.7));whoosh(M['zero.9']+.2,1.3,.7,260,1500,(.7,-.7))
# quench: a click, a breath, the blast, boiling, then the roof
for t in np.arange(B[8]+.35,QN-.3,1.02):chirp(t,.55)
tick(QN-.03,1.5,900);clang(QN,.5);bang(QN+.03,1.0);hiss(QN+.1,B[9]-.1,1.0,900,9000);roar(QN+.1,RO,.42,700,.15,.3,2);bubbles(QN+.6,RO,60,1.2)
for i in range(16):tick(M['quench.10']+i*.045,.6,1500+i*70)
whoosh(RO+.1,1.0,1.2,300,3400,(-.5,.5));roar(RO,B[9]-.15,.6,None,.08,.35,5);boom(RO,.9,48)
# loop: the quiet room, the magnet still awake, and the plug again
tone(B[9],D-.3,58,.5,((1,1),(2,.5),(3,.2)),.4,.3)
for t in(B[9]+.3,B[9]+1.4,B[9]+2.45):chirp(t,.95)
tone(M['loop.9']-.1,D,100,.4,a=.3,rel=.01);zap(D-.36,.36,.9)
w=out[:N].copy();w=hp(w,28);w/=np.abs(w).max()*1.02;sf.write('sfx.wav',w.astype('float32'),SR,subtype='FLOAT')
print([round(20*np.log10(np.sqrt((w[int(a*SR):int((a+.96)*SR)]**2).mean())+1e-9)) for a in np.arange(0,D-.9,.96)])
