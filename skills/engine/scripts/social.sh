#!/usr/bin/env bash
# Lighter copy for browser uploads, and pieces under the browser tool's 3.8 MB limit. usage: social.sh FINAL.mp4 OUTDIR [keep]
# "keep" cuts the original as it is, without making a lighter copy. Prints the checksum that the joined file must have.
set -e
IN=${1:?final mp4}; D=${2:?new folder for the pieces}; [ -e "$D" ] && { echo "$D exists; give a new folder"; exit 1; }; mkdir -p "$D"
if [ "$3" = keep ]; then cp "$IN" "$D/upload.mp4"; else
ffmpeg -y -v error -i "$IN" -c:v libx264 -preset medium -b:v 5000k -maxrate 7500k -bufsize 10000k -pix_fmt yuv420p -r 30 -g 60 -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$D/upload.mp4"; fi
(cd "$D" && split -b 3700000 -d -a 2 --additional-suffix=.bin upload.mp4 part_ && ls part_*.bin | wc -l && stat -c '%s bytes' upload.mp4 && sha256sum upload.mp4)
