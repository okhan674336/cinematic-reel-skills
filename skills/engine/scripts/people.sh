#!/usr/bin/env bash
# Realistic people for a reel: Microsoft Rocketbox characters and motion-capture clips (MIT licence), fetched one by one.
# usage: people.sh WORKROOT                                     the MRI reel's nurse, patient and three clips
#        people.sh WORKROOT "Medical_Male_01 Male_Adult_05" "m_idle_breathe_01 m_walk_neutral_01"
#        people.sh WORKROOT --list [word]                       every character and clip name, filtered
#        people.sh WORKROOT --look NAME                         saves the character's picture as WORKROOT/people/look_NAME.png
set -e
ROOT=${1:?give the work folder}; cd "$ROOT"; ROOT=$PWD; G="$ROOT/.rocketbox"
[ -d "$G/.git" ] || git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/microsoft/Microsoft-Rocketbox.git "$G"
cd "$G"; [ -f files.txt ] || git ls-tree -r --name-only HEAD > files.txt
if [ "$2" = "--list" ]; then
  echo "CHARACTERS"; grep -oE '^Assets/Avatars/(Adults|Professions|Children)/[^/]+' files.txt | sed 's#.*/##' | sort -u | grep -i "${3:-.}" | paste -sd " " | fold -sw 150 || true
  echo "CLIPS (f_ = woman, m_ = man)"; grep -oE '^Assets/Animations/all_animations_max_motextr_(static|xy)/[^/]+\.max\.fbx' files.txt | sed 's#.*/##;s#\.max\.fbx##' | sort -u | grep -i "${3:-.}" | paste -sd " " | fold -sw 150 || true; exit 0; fi
if [ "$2" = "--look" ]; then f=$(grep -E "^Assets/Avatars/.*/$3/$3\.png$" files.txt | head -1); [ -n "$f" ] || { echo "no picture for $3"; exit 1; }; git checkout -q HEAD -- "$f"; mkdir -p "$ROOT/people"; cp "$f" "$ROOT/people/look_$3.png"; echo "$ROOT/people/look_$3.png"; exit 0; fi
WHO=${2:-Medical_Female_01 Male_Adult_15}; CLIPS=${3:-f_idle_breathe_01 f_idle_look_around_01 f_gestic_listen_nervous_01}
mkdir -p "$ROOT/people/anim"; git checkout -q HEAD -- LICENSE.md; cp LICENSE.md "$ROOT/people/ROCKETBOX_LICENSE.md"
for w in $WHO; do
  D=$(grep -oE "^Assets/Avatars/[A-Za-z]+/$w/" files.txt | head -1); [ -n "$D" ] || { echo "no character called $w (try --list)"; exit 1; }
  O="$ROOT/people/$w"; [ -f "$O/model.fbx" ] && { echo "have $w"; continue; }; mkdir -p "$O"
  F="$D""Export/${w}.fbx"; git checkout -q HEAD -- "$F" $(grep "^${D}Textures/.*tga$" files.txt); cp "$F" "$O/model.fbx"
  python3 - "$D"Textures "$O" <<'P'
import sys,os,re
from PIL import Image
s,o=sys.argv[1:]
for f in sorted(os.listdir(s)):
    m=re.search(r'(body|head|opacity)_(color|normal|specular)\.tga$',f)
    if not m:continue
    i=Image.open(os.path.join(s,f));k=f'{m[1]}_{m[2]}'
    if m[1]=='opacity':i.convert('RGBA').save(f'{o}/{k}.png')
    else:i.convert('RGB').save(f'{o}/{k}.jpg',quality=95)
P
  echo "got $w: $(ls "$O" | tr '\n' ' ')"
done
for c in $CLIPS; do
  f=$(grep -E "^Assets/Animations/all_animations_max_motextr_(static|xy)/$c\.max\.fbx$" files.txt | head -1); [ -n "$f" ] || { echo "no clip called $c (try --list)"; exit 1; }
  [ -f "$ROOT/people/anim/$c.fbx" ] || { git checkout -q HEAD -- "$f"; cp "$f" "$ROOT/people/anim/$c.fbx"; }; echo "clip $c"
done
