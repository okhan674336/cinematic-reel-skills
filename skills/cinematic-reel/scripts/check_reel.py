"""Check the default 9:16 reel master. Usage: python check_reel.py FILE.mp4 [timeline.json]."""
import json, re, subprocess as sp, sys
from fractions import Fraction
from pathlib import Path

def check(movie, plan=None):
    data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',movie]))
    video=next(s for s in data['streams'] if s['codec_type']=='video')
    audio=next(s for s in data['streams'] if s['codec_type']=='audio')
    frames=int(video['nb_frames'])
    dur=float(video['duration'])
    report=sp.run(['ffmpeg','-hide_banner','-nostats','-i',movie,'-vn','-af',
        'loudnorm=I=-14:TP=-1:LRA=9:print_format=json','-f','null','-'],
        check=True,stderr=sp.PIPE).stderr.decode('utf-8','replace')
    meter=json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}',report)[-1])
    loud,peak=float(meter['input_i']),float(meter['input_tp'])
    tests={
        'video': (video['codec_name'],video['width'],video['height'])==('h264',1080,1920) and (video['pix_fmt']=='yuv420p' or (video['pix_fmt']=='yuvj420p' and video.get('color_range')=='pc')),
        'timing': Fraction(video['avg_frame_rate'])==30 and Fraction(video['r_frame_rate'])==30 and 55<=dur<=59 and abs(frames-30*dur)<0.1,
        'audio': (audio['codec_name'],audio['channels'],int(audio['sample_rate']))==('aac',2,48000),
        'sync_length': abs(float(audio['duration'])-dur)<.05,
        'loudness': abs(loud+14)<=.5, 'true_peak': peak<=-1,
    }
    if plan:
        d=json.loads(Path(plan).read_text(encoding='utf-8-sig'))
        shots=d['shots']
        tests['shots']=bool(shots) and shots[0]['a']==0 and shots[-1]['b']==frames and all(
            a['a']<a['b'] and (i==0 or shots[i-1]['b']==a['a']) for i,a in enumerate(shots))
        caps=d['caps']
        tests['captions']=bool(caps) and all(0<=c['a']<c['b']<=dur+.001 and
            (i==0 or caps[i-1]['b']<=c['a']+.001) and len(c['text'].split())==len(c['times'])
            and c['times']==sorted(c['times']) and all(c['a']<=t<c['b'] for t in c['times'])
            for i,c in enumerate(caps))
    if video["pix_fmt"]=="yuvj420p": print("Full-range 4:2:0 detected. For narrow-range delivery, convert levels explicitly before encoding.")
    print(json.dumps(dict(seconds=dur,frames=frames,LUFS=loud,dBTP=peak,checks=tests),indent=2))
    return all(tests.values())

if __name__=='__main__':
    if len(sys.argv) not in (2,3):sys.exit(__doc__)
    sys.exit(0 if check(*sys.argv[1:]) else 1)
