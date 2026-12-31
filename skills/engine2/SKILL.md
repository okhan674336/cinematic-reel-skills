---
name: "engine2"
description: Improved second version of the engine skill. Makes a cinematic 3D reel, written fully in code, about an engine or machine or about how something large is built, in the style of the Raptor 3, jet engine blade-off, submarine and lift reels. Has fully textured materials, strong contrast without glare, full scenery, real human models whose hands really hold their tools, approval stops before anything is spent, automatic checks of every word and frame, a render that takes minutes on a graphics chip, and a results log that guides the next topic. Use when the user says "engine2", "/engine2" or "the new engine skill", or wants to log or compare how the machine reels performed. For "/engine" or "engine skill" without the 2, use the original engine skill instead. Not for ordinary questions about engines.
---

# Engine2: a 3D machine reel from code, with checks and memory

The process behind the machine reels, improved with what each one taught. Four are included as complete, working projects. **The lift is the newest and has the look the user approved: start new reels from it** unless the subject clearly fits another one better.

| | Raptor 3 | Jet engine blade-off | Submarine | Lift |
|---|---|---|---|---|
| Hook | Andar teen hazaar degree ki aag... phir bahar BARF kyun? | Jet engine ka BLADE jaan-boojhkar TODA jaata hai... full speed par! KYUN? | Yeh SUBMARINE ek saath nahi banti... PAANCH TUKDON mein banti hai! KYUN? | Isne apni hi LIFT ki RASSI kaat di! KYUN? |
| Start from it for | A standing machine, pipes, fluids, fire, frost, cutaways | Spinning parts, breakage, vibration, aircraft, test stands | Something large being built, a hall with working people and tools, cinema light, sea and deep water | **Any new reel**: photo materials, real people holding tools, several full places, a story from history plus a modern machine opened up |
| Script, shots, length | 149 words, 23 shots, 57.5 s | 148 words, 25 shots, 56.4 s | 146 words, 29 shots, 58.0 s | 145 words, 40 shots, 58.7 s |
| Music | From Holst, "Mars" | From Grieg, "In the Hall of the Mountain King" | Original, made in code, no download | Original, made in code, no download |

No 3D software is needed. The scene is Three.js, drawn one frame at a time in a hidden browser, by the graphics chip when there is one. Voice, music and effects are mixed in Python.

**A finished reel is:** 1080 × 1920, 30 fps, 55–59 s, H.264 + AAC 48 kHz, −14 LUFS, true peak at or below −1 dB, Hindi voice, Roman Hinglish captions, music, effects, a cover, a Hindi subtitle file and post text.

Talk to the user in short, plain English.

## The look he wants, every time

His words, 24 December 2026: full texture that fits each object's material, strong contrast, every environment filled with its own scenery, and no over-bright light that pinches the eyes. Then: hands and the way they hold a tool must be perfect. → `references/8-realistic-look-hands.md`

| Gate before the voice take | Tool | Pass |
|---|---|---|
| Texture, contrast, glare, scenery | `look.py`, then your eyes | Numbers in guide 8; no empty background |
| Hands on tools | `gripcheck.py`, then enlarged crops | No LOOK; every finger touches, nothing passes through |
| **Every** person's body | `bodycheck.py`, `standcheck.py`, then each person at full size | 0 to look at: no arm through a body, nobody inside an object or another person, feet on the ground |
| Opening | The growth skill's first-3-seconds gate, if that skill is available | One big subject, moving at frame 0, new view by 2–3 s |

## Three stops for his approval

Show the thing, ask one question, and wait. Each stop sits just before something that is expensive to undo.

| Stop | After stage | Show | Why here |
|---|---|---|---|
| 1. Script | 3 | Topic with its reason, the three hooks with your pick, the ten lines | Every later step is built on these words |
| 2. Pictures | 5 | `m.jpg` (one still per shot) and the first-frame cover idea | Next comes the voice take, which spends about 750 of his credits and cannot be undone |
| 3. Preview | 8 | Where the graphics chip draws, the whole reel in full size with sound. Otherwise a short low-resolution motion check with sound. Say what is approximate | Next comes the long render, or delivery |

