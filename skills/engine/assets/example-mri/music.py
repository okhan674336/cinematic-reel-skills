"""Music: adapted from Antonio Vivaldi, Concerto in F minor "L'inverno" (Winter), Op. 8 No. 4, RV 297, published 1725, public domain.
Its shivering repeated quavers that pile up into a chord, and its chain of falling fifths, are cut to this film and newly performed with VSCO 2 Community Edition samples (CC0)."""
import numpy as np,json,soundfile as sf
from smp import *
TL=json.load(open('timeline.json'));B=TL['beats']+[TL['dur']];D=TL['dur'];MK=TL['marks'];N=int((D+3)*SR);bus={k:np.zeros((N,2),'float32') for k in('lo','st','br','pc')}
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
TIM={41:('3',87.3/70.7),36:('1',65.4/45.8),48:('5',130.8/93.9),47:('5',123.5/93.9),42:('3',92.5/70.7),35:('1',61.7/45.8),54:('5',185/93.9)}
def timp(t,m,v=.6,g=1):n,r=TIM[m];V='v4' if v>.75 and n!='1' else 'v3' if v>.4 else 'v1';one(bus['pc'],f'Percussion/Timpani/Timpani{n}_Hit_{V}_rr{1+int(rg.random()>.5)}_Sum.wav',t,g*(.25+v),.15,r)
def roll(t0,t1,m=47,g=.6):
    n,r=TIM[m];b=np.zeros((N,2),'float32');one(b,f'Percussion/Timpani/Rolls/Timpani{n}_Roll_v{4 if n=="5" else 5}_rr1_Sum.wav',t0,1,.15,r,cut=t1-t0+.12,fade=.14);i,j=int(max(0,t0)*SR),min(N,int((t1+.12)*SR));b[i:j]*=np.linspace(.1,1,j-i)[:,None]**1.7;bus['pc'][:]+=b*g
# theme in quavers: (start, length, midi), four bars of 4/4 = 32 quavers
def ph(x):
    o=[];q=0
    for m,d in x:o.append((q,d,m));q+=d
    return o

HP=Inst('Strings/Harp',-.15,.8)
F0,F1,F2,F3=B[1],B[3],B[4],B[5]
IMP=MK['hook.11']-.12+.62        # the cylinder hits
MEL=MK['melt.10']-.05;QN=MK['quench.8']-.06;ZR=MK['zero.4']
def stab(t,v=.95,g=1,ch=(41,48,53,56,60,65),dur=.5):
    for m in ch:(TBs if m<58 else TPs).note(bus['br'],t,m,dur,v,.8*g);Hs.note(bus['br'],t,m if m<72 else m-12,dur,v,.7*g);vn.note(bus['st'],t,m+12 if m+12>=55 else m+24,.3,v,.8*g);cs.note(bus['lo'],t,m if m<60 else m-12,.3,v,.9*g)
    TUs.note(bus['br'],t,29,dur,v,1.1*g);cb.note(bus['lo'],t,29,.4,v,1.2*g);timp(t,41,v,.9*g);bd(t,.9*g)
def grid(a,b,per):n=max(1,int(round((b-a)/per)));return [a+(b-a)*i/n for i in range(n)],(b-a)/n
def shiver(a,b,rows,v0,v1,per=.232,g=1,b_='st'):
    """repeated quavers; rows = [(instrument, midi, start fraction)] so the chord piles up"""
    T,d=grid(a,b,per)
    for i,t in enumerate(T):
        k=i/len(T);v=v0+(v1-v0)*k
        for ins,m,f in rows:
            if k>=f:ins.note(bus['lo' if ins in(cs,cb) else b_],t+hu(),m,d*.55,v*(1.12 if i%4==0 else .9),g)
