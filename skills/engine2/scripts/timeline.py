"""short.json + words.txt -> timeline.json (beats, word marks, captions, edit list).
words.txt holds "start end" in seconds for every spoken word. Without it, an estimated timing is used for previews only."""
import base
import json,re
S=json.loads(base.read('short.json'))
# start,end of each spoken word, from the transcription of the single take
import os
def est():
    W=[];t=.15
    for l in S['devanagari']:
        for w in l.split():
            d=.13+.052*len(re.sub(r'[^\w]','',w))*1.0;W.append((t,t+d));t+=d+.02+(.3 if re.search(r'[।?!…]$',w) else .12 if w.endswith(',') else 0)
    return W
if os.path.exists('words.txt'):
    W=[float(x) for x in base.read('words.txt').split()];W=list(zip(W[::2],W[1::2]))
else:W=est()
rom=[l.replace('...',' ').split() for l in S['lines']];dev=[l.split() for l in S['devanagari']]
for r,d in zip(rom,dev):assert len(r)==len(d),(len(r),len(d),r,d)
assert sum(map(len,dev))==len(W)
TEMPO,LEAD,TRIM,TAIL=1.06,.15,.11,.35
if not os.path.exists('words.txt'):TEMPO=.78
cuts=[]  # (from,to) pieces of silence removed from the take
for (a,b),(c,d) in zip(W,W[1:]):
    if c-b>=.235:m=(b+c)/2+.02;cuts.append((round(m-TRIM/2,3),round(m+TRIM/2,3)))
if os.path.exists('cuts.json') and os.path.exists('words.txt'):cuts=[tuple(c) for c in json.loads(base.read('cuts.json'))]  # from cuts.py: real pauses in the recording
def nt(t):return LEAD+(t-sum(min(max(t-a,0),b-a) for a,b in cuts))/TEMPO
i=0;beats=[];caps=[];marks={}
HERO=set(S.get('hero',[]))
for bi,(r,id_) in enumerate(zip(rom,S['ids'])):
    beats.append(round(nt(W[i][0])-(.12 if bi else .15),3));grp=[]
    for k,w in enumerate(r):
        t0,t1=nt(W[i][0]),nt(W[i][1]);cl=re.sub(r'[^\w]','',w);marks[f'{id_}.{k}']=round(t0,3)
        grp.append(dict(w=re.sub(r'[,.]$','',w) if not w.endswith('?') else w,t=round(t0,3),y=int(cl.isupper() and len(cl)>1),h=int(cl in HERO)))
        end=bool(re.search(r'[.,?!]$',w)) or k==len(r)-1;chars=sum(len(g['w']) for g in grp)
        pe=next(q for q in range(k,len(r)) if re.search(r'[.,?!]$',r[q]) or q==len(r)-1);nxt=pe-k
        if end or (nxt>1 and (len(grp)>=3 and nxt==3 or len(grp)>=4 or chars>=19)):caps.append(dict(t0=grp[0]['t'],t1=round(t1,3),w=grp));grp=[]
        i+=1
dur=round(nt(W[-1][1])+TAIL,3);dur=round(round(dur*30)/30,4)
for a,b in zip(caps,caps[1:]):a['t1']=b['t0']-.02 if b['t0']-a['t1']<.6 else a['t1']+.3
caps[-1]['t1']=dur
base.write('timeline.json',json.dumps(dict(dur=dur,beats=beats,caps=caps,marks=marks,ids=S['ids'],edit=dict(cuts=cuts,tempo=TEMPO,lead=LEAD)),indent=0))
print(dur,beats);print([' '.join(w['w'] for w in c['w']) for c in caps])
