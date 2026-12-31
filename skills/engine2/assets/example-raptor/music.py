"""Music: adapted from Gustav Holst, 'Mars, the Bringer of War' (The Planets, 1914-16, published 1921). The 5/4 ostinato, the rising-fifth/falling-semitone
theme (G-D-Db) and its parallel brass triads are Holst's; re-scored and cut to this film. Instruments: VSCO 2 Community Edition (CC0)."""
import numpy as np,json,soundfile as sf
from smp import *
TL=json.load(open('timeline.json',encoding='utf-8'));B=TL['beats']+[TL['dur']];D=TL['dur'];MK=TL['marks'];TAIL=3
K=[12,19,12,22,17,18,13,25,12,9]
N=int((D+TAIL)*SR);bus={k:np.zeros((N,2),'float32') for k in('lo','st','br','pc')}
def T(s,q):return B[s]+(B[s+1]-B[s])*q/K[s]
cs,cb,vs,vn=Inst('Strings/Cello Section/spic',.25,1.0),Inst('Strings/Solo Contrabass/Spic',.35,1.1),Inst('Strings/Viola Section/spic',.05,.8),Inst('Strings/Violin Section/Spic',-.35,.7)
cS,cB,vS,vN=Inst('Strings/Cello Section/susvib',.25,.8),Inst('Strings/Solo Contrabass/SusVib',.3,.9),Inst('Strings/Viola Section/susvib',.1,.7),Inst('Strings/Violin Section/susVib',-.3,.7)
cT,vT,nT=Inst('Strings/Cello Section/trem',.25,.7),Inst('Strings/Viola Section/trem',.05,.7),Inst('Strings/Violin Section/Trem',-.3,.6)
H,Hs=Inst('Brass/F Horn/sus',-.3,1.0),Inst('Brass/F Horn/stac',-.3,.9);TB,TBs=Inst('Brass/Tenor Trombone/sus',.3,.8),Inst('Brass/Tenor Trombone/stac',.3,.8)
TP,TPs=Inst('Brass/Trumpet/sus',.1,.55),Inst('Brass/Trumpet/stac',.1,.55);TU,TUs=Inst('Brass/Tuba/sus',.2,.9),Inst('Brass/Tuba/stac',.2,.9)
rg=np.random.default_rng(3);hu=lambda:float(rg.normal(0,.006))
TIM={43:('5',97.999/93.9),38:('3',73.416/70.7),36:('3',65.406/70.7),48:('5',130.81/93.9),31:('1',48.999/45.8),39:('4',77.78/82.8),41:('4',87.31/82.8)}
def timp(t,m,v=.7,g=1):
    n,r=TIM[m];V='v4' if v>.75 and n!='1' else 'v3' if v>.4 else 'v1';one(bus['pc'],f'Percussion/Timpani/Timpani{n}_Hit_{V}_rr{1+int(rg.random()>.5)}_Sum.wav',t+hu()*.4,g*(.25+v),.15,r)
def roll(t0,t1,m=43,g=.8):
    n,r=TIM[m];b=np.zeros((N,2),'float32');one(b,f'Percussion/Timpani/Rolls/Timpani{n}_Roll_v{4 if n=="5" else 5}_rr1_Sum.wav',t0,1,.15,1 if n=='5' else r,cut=t1-t0+.12,fade=.14)
    i,j=int(t0*SR),min(N,int((t1+.12)*SR));b[i:j]*=np.linspace(.12,1,j-i)[:,None]**1.7;bus['pc'][:]+=b*g
P='VSCO 1 Percussion/'
def bd(t,g=1,s='fff_1'):one(bus['pc'],P+f'drums/bass/bdrum_{s}.wav',t,g*1.1)
def gong(t,g=.5,s='ff'):one(bus['pc'],P+f'varMetal/Gong/gong_hit_{s}.wav',t,g,-.3)
def crash(t,g=.5,s='fff_loose'):one(bus['pc'],P+f'varMetal/Cymbals/clash/crash_hit_{s}.wav',t,g,.2)
def swell(t,g=.45,s='susp_hit_softmall_roll2_cresc'):one(bus['pc'],P+f'varMetal/Cymbals/susp/{s}.wav',t,g,-.2,align='peak')
def snare(t,g=.4,s='f_1'):one(bus['pc'],P+f'drums/snare/drum3_marching/snare3_{s}.wav',t,g,-.1)
OST=[(0,.9),(1/3,.62),(2/3,.66),(1,.85),(2,.85),(3,.8),(3.5,.62),(4,.85)]
def ost(s,q0,q1,v=.6,root=31,up=1,tm=0,sn=0,hi=0,br=0,ramp=0):
    q=q0
    while q<q1-1e-6:
        for o,a in OST:
            if q+o>=q1-1e-6:break
            t=T(s,q+o)+hu();f=(q+o-q0)/(q1-q0);w=min(1,(v+ramp*f)*(.45+.6*a));d=.16
            cb.note(bus['lo'],t,root,.3,w,1);cs.note(bus['lo'],t+.004,root+12,.3,w,1)
            if up:vs.note(bus['st'],t+.003,root+24,.3,w,.8)
            if hi:vn.note(bus['st'],t,root+36,.3,w,.8*hi)
            if tm:timp(t,root+12 if root+12 in TIM else 43,w*tm,.55)
            if sn:snare(t,.3*sn*w*(1.2 if o in(0,1,2,4) else .8),'f_1' if w>.6 else 'mp_1')
            if br:TBs.note(bus['br'],t,root+12,.22,w,.8*br);TUs.note(bus['br'],t,root+12 if root<34 else root,.22,w,.7*br)
        q+=5
