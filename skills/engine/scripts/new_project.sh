#!/usr/bin/env bash
# Start a reel from a finished, working example. usage: new_project.sh WORKROOT NAME [jet|raptor|mri]   (run setup.sh first)
# mri: people, indoor room, cutaways, neon film look (run people.sh first).   jet: spinning machine, breakage, aircraft, labels in overlay.js.   raptor: standing machine, pipes, flowing fluids, fire and frost.
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd); D="${1:?work folder}/${2:?project name}"; X="$HERE/assets/example-${3:-jet}"
[ -d "$X" ] || { echo "no example called ${3}; use jet, raptor or mri"; exit 1; }
[ -e "$D" ] && { echo "$D exists; pick another name, so finished work is never overwritten"; exit 1; }
[ "${3:-jet}" = mri ] && [ ! -d "$1/people/anim" ] && { echo "run people.sh $1 first: this example needs the characters"; exit 1; }
mkdir -p "$D"; cp "$HERE"/scripts/*.py "$HERE"/scripts/{fin,render,social}.sh "$HERE"/assets/fonts/*.ttf "$D"/
find "$X" -maxdepth 1 -type f ! -name '*.jpg' -exec cp {} "$D"/ \;
cd "$D"; python3 timeline.py | sed -n 1p; echo "project: $D"
