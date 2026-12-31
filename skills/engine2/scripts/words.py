"""Transcript of the one voice take -> words.txt, checked word by word against the script.
usage: words.py transcript.json   (any JSON that holds {"words":[{"text","type","start","end"}...]} somewhere: a transcript, or the saved answer of creative_get_flow_run_status)"""
import base
import json,re,sys
def find(x):  # the first list of timed words, wherever the tool put it
    if isinstance(x,dict):
        if isinstance(x.get('words'),list) and x['words'] and 'start' in x['words'][0]:return x
        x=list(x.values())
    for y in x if isinstance(x,list) else []:
        r=find(y)
        if r:return r
d=find(json.loads(base.read(sys.argv[1]))) or sys.exit('No timed words in this file.')
w=[x for x in d['words'] if x.get('type','word')=='word'];dev=' '.join(json.loads(base.read('short.json'))['devanagari']).split()
c=lambda s:re.sub(r'[^\u0904-\u0939\u0958-\u0961]','',s.replace('\u093c',''))
bad=[(i,a['text'],b) for i,(a,b) in enumerate(zip(w,dev)) if c(a['text'])!=c(b)]
print(len(w),'spoken /',len(dev),'written; differences:',bad)
if len(w)!=len(dev):sys.exit('Word counts differ. Fix by hand: one start/end pair per written word.')
base.write('words.txt',' '.join(f"{x['start']} {x['end']}" for x in w)+'\n');print('last word ends',w[-1]['end'])