def held(b,ins,s,q0,q1,ms,v=.6,g=1,sw=None,att=.03,rel=.25):
    t0,t1=T(s,q0),T(s,q1)
    for m in ms:ins.note(bus[b],t0+hu(),m,t1-t0,v,g,att,rel,sw)
def theme(s,q,seq,v=.7,horn=1,tbn=1,tpt=0,tub=0,tr=0,g=1): # seq of (midi,quarters)
    for m,d in seq:
        m+=tr;sw=[.75,1,.86,.8] if d>2.5 else None
        if horn:held('br',H,s,q,q+d*.97,[m+12],v,g*horn,sw)
        if tbn:held('br',TB,s,q,q+d*.97,[m],v,g*tbn,sw)
        if tpt:held('br',TP,s,q,q+d*.97,[m+24],v,g*tpt,sw)
        if tub:held('br',TU,s,q,q+d*.97,[m-12 if m-12>=29 else m],v,g*tub,sw)
        q+=d
def triad(s,q,d,r,v=.7,g=1,tpt=1,stac=0):
    for ins,sh in((TBs if stac else TB,(0,4,7)),(Hs if stac else H,(12,7))):
        for x in sh:ins.note(bus['br'],T(s,q)+hu(),r+x,T(s,q+d)-T(s,q) if not stac else .3,v,g*.62,.01 if stac else .02,.2)
    if tpt:
        for x in(12,16,19):(TPs if stac else TP).note(bus['br'],T(s,q)+hu(),r+x,T(s,q+d)-T(s,q) if not stac else .3,v,g*.5*tpt,.01,.2)
G,C_=43,36
def tutti(t,root=43,v=1,g=1,cr=.5,go=.45):
    for ins,m in((TBs,root),(TBs,root+7),(TUs,root),(Hs,root+12),(Hs,root+7),(TPs,root+24),(TPs,root+19)):ins.note(bus['br'],t,m,.4,v,g*.75)
    cb.note(bus['lo'],t,root-12,.5,v,g*1.2);cs.note(bus['lo'],t,root,.5,v,g*1.2);vn.note(bus['st'],t,root+24,.5,v,g);vs.note(bus['st'],t,root+12,.5,v,g)
    bd(t,g*.9);timp(t,43 if root==43 else 36 if root==48 else 38,v,.9*g)
    if cr:crash(t,cr*g)
    if go:gong(t,go*g)
