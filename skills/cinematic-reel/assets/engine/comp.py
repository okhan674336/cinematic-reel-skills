# composite captions/labels over world frames, one encoded segment per shot, then concat
import json,sys,os,base64,subprocess as sp
from still import sync_playwright
TL=json.load(open('timeline.json')); only=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1] else None
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_page(); c.on('pageerror',lambda e:print('ERR',e)); c.goto('http://localhost:8123/comp.html'); c.wait_for_function('window.ready===1')
    for s in TL['shots']:
        if only and s['id'] not in only: continue
        A=json.load(open(f"frames/{s['id']}/anchors.json")); assert len(A)==s['b']-s['a']
        o=f"seg/{s['id']:02d}.mp4"; tmp=o[:-4]+'_tmp.mp4'
        ff=sp.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-crf','18','-preset','medium','-r','30','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',tmp],stdin=sp.PIPE)
        for i,m in enumerate(A):
            c.evaluate('u=>load(u)',f"frames/{s['id']}/{i:04d}.jpg"); c.evaluate('([f,m])=>frame(f,m)',[s['a']+i,m]); ff.stdin.write(base64.b64decode(c.evaluate('grab()').split(',')[1]))
        ff.stdin.close(); assert ff.wait()==0; n=int(sp.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',tmp]).decode().strip().strip(',')); assert n==len(A),(n,len(A)); os.replace(tmp,o); print(s['id'],n,flush=True)
    b.close()
open('seg/list.txt','w').write(''.join(f"file '{s['id']:02d}.mp4'\n" for s in TL['shots']))
sp.check_call(['ffmpeg','-v','error','-y','-f','concat','-i','seg/list.txt','-c','copy','picture.mp4']); print('picture.mp4')
