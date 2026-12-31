---
name: "cinematic-reel"
description: "Make or revise a cinematic 3D science or engineering reel in the style of the bullet train tunnel boom, Pamban Bridge and Gol Gumbaz episodes. Use for code-generated Shorts, channel topic audits, real-reference modelling, camera direction, cinematic lighting, Hinglish scripts, one-take Hindi narration, highlighted captions, cinematic BGM, SFX, vertical rendering or an editable project. Use this for production requests, not ordinary factual questions."
---

# Cinematic 3D reel

Direct a short science film for a Hindi-speaking viewer on a phone. Open on a physical event that looks impossible, make the viewer commit to a guess, then reveal the cause through motion. It must be clear with the sound off, and gripping with the screen hidden.

A working engine is included. Do not rebuild it. Copy it and write only the new world, shots, labels and effects.

| Read this | When |
| --- | --- |
| [references/topic-ledger.md](references/topic-ledger.md) | Before choosing any topic |
| [references/retention.md](references/retention.md) | Before writing the script |
| [references/cinematography.md](references/cinematography.md) | Before writing `world.js` and `shots.js` |
| [references/voice-and-sound.md](references/voice-and-sound.md) | Before spending voice credits, and before mixing |
| [references/lessons.md](references/lessons.md) | When something looks or behaves wrong, and once before the full render |
| [references/engine.md](references/engine.md) | When setting up or changing the code |
| [references/example-tunnel-boom.md](references/example-tunnel-boom.md) | For a complete sourced example with an edit map |

## 1. Understand the brief

- Follow the requested deliverable. For a complete reel, research, build, render, mix, check and deliver real files. For an idea, script, storyboard or sample, stop there. For a revision, reuse the approved script, assets and voice take.
- Use the supplied topic. If asked to choose, choose independently and tell the user the topic with the reason as soon as it is settled, then keep working.
- Default: 58 seconds (55 to 59), 1080 × 1920, constant 30 fps, H.264, stereo AAC at 48 kHz. Hindi speech, Roman Hinglish captions, audible music, story-specific effects.
- Reply in short Hinglish. Say plainly and early when a supplied file is wrong or something is blocked. Give one clear action, once.
- Publish, upload or message only on explicit instruction. Never promise views or claim an unverified trend.

## 2. Audit, choose, verify

1. **Audit the channel every time.** Open the channel's Shorts page, then its videos page. Compare the number of titles read with the video count in the header. If they differ, say how many are missing. Add new titles to the ledger. A topic repeats if the *mechanism* repeats, even with a different object.
2. Compare three candidates on: recent dated interest, Indian relevance, visual surprise, evidence quality, 3D feasibility and freedom from repetition. Drop a candidate when its popular explanation is weakly supported, and say so.
3. Write the answer in one sentence. Then name the **deciding experiment**: one observation that separates the right explanation from the most tempting wrong one. A reel with a real deciding experiment is stronger than one with only a mechanism.
4. Prefer primary papers, official bodies and measured dimensions. Keep URLs, dates, units, calculations and doubts in `Sources.md`. Mark what is calculated, simulated or illustrated.
5. View real photographs from several angles before modelling. Copy silhouette, proportions and finish. Never put an invented figure, quote or diagram on a real person's document. Show a real title only, with an "illustration" label.
6. Where the mechanism is a wave, flow or force, run a small real simulation and show its output. A few seconds of C beats a hand-drawn arrow, and gives an honest number. Label it "simulation (saral model)".

## 3. Write for attention

Use the beat plan below with the devices in `references/retention.md`. Use 110 to 135 spoken words. Leave 3 to 4 seconds of planned silence for the guess and for one pure sound moment.

| Seconds | Beat | Job |
| --- | --- | --- |
| 0–2 | Impossible event, already moving | Stop the thumb. The first frame proves the line |
| 2–6 | Result shown, cause withheld | Open the main loop |
| 6–12 | Place and scale shock | Make it real and Indian |
| 12–18 | The ordinary case fails | Prove it should not work |
| 18–25 | Two options and a countdown | Viewer commits to a guess |
| 25–31 | Reveal, then the mechanism in motion | Pay off the guess |
| 31–41 | Deciding experiment, in two halves | Wrong idea survives nothing |
| 41–47 | Sensory peak, almost no words | The moment people share |
| 47–54 | Human or historical twist | A new small question |
| 54–58 | Unfinished sentence | Grammar completes in frame one |

Write matching Devanagari speech and Roman captions. Spell numbers as words for speech and show digits on screen. Read it aloud. Remove any line that does not raise or answer a question.

## 4. Build

1. Run `bash scripts/start.sh <new-folder>`. It copies the engine and the Gol Gumbaz example. Work only in the new folder. Never overwrite an older master.
2. Replace `world.js` (sets, real metres), `shots.js` (camera and light per shot), the overlays in `comp.html`, `timeline.py` captions, `music.py` and `sfx.py`.
3. Direct 22 to 28 shots with at least six different camera ideas, and light each shot for its own mood. Use the patterns in `references/cinematography.md`.
4. Preview with `strip.py` (two or three moments per shot) and `draftcomp.py` (with captions). Look at every shot. Check caption collisions, cropped subjects, flat light and unclear action. Fix staging before paying for voice.
5. Mark reconstructions and imagined events: "Slow motion", "3D illustration", "Kalpanik timelapse", "simulation".

## 5. Voice, once

Follow `references/voice-and-sound.md`. Check the account, estimate one take, generate exactly one, and compare its length and last word with the script. Use the word times returned with the generation. Build the full timeline from them, so rendering never waits for the audio file.

## 6. Render, mix, check

1. Start two `render.py` workers. They are resumable and skip finished shots. Make music and effects while they run.
2. Composite, assemble, mix, then run `python3 scripts/check_reel.py master.mp4 timeline.json`. Every check must be true.
3. Inspect a contact sheet of the finished MP4, the hook frame by frame, the fastest move, the reveal, and the join from the last frame to the first. View captions at 360 × 640.
4. State what could not be checked. Without a way to listen, say so and ask the user to listen once with headphones.

## 7. Deliver

Send in chat first: master MP4, cover JPG, `Sources.md` and the editable project zip. Then save to `Reels/YYYY-MM-DD Topic/` with subfolders Script, Audio, Visuals, Thumbnail, Final when the computer is connected. Use `_v2`, `_v3` for new versions. Delete nothing there without asking.

Report duration, loudness, approximations and any licence limits in a few lines. Then offer title, description and hashtags. Never call a silent preview or failed export a finished reel.

After delivery, add the topic to the ledger and any new lesson to `lessons.md`, and offer the updated skill.
