"""Procedural, story-specific effects placed from timeline.json. No recordings used."""
import numpy as np, json, soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; TL=json.load(open('timeline.json')); D=TL['frames']/30; Nn=int(D*SR); out=np.zeros((Nn+SR*4,2)); r=np.random.default_rng(9)
sh={s['id']:(s['a']/30,s['b']/30) for s in TL['shots']}; cue=TL['cues']
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x); lp=lambda x,a,o=2:sosfilt(butter(o,a,fs=SR,output='sos'),x); hp=lambda x,a,o=2:sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR
ns=lambda d:r.standard_normal(int(d*SR))
def hall(s,dec=1.5,n=4.0,lo=140,hi=3600):
    n=int(n*SR); ir=r.standard_normal((n,2))*np.exp(-np.arange(n)/SR*dec)[:,None]; ir=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); return np.stack([fftconvolve(s[:,k],ir[:,k]) for k in(0,1)],1)
def put(x,t,g=1,pan=0,verb=0,dec=1.7):                                  # pan: number or per-sample array (-1 left .. 1 right)
    x=np.asarray(x,float); i=max(0,int(t*SR)); p=np.broadcast_to(np.asarray(pan,float),x.shape); s=np.stack([x*np.sqrt(.5*(1-p)),x*np.sqrt(.5*(1+p))],1)*g
    if verb: w=hall(s,dec)*verb; w[:len(s)]+=s; s=w
    e=min(len(out),i+len(s)); out[i:e]+=s[:e-i]
def env(n,a,rl): e=np.ones(n);A=int(a*SR);R=int(rl*SR);e[:A]=np.linspace(0,1,A)**1.5;e[-R:]*=np.linspace(1,0,R)**1.5;return e
def boom(f=46,d=1.6): q=T(d); return np.sin(2*np.pi*(f*q+7*(1-np.exp(-q*9))))*np.exp(-q*3.0)+.5*lp(ns(d),240)*np.exp(-q*7)
def tick(f=1900,k=95): q=T(.06); return np.sin(2*np.pi*f*q)*np.exp(-q*k)+.4*hp(ns(.06),3000)*np.exp(-q*170)
def thunk(f=190): q=T(.35); return np.sin(2*np.pi*f*q)*np.exp(-q*26)+.6*np.sin(2*np.pi*f*2.32*q)*np.exp(-q*40)+.7*bp(ns(.35),300,2600)*np.exp(-q*75)
def rise(d,a,b): x=ns(d); k=np.linspace(0,1,len(x)); return (bp(x,a,a*2)*(1-k)+bp(x,b,min(b*2,20000))*k)*k**2
# breath-like creeping sound: noise with vowel formants, flutter at the crest rate
def creep(d,rate=(9,22)):
    q=T(d); x=ns(d); y=bp(x,900,1500)*.8+bp(x,2300,3300)+.7*bp(x,4800,7600); f=np.linspace(*rate,len(q)); return y*(.45+.55*np.sin(np.pi*np.cumsum(f)/SR)**2)