If he says to go ahead without asking, skip the stops, but still tell him the credit estimate before the voice take. "ok" approves only the stop you just showed. "Save the final reel" at any stop means finish everything up to the saved file; it does not mean post.

## Rules that protect him

- **One voice take per reel.** Estimate with one generation, compare with the balance, run once. After an error, check the node's history and the account usage; run again only if both show nothing was made or charged.
- **Posting is separate.** Making a reel never includes uploading it. Post only when he asks, only where he names, at the time he gives. Never boost or pay. Never reply to comments unless he asks.
- **He types passwords, codes and identity checks himself.**
- **Honest claims.** Every number has a source or a sum in `sources.md`. Label cutaways "Simplified illustration", slow motion "Slow motion", and exaggerated movement or size in plain words. Never promise views.
- **Free ElevenLabs credits** need "11.ai" or "elevenlabs.io" in the published title or caption and are non-commercial. Check the plan before publishing.
- **Finished work is never overwritten.** Every reel gets a new project folder with its own copy of the scripts and kit.

## Setup

`PY` is `python` on Windows and `python3` elsewhere until the workspace exists. After that, always use the workspace's own Python, which `setup.py` prints at the end (`W/venv/Scripts/python.exe` or `W/venv/bin/python`).

```bash
PY S/scripts/setup.py W --check             # S = this skill's folder, W = a work folder. Lists what is missing, downloads nothing
PY S/scripts/setup.py W                     # once per workspace: three.js and Python tools. Ask before downloading
PY S/scripts/setup.py W --music             # only for the jet or raptor score: the orchestra as well, about 1 GB
PY S/scripts/new_project.py W my_engine lift # the approved look. Or jet, raptor, submarine
cd W/my_engine && PY get_assets.py          # lift only: people, movements and materials, about 1.8 GB once. Ask before downloading
```

Then run every script from inside `W/my_engine`. The project starts as a full copy of a finished reel, so it works from the first minute. Replace it piece by piece.

## Which Claude is this running in?

The same skill serves all three places. Work out which one you are in from the tools you have, not from the name.

| Place | What fits | Mind |
|---|---|---|
| **Claude Code on the user's Windows PC** | Everything. **Best place for the render**: the Intel chip drew 1,739 full-size frames in 4.9 minutes | Use PowerShell. It drops empty `""` arguments, and Git Bash can fail when memory is short |
| **Cowork, or Claude Code in the cloud** | Everything, if the workspace can reach the internet for setup | No graphics chip: allow an hour or more, and run `render.py` again until ALL DONE. If the user's PC is connected, render there |
| **Claude chat** | Topic, research, script, sources, post text, reading results. With code running turned on, also the text checks and a few stills, if setup can download | Do not promise a full render. Files disappear with the chat, so hand over a zip of the project and say to continue in Claude Code on the PC |

To continue somewhere else, copy the whole project folder. `take.json` must go with it, so nobody pays for the voice twice.

**Which one draws.** `pw.py` tests for a Windows graphics chip and uses it; otherwise the processor draws. `PY pw.py` says which. The two differ by about 2 of 255 in brightness, invisible but not identical, so `render.py` finishes a film with the one that started it. `FILM_GPU=0` forces the processor. Before telling the user how long a render takes, time three real frames; a guess of "many hours" was once wrong by a hundred times.

| File | For a new machine |
|---|---|
| `words.txt`, `cuts.json` | Delete at once. They belong to the old voice; without them timing is estimated for previews |
| `short.json`, `sources.md` | Rewrite. Optional extras in `short.json`: `"duck": [["hook.11", -6]]` lowers music and effects by 6 dB under that word; `"shadow_offset": 0.015` for a small machine or a room; `"cinema": true` for the film lights in guide 7 |
| `core.js`, `scenes.js`, `head.js`, `body.js` | Lift example only, in place of `model.js`, `people.js` and `shots.js` → guide 8 |
| `model.js` | Rewrite: the new machine and its surroundings |
| `film.js` | Keep lens, light, sky and render loop. Replace materials, moving parts and the state list |
| `people.js` | Only in the submarine example. Keep it; choose who does what in `shots.js` → `references/7-people-light-lens.md` |
| `overlay.js` | Only the small icon on the progress line. Text layout is in `kit/text.js`; leave it alone |
| `shots.js` | Rewrite: camera, action, labels |
| `music.py`, `sfx.py` | Rewrite the score and cues. Keep the helper functions |

