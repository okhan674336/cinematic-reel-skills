"""Voice (if present) + score + effects -> master.wav. usage: mix.py [voice.mp3]"""
import base
import numpy as np,json,soundfile as sf,sys,subprocess,os
from scipy.signal import butter,sosfiltfilt,sosfilt
SR=48000;TL=json.loads(base.read('timeline.json'));D=TL['dur'];N=int(D*SR);M=TL['marks']
mu=sf.read('music.wav')[0][:N];fx=sf.read('sfx.wav')[0][:N]
mu=mu-.32*sosfiltfilt(butter(1,[120,330],'band',fs=SR,output='sos'),mu,axis=0)
mu=mu+.7*sosfiltfilt(butter(1,1800,'high',fs=SR,output='sos'),mu,axis=0)
def lufs(x):
    sf.write(base.tmp('l.wav'),x.astype('float32'),SR,subtype='FLOAT');o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',base.tmp('l.wav'),'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(o.split('Summary')[1].split('I:')[1].split('LUFS')[0])
def to(x,l):return x*10**((l-lufs(x))/20)
def sm(a,up,dn): # envelope follower
    o=np.zeros_like(a);v=0;ku,kd=1-np.exp(-1/(up*200)),1-np.exp(-1/(dn*200))
    for i,x in enumerate(a):v+=(x-v)*(ku if x>v else kd);o[i]=v
    return o
fr=np.arange(0,N,SR//200);vo=None
sp=np.zeros(len(fr))
if len(sys.argv)>1:
    subprocess.run(['ffmpeg','-y','-v','error','-i',sys.argv[1],'-c:a','pcm_f32le',base.tmp('voice.wav')],check=True)
    raw,s0=sf.read(base.tmp('voice.wav'));raw=raw.mean(1) if raw.ndim>1 else raw;keep=[];a=0
    for x,y in TL['edit']['cuts']:keep.append(raw[int(a*s0):int(x*s0)]);a=y
    keep.append(raw[int(a*s0):]);f=int(.004*s0)
    for k in keep:n_=min(f,len(k)//2);k[:n_]*=np.linspace(0,1,n_);k[-n_:]*=np.linspace(1,0,n_)
    o=np.concatenate(keep)  # cuts sit in silence; short fades, no overlap, so timing stays exact
    sf.write(base.tmp('v.wav'),o,s0);
    subprocess.run(['ffmpeg','-y','-v','error','-i',base.tmp('v.wav'),'-af',f"atempo={TL['edit']['tempo']},highpass=f=75,equalizer=f=230:t=q:w=1:g=-2,equalizer=f=3400:t=q:w=1.1:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2",'-ar',str(SR),'-ac','1',base.tmp('v2.wav')],check=True)
    v=sf.read(base.tmp('v2.wav'))[0];z=np.zeros(N);L=int(TL['edit']['lead']*SR);k=min(len(v),N-L);z[L:L+k]=v[:k];vo=to(np.stack([z,z],1),-15.2)
    e=np.abs(vo[:,0]);sp=np.array([e[i:i+SR//200*4].max() for i in fr])>.03
else: pass
g=sm(np.convolve(sp,np.ones(13),"full")[6:6+len(sp)].clip(0,1),.03,.3);G=np.interp(np.arange(N),fr,g)[:,None]
if vo is None:m=to(mu,-16)+to(fx,-20)
else:
    mu=to(mu,-18.5);fx=to(fx,-21.5);b=sosfiltfilt(butter(2,[350,4200],'band',fs=SR,output='sos'),mu,axis=0) ;fb=sosfiltfilt(butter(2,[350,4200],"band",fs=SR,output="sos"),fx,axis=0)  # make room in the speech band first
    m=vo+(mu-b*G*.62)*10**(-8*G/20)+(fx-fb*G*.5)*10**(-8.5*G/20)
if vo is not None:
    q=np.interp(np.arange(N)/SR,[0,.1,.16,1.0,1.3],[0,0,-5,-4,0])
    for mark,db in json.loads(base.read('short.json')).get('duck',[]):  # e.g. [["hook.11",-6]]: these words stay clear of a loud effect
        k=M[mark];q=q+np.interp(np.arange(N)/SR,[k-.1,k-.04,k+.32,k+.6],[0,db,db,0])
    q=q[:,None];m=vo+(m-vo)*10**(q/20)  # opening hit steps back for the first word
# soft limiter with look-ahead
def limit(x,c=.70):
    p=np.abs(x).max(1);w=int(.004*SR);from_=np.maximum.reduceat(p,np.arange(0,N,w));need=np.minimum(1,c/np.maximum(from_,1e-9));q=np.minimum(np.minimum(need,np.r_[need[1:],1]),np.r_[1,need[:-1]]);o=q.copy()
    for i in range(1,len(o)):o[i]=min(q[i],o[i-1]+.02)
    return x*np.interp(np.arange(N),np.arange(len(o))*w+w/2,o)[:,None]
for _ in range(4):m=limit(m*10**((-14-lufs(m))/20))
f=int(.004*SR);m[:f]*=np.linspace(0,1,f)[:,None];m[-f:]*=np.linspace(1,0,f)[:,None]
OUT=sys.argv[2] if len(sys.argv)>2 else 'master.wav'
if vo is not None:sf.write(base.tmp('vo.wav'),vo,SR)
sf.write(OUT,m.astype('float32'),SR,subtype='FLOAT');print('LUFS',lufs(m),'peak',20*np.log10(np.abs(m).max()))
