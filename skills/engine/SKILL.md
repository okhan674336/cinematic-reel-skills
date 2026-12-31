---
name: "engine"
description: Make a cinematic 3D reel about an engine or machine, written fully in code, by following every step used for the Raptor 3, jet engine blade-off and hospital MRI reels, with realistic people and neon film lighting. Use when the user says "engine skill", "/engine", asks for a reel like the Raptor, jet engine or MRI one, or wants any engine, turbine, pump, gearbox, vehicle or industrial machine explained in a 3D reel. Also use to schedule such a reel on Facebook and Instagram, or post it on YouTube, when he asks. Not for ordinary questions about engines.
---

# Engine: a 3D machine reel from code, step by step

This is the exact process behind three finished reels. All are included as complete, working projects.

| | Raptor 3 | Jet engine blade-off | MRI scanner (newest look) |
|---|---|---|---|
| Hook | Andar teen hazaar degree ki aag... phir bahar BARF kyun? | Jet engine ka BLADE jaan-boojhkar TODA jaata hai... full speed par! KYUN? | MRI ki BIJLI kaat do... phir bhi iska CHUMBAK band nahi hota! KYUN? |
| Start from it for | A standing machine, pipes, fluids, fire, frost, cutaways | Spinning parts, breakage, vibration, aircraft, test stands | **Any new reel with people or an indoor room**; layered cutaways, neon light, magnetism, cold |
| Script | 149 words | 148 words | 150 words |
| Shots | 23 | 25 | 29 |
| Length | 57.5 s | 56.4 s | 57.6 s |
| Music adapted from | Holst, "Mars" | Grieg, "In the Hall of the Mountain King" | Vivaldi, "Winter" |

**Look he wants:** realistic people, faces, hands and movement, never figures built from code shapes, and soft neon reflections that suit the mood of each shot. → `references/7-people-and-film-look.md`

No 3D software and no graphics card are needed. The scene is Three.js, drawn one frame at a time in a hidden browser. Voice, orchestra and effects are mixed in Python.

**A finished reel is:** 1080 × 1920, 30 fps, 55–59 s, H.264 + AAC 48 kHz, −14 LUFS, true peak at or below −1 dB, Hindi voice, Roman Hinglish captions, music, effects, a cover, a Hindi subtitle file and post text.

Talk to the user in short, plain English. **Always send preview frames and a few seconds of movement, and wait for his yes, before the long render.**

## Rules that protect him

- **One voice take per reel.** It spends his credits. Estimate with one generation, compare with the balance, run once. After an error, check the node's history and the account usage; run again only if both show nothing was made or charged.
- **Posting is separate.** Making a reel never includes uploading it. Post only when he asks, only where he names, at the time he gives. Never boost or pay. Never reply to comments unless he asks.
- **He types passwords, codes and identity checks himself.**
- **Honest claims.** Every number has a source or a sum in `sources.md`. Label cutaways "Simplified illustration", slow motion "Slow motion", and exaggerated movement or size in plain words. Never promise views.
- **Free ElevenLabs credits** need "11.ai" or "elevenlabs.io" in the published title or caption and are non-commercial. Check the plan before publishing.
- **Finished work is never overwritten.** Every reel gets a new project folder.

## Setup

```bash
S=<this skill's folder>; W=<a work folder>
bash $S/scripts/setup.sh $W --music               # once per workspace: three.js, Python tools, orchestra (~1 GB)
bash $S/scripts/people.sh $W                      # realistic people (about 20 MB); needed by the mri example
bash $S/scripts/new_project.sh $W my_engine mri   # or jet, raptor: the finished example closest to the new subject
cd $W/my_engine                                   # run every script from here
```

The new project is a full copy of a finished reel, so it works from the first minute. Replace it piece by piece.

| File | For a new machine |
|---|---|
| `words.txt`, `cuts.json` | Delete at once. They belong to the old voice; without them timing is estimated for previews |
| `short.json`, `sources.md` | Rewrite |
| `model.js` | Rewrite: the new machine and its surroundings |
| `film.js` | Keep lens, light, sky and render loop. Replace materials, moving parts and the state list |
| `overlay.js` (jet, mri) | Keep. Change the small icon on the progress line |
| `people.js`, `cine.py`, `asm.py` (mri) | Keep: people and film look |
| `shots.js` | Rewrite: camera, action, labels |
| `music.py`, `sfx.py` | Rewrite the score and cues. Keep the helper functions |

## The 12 stages

Make these a task list. Open each reference when you reach its stage.

1. **Topic.** Use his, or compare three. → `references/1-topic-research-script.md`
2. **Research** with maker, regulator and paper sources, and real photos. → same
3. **Script**: three hooks, ten beats, 125–150 words in two scripts. → same
4. **Model** the machine from real dimensions. → `references/2-model-camera-labels.md`
5. **Shots**: 23–29, one idea each. Look at a still of each. → same, and `references/7-people-and-film-look.md`
   ```bash
   python3 timeline.py && python3 marks.py          # every word with its number and time
   python3 asm.py 540 960 4 && python3 still.py $(python3 mids.py) 6     # m.jpg: one picture per shot
   ```
6. **Voice**: one Aaditya K take, transcript, MP3. → `references/3-voice-music-effects.md`
7. **Timing** from the real voice. Trim only true silence:
   ```bash
   python3 words.py transcript.json && python3 cuts.py voice.mp3 && python3 timeline.py && python3 cuts.py voice.mp3 --check
   ```
   Need 55–59 s and "ALL IN SILENCE". Then look at every shot again, because each cut has moved.
8. **Music, effects, mix**: → same reference
   ```bash
   python3 music.py && python3 sfx.py && python3 mix.py voice.mp3 && python3 chk.py master.wav
   ```
9. **Preview, then render and check.** Send all shots, faces and hands close up, and 6–8 s of movement; render after his yes. → `references/4-render-cover-deliver.md`
   ```bash
   rm -rf fr video.mp4; python3 asm.py 1080 1920 4 && bash render.sh 540      # repeat render.sh until ALL DONE
   python3 sheet.py && bash fin.sh master.wav My_Topic.mp4 && python3 check_reel.py My_Topic.mp4
   ```
10. **Cover and subtitles**: → same reference
    ```bash
    python3 cover.py 2.62 "BLADE TODA," "JAAN-BOOJHKAR?"      # also makes cover_grid.jpg, the Instagram grid view
    python3 srt.py Topic.hi_IN.srt
    ```
11. **Deliver** the video, cover, subtitles and post text, and save them to his computer in order. → same reference
12. **Post, only if he asks**, then check again after it is live. → `references/5-posting.md`

`references/6-mistakes-and-fixes.md` lists what went wrong on these reels. Read it before stage 4 and whenever something looks or sounds wrong.

## Final check before delivery

- Contact sheet: no clipped caption, no label covering the proof, nothing important below y = 1540 or behind the right-hand buttons.
- Each fact appears on screen as it is spoken, and every mark points at the right word.
- People: fingers touch what they hold, nothing pokes through cloth, skin is not shiny, nobody is frozen.
- With the sound off, the story still makes sense. With the picture hidden, the sound still tells it.
- The last frame matches the first, and the last half-sentence runs into the hook.
- `check_reel.py` is all true on the final file, not only on the WAV.
- Tell him plainly what could not be checked, such as listening on real speakers.
