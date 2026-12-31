#!/usr/bin/env bash
# Start a reel from the working Raptor 3 example. usage: new_project.sh WORKROOT NAME   (run setup.sh first)
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd); D="${1:?work folder}/${2:?project name}"
[ -e "$D" ] && { echo "$D exists; pick another name, so finished work is never overwritten"; exit 1; }
mkdir -p "$D"; cp "$HERE"/scripts/*.py "$HERE"/scripts/{fin,render}.sh "$HERE"/assets/fonts/*.ttf "$HERE"/assets/example-raptor/*.{js,py,json,txt,md} "$D"/
cd "$D"; python3 timeline.py | head -1; echo "project: $D"
