"""Hindi subtitle file from the script and the real timing. usage: srt.py OUT.hi_IN.srt   (the .hi_IN part tells Facebook the language)"""
import base
import json,sys
T=json.loads(base.read('timeline.json'));dev=json.loads(base.read('short.json'))['devanagari'];D=[w for l in dev for w in l.split()];ends=set();c=0
for l in dev:c+=len(l.split());ends.add(c)
O=[];i=0
for cap in T['caps']:
    n=len(cap['w']);w=D[i:i+n];i+=n;txt=' '.join(w)
    if O and O[-1][3] not in ends and len(O[-1][2]+' '+txt)<=42 and O[-1][2][-1] not in '।?!…':O[-1][1:]=[cap['t1'],O[-1][2]+' '+txt,i]
    else:
        if O and O[-1][3] not in ends and w[0] in('है…','है।','हैं।','है','हैं'):O[-1][2]+=' '+w[0];txt=' '.join(w[1:])  # never start a line with a stray verb ending
        if txt:O.append([cap['t0'],cap['t1'],txt,i])
assert i==len(D),(i,len(D))
f=lambda x:f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(round(x%1*1000))%1000:03d}"
base.write(sys.argv[1],'\n'.join(f"{k+1}\n{f(a)} --> {f(b)}\n{t}\n" for k,(a,b,t,_) in enumerate(O)));print(len(O),'subtitles ->',sys.argv[1])