# 0 hook: full force, then the ice
tutti(0,43,1,1.05,.45,.5);qf=(MK['hook.6']-.05)/(B[1])*12
ost(0,0,qf-.3,.78,31,1,.9,.7,.5,.55);theme(0,0,[(43,3),(50,2),(49,qf-5.2)],.9,.8,.8,.3,.5)
held('st',nT,0,qf,12,[79,80],.35,.8,[.3,1,.8,.6]);held('st',nT,0,qf,12,[86],.3,.6,[.2,1,.9]);held('lo',cB,0,qf,12,[31],.35,.8,[.6,1,.8]);ost(0,10,12,.3,31,0,0,0)
swell(B[1],.4);roll(T(0,9.5),B[1],43,.5)
# 1 meet: theme over the ostinato; ignition
bd(B[1],.75,'ff_1');gong(B[1],.3,'mf');ost(1,0,10,.5,31,1,.55,.25);theme(1,0,[(43,3),(50,2),(49,4.6)],.55,.8,.6,0,.4)
qi=(MK['meet.12']-B[1])/(B[2]-B[1])*19;ost(1,10,qi-.5,.42,31,1,.4,0,ramp=.35);theme(1,10,[(43,2.6),(50,qi-13.1)],.5,.8,.5)
swell(MK['meet.12'],.5);roll(T(1,12),MK['meet.12']-.12,43,.7);tutti(MK['meet.12'],43,1,1,.5,.35)
for m,i_,g in((49,TB,.8),(61,H,.9),(56,TB,.6),(53,H,.6),(73,TP,.4),(37,TU,.8)):i_.note(bus['br'],MK['meet.12']+.02,m,B[2]-MK['meet.12']-.15,.9,g,.01,.35,[1,.8,.7,.85])
ost(1,15,19,.7,31,1,.7,.5,.3)
# 2 thirst: cold strings, low theme
ost(2,0,12,.36,31,1,.3,0);
for q,ch in((0,(67,70,74)),(3,(68,72,75)),(5,(66,70,73)),(8,(67,71,74)),(10,(69,73,76))):held('st',vT,2,q,q+(3 if q in(0,5) else 2),ch[:2],.4,.8);held('st',nT,2,q,q+(3 if q in(0,5) else 2),(ch[2],ch[0]+12),.4,.7)
for m,q,d in((43,0,3),(50,3,2),(49,5,5)):held('lo',cS,2,q,q+d*.97,[m],.55,1,[.7,1,.8])
swell(B[3],.4);roll(T(2,9),B[3],38,.45)
# 3 pumps: machine starts turning
bd(B[3],.6,'f_1');ost(3,0,10,.42,31,1,.4,.12,ramp=.12);ost(3,10,20,.52,31,1,.5,.2,.2,ramp=.15)
for q in np.arange(0,21,.5):vn.note(bus['st'],T(3,q)+hu(),(67,74,73,74)[int(q*2)%4] if q<10 else (70,77,76,77)[int(q*2)%4],.25,.35+.012*q,.7)
theme(3,0,[(43,3),(50,2),(49,5)],.42,.7,.35);theme(3,10,[(43,3),(50,2),(49,5)],.52,.8,.5,0,.3,3)
held('lo',cS,3,20,22,[43,50],.6,.8,[.4,1]);swell(B[4],.35);roll(T(3,19),B[4],43,.5);snare(T(3,21),.25,'mp_1');snare(T(3,21.5),.3,'f_1')
# 4 burners: two ignitions
b1,b2=MK['burners.7'],MK['burners.9']+.24
bd(B[4],.5,'mp_1');ost(4,0,7,.38,31,1,.35,0,ramp=.15);held('st',nT,4,0,7,[74,75],.35,.7,[.4,.6,1]);held('lo',cS,4,0,3,[43],.5,.9);held('lo',cS,4,3,5,[50],.55,.9);held('lo',cS,4,5,7,[49],.6,.9)
tutti(b1,43,.85,.75,.22,0);tutti(b2,46,.9,.8,.3,.2);roll(b1+.1,b2-.05,43,.4)
ost(4,10,17,.5,31,1,.55,.3,.25,.2,ramp=.25)
for q,r in((10,43),(11,44),(12,46),(13,44),(14,46),(15,48),(16,49)):triad(4,q,.95,r,.6+.03*(q-10),.75,.3)
swell(B[5],.42);roll(T(4,14.5),B[5],43,.55)
# 5 full flow -> the whole engine
qc=(MK['full.8']-.06-B[5])/(B[6]-B[5])*18;bd(B[5],.7,'ff_1');ost(5,0,qc-.6,.52,31,1,.5,.35,.35,.2,ramp=.3)
for q in np.arange(0,qc-.4,1/3):vn.note(bus['st'],T(5,q)+hu(),79 if int(q*3)%3 else 74,.2,.4+.03*q,.6)
for q,r in((0,43),(3,46),(5,45),(7,48)):triad(5,q,2.9 if q==0 else 1.9 if q<7 else qc-7.5,r,.62+.02*q,.75,.35)
swell(MK['full.8']-.06,.5);roll(T(5,5),MK['full.8']-.2,43,.8);tutti(MK['full.8']-.06,43,1,1.05,.55,.5)
r5=18-qc;theme(5,qc+.05,[(43,r5*.36),(50,r5*.24),(49,r5*.36)],.95,1,.95,.55,.7);ost(5,np.ceil(qc),18,.8,31,1,.8,.6,.5,.4)
for m in(67,74):held('st',vN,5,qc+.05,17.6,[m],.8,.8)
# 6 melt: the floor drops out
gong(B[6],.4,'mf');held('st',nT,6,0,8.4,[91,92],.3,.75,[.3,1,.9,1]);held('st',nT,6,2,8.4,[80],.3,.5,[.2,1]);held('lo',cB,6,0,8.6,[31],.45,1,[.5,1,.8]);held('lo',cT,6,3,8.6,[43,44],.35,.8,[.2,1])
for q in range(0,8):timp(T(6,q),43,.32,.5);timp(T(6,q+1/3) if q%2==0 else T(6,q+.5),43,.2,.35)
tm=MK['melt.11']-.05;swell(tm,.35);tutti(tm,43,.85,.75,.25,.25);ost(6,10,13,.55,31,1,.5,.2,.1);theme(6,9.6,[(49,3)],.6,.8,.6,0,.4)
# 7 the wall: small and exact, then it opens
for q in np.arange(0,11,.5):
    m=(67,74,73,67,70,74,73,70)[int(q*2)%8];vs.note(bus['st'],T(7,q)+hu(),m-12,.25,.32,.75);one(bus['st'],f'Strings/Harp/KSHarp_{"G3" if int(q*2)%4==0 else "D4"}_mf.wav',T(7,q),.32,-.5,cut=1.2,fade=.8) if int(q*2)%2==0 else None
