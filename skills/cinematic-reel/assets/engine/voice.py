"""Edits the single approved take to the plan in timeline.py: inserts the two planned silences, sets the tempo, and places whispers in space."""
import json,subprocess as sp,numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; src=sys.argv[1] if len(sys.argv)>1 else 'audio/take.mp3'; TL=json.load(open('timeline.json')); E=TL['edit']; cue=TL['cues']; D=TL['frames']/30; N=int(D*SR)
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy(); dur=len(x)/SR; W=json.load(open('audio/words_raw.json'))
print('take',round(dur,2),'s; words end',W[-1]['end']); assert abs(dur-54.88)<.6,'wrong or truncated take: length does not match the word times'
lv=lambda a,b:20*np.log10(np.abs(x[int(a*SR):int(b*SR)]).max()+1e-6)
print('speech level',round(lv(5,10),1),'last word',round(lv(54.2,54.85),1))
# find the quietest 40 ms near each planned insert so no syllable is cut
parts=[];p=0
for t,d in E['ins']:
    c=[(np.abs(x[int(u*SR):int((u+.04)*SR)]).max(),u) for u in np.arange(t-.22,t+.10,.01)]; l,u=min(c); print('insert',t,'->',round(u,2),'level',round(20*np.log10(l+1e-6),1)); i=int((u+.02)*SR)
    s=x[p:i].copy(); s[-480:]*=np.linspace(1,0,480); parts+=[s,np.zeros(int(d*E['tempo']*SR),np.float32)]; p=i
s=x[p:].copy(); s[:480]*=np.linspace(0,1,480); parts.append(s); y=np.concatenate(parts); sf.write('audio/vo_edit.wav',y,SR)
sp.check_call(['ffmpeg','-v','error','-y','-i','audio/vo_edit.wav','-af',f"atempo={E['tempo']},highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.2,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-22dB:ratio=2.8:attack=6:release=110:makeup=3dB",'-ar',str(SR),'-ac','1','audio/vo_mono.wav'])
y,_=sf.read('audio/vo_mono.wav'); z=np.zeros(N); i=int(E['lead']*SR); n=min(len(y),N-i); z[i:i+n]=y[:n]; z[-960:]*=np.linspace(1,0,960)
q=np.arange(N)/SR; sh={s['id']:s['a']/30 for s in TL['shots']}
# pan: hook whisper close on the left, then centre; last whisper drifts left so the loop joins
pan=np.interp(q,[0,sh[1]-.12,sh[1]+.05,sh[25]-.05,sh[25]+.3,D],[-.62,-.62,0,0,-.35,-.62]); st=np.stack([z*np.sqrt(.5*(1-pan)),z*np.sqrt(.5*(1+pan))],1)*np.sqrt(2)
# whispers are lifted a little; a faint copy of the first whisper lands in the right ear at the listener
g=np.interp(q,[0,sh[1]-.12,sh[1],sh[25]-.05,sh[25]+.05,D],[1.5,1.5,1,1,1.35,1.35]); st*=g[:,None]
a,b=int(.05*SR),int((sh[1]-.05)*SR); w=z[a:b].copy(); w=sosfilt(butter(2,[700,6500],'band',fs=SR,output='sos'),w); w*=np.minimum(1,np.arange(len(w))[::-1]/2400); k=int((sh[3]-.02-len(w)/SR*.0-.9)*SR); r=np.random.default_rng(2)
ir=r.standard_normal((int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR*2.4)[:,None]; ir=sosfilt(butter(2,[300,4200],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
ws=np.stack([w*.18,w*1.0],1)*.30; wet=np.stack([fftconvolve(ws[:,c],ir[:,c]) for c in(0,1)],1)*.6; wet[:len(ws)]+=ws; e=min(N,k+len(wet)); st[k:e]+=wet[:e-k]
room=np.stack([fftconvolve(st[:,c],ir[:,c])[:N] for c in(0,1)],1); inside=np.zeros(N)
for s in TL['shots']: inside[int(s['a']/30*SR):int(s['b']/30*SR)]={5:.2,6:.2,7:0,8:0,15:.2,16:.2,17:.2,18:.2,19:.2,22:.2,23:.2,24:.2}.get(s['id'],1)
st+=room*(.10*np.convolve(inside,np.ones(2400)/2400,'same'))[:,None]; sf.write('audio/vo.wav',st/max(1,np.abs(st).max()/.97),SR); print('vo.wav',round(len(st)/SR,2),'peak',round(np.abs(st).max(),2))