# dome air: huge quiet room
rm=lp(ns(D),260)+.25*bp(ns(D),500,1400); lv=np.interp(np.arange(Nn)/SR,sum([[sh[i][0],sh[i][1]-.02] for i in range(26)],[]),sum([[{5:.2,6:.2,7:.15,8:.1,15:.25,16:.25,17:.25,18:.25,19:.25,22:.3,23:.3,24:.2}.get(i,1)]*2 for i in range(26)],[])); put(rm[:Nn]*lv,0,.030)
# --- hook: the whisper leaves on the left, runs round, lands in the right ear
a,b=sh[1][0]-.65,sh[2][0]+.55; d=b-a; k=np.linspace(0,1,int(d*SR)); put(creep(d)[:len(k)]*np.sin(np.pi*np.clip(k*1.02,0,1))**.6,a,.16,np.sin(np.linspace(-1.45,1.5,len(k))),.35)
put(rise(.55,200,1600),sh[1][0]-.05,.16,-.4); q=T(sh[1][1]-sh[1][0]); put(lp(ns(len(q)/SR),420)[:len(q)]*np.sin(np.pi*q/q[-1])**1.2,sh[1][0],.30,np.linspace(-.6,.7,len(q)))
q=T(.9); put(sum(np.sin(2*np.pi*f*q)*np.exp(-q*4.5) for f in(1318,1975)),sh[2][0]+.34,.045,.7,.5)
for c in('taar','mic'): put(thunk(230),cue[c]-.05,.24,-.3 if c=='taar' else .3,.25); put(rise(.12,900,3000),cue[c]+.05,.10)
q=T(sh[4][1]-sh[4][0]); put(rise(len(q)/SR,160,900),sh[4][0],.20,0,.3)
put(boom(40,2.2),sh[5][0],.62,0,.35); put(lp(ns(1.2),900)*np.exp(-T(1.2)*3.2),sh[5][0],.12)
# timelapse shutter flutter
a,b=sh[6]; n=int((b-a)/.075)
for i in range(n): put(tick(1100+i*16,130),a+i*.075,.05,-.4+.8*i/n)
put(rise(b-a,220,1100),a,.11)
# open field: wind, crickets, a whisper that dies away
a,b=sh[7][0],sh[8][1]; d=b-a; q=T(d); put((lp(ns(d),500)*(.6+.4*np.sin(2*np.pi*q/2.3)))*env(len(q),.12,.15),a,.075,.1); put(np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*19*q)>.2)*(np.sin(2*np.pi*1.15*q)>-.1)*env(len(q),.15,.12),a,.010,.6)
for i in range(4): c=creep(.5); put(c*env(len(c),.08,.3),a+.1+i*.55,.13*.45**i,-.75+i*.35)
put(boom(52,.9),cue['n1400'],.30); 
for i in range(9): put(tick(1700-i*110),cue['n1400']-.12+i*.055,.07,.5-i*.1)
# question swell, options, countdown heartbeat
a,b=sh[9]; put(rise(b-a,120,1400),a,.20,0,.2)
for c,f,p in(('seedhi',520,-.5),('ya',780,.5)): q=T(.5); put(np.sin(2*np.pi*f*q)*np.exp(-q*9)+.4*np.sin(4*np.pi*f*q)*np.exp(-q*14),cue[c]-.03,.12,p,.3)
g=cue['guess']
for i in range(3): put(boom(58,.4),g+i*.5,.21); put(boom(50,.4),g+i*.5+.16,.13); put(tick(1500+i*350),g+i*.5,.12,0,.15)
put(rise(1.5,300,3500),g,.12)
c=cue['deewar']; q=T(.45); put(np.tanh(3*np.sin(2*np.pi*118*q))*env(len(q),.005,.12),c-.02,.075,-.2); put(boom(41,2),c,.62,0,.3); q=T(1.6); put(sum(np.sin(2*np.pi*f*q)*np.exp(-q*3) for f in(622,831,1245)),c+.14,.055,.2,.5)
# creeping chase, right to left, then the simulated disc
a,b=sh[12]; d=b-a+.2; q=T(d); put(creep(d,(12,20))*env(len(q),.25,.3),a-.05,.17,np.sin(np.linspace(1.4,-1.4,len(q))),.35)
a,b=sh[13][0],sh[14][1]; d=b-a; q=T(d); put(creep(d,(16,30))*env(len(q),.3,.4)*(.6+.4*np.sin(2*np.pi*q*.6)),a,.085,.95*np.sin(2*np.pi*q*.42),.35); put(rise(d*.8,260,1800),a,.07)
# lab: gas flame, bird-call chirps, wood
def flame(d,rough): q=T(d); return bp(ns(d),1400,5200)*.35+(lp(ns(d),420)*(1+rough*3*np.abs(lp(ns(d),14))*20))*(.25+rough)
a,b=sh[15][0],sh[19][1]; put(flame(b-a,.05)*env(int((b-a)*SR),.08,.2),a,.055,.45)
q=T(.12); put(hp(ns(.5),1500)*np.exp(-T(.5)*7),a,.12,.4)
def chirp(d=.34): q=T(d); f=np.interp(q,[0,.05,d],[3600,5200,4900]); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(q),.02,.1)
put(thunk(120),cue['ruk']+.30,.42,0,.2); put(boom(60,.6),cue['ruk']+.30,.25)
put(chirp(),sh[17][0]+.02,.055,-.8,.2); fb=sh[17][0]+.70; d=sh[17][1]-fb+.15; put(flame(d,1.0)*env(int(d*SR),.03,.14),fb,.42,.6)
put(rise(.28,700,2600),cue['patti']-.03,.13); put(thunk(260),cue['patti']+.27,.42,.05,.15); put(tick(900,60),cue['patti']+.27,.2)
put(chirp(),sh[19][0]+.02,.055,-.8,.2)
# --- the clap: one hit, ten returns 0.2217 s apart (76 m round trip / 343 m/s), each softer and duller
def clap(cut): q=T(.16); x=bp(ns(.16),700,min(cut,9000))*np.exp(-q*58)+.9*bp(ns(.16),1000,min(cut,3200)+400)*np.exp(-q*95); x[:int(.0012*SR)]*=.3; return x/np.abs(x).max()
c=cue['clap']
for k in range(11): put(clap(9000*.80**k+1400),c+k*.2217,.92*(.85**k),0 if k==0 else (.55 if k%2 else -.55),.55 if k==0 else .28,1.25)
put(boom(44,1.4),c,.34)
# 1922 page: paper, tuning fork A
a,b=sh[22]; q=T(.5); put(hp(ns(.5),1800)*np.abs(lp(ns(.5),26))*14*env(len(q),.05,.25),a+.02,.16,-.2); q=T(3.2); put((np.sin(2*np.pi*440*q)+.15*np.sin(2*np.pi*2756*q)*np.exp(-q*6))*np.exp(-q*1.1),a+.30,.05,.4,.4)
# building rises
a,b=sh[23]; q=T(b-a); put(lp(ns(b-a),160)*np.linspace(.3,1,len(q)),a,.55); 
for i in range(11): put(thunk(130+r.integers(0,90)),a+.08+i*.165,.13,r.uniform(-.6,.6),.15)
put(boom(43,1.6),sh[24][0],.42,0,.3); q=T(1.5); put(lp(ns(1.5),700)*env(len(q),.2,.6),sh[24][0],.05)
for g0 in(.35,.8,1.05): q=T(.16); f=np.interp(q,[0,.06,.16],[2100,2900,2300]); put(np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(q),.02,.08),sh[24][0]+g0,.02,r.uniform(-.7,.7),.4)
# last breath that leads back into the first word
a,b=sh[25]; put(rise(b-a,180,900),a,.10); c1=creep(.55); put(c1*np.linspace(0,1,len(c1))**2,D-.55,.07,-.7)
x=out[:Nn]; x[-int(.02*SR):]*=np.linspace(1,.2,int(.02*SR))[:,None]; print('peak',np.abs(x).max()); sf.write('audio/sfx_raw.wav',x/max(1,np.abs(x).max()/.95),SR)
