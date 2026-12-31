"""Music: adapted from Edvard Grieg, 'In the Hall of the Mountain King' (Peer Gynt, Op. 23, 1875; Suite No. 1, Op. 46, published 1888), public domain.
Its creeping theme and steady acceleration are kept, cut to this film, and newly performed with VSCO 2 Community Edition samples (CC0)."""
import numpy as np,json,soundfile as sf
from smp import *
TL=json.load(open('timeline.json',encoding='utf-8'));B=TL['beats']+[TL['dur']];D=TL['dur'];MK=TL['marks'];N=int((D+3)*SR);bus={k:np.zeros((N,2),'float32') for k in('lo','st','br','pc')}
cs,cb,vs,vn=Inst('Strings/Cello Section/spic',.25,1.0),Inst('Strings/Solo Contrabass/Spic',.35,1.1),Inst('Strings/Viola Section/spic',.05,.85),Inst('Strings/Violin Section/Spic',-.35,.8)
cS,cB,vS,vN=Inst('Strings/Cello Section/susvib',.25,.8),Inst('Strings/Solo Contrabass/SusVib',.3,.9),Inst('Strings/Viola Section/susvib',.1,.7),Inst('Strings/Violin Section/susVib',-.3,.7)
cT,vT,nT=Inst('Strings/Cello Section/trem',.25,.7),Inst('Strings/Viola Section/trem',.05,.7),Inst('Strings/Violin Section/Trem',-.3,.6)
H,Hs=Inst('Brass/F Horn/sus',-.3,1.0),Inst('Brass/F Horn/stac',-.3,.9);TB,TBs=Inst('Brass/Tenor Trombone/sus',.3,.8),Inst('Brass/Tenor Trombone/stac',.3,.8);TP,TPs=Inst('Brass/Trumpet/sus',.1,.55),Inst('Brass/Trumpet/stac',.1,.6);TU,TUs=Inst('Brass/Tuba/sus',.2,.9),Inst('Brass/Tuba/stac',.2,.9)
rg=np.random.default_rng(4);hu=lambda:float(rg.normal(0,.004));P='VSCO 1 Percussion/'
def bd(t,g=1,s='fff_1'):one(bus['pc'],P+f'drums/bass/bdrum_{s}.wav',t,g*1.1)
def gong(t,g=.4,s='mf'):one(bus['pc'],P+f'varMetal/Gong/gong_hit_{s}.wav',t,g,-.3)
def crash(t,g=.4):one(bus['pc'],P+'varMetal/Cymbals/clash/crash_hit_fff_loose.wav',t,g,.2)
def swell(t,g=.4):one(bus['pc'],P+'varMetal/Cymbals/susp/susp_hit_softmall_roll2_cresc.wav',t,g,-.2,align='peak')
def snare(t,g=.3):one(bus['pc'],P+'drums/snare/drum3_marching/snare3_f_1.wav',t,g,-.1)
TIM={47:('5',123.5/93.9),42:('3',92.5/70.7),35:('1',61.7/45.8),54:('5',185/93.9)}
def timp(t,m,v=.6,g=1):n,r=TIM[m];V='v4' if v>.75 and n!='1' else 'v3' if v>.4 else 'v1';one(bus['pc'],f'Percussion/Timpani/Timpani{n}_Hit_{V}_rr{1+int(rg.random()>.5)}_Sum.wav',t,g*(.25+v),.15,r)
def roll(t0,t1,m=47,g=.6):
    n,r=TIM[m];b=np.zeros((N,2),'float32');one(b,f'Percussion/Timpani/Rolls/Timpani{n}_Roll_v{4 if n=="5" else 5}_rr1_Sum.wav',t0,1,.15,r,cut=t1-t0+.12,fade=.14);i,j=int(max(0,t0)*SR),min(N,int((t1+.12)*SR));b[i:j]*=np.linspace(.1,1,j-i)[:,None]**1.7;bus['pc'][:]+=b*g
# theme in quavers: (start, length, midi), four bars of 4/4 = 32 quavers
def ph(x):
    o=[];q=0
    for m,d in x:o.append((q,d,m));q+=d
    return o
