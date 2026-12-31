# usage: fin.sh master.wav out.mp4   (video encoded once, sound copied over it)
set -e
[ -f video.mp4 ] || { ffmpeg -y -v error -framerate 30 -i fr/%04d.jpg -vf "unsharp=5:5:0.35:5:5:0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 20 -preset veryfast -maxrate 15M -bufsize 25M -profile:v high -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 v.tmp.mp4; mv v.tmp.mp4 video.mp4; }
M=$(ffmpeg -hide_banner -nostats -i "$1" -af loudnorm=I=-14:TP=-2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -v error -i video.mp4 -i "$1" -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -t $(python3 -c "import json;print(round(json.load(open('timeline.json'))['dur']-.03,3))") -c:a aac -b:a 256k -movflags +faststart "$2"
ffmpeg -hide_banner -nostats -i "$2" -map 0:a -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak:|LRA:"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 "$2"; ls -la "$2"
