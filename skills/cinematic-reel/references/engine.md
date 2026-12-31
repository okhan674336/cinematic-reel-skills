# Engine

Folder made by `scripts/start.sh`. Needs Python 3, Playwright with Chromium, FFmpeg, gcc, Node and npm.

| File | Role | Change per episode |
| --- | --- | --- |
| `kit.js` | Weathered material `std()`, geometry `Bag`, `arch()`, `inst()`, `blob()` | Rarely |
| `world.js` | Sets, people, lights, effect shaders | Yes |
| `stage.js` | Applies a state object, places the camera, motion blur, `renderShot`, `grab` | When a set gains a control |
| `shots.js` | One line per shot: state from `p` (0 to 1), `d`, `l` seconds | Yes |
| `timeline.py` | Captions mapped to spoken words, cuts hung on cues | Yes |
| `comp.html` | Captions, labels, bloom, grade, shake | Overlays only |
| `sim/wave.c`, `sim/export.py` | 2D wave equation, then frames for the shaders | If the topic needs it |
| `maketex.py` | Sky, plaster, paving, grass, wood, grime | Colours and seeds |
| `render.py`, `comp.py` | Resumable frames, then one encoded segment per shot | No |
| `music.py`, `sfx.py`, `voice.py`, `mix.py`, `cover.py` | Sound and cover | Yes, except `mix.py` cues |

## Order of commands

```bash
python3 maketex.py
gcc -O3 -march=native -ffast-math -fopenmp sim/wave.c -o sim/wave -lm
for m in a b c g; do ./sim/wave $m sim/$m.raw; done; python3 sim/export.py
python3 -m http.server 8123 &                   # must be running for every page step
python3 strip.py 0,1,2 .1,.5,.95                # bare shots
python3 timeline.py                             # after the voice exists: audio/words_raw.json
python3 draftcomp.py "" .8                      # every shot with captions
rm -f frames/lock_*; python3 render.py 0 2 & python3 render.py 1 2 & wait
python3 comp.py                                 # picture.mp4
python3 music.py
# last two steps plus delivery encode and checks in one go:
bash finish.sh audio/take.mp3 master.mp4
```

## Contracts

- Each shot stays on one line that starts with a space, the ID and a colon. `render.py` hashes that line to know what to redo.
- Changing `world.js`, `stage.js`, `kit.js`, cue times or the shared lines at the top of `shots.js` invalidates every shot. Finish them before the full render.
- A shot returns plain values. No randomness at render time and no state between frames.
- Shots are `a <= frame < b`, contiguous from 0. Caption times are seconds, one onset per word.
- `mark` projects world points to the compositor for labels.
- Expect 1.5 to 2 s per frame per worker without a GPU, so about 30 to 40 minutes for a 58 s film with two workers. `mb:5` multiplies that shot's cost by five.
