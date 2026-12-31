#!/usr/bin/env bash
# usage: bash scripts/start.sh /path/to/new-reel-folder
set -e
here="$(cd "$(dirname "$0")/.." && pwd)"; dst="${1:?new folder}"
[ -e "$dst" ] && { echo "exists: $dst (use a new folder)"; exit 1; }
mkdir -p "$dst"; cp -r "$here/assets/engine/." "$dst/"; cp "$here/scripts/check_reel.py" "$dst/"
cd "$dst"; mkdir -p audio frames seg stills tex sim
npm init -y >/dev/null 2>&1; npm i three@0.170 --silent --no-audit --no-fund
python3 -c "import playwright" 2>/dev/null || pip install playwright --break-system-packages -q
python3 -c "import tinysoundfont" 2>/dev/null || pip install --no-deps tinysoundfont --break-system-packages -q
ls /usr/share/sounds/sf2/*.sf2 2>/dev/null || echo "No General MIDI bank found: install timgm6mb-soundfont or edit the path in music.py"
echo "Ready: $dst . Next: python3 maketex.py, then read references/engine.md"
