"""Join picture and sound. usage: fin.py master.wav OUT.mp4   (the picture is encoded once; a new sound is copied over it)"""
import base
import json, os, re, subprocess as sp, sys

if len(sys.argv) != 3:
    sys.exit(__doc__)
wav, out = sys.argv[1:]
dur = json.loads(base.read('timeline.json'))['dur']
n = round(dur * 30)
if not os.path.exists('video.mp4'):
    gaps = [i for i in range(n) if not os.path.exists(f'fr/{i:04d}.jpg')]
    if gaps:
        sys.exit(f'{len(gaps)} frames are missing (first: {gaps[0]}). Run render.py until ALL DONE.')
    sp.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', 'fr/%04d.jpg', '-frames:v', str(n), '-vf',
            'unsharp=5:5:0.35:5:5:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '20',
            '-preset', 'veryfast', '-maxrate', '15M', '-bufsize', '25M', '-profile:v', 'high', '-g', '60', '-colorspace', 'bt709',
            '-color_primaries', 'bt709', '-color_trc', 'bt709', 'v.tmp.mp4'], check=True)
    os.replace('v.tmp.mp4', 'video.mp4')
rep = sp.run(['ffmpeg', '-hide_banner', '-nostats', '-i', wav, '-af', 'loudnorm=I=-14:TP=-2:LRA=11:print_format=json', '-f', 'null', '-'],
             check=True, stderr=sp.PIPE).stderr.decode('utf-8', 'replace')
m = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', rep)[-1])
af = ('loudnorm=I=-14:TP=-2:LRA=11:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:'
      'measured_thresh={input_thresh}:offset={target_offset}:linear=true,aresample=48000').format(**m)
# AAC adds a little padding at the end; stopping 0.03 s early keeps sound and picture the same length
sp.run(['ffmpeg', '-y', '-v', 'error', '-i', 'video.mp4', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', af,
        '-t', f'{dur - .03:.3f}', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], check=True)
print(out, f'{os.path.getsize(out) / 1e6:.1f} MB')