def seq(a,b,chs,v,brass=0,tim=1,g=1,oct_=0):
    """Vivaldi's chain of fifths: running violins over a striding bass; one chord = 8 semiquavers"""
    d=(b-a)/(len(chs)*8)
    for c,(root,third,fifth) in enumerate(chs):
        t0=a+c*8*d;fig=[fifth,fifth,fifth,fifth,third,third,root,third]
        for i,m in enumerate(fig):
            t=t0+i*d;vn.note(bus['st'],t+hu(),m+12+oct_,d*.7,v*(1.12 if i%4==0 else .9),.9*g);vs.note(bus['st'],t+hu(),(root if i%2 else third),d*.7,v*.9,.75*g)
        for i in(0,2,4,6):cs.note(bus['lo'],t0+i*d+hu(),(root-12)-(12 if root-12>52 else 0),d*1.4,v,1.0*g);cb.note(bus['lo'],t0+i*d+hu(),(root-24)-(12 if root-24>45 else 0),d*1.4,v,1.0*g)
        if tim:timp(t0,41 if c%2==0 else 48,.45+.4*v,.45*g);timp(t0+4*d,36,.35+.3*v,.35*g)
        if brass:
            for m in(root,third,fifth):H.note(bus['br'],t0,m-12 if m>64 else m,8*d*.95,v*brass,.55*g,.03,.12);
            TB.note(bus['br'],t0,(root-12)-(12 if root-12>50 else 0),8*d*.95,v*brass,.6*g,.03,.12)
FM,BBM,EB,AB,DB,GD,C_=[(65,68,72),(58,61,65),(63,67,70),(56,60,63),(61,65,68),(55,58,61),(60,64,67)]
# 1. hook: the plug comes out, a hush in the dark, the cylinder hits
stab(0);crash(0,.22)
for i,m in((cT,41),(vT,53),(nT,68)):i.note(bus['st'],MK['hook.4'],m,IMP-MK['hook.4']-.15,.4,.55,.15,.08,[.3,.5,1])
roll(IMP-1.1,IMP-.04,41,.6);stab(IMP,1,.95,(41,48,53,56,59,65));crash(IMP,.26);gong(IMP,.22)
# 2. the shiver begins: one note, then the next, until the chord is full
shiver(F0,B[2],[(cs,41,0),(cb,29,0),(vs,55,.3),(vn,58,.62)],.34,.55)
swell(MK['meet.9'],.3);stab(MK['meet.9'],.6,.5);timp(MK['meet.9'],41,.7,.5)
shiver(B[2],F1,[(cs,41,0),(cb,29,0),(vs,56,0),(vn,61,.0),(vn,65,.35),(vs,60,.6)],.42,.66)
for t,ch in((MK['body.6'],(65,68,72,77)),(MK['body.11'],(61,65,68,73)),(MK['body.15'],(60,64,67,72,76))):
    for j,m in enumerate(ch):HP.note(bus['st'],t+.045*j,m,1.4,.6,.9)
# 3. knocking: everyone short and hard, on the scanner's own beat
t0=MK['noise.2']+.143
for t in np.arange(t0,MK['noise.4'],.571/2):stab(t,.6 if abs((t-t0)/.571-round((t-t0)/.571))<.2 else .35,.45,(41,48,53,56))
seq(MK['noise.4'],F2,[FM,BBM,C_,FM],.68,0,1,.95)
swell(F2,.45)
# 4. the full chain of fifths for the wire and the current
stab(F2,.8,.7);crash(F2,.2);seq(F2,F3,[FM,BBM,EB,AB,DB,GD,C_],.82,.6,1,1)
# 5. copper heats: rising tremolo, then the break
for k,m in enumerate((53,55,56,58,60,61,63,64)):
    a=F3+(MEL-F3)*k/8;d=(MEL-F3)/8
    for i,o in((cT,-12),(vT,0),(nT,12)):i.note(bus['st'],a,m+o,d*1.15,.4+.07*k,.5,.03,.05)
