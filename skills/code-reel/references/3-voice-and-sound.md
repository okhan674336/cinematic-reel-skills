# Voice, timing, music and effects

## Voice (ElevenLabs connector)
1. Look up "Aaditya K" with the Hindi filter. Use the suspense/storytelling voice, not the English or support ones. Model `eleven_v4`.
2. Join the ten Devanagari lines with spaces. Call with `estimate_only` and `generations_count: 1`; compare with the credits left. A take costs about 740 credits.
3. Run once. Save the flow, node, session and generation ids in the project at once, so the take can always be found again.
4. On an error, read the node's generations and the account usage. If nothing was made or charged, running that same node later is safe. A service fault can last an hour; continue with the picture and sound meanwhile.
5. Transcribe the take from its node (`eleven_scribe_v1`, a few credits or free). Save the result as JSON and run `python3 words.py transcript.json`. It compares every spoken word with the script and writes `words.txt`.
6. Get the MP3 into the project. If its host is blocked, ask him to attach the file.

`timeline.py` trims silences longer than 0.235 s, speeds the voice by 1.06 without changing pitch, and writes beats, marks, captions and the edit list that `mix.py` applies to the voice. If the reel is over 59 s, trim more silence first (`TRIM`, or find real gaps in the waveform), then raise the tempo slightly, never above about 1.09. Never cut a word.

## Music
Adapt a piece whose score is out of copyright (published at least 95 years ago) and perform it with the supplied sampler and the CC0 orchestra. Copy no recording. Read real notes, for example from the Mutopia Project, and record piece, edition and samples in `sources.md`. Raptor used Holst's "Mars". Choose a different piece each time, matched to the mood.

Shape it to the story: a strong first chord, quiet pulse under the explanation, growing layers, a dip before the secret, everyone at the answer, and an ending that leads into the first chord. `T(section, quarter)` maps music onto the beats; keep the tempo within a few percent between sections.

Sampler: `Inst(folder, pan, gain).note(buffer, time, midi, length, velocity, gain)`, `one(buffer, file, time, …)` for single hits, `hall()` for the room.

## Effects
Synthesise sounds that belong to the subject, on the picture's own marks: engine roar, valve hiss, liquid flow, turbine whine, ice crack, measuring ticks. Leave quiet before the reveal. A whoosh on every cut is tiring.

## Mix
`mix.py voice.mp3` cleans the voice, ducks music and effects mainly in the speech band, limits, and lands on −14 LUFS. `chk.py master.wav` prints how far the voice stands above the rest: aim for a median above about 10 dB. A low value at 0.0 s is the opening hit and is normal. `fin.sh` normalises again in two passes and measures the final file.
