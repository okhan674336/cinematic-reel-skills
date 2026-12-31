#!/usr/bin/env bash
# usage: bash finish.sh take.mp3 out.mp4   -> voice edit, mix, delivery encode, checks
set -e; cd "$(dirname "$0")"
[ "$1" != none ] && python3 voice.py "$1"
python3 sfx.py >/dev/null; python3 mix.py mixed.mp4 2>&1 | grep -v sandbox
ffmpeg -v error -y -i mixed.mp4 -c:v libx264 -crf 20 -maxrate 13M -bufsize 26M -preset medium -pix_fmt yuv420p -r 30 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart "$2" 2>&1 | grep -v sandbox || true
python3 check_reel.py "$2" timeline.json