A=ph([(47,1),(49,1),(50,1),(52,1),(54,1),(50,1),(54,2),(53,1),(49,1),(53,2),(52,1),(48,1),(52,2),(47,1),(49,1),(50,1),(52,1),(54,1),(50,1),(54,1),(59,1),(57,1),(54,1),(50,1),(54,1),(57,4)])
F=ph([(54,1),(56,1),(58,1),(59,1),(61,1),(58,1),(61,2),(62,1),(58,1),(62,2),(61,1),(58,1),(61,2),(54,1),(56,1),(58,1),(59,1),(61,1),(58,1),(61,2),(62,1),(58,1),(62,2),(61,4)])
class Sec: # a stretch of music whose speed rises from s0 to s1 (relative)
    def __init__(s,a,b,n,s0,s1):s.a,s.b,s.n,s.r=a,b,n,s1/s0
    def __call__(s,q):
        r=s.r;x=q/s.n
        return s.a+(s.b-s.a)*(x if abs(r-1)<1e-3 else np.log1p((r-1)*x)/np.log(r))
def play(T,q0,P_,v,up=(0,),ins=(cs,cb),g=1,b='lo',stop=1e9):
    for q,d,m in P_:
        if q0+q>=stop:continue
        t=T(q0+q);L=T(q0+q+d)-t
        for i in ins:
            for u in up:i.note(bus[b],t+hu(),m+u-(12 if i is cb and u==0 else 0),min(L*.8,.32),v*(1.1 if q%4==0 else .92),g)