## The 12 stages

Make these and the three stops a task list. Open each reference when you reach its stage. `PY` below is the workspace's Python.

1. **Topic.** Read the results log first, then use his topic or compare three. → `references/1-topic-research-script.md`
   ```bash
   PY S/scripts/results.py show
   ```
2. **Research** with maker, regulator and paper sources, and real photos. → same
3. **Script**: three hooks, ten beats, 125–150 words in two scripts. → same. **Stop 1.**
4. **Model** the machine from real dimensions. → `references/2-model-camera-labels.md`. Materials, places, people, hands → `references/8-realistic-look-hands.md`. Film light and lens → `references/7-people-light-lens.md`
5. **Shots**: 23–29, or up to 40 short ones, one idea each, something already moving in frame 0. Look at a still of each. → same. **Stop 2.**
   ```bash
   PY timeline.py && PY marks.py                    # every word with its number and time
   PY asm.py 540 960 4 && PY textcheck.py           # text that overlaps or leaves the safe area
   PY mids.py                                       # prints the times to give to still.py
   PY still.py TIMES 6                              # m.jpg: one picture per shot
   PY look.py TIMES                                 # contrast, darkness and glare of those pictures
   PY gripcheck.py                                  # lift example: hands on the tool in every second frame
   PY bodycheck.py && PY standcheck.py              # lift example: every person: arms through bodies, people inside things
   ```
6. **Voice**: one Aaditya K take, transcript, MP3. → `references/3-voice-music-effects.md`
7. **Timing** from the real voice. Trim only true silence:
   ```bash
   PY words.py transcript.json && PY cuts.py voice.mp3 && PY timeline.py && PY cuts.py voice.mp3 --check
   ```
   Need 55–59 s and "ALL IN SILENCE". Then run `asm.py` and `textcheck.py` again and look at every shot, because each cut has moved.
8. **Music, effects, mix**: → same reference. **Stop 3.**
   ```bash
   PY music.py && PY sfx.py && PY mix.py voice.mp3 && PY chk.py master.wav
   ```
9. **Render and check** → `references/4-render-cover-deliver.md`
   ```bash
   PY asm.py 1080 1920 4 && PY render.py 540        # repeat render.py until ALL DONE
   PY framecheck.py                                 # black, frozen or jumping frames; then look at opening.jpg, closing.jpg, review_*.jpg
   PY finish.py voice.mp3 My_Topic.mp4        # frames, silence, text, mix, clarity, join and file checks in one go
   ```
10. **Cover and subtitles**: → same reference
    ```bash
    PY cover.py 2.62 "BLADE TODA," "JAAN-BOOJHKAR?"  # also makes cover_grid.jpg, the Instagram grid view
    PY srt.py Topic.hi_IN.srt
    ```
11. **Deliver** the video, cover, subtitles and post text, and save them to his computer in order. → same reference
12. **Post, only if he asks**, check again after it is live, and log the results. → `references/5-posting.md`

`references/6-mistakes-and-fixes.md` lists what went wrong before. Read it before stage 4 and whenever something looks or sounds wrong. When a reel teaches something new, tell him and offer to add it there, so the next reel starts with it.

## Final check before delivery

- `finish.py` printed FINISHED, so trims, text, loudness, length and sync are all measured on the final file.
- `opening.jpg`: the first two seconds move and show the strange thing. `closing.jpg`: nothing is there that frame 0 does not have.
- `review_*.jpg`: no label covers the proof. `textcheck.py` compares words with words; it cannot see the machine behind them.
- `look.py` on the final timing: no GLARE except big white numbers. `gripcheck.py`, `bodycheck.py`, `standcheck.py`: nothing to look at. Run them again after **any** change to a pose, place or camera.
- Each "look" line from `textcheck.py` was looked at, above all labels behind the right-hand buttons.
- Each fact appears on screen as it is spoken, and every mark points at the right word.
- With the sound off, the story still makes sense. With the picture hidden, the sound still tells it.
- The last frame matches the first, and the last half-sentence runs into the hook.
- Tell him plainly what could not be checked, such as listening on real speakers.
