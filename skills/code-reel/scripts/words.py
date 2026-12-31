"""Transcript of the one voice take -> words.txt, checked word by word against the script.
usage: words.py transcript.json   (any JSON holding {"words":[{"text","type","start","end"}...]}, at the top or under "transcripts")"""
import json,re,sys
d=json.load(open(sys.argv[1]));d=d['transcripts'][0] if 'transcripts' in d else d
w=[x for x in d['words'] if x.get('type','word')=='word'];dev=' '.join(json.load(open('short.json'))['devanagari']).split()
c=lambda s:re.sub(r'[^\u0904-\u0939\u0958-\u0961]','',s.replace('\u093c',''))
bad=[(i,a['text'],b) for i,(a,b) in enumerate(zip(w,dev)) if c(a['text'])!=c(b)]
print(len(w),'spoken /',len(dev),'written; differences:',bad)
if len(w)!=len(dev):sys.exit('Word counts differ. Fix by hand: one start/end pair per written word.')
open('words.txt','w').write(' '.join(f"{x['start']} {x['end']}" for x in w)+'\n');print('last word ends',w[-1]['end'])
