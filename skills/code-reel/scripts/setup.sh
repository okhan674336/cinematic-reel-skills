#!/usr/bin/env bash
# One-time workspace. usage: setup.sh WORKROOT [--music]
# Gets three.js r160 (npm) and the Python tools. --music also fetches the free orchestra recordings (VSCO 2 CE, CC0, about 1 GB).
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd); ROOT=${1:?give a work folder}; mkdir -p "$ROOT"; cd "$ROOT"
cp -r "$HERE/assets/kit" .
if [ ! -f lib/package/build/three.module.js ]; then mkdir -p lib; (cd lib && npm pack three@0.160.0 --silent >/dev/null && tar xzf three-0.160.0.tgz && rm three-0.160.0.tgz); fi
python3 - <<'P' || pip install --break-system-packages -q numpy scipy soundfile opencv-python-headless pillow playwright
import numpy,scipy,soundfile,cv2,PIL,playwright
P
command -v ffmpeg >/dev/null || echo "MISSING: ffmpeg"
python3 - <<'P' || echo "MISSING: a Chromium for Playwright (try: python3 -m playwright install chromium)"
from playwright.sync_api import sync_playwright
with sync_playwright() as p:p.chromium.launch(args=["--use-angle=swiftshader"]).close()
P
if [ "$2" = "--music" ] && [ ! -d vsco/Strings ]; then
  git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/sgossner/VSCO-2-CE.git vsco; cd vsco
  git sparse-checkout set --no-cone '/Brass/F Horn/stac/' '/Brass/F Horn/sus/' '/Brass/Tenor Trombone/stac/' '/Brass/Tenor Trombone/sus/' '/Brass/Trumpet/sus/' '/Brass/Trumpet/stac/' '/Brass/Tuba/sus/' '/Brass/Tuba/stac/' '/Strings/Cello Section/spic/' '/Strings/Cello Section/susvib/' '/Strings/Cello Section/trem/' '/Strings/Solo Contrabass/Spic/' '/Strings/Solo Contrabass/SusVib/' '/Strings/Viola Section/spic/' '/Strings/Viola Section/susvib/' '/Strings/Viola Section/trem/' '/Strings/Violin Section/Spic/' '/Strings/Violin Section/Trem/' '/Strings/Violin Section/susVib/' '/Strings/Harp/' '/Percussion/Timpani/' '/VSCO 1 Percussion/drums/bass/' '/VSCO 1 Percussion/varMetal/Cymbals/' '/VSCO 1 Percussion/varMetal/Gong/' '/VSCO 1 Percussion/drums/snare/drum3_marching/' '/LICENSE' '/README.md'
  git checkout -q
fi
echo "ready: $ROOT"
