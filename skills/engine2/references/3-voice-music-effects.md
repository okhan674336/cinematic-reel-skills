# Stages 6–8: voice, timing, music, effects, mix

## 6. The one voice take (ElevenLabs connector)
1. Do this only after Stop 2. `account_get_usage`: note the credits left. A take costs about 740–760.
2. `creative_list_voices`: "Aaditya K", Hindi, the suspense or storytelling voice. Not the English or support one.
3. Read the guide for `eleven_v4`. Create a flow named after the reel.
4. Join the ten Devanagari lines with spaces. Call `creative_generate_speech` with `generations_count: 1` and `estimate_only: true`. Continue only if the estimate is one generation and fits the balance.
5. Run it once. Save flow, node, session and generation ids in `take.json` at once.
6. On an error, read the generations and usage first. Nothing made and nothing charged means the same node may be run again later. A service fault can last an hour; do picture and music work meanwhile.
7. Word times: `creative_get_flow_run_status` with the flow and session ids returns them with the finished take, free. Save that answer as `transcript.json`; `words.py` finds the words in it. Transcribe from the node only if they are missing.
8. The same answer holds a fresh `content_url` for the MP3 (about 1 MB). With his yes to the download, save it as `voice.mp3` with `curl`. If its host is blocked here, download it through his Chrome if connected, or ask him to download it from the voice card and attach it.

## 7. Timing
1. `words.py transcript.json` compares every spoken word with the script and writes `words.txt`. Spelling differences are fine; a different word count needs fixing by hand.
2. `cuts.py voice.mp3` finds real pauses in the sound. Transcript times often include the pause, so trimming by them alone clipped two words on these reels.
3. `timeline.py` writes beats, word marks, captions and the edit list. It plays the voice 1.06 times faster without changing pitch.
4. `cuts.py voice.mp3 --check` must say ALL IN SILENCE.
5. Over 59 s: allow more trimming (`cuts.py voice.mp3 0.22 0.34` took the submarine from 59.7 to 58.0 s), then raise `TEMPO` slightly, never above 1.09. Under 55 s: trim less. Never cut a word and never record again for length.
6. Expect the raw take to be longer than the reel: 66 s became 58 s. The estimate before the voice can be seconds off, so judge no shot length by it.
7. Run `marks.py` again. Recheck every mark in `shots.js`, `music.py` and `sfx.py`.

## 8a. Music
**Two ways.** The quick one is the submarine score (`example-submarine/music.py`): original, all made in code, no download, no rights to check, ready in under a minute. It has `spic` (short low strings), `pad`, `brass`, `taiko`, `anvil`, `bell`, `swell`, `hit`, `pulse` and `spread` (chords over a stretch). Change key, chords and pulse for each reel, and use a sound from the subject itself, as the anvil is for a shipyard. It is thinner than a real orchestra; say so. The other way is below, and needs the 1 GB of recordings.

1. Choose a piece whose score is out of copyright (published at least 95 years ago) and fits the story. "Mars" for raw power; "Mountain King" for a countdown that keeps speeding up. Use a new piece each time.
2. Read real notes from a printed edition or the Mutopia Project. If they are written from knowledge, say so in `sources.md` and tell him. Copy no recording.
3. Shape it to the beats. The jet score:
   - two hits and a held breath on the hook, a third hit when the blade goes
   - the theme creeps in low and speeds up from line 2 to the word before the blast
   - two seconds of almost nothing, then the full blast
   - everyone at full speed for impact, shaking and 15 seconds
   - hammer blows on the answer, then a roll into the first chord
4. Tools in `smp.py`: `Inst(folder, pan, gain).note(buffer, time, midi, length, velocity, gain)`, `one(...)` for single hits, `hall()` for the room. Four groups: low strings, strings, brass, percussion.
5. Tempo may rise smoothly (`Sec` in the jet score) or stay near even (`T` in the Raptor one). Avoid sudden jumps between sections.

## 8b. Effects
All are synthesised in `sfx.py` and placed on the film's own marks.
- **Engine set**: `whine` (spool up and down), `roar`, `air`, `flow`, `hiss`, `thump` (unbalanced shaking), `bang`, `clang`, `rattle` (pieces running round), `boom`, `cut` (metal opened), `crack` (ice), `tick` (measuring and counting), `whoosh`.
- **Workshop set** (submarine `sfx.py`): `weld`, `clang`, `motor`, `groan` (steel under load), `ping`, `bed` (steady air or water), `hall_`, `hiss`, `boom`.
- Match counts to the picture: 18 ticks for 18 blades, 15 ticks for 15 seconds.
- Leave quiet before the event. A whoosh on every cut is tiring.

## 8c. Mix
1. `mix.py voice.mp3` cleans the voice, lowers music and effects under it mainly in the speech range, limits, and lands on −14 LUFS.
2. `chk.py master.wav` shows how far the voice stands above the rest. Aim for a median above about 10 dB. A low value at 0.0 s is the opening hit and is normal.
3. If a word is hard to hear, lower the sound under that word only: add its mark to `short.json`, for example `"duck": [["hook.11", -6], ["quench.8", -4]]`, and run `mix.py` again.
4. **Stop 3.** Where the graphics chip draws, render the whole reel and show that: it takes minutes. Otherwise make a short low-resolution motion check of the hook, the event and the loop with this sound. Send it, say what is approximate, and ask one question: is it right, and may I finish it?