roll(MEL-1.6,MEL-.03,36,.75);stab(MEL,.95,.95,(36,48,52,55,58,64));crash(MEL,.3)
# 6. deep cold: almost nothing but ice
C0,C1=B[6],B[7]
for m,v in((89,.3),(84,.25)):nT.note(bus['st'],C0+.1,m,C1-C0,v,.4,.4,.4,[.5,1,.8,1])
shiver(C0+.05,MK['cold.8'],[(vs,56,0),(vn,65,.4)],.22,.3,.232,.7)
stab(MK['cold.8'],.5,.45,(41,48,53,56));gong(MK['cold.8'],.25)
for i,(t,m) in enumerate(zip(np.linspace(C0+.2,C1-.3,18),(77,72,68,65,77,73,70,65,75,72,67,63,73,68,65,61,72,67))):HP.note(bus['st'],t+hu(),m,1.3,.42,.75)
for m in(29,41):cB.note(bus['lo'],C0+.1,m if m>28 else 41,C1-C0,.4,.5,.2,.4)
# 7. no resistance: the harmony opens into the major
for i,m in((cS,44),(vS,56),(vS,60),(vN,63),(vN,72)):i.note(bus['st' if i is not cS else 'lo'],B[7],m,ZR-B[7],.5,.7,.1,.2,[.4,.7,1])
swell(ZR,.35);stab(ZR,.75,.6,(44,51,56,60,63,68))
for i,m in((cS,44),(vS,60),(vN,68),(vN,75),(H,56),(H,63)):i.note(bus['br' if i is H else 'st' if i is not cS else 'lo'],ZR+.05,m,B[8]-ZR,.6,.62,.06,.25,[.8,1,1,.7])
for k,t in enumerate(np.arange(ZR+.1,B[8]-.2,.145)):HP.note(bus['st'],t+hu(),(68,72,75,80,84,80,75,72)[k%8],.6,.5,.8)
# 8. the button: heartbeat, a held breath, then everything
for t in np.arange(B[8]+.1,QN-.35,.62):timp(t,41,.45,.55);bd(t,.3,'f_1')
nT.note(bus['st'],B[8],77,QN-B[8]-.2,.35,.4,.2,.05,[.3,.6,1]);cT.note(bus['st'],B[8],40,QN-B[8]-.2,.4,.5,.2,.05,[.4,.7,1])
stab(QN,1,1.15);crash(QN,.45);gong(QN,.45,'ff');bd(QN+.07,.8)
seq(QN+.35,B[9],[FM,BBM,EB,AB,DB,GD,C_],.95,.85,1,1.1)
RO=MK['quench.15']-.08;crash(RO,.32);bd(RO,.8)
for i,m in((TP,77),(TP,72),(H,65),(H,60),(TB,53),(TU,29)):i.note(bus['br'],RO,m,B[9]-RO-.1,.8,.55,.03,.25,[.8,1,.8])
# 9. the empty room, and back into the first chord
stab(B[9],.85,.75);shiver(B[9]+.1,D-.1,[(cs,41,0),(cb,29,0),(vs,56,.3),(vn,65,.55)],.4,.8,.225)
for i,m in((cT,36),(vT,52),(nT,67)):i.note(bus['st'],MK['loop.5'],m,D-MK['loop.5']-.04,.55,.6,.2,.04,[.3,.6,1])
roll(D-1.5,D,36,.85);swell(D,.55)
if __name__=='__main__':
    for k,b in bus.items():print(k,round(20*np.log10(np.sqrt((b[:int(D*SR)]**2).mean())+1e-9),1))
    dry=bus['lo']*.95+bus['st']*1.25+bus['br']*.9+bus['pc']*.8;wet=hall(bus['lo']*.6+bus['st']*1.2+bus['br']*1.1+bus['pc']*.7,2.2);m=dry+wet*.6;n=int(D*SR);tail=m[n:].copy();m=m[:n];m[:len(tail)]+=tail*np.linspace(1,0,len(tail))[:,None]*.5
    from scipy.signal import butter,sosfilt
    m=sosfilt(butter(2,32,'high',fs=SR,output='sos'),m,axis=0);m=np.tanh(m/np.abs(m).max()*1.7);m/=np.abs(m).max()*1.02;sf.write('music.wav',m.astype('float32'),SR,subtype='FLOAT')
    print([round(20*np.log10(np.sqrt((m[int(a*SR):int((a+.96)*SR)]**2).mean())+1e-9)) for a in np.arange(0,D-.9,.96)])
