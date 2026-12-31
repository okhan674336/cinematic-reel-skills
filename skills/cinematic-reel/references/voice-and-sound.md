# Voice, music, effects, mix

## Voice

1. Use the user's own recording if he gives one. Otherwise use his ElevenLabs connection. Look the voice up live, Hindi: **Aaditya - Rich, Deep and Suspenseful**. "Aaditya K - Deep Suspense Narrator" is an English voice. Model `eleven_v4`.
2. Check account usage and plan first. The connected workspace can change. If it is a free plan, say that commercial use and attribution limits may apply.
3. Call with `estimate_only: true` and `generations_count: 1`. State the cost, then generate once. Never repeat a call that may have worked. Never pay for a transcription: the run status already returns every word with start and end times.
4. Direction tags work: `[whispers]`, `[excited]`, `[curious]`. Use a whisper for the hook and the last line, so the loop joins.
5. **Accept a take only if** its length is 12 to 16 characters per second, the last word is present, and nothing stops mid-word. Truncated 30 s and 48 s takes have happened.
6. The cloud shell cannot download from ElevenLabs. Give the user the direct link once and ask him to attach the MP3 in chat or put it in Google Drive (search Drive by creation time, then download the file into the workspace). Keep rendering from the word times meanwhile. If he has already attached a file, check it at once. Do not ask again for the same thing.
7. `timeline.py` holds the planned silences and tempo. `voice.py` applies them at the quietest nearby point. Keep tempo between 1.00 and 1.08.

## Music

Perform a public-domain score with `music.py` (tinysoundfont and a General MIDI bank). Check the composer's death date and publication year. Do not reuse a piece.

Used: Beethoven Symphony 5 (tunnel boom) · Grieg, In the Hall of the Mountain King (Pamban) · Beethoven, Moonlight Sonata, first movement (Gol Gumbaz).

Match the bars to the film length, end on the dominant so the loop pulls back to the start, and shape intensity to the story. Automate the level: down for the countdown, silent for the vanish, silent under the sensory peak.

## Effects

- Synthesize them in `sfx.py` from `timeline.json`, so they stay in sync after edits.
- Give the story one signature sound and move it in space. Pan it with the picture.
- Compute real timing. Ten echoes are 0.2217 s apart because the round trip is 76 m at 343 m/s.
- Change the room with the place: hall, open field, small lab.
- Leave holes. Silence just before a hit makes the hit larger.

## Mix

`mix.py` ducks music and effects under speech, then targets −14 LUFS with true peak at or below −1 dBTP. Check with `scripts/check_reel.py`. Test on headphones and as mono on a phone speaker: a panned whisper must still be audible in mono.
