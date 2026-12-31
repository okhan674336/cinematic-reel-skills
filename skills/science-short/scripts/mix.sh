#!/usr/bin/env bash
# Join rendered scenes and mix voice + music + SFX into the final Short.
# Usage (in the Short's work folder): bash mix.sh OUT.mp4
# Needs: scenes/NN_*.mp4 (from the renderer), vo.wav (vo_timing.py), music.wav + sfx.wav (music script)
set -euo pipefail
OUT=${1:?usage: bash mix.sh OUT.mp4}
ls scenes/*.mp4 | grep -v '\.part\.mp4$' | sort | sed "s/^/file '/; s/$/'/" > concat.txt
ffmpeg -y -v error -f concat -safe 0 -i concat.txt -c copy video_only.mp4
# voice delayed 150 ms (= VO_OFFSET in vo_timing.py); music ducks under the voice; loudness -14 LUFS for YouTube
ffmpeg -y -v error -i video_only.mp4 -i vo.wav -i music.wav -i sfx.wav -filter_complex \
"[1:a]aformat=sample_rates=44100:channel_layouts=stereo,adelay=150|150,apad[vo];[vo]asplit=2[vo1][vo2];\
[2:a]volume=0.20[mus];[mus][vo1]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=300[duck];\
[3:a]volume=0.55[fx];[vo2][duck][fx]amix=inputs=3:duration=first:normalize=0,\
loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
LUFS=$(ffmpeg -hide_banner -i "$OUT" -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1 | awk '{print $2}')
echo "$OUT  duration ${DUR}s  loudness ${LUFS} LUFS  size $(du -h "$OUT" | cut -f1)"
