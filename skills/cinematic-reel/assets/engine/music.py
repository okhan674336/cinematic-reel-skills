"""BGM: L. van Beethoven, Piano Sonata No.14 Op.27 No.2 ('Moonlight'), 1st movement (1802, public domain). New programmed orchestral performance."""
import numpy as np, tinysoundfont, json, soundfile as sfile
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; TL=json.load(open('timeline.json')); END=TL['frames']/30; cue=TL['cues']
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def m(s): return N[s[0]]+s.count('#')+12*(int(s[-1])+1)
# bar: (4 triplet groups), bass (note, beat, length), melody (note, beat, length)
B={1:([('G#3','C#4','E4')]*4,[('C#2',0,4)],[]),2:([('G#3','C#4','E4')]*4,[('B1',0,4)],[]),
 3:([('A3','C#4','E4')]*2+[('A3','D4','F#4')]*2,[('A1',0,2),('F#1',2,2)],[]),
 4:([('G#3','B#3','F#4'),('G#3','C#4','E4'),('G#3','C#4','D#4'),('F#3','B#3','D#4')],[('G#1',0,2),('G#1',2,2)],[]),
 5:([('E3','G#3','C#4')]+[('G#3','C#4','E4')]*3,[('C#2',0,4)],[('G#4',3,.75),('G#4',3.75,.25)]),
 6:([('G#3','D#4','F#4')]*4,[('B#1',0,4)],[('G#4',0,3),('G#4',3,.75),('G#4',3.75,.25)]),
 7:([('G#3','C#4','E4')]*2+[('A3','C#4','F#4')]*2,[('C#2',0,2),('F#1',2,2)],[('G#4',0,2),('A4',2,2)]),
 8:([('G#3','B3','E4')]*2+[('A3','B3','D#4')]*2,[('B1',0,2),('B1',2,2)],[('G#4',0,2),('F#4',2,1),('B4',3,1)])}
seq=[1,2,3,4,5,6,7,8,1,2,3,4,5,6,7,4]; beat=END/len(seq)/4; print('bpm',60/beat)
s=tinysoundfont.Synth(samplerate=SR,gain=-6); sid=s.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2')
for c,p in {0:0,1:46,2:43,3:48,4:60,5:44,6:52,7:47,8:8,10:42}.items(): s.program_select(c,sid,0,p)   # piano harp bass strings horn tremolo choir timpani celesta celli
s.program_select(15,sid,128,48); ev=[]
r=np.random.default_rng(4)
def note(c,p,t,d,v): t=max(0,t+r.normal(0,.006)); ev.append((t,1,c,p,int(np.clip(v,1,122)))); ev.append((min(END-.01,t+d),0,c,p,0))
inten=lambda t:np.interp(t,[0,6,8,17,21,24.2,25,30,38,40,45,48,54,END],[.25,.35,.62,.5,.42,.40,.80,.92,.85,.6,.5,.72,.62,.3])
for i,b in enumerate(seq):
    g,bs,ml=B[b]; t0=i*4*beat
    for q,tr in enumerate(g):
        for k,n in enumerate(tr):
            t=t0+(q+k/3)*beat; I=inten(t); v=38+46*I+(8 if k==0 else 0); note(0,m(n),t,beat*.9,v); 
            if I>.45: note(1,m(n)+12,t,beat*.5,v-12)
            if I>.7: note(10,m(n)-12,t,beat*.28,v-6)
            if I<.45 and k==2: note(8,m(n)+24,t,beat,30)
        if inten(t0+q*beat)>.55: 
            for n in tr[1:]: note(5,m(n)+12,t0+q*beat,beat*.98,30+46*inten(t0+q*beat))
    for n,a,d in bs:
        t=t0+a*beat; I=inten(t); note(2,m(n)+12,t,d*beat*.97,56+44*I); note(3,m(n)+12,t,d*beat*.99,40+44*I); note(3,m(n)+19,t,d*beat*.99,28+40*I); note(7,m(n)+12,t,1.2,40+60*I)
        if I>.6: note(4,m(n)+24,t,d*beat*.97,44+30*I)
    for n,a,d in ml:
        t=t0+a*beat; I=inten(t); note(6,m(n),t,d*beat*.95,60+44*I); note(4,m(n),t,d*beat*.95,40+46*I); note(3,m(n)+12,t,d*beat*.95,40+40*I)
    for q in range(8):                                             # low heartbeat pulse, then driving toms
        t=t0+q*beat/2; I=inten(t)
        if I>.55: ev.append((t,1,15,36 if q%2==0 else 41,int(40+62*I-(14 if q%2 else 0))))
        elif q in(0,1): ev.append((t if q==0 else t0+beat*.36,1,15,36,int(44+30*I)))
for c in ('deewar','gumbad'): ev.append((cue[c],1,15,49,80))
ev.sort(key=lambda e:(e[0],e[1])); buf=[];cur=0
for t,on,c,p,v in ev:
    n=int(min(t,END)*SR)-cur
    if n>0: buf.append(np.frombuffer(s.generate(n),np.float32).reshape(-1,2)); cur+=n
    (s.noteon(c,p,v) if on else s.noteoff(c,p))
n=int(END*SR)-cur
if n>0: buf.append(np.frombuffer(s.generate(n),np.float32).reshape(-1,2))
x=np.vstack(buf)[:int(END*SR)].astype(float); L=int(3.2*SR); ir=r.standard_normal((L,2))*np.exp(-np.arange(L)/SR*2.2)[:,None]; ir=sosfilt(butter(2,[160,4800],'band',fs=SR,output='sos'),ir,axis=0); ir[:int(.03*SR)]=0; ir/=np.sqrt((ir**2).sum(0))
x=x+.55*np.stack([fftconvolve(x[:,i],ir[:,i])[:len(x)] for i in(0,1)],1); x/=np.abs(x).max()/.8; sfile.write('audio/music_raw.wav',x,SR); print('music',len(x)/SR)
