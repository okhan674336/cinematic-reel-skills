"""Find the real pauses in the recorded voice and trim only those.
Word times from a transcript often include the pause, so trimming by them alone can clip a syllable. This looks at the sound itself.
usage: cuts.py voice.mp3 [keep=0.30] [most=0.25]   writes cuts.json (then run timeline.py again)
       cuts.py voice.mp3 --check                   lists any trim in timeline.json that would remove speech"""
import base
import sys,json,subprocess,numpy as np,soundfile as sf
subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[1],'-ac','1',base.tmp('cuts.wav')],check=True);x,s=sf.read(base.tmp('cuts.wav'));h=s//200
e=np.array([np.sqrt((x[i:i+h]**2).mean()+1e-12) for i in range(0,len(x)-h,h)]);db=20*np.log10(e/np.percentile(e,95))
if '--check' in sys.argv:
    C=json.loads(base.read('timeline.json'))['edit']['cuts'];bad=[(a,b,round(float(db[int(a*200):int(b*200)+1].max()),1)) for a,b in C if db[int(a*200):int(b*200)+1].max()>-28]
    print(len(C),'trims;','ALL IN SILENCE' if not bad else f'CLIPS SPEECH: {bad}');sys.exit(bool(bad))
keep=float(sys.argv[2]) if len(sys.argv)>2 else .30;most=float(sys.argv[3]) if len(sys.argv)>3 else .25;q=db<-36;i=0;C=[];P=0
while i<len(q):
    if not q[i]:i+=1;continue
    j=i
    while j<len(q) and q[j]:j+=1
    L=(j-i)/200;P+=L*(L>=.15)
    if L>keep and i>20 and j<len(q)-60:k=min(L-keep,most);m=(i+j)/400+.01;C.append((round(m-k/2,3),round(m+k/2,3)))
    i=j
base.write('cuts.json',json.dumps(C));print(f'{len(C)} pauses trimmed, {sum(b-a for a,b in C):.2f} s removed (pauses in the take: {P:.1f} s). Now run timeline.py and check the length.')