held('lo',cS,7,0,5,[43],.4,.8,[.5,1]);held('lo',cS,7,5,8,[50],.45,.8);held('lo',cS,7,8,10.8,[49],.5,.8,[.8,1,1.2]);theme(7,5,[(55,3),(62,2.8)],.3,.6,0)
qw=(MK['wall.9']-.05-B[7])/(B[8]-B[7])*25;q8=(MK['wall.18']-.03-B[7])/(B[8]-B[7])*25;swell(T(7,qw),.42);roll(T(7,8.5),T(7,qw),43,.35);bd(T(7,qw),.7,'ff_1');gong(T(7,qw),.25,'mf')
for q,d,ch in((qw,3.6,(43,50,58,62,67,74,79)),(qw+3.6,3,(39,51,58,63,67,75,79)),(qw+6.6,q8-qw-6.8,(41,53,60,65,69,77,81))):
    for i,m in enumerate(ch):(cS if i<2 else vS if i<4 else vN).note(bus['lo' if i<2 else 'st'],T(7,q)+hu(),m,T(7,q+d)-T(7,q),.62,.85,.08,.35,[.7,1,.95])
    H.note(bus['br'],T(7,q),ch[3],T(7,q+d)-T(7,q),.5,.6,.08,.3,[.6,1,.9]);cb.note(bus['lo'],T(7,q),ch[0]-12,.5,.6,1)
ost(7,np.ceil(qw),20,.34,31,0,.3,0,ramp=.2);roll(T(7,17),T(7,q8),43,.6);swell(T(7,q8),.42);tutti(T(7,q8),43,.9,.85,.35,.2)
ost(7,21,25,.65,31,1,.6,.4,.35,.25)
for q,r in((21,43),(22,46),(23,48),(24,49)):triad(7,q,.95,r,.72,.75,.45)
roll(T(7,22),B[8],43,.7);swell(B[8],.5)
# 8 the answer
tutti(B[8],43,1,1.05,.5,.45);qa=(MK['answer.6']-.05-B[8])/(B[9]-B[8])*12;ost(8,0,10,.68,31,1,.65,.45,.45,.35);theme(8,0,[(43,3),(50,qa-3.1),(49,12-qa-.3)],.88,.9,.85,.5,.6)
for m,q,d in((67,0,3),(74,3,qa-3),(73,qa,11.8-qa),(79,0,3),(82,3,qa-3),(80,qa,11.8-qa)):held('st',vN,8,q,q+d,[m],.8,.75)
bd(T(8,qa),.9);timp(T(8,qa),43,.9,.8);crash(T(8,qa),.3);ost(8,10,12,.5,31,1,.5,.2);roll(T(8,10),B[9],43,.5)
# 9 back to the first picture: hammering, then a breath into the opening hit
bd(B[9],.7,'ff_1');ost(9,0,8.4,.6,31,1,.6,.35,.35,.35,ramp=.3);theme(9,0,[(43,3),(50,2),(49,3.2)],.7,.8,.7,.3,.5)
held('st',nT,9,0,8.4,[79,80],.5,.7,[.4,.7,1.1]);roll(T(9,4),T(9,8.6),43,.7);swell(D,.55)
if __name__=='__main__':
    for k,b in bus.items():print(k,round(20*np.log10(np.sqrt((b[:int(D*SR)]**2).mean())+1e-9),1))
    dry=bus['lo']*.72+bus['st']*1.35+bus['br']*1.2+bus['pc']*1.0;wet=hall(bus['lo']*.4+bus['st']*1.4+bus['br']*1.35+bus['pc']*.8);m=dry+wet*.75
    n=int(D*SR);tail=m[n:].copy();m=m[:n];m[:len(tail)]+=tail*np.linspace(1,0,len(tail))[:,None]*.6 # last ring carries into the loop
    from scipy.signal import butter,sosfilt
    m=sosfilt(butter(2,32,'high',fs=SR,output='sos'),m,axis=0);m/=np.abs(m).max()*1.02;sf.write('music.wav',m.astype('float32'),SR,subtype='FLOAT')
    e=[20*np.log10(np.sqrt((m[int(a*SR):int((a+.96)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-.9,.96)];print([round(x) for x in e])
