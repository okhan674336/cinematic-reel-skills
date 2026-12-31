---
name: code-reel
description: Make a cinematic 3D vertical reel written entirely in code, the way the Raptor 3 engine reel was made. Covers topic research, sources, Hinglish script, one Hindi voice take, code-built 3D model and cutaways, camera shots, captions, orchestral music, sound effects, cover, rendering, checks, delivery and optional posting to YouTube, Instagram and Facebook. Includes the working engine and the full Raptor example. Use it whenever the user says "code-reel", or asks for a reel, Short or explainer "like the Raptor one", a machine or engine explained in 3D, a code-only 3D video, or another reel in the same style, even if he names only a topic. Not for ordinary science questions or for editing a video he supplies.
---

# Code reel: a 3D reel from code, start to finish

This is the process that made "Andar 3,000°C ki aag, bahar BARF kyun?" (Raptor 3, 57.5 s). It needs no 3D software and no GPU: the scene is Three.js, drawn frame by frame in headless Chromium, with voice, orchestra and effects mixed in Python.

**What a finished reel is:** 1080 × 1920, 30 fps, 55–59 s, H.264 + AAC 48 kHz, −14 LUFS, true peak ≤ −1 dB, Hindi voice, Roman Hinglish captions, music, effects, and a separate vertical cover.

Talk to the user in plain English, briefly. Show him useful drafts early (test frames, preview, cover) so he can redirect before the long render.

## Rules that protect him

- **One voice take per reel.** It costs his credits. Estimate first with one generation, then run once. If a run fails, check the node's history and the account usage before trying again; run again only when both show nothing was made or charged.
- **Posting is separate.** Making a reel never includes uploading it. Post only when he asks, to the places he names.
- **Honest claims.** Compare topics with evidence but never promise views. Every number on screen has a source or a calculation in `sources.md`. Label cutaways "Simplified illustration", and say when size or distance is not to scale.
- **Free ElevenLabs credits** need "elevenlabs.io" or "11.ai" in the published title and are for non-commercial use. Check the current plan before publishing.
- **Blocked downloads stay blocked.** If the voice file's host cannot be reached from the workspace, ask him to download the MP3 from the voice card and attach it.

## Setup

```bash
S=<this skill's folder>; W=<a work folder>
bash $S/scripts/setup.sh $W --music      # once: three.js r160, Python tools, free orchestra samples (~1 GB)
bash $S/scripts/new_project.sh $W my_topic
cd $W/my_topic
```

A new project starts as a complete copy of the Raptor reel, so everything runs from the first minute. Replace it piece by piece. Run every script from inside the project folder.

| File | What to do with it for a new topic |
|---|---|
| `short.json` | Rewrite: `ids`, Roman `lines`, matching `devanagari`, and `hero` words (drawn large and yellow) |
| `words.txt` | Delete at once. Without it, `timeline.py` estimates the timing for previews |
| `sources.md` | Rewrite |
| `model.js` | Rewrite: the new object |
| `film.js` | Keep lens, light, captions and brand; replace materials, flames, flows and the per-frame state |
| `shots.js` | Rewrite: camera, action, labels |
| `music.py`, `sfx.py` | Rewrite: new piece, new sounds; keep the helper functions |

## The steps

Track these as a task list. Read each reference when you reach its step.

1. **Choose the topic.** If he gave one, use it. Otherwise compare three. → `references/1-topic-and-script.md`
2. **Research** with primary sources and real reference pictures; write `sources.md`. → same file
3. **Write the script**: three hooks, ten beats, 125–150 words, Roman and Devanagari matching word for word. → same file
4. **Model and stage it.** Build the object from real dimensions, then one still per shot. → `references/2-scene-and-shots.md`
   ```bash
   python3 timeline.py && python3 asm.py 540 960 4 && python3 still.py 1,5,12 6     # m.jpg shows them side by side
   ```
   Look at the stills yourself, at phone size, and fix them. Test the hardest pictures before spending on the voice.
5. **Voice**: one Aaditya K take, then word timings into `words.txt`. → `references/3-voice-and-sound.md`
6. **Time it**: `python3 timeline.py`. All cuts, captions, music and effects follow its marks. Check the length is 55–59 s, then look at a still of every shot again.
7. **Music and effects**: `python3 music.py && python3 sfx.py && python3 mix.py voice.mp3 && python3 chk.py master.wav`. → same file
8. **Render** at 1080 × 1920:
   ```bash
   rm -rf fr video.mp4; python3 asm.py 1080 1920 4 && bash render.sh 540     # repeat render.sh until ALL DONE
   python3 sheet.py      # contact sheet; its last two pictures are the first and last frame
   bash fin.sh master.wav My_Topic.mp4 && python3 check_reel.py My_Topic.mp4
   ```
   Allow 25–75 minutes on two cores, depending on the scene. `render.sh` resumes, so an interruption costs nothing. After changing a shot, delete only that shot's frames and `video.mp4`.
9. **Cover**: `python3 cover.py 0.5 "WHITE LINE," "YELLOW LINE?" "badge"`. White line first, larger yellow line second, one strong subject, lower fifth free of text. `assets/example-raptor/cover_reference.jpg` shows the standard: half fire, half ice.
10. **Check and deliver** (below), then offer posting. If he says yes → `references/4-delivery-and-posting.md`

## Final check before delivery

- Contact sheet: no clipped captions, no label over the proof, nothing important below y = 1540 or behind the right-hand buttons.
- Every spoken fact appears on screen at the moment it is said. A shot's mark must point at the right word; count words from 0.
- With the sound off, the story still makes sense. With the picture hidden, the sound still tells it.
- The last frame matches the first, and the last sentence runs into the hook.
- `check_reel.py` passes on the encoded file, not only on the WAV.
- Say plainly what could not be checked, such as listening on real speakers.

Problems seen before and their fixes are in `references/5-lessons.md`. Read it before building the scene and again if something looks wrong.