def off(T,q0,n,chords,v,ins,g,b='st',every=2,ph_=1): # off-beat chords
    for q in range(ph_,n,every):
        ch=chords[(q//8)%len(chords)]
        for i,m in zip(ins*3,ch):i.note(bus[b],T(q0+q)+hu(),m,.14,v,g)
Bm,Fs,Em=[59,62,66],[58,61,66],[57,60,64]
def stab(t,v=.95,g=1,ch=(47,54,59,62,66,71),dur=.5):
    for m in ch:(TBs if m<60 else TPs).note(bus['br'],t,m,dur,v,.8*g);Hs.note(bus['br'],t,m if m<72 else m-12,dur,v,.7*g);vn.note(bus['st'],t,m+12,.3,v,.8*g);cs.note(bus['lo'],t,m-12 if m>54 else m,.3,v,.9*g)
    TUs.note(bus['br'],t,35,dur,v,1.1*g);cb.note(bus['lo'],t,35,.4,v,1.2*g);timp(t,47,v,.9*g);bd(t,.9*g)
# 1. hook: two hits, a held breath, a third
stab(0);crash(0,.22);tb=MK['hook.5'];
for i,m in((cT,47),(vT,54),(nT,66)):i.note(bus['st'],.25,m,tb-.3,.4,.5,.2,.1,[.25,.5,1])
roll(tb-1.0,tb-.05,47,.6);stab(tb,1);crash(tb,.32);gong(tb,.3)
for i,m in((cT,42),(vT,54),(nT,65)):i.note(bus['st'],tb+.35,m,B[1]-tb-.45,.42,.5,.1,.3,[.5,1,.4])
stab(MK['hook.11'],.8,.7,(42,49,54,58,61))
# 2. the theme creeps in and speeds up, up to the pause before the blast
TA=MK['test.15']-.05;T=Sec(B[1],TA,128,1,1.75);print('quarter bpm',[round(60/(T(q+2)-T(q))) for q in(0,30,62,94,125)])
play(T,0,A,.42,(0,),(cs,cb),1.0);play(T,32,F,.5,(0,),(cs,cb),1.0);play(T,32,F,.35,(12,),(vs,),.6,'st')
off(T,32,32,[Fs],.35,[vn],.5)
play(T,64,A,.62,(0,),(cs,cb),1.0);play(T,64,A,.6,(12,),(vs,vn),.8,'st');off(T,64,32,[Bm,[57,61,65],Bm,[57,62,66]],.5,[Hs],.45,'br')
play(T,96,F,.8,(0,),(cs,cb),1.05);play(T,96,F,.8,(12,24),(vn,vs),.8,'st');play(T,96,F,.7,(0,),(TBs,),.55,'br');off(T,96,32,[Fs],.7,[Hs,TPs],.5,'br')
for q in range(0,128,4):timp(T(q),42 if 32<=q<64 or q>=96 else 47,.25+.0035*q,.45)
for q in range(64,128,2):timp(T(q+1),35,.2+.003*q,.3)
for q in range(96,128):snare(T(q),.05+.004*(q-96))
swell(TA,.5);roll(T(112),TA,42,.7)
# 3. two seconds of nothing but a high whisper, then the blast
tb=MK['test.17']-.03;nT.note(bus['st'],TA+.1,90,tb-TA-.2,.2,.35,.1,.05,[.3,.6,1]);
stab(tb,1,1.15);crash(tb,.5);gong(tb,.5,'ff');bd(tb+.08,.8)
for i,m in((cS,35),(cB,35),(TU,35)):i.note(bus['lo' if i is not TU else 'br'],tb+.1,m,B[5]-tb-.1,.7,.8,.02,.4,[1,.6,.3])
# 4. everyone, at full speed: the case, the shaking, the fifteen seconds
T2=Sec(B[5],B[8],128,1,1.12);print('quarter bpm',[round(60/(T2(q+2)-T2(q))) for q in(0,64,125)])
for k,(p,ch) in enumerate(((A,[Bm,[57,61,65],Bm,[57,62,66]]),(F,[Fs]),(A,[Bm,[57,61,65],Bm,[57,62,66]]),(F,[Fs]))):
    v=(.72,.8,.92,.7)[k];q0=32*k;play(T2,q0,p,v,(0,),(cs,cb),1.05);play(T2,q0,p,v,(12,24),(vn,vs),.85,'st');play(T2,q0,p,v,(0,),(TBs,),.7,'br')
    if k in(1,2):play(T2,q0,p,v,(12,),(TPs,Hs),.6,'br')
    off(T2,q0,32,ch,v,[Hs,TPs],.55,'br')
    for q in range(0,32,2):timp(T2(q0+q),47 if k%2==0 else 42,.55+.1*(q%8==0),.5)
    for q in range(0,32,4):bd(T2(q0+q),.35 if q%8 else .55,'f_1')
    for q in range(0,32,2):snare(T2(q0+q+1),.13 if k<3 else .09)
crash(B[5],.3);crash(B[6],.3);swell(B[6],.35);swell(B[8],.45)
# 5. the closing hammer blows, and back into the first chord
stab(B[8],.9,.9);stab(MK['answer.3'],1,1.0,(47,54,59,63,66,71));crash(MK['answer.3'],.3)
for i,m in((cS,47),(vS,54),(vN,63),(vN,71),(H,59),(H,66),(TB,47)):i.note(bus['st' if i in(vS,vN) else 'lo' if i is cS else 'br'],MK['answer.3']+.15,m,B[9]-MK['answer.3']-.1,.55,.75,.08,.5,[.6,.8,1,.7])
stab(MK['answer.7'],.75,.6);stab(MK['answer.11'],.9,.8,(47,54,59,63,66,71))
for i,m in((cT,42),(vT,54),(nT,66),(nT,78)):i.note(bus['st'],B[9],m,D-B[9]-.05,.6,.7,.1,.05,[.3,.6,1])
roll(D-1.6,D,42,.9);swell(D,.6)
if __name__=='__main__':
    for k,b in bus.items():print(k,round(20*np.log10(np.sqrt((b[:int(D*SR)]**2).mean())+1e-9),1))
    dry=bus['lo']*.95+bus['st']*1.25+bus['br']*.9+bus['pc']*.8;wet=hall(bus['lo']*.6+bus['st']*1.2+bus['br']*1.1+bus['pc']*.7,2.2);m=dry+wet*.6;n=int(D*SR);tail=m[n:].copy();m=m[:n];m[:len(tail)]+=tail*np.linspace(1,0,len(tail))[:,None]*.5
    from scipy.signal import butter,sosfilt
    m=sosfilt(butter(2,32,'high',fs=SR,output='sos'),m,axis=0);m=np.tanh(m/np.abs(m).max()*1.7);m/=np.abs(m).max()*1.02;sf.write('music.wav',m.astype('float32'),SR,subtype='FLOAT')
    print([round(20*np.log10(np.sqrt((m[int(a*SR):int((a+.96)*SR)]**2).mean())+1e-9)) for a in np.arange(0,D-.9,.96)])
