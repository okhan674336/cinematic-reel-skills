"""Word times (from the voice generation) -> Roman captions -> shots hung on spoken cues -> timeline.json"""
import json
TEMPO=1.02; LEAD=.05
INS=[(23.36,1.15),(43.97,2.62)]            # silence inserted into the take: (take time, seconds in the final film)
CUT=[]                                      # (a,b) take times removed
C=[
 [[('Yahan',1),('PHUSPHUSAO...',1)],[('aur',1),('38',1),('METRE',1),('DOOR,',1)],[('SAAF',1),('sunai',1),('dega!',1)]],
 [[('Na',1),('koi',1),('TAAR,',1)],[('na',1),('MIC.',1)],[('Bas...',1),('ek',1),('GUMBAD.',1)]],
 [[('Ye',1),('hai',1),('KARNATAKA',1),('ka',1)],[('GOL',1),('GUMBAZ.',1)],[('370',3),('SAAL',1),('purana.',1)]],
 [[('Khule',1),('MAIDAN',1),('mein,',1)],[('itni',1),('door,',1)],[('PHUSPHUSAHAT',1)],[('1,400',2),('GUNA',1)],[('KAMZOR',1),('pad',1)],[('jaati',1),('hai.',1)]],
 [[('Toh',1),('yahan',1),('AWAAZ',1)],[('pahunchi',1),('KAISE?',1)],[('SEEDHI...',1)],[('ya',1),('DEEWAR',1),('se?',1)]],
 [[('Jawab',1),('hai...',1)],[('DEEWAR!',1)],[('Awaaz',1),('usse',1)],[('CHIPAKKAR',1)],[('daudti',1),('hai.',1)]],
 [[('Gol',1),('deewar',1),('use',1)],[('MODTI',1),('rehti',1),('hai,',1)],[('BIKHARNE',1),('nahi',1)],[('deti.',1)]],
 [[('SABOOT?',1)],[('LORD',1),('RAYLEIGH',1),('ne',1)],[('beech',1),('mein',1)],[('RUKAWAT',1),('rakhi...',1)],[('koi',1),('ASAR',1),('nahi.',1)],[('Phir',1),('DEEWAR',1),('par',1)],[('2',1),('INCH',1),('ki',1)],[('PATTI',1),('lagayi...',1)],[('awaaz',1),('GAYAB!',1)]],
 [[('Aur',1),('yahan',1)],[('TAALI',1),('bajao,',1)],[('toh',1),('GOONJ',1)],[('10',1),('BAAR',1)],[('lautti',1),('hai.',1)]],
 [[('1922',3),('mein,',1)],[('C.',1),('V.',1),('RAMAN',1),('ne',1)],[('bhi',1),('is',1),('par',1)],[('PAPER',1),('likha.',1)]],
 [[('Par',1),('kya',1),('ye',1)],[('SOCHKAR',1),('banaya',1),('tha?',1)],[('Koi',1),('RECORD',1)],[('nahi',1),('milta!',1)]],
 [[('Toh',1),('RAAZ',1),('ki',1),('baat',1)],[('yahan',1),('kabhi',1)],[('MAT',1),('karna...',1)],[('KYUNKI...',1)]],
]
def f(t): return LEAD+(t-sum(max(0,min(t,b)-a) for a,b in CUT))/TEMPO+sum(d for a,d in INS if t>a)
W=[(w['start'],w['end']) for w in json.load(open('audio/words_raw.json')) if not w['text'].startswith('[')]
assert sum(n for c in C for cap in c for _,n in cap)==len(W),(sum(n for c in C for cap in c for _,n in cap),len(W))
END=f(54.97)+.03; F=round(END*30); END=F/30
caps=[];k=0;l0=[]
for li,c in enumerate(C):
    l0.append(len(caps))
    for cap in c:
        ts=[]
        for _,n in cap: ts.append(round(f(W[k][0]),3)); k+=n
        caps.append(dict(a=ts[0],b=round(f(W[k-1][1]),3),text=' '.join(r for r,_ in cap),times=ts,w=int((li==0 and cap is c[0]) or li==11)))
for i,c in enumerate(caps[:-1]): c['b']=min(c['b'],caps[i+1]['a']); c['b']=caps[i+1]['a'] if caps[i+1]['a']-c['b']<.3 else c['b']
caps[-1]['b']=END-.01; caps[0]['a']=0.; caps[0]['times'][0]=0.
W0=1
T=lambda l,c,w=0: caps[l0[l]+c]['times'][w]
CLAP=f(43.90)+.12
for q in caps:
    if q['a']<CLAP<q['b']: q['b']=round(CLAP,3)
st=[(0,0),(1,T(0,1)-.12),(2,T(0,2)-.10),(3,T(1,0)-.08),(4,T(1,2)-.05),(5,T(2,0)-.12),(6,T(2,2)-.08),(7,T(3,0)-.06),(8,T(3,2)-.06),(9,T(4,0)-.12),(10,T(4,2)-.10),(11,T(5,0)-.08),(12,T(5,2)-.10),(13,T(6,0)-.08),(14,T(6,2)-.06),(15,T(7,0)-.10),(16,T(7,1)-.08),(17,T(7,4)-.20),(18,T(7,5)-.08),(19,T(7,8)-.26),(20,T(8,0)-.10),(21,CLAP),(22,T(9,0)-.12),(23,T(10,0)-.10),(24,T(10,2)-.08),(25,T(11,0)-.10)]
fr=[round(max(0,s)*30) for _,s in st]+[F]
shots=[dict(id=i,a=fr[k],b=fr[k+1]) for k,(i,_) in enumerate(st)]
A={s['id']:s['a']/30 for s in shots}
cues=dict(seedhi=T(4,2)-A[10],ya=T(4,3,1)-A[10],deewar=T(5,1)-A[11],ruk=T(7,3)-A[16]+.05,patti=T(7,6)-A[18],clap=CLAP-A[20])   # local seconds, used by shots.js
abs_=dict(taar=T(1,0,2),mic=T(1,1,1),gumbad=T(1,2,2),y370=T(2,2),n1400=T(3,3),kaise=T(4,1,1),seedhi=T(4,2),ya=T(4,3,1),guess=f(23.10),deewar=T(5,1),chipak=T(5,3),modti=T(6,1),saboot=T(7,0),ruk=T(7,3)+.05,asar=T(7,4,1),patti=T(7,6),gayab=T(7,8,1),taali=T(8,1),clap=CLAP,raman=T(9,1,2),paper=T(9,3),kya=T(10,0),record=T(10,2),raaz=T(11,0),kyunki=T(11,3),voice_end=f(54.96))
json.dump(dict(frames=F,fps=30,shots=shots,caps=caps,local=cues,cues=abs_,edit=dict(tempo=TEMPO,lead=LEAD,ins=INS,cut=CUT)),open('timeline.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    print(F,END); print(' '.join(f"{s['id']}:{(s['b']-s['a'])/30:.2f}" for s in shots)); print(abs_)
