import numpy as np, soundfile as sf, json, os, subprocess as sp, re, sys
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000; TL=json.load(open('timeline.json')); N=round(TL['frames']/30*SR); cue=TL['cues']
def L(p):
    x,_=sf.read(p,always_2d=True); x=np.repeat(x,2,1) if x.shape[1]==1 else x; y=np.zeros((N,2)); y[:min(N,len(x))]=x[:N]; return y
mu,fx=L('audio/music_raw.wav'),L('audio/sfx_raw.wav'); vo=L('audio/vo.wav') if os.path.exists('audio/vo.wav') else np.zeros((N,2)); has=np.abs(vo).max()>0
rms=lambda x:np.sqrt((x**2).mean()+1e-12)
if has: vo*=10**(-19/20)/rms(vo[np.abs(vo).max(1)>.02])
def follow(x,a,r):
    e=np.abs(x).max(1); h=SR//200; e=e[:len(e)//h*h].reshape(-1,h).max(1); o=np.zeros(len(e)); s=0
    for i,v in enumerate(e): k=(a if v>s else r); s+=(v-s)*k; o[i]=s
    return np.interp(np.arange(len(x)),np.arange(len(o))*h,o)
sp_=np.clip(follow(vo,.5,.035)/.10,0,1) if has else np.zeros(N)
mu*=10**(-19.6/20 if has else -17/20)/rms(mu)
g=1-.69*sp_
t=np.arange(N)/SR
def auto(t0,t1,v,f=.25): return np.interp(t,[0,t0-f,t0,t1,t1+f,1e9],[1,1,v,v,1,1])
g*=auto(cue['guess']-.05,cue['deewar']-.03,.30,.25)            # hold the breath during the countdown
g*=auto(cue['gayab'],cue['taali']-.35,.03,.12)                 # the sound really disappears
g*=auto(cue['clap']-.10,cue['clap']+2.44,.02,.14)              # the ten echoes play alone
g*=np.interp(t,[0,.05,TL['frames']/30-.25,TL['frames']/30],[.75,1,1,.75])
g*=np.interp(t,[0,7.5,9,58],[1.9,1.9,1,1.1])                          # lift the quiet opening bars
mu=mu*g[:,None]; mid=sosfiltfilt(butter(1,[1200,3600],'band',fs=SR,output='sos'),mu,axis=0); mu-=mid*.45*sp_[:,None]
g_end=np.interp(t,[0,cue.get('voice_end',1e9)+.1,cue.get('voice_end',1e9)+.7,1e9],[1,1,1.35,1.35]); mu=mu*g_end[:,None]
fx*=(1-.42*sp_)[:,None]*(1.25 if has else 1.7)
for n,x in (('voice',vo),('music',mu),('sfx',fx)): sf.write(f'audio/stem_{n}.wav',x,SR,subtype='PCM_24'); print(n,'rms dB',round(20*np.log10(rms(x)),1))
x=vo+mu+fx; th=.72; a=np.abs(x); x=np.where(a>th,np.sign(x)*(th+(1-th)*np.tanh((a-th)/(1-th))),x); sf.write('audio/premix.wav',x,SR,subtype='PCM_24')
f='loudnorm=I=-14:TP=-1.6:LRA=9'; r=sp.run(['ffmpeg','-hide_banner','-i','audio/premix.wav','-af',f+':print_format=json','-f','null','-'],stderr=sp.PIPE,text=True).stderr; m=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',r)[-1]); print(m['input_i'],m['input_tp'],m['input_lra'])
out=sys.argv[1]
def enc(gain):
    sp.check_call(['ffmpeg','-v','error','-y','-i','picture.mp4','-i','audio/premix.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={gain}dB,alimiter=limit=0.70:attack=3:release=60:level=disabled,aresample=48000','-c:a','aac','-b:a','256k','-ar','48000','-t',str(TL['frames']/30),'-movflags','+faststart',out])
    r=sp.run(['ffmpeg','-hide_banner','-i',out,'-vn','-af',f+':print_format=json','-f','null','-'],stderr=sp.PIPE,text=True).stderr; return json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',r)[-1])
gain=-14-float(m['input_i'])
for _ in range(4):
    q=enc(gain); e=-14-float(q['input_i']); print('master',q['input_i'],q['input_tp']); 
    if abs(e)<.15: break
    gain+=e
