# 8. Sound, voice and music

Lead roles: production sound mixer, sound designer, dialogue editor, foley artist, composer, re-recording mixer, AI voice operator.

**General rule first: voice carries meaning, effects carry truth, music carries feeling, silence carries importance. Only one leads at a time.**

## Contents
1 Sound plan, 2 Recording, 3 Voice-over, 4 Dialogue cleaning, 5 Effects layers, 6 Foley, 7 Material sounds, 8 Ambience, 9 Space, 10 Music, 11 Making sound in code, 12 Mix, 13 Loudness targets, 14 Problems, 15 Checks

For what music, effects and silence do to attention, and for ready code sounds, see `23-music-sfx-psychology.md`.

## 1. Sound plan
Before editing, fill a line for each shot: what we hear in the place, what moves, what is heard but not seen, what the person feels, where silence is. Choose three signature sounds for the work.

## 2. Recording
- Distance beats price: a cheap microphone near is better than a costly one far.
- Boom above, just out of frame, pointing at the chest or mouth. Hidden microphone as a second track.
- Peaks around −12 dBFS, average speech −24 to −18. 48 kHz, 24-bit or 32-bit float.
- Listen for fridge, fan, traffic, planes, cloth, jewellery, echo. Fix the room before the file.
- Record 60 seconds of room tone, wild lines, and the real sounds of the objects.
- Slate or clap for sync.

## 3. Voice-over
Small soft room, 15 to 20 cm, slightly off axis, pop shield, water, standing. Mark breath, stress and turns. Speak to one person. Record the whole script in one mood, then problem lines.
For AI voice: check credits and tell the cost first, then one take only for the user's work, with his chosen voice. Never copy a real person's voice without permission. Write numbers and foreign words as they should be spoken. After the take, compare the transcript with the script, then trim only true silence.

## 4. Dialogue cleaning
Choose best take by line, fill gaps with room tone, remove clicks, low cut around 70 to 100 Hz, soften harsh "s" near 5 to 8 kHz, gentle compression, small cut of boxiness near 300 to 500 Hz, small lift near 2 to 5 kHz if unclear. Too much noise removal sounds like water; leave a little air.

## 5. Effects in layers
Big sound = low body + middle character + high detail + space + tail. Start a hair before or on the contact frame. Change pitch and level on every repeat.
| Event | Layers |
|---|---|
| Bolt tightened | Ratchet clicks, metal creak, hand cloth, small stop |
| Engine start | Relay click, starter whine, first uneven firing, rising body, fan air |
| Explosion | Sharp crack, low push, debris, echo, settling dust. Light first, sound later with distance |
| Water pour | High thin stream, filling pitch rises, surface bubble, vessel ring |
| Door | Handle, latch, hinge, air, room change |
| Punch | Cloth, body, breath, reaction |
| Space | Silence outside. Inside: hum, breath, touch through suit |

## 6. Foley
Three passes: feet, cloth, touch. Choose right shoe, surface, weight, mood. Quiet foley makes people real in 3D and AI scenes, where nothing has a sound of its own.

## 7. What materials sound like
Thin steel: bright ring. Thick steel: dull knock with long low tone. Cast iron: short dead clang. Wood: warm, short. Glass: high, clear, then scatter. Concrete: hard slap. Mud: suck. Sand: hiss. Cloth: soft rub. Plastic: hollow click. Full vessel: low, short; empty: high, long.

## 8. Ambience
Every place has a bed (steady), events (now and then) and a character sound. Indian morning lane: distant temple bell, scooter, broom, crows, pressure cooker, hawker. Refinery night: broad hum, steam, far siren, footsteps on grating. Change the bed at a cut to announce a new place, or let it lead into the cut.

## 9. Space
Near: dry, full. Far: thin, more echo, less high. Match echo to room size. Pan only when it helps; keep voice in the centre. Check mono, because many phones are nearly mono.

## 10. Music
- Decide its job: pulse, place, feeling, comment, silence breaker. If none, no music.
- Theme for an idea, changed with the story: slower, broken, larger.
- Leave the voice space: fewer notes, less sound near 1 to 4 kHz while someone speaks.
- Enter after the event more often than before it. Stop before the most important line.
- Tempo: calm 60 to 80, walk 90 to 110, drive 120 to 140 beats a minute.
- Keys and scales carry culture. Use ragas, instruments and devotional music with respect and knowledge.
- Old works may be free while a modern recording is not. Save licence, territory, length, platforms.

## 11. Music and effects in code
Numpy or similar: layered oscillators with slight detune, noise through filters for air, steam and impact, envelopes with fast attack and curved fall, room echo by convolution or delay network, random small changes. Mix real recorded sounds with licence wherever a synthetic one feels thin. Always check by numbers and ask a person to listen, because Claude cannot hear.

## 12. Mix order
Voice to target, ambience, effects, music under voice, automation by hand, then master. Music under speech about 12 to 20 dB lower, dipping only when words come. Keep one or two moments truly loud and one truly quiet. No clipping, no pumping.

## 13. Loudness targets (check the platform's current page)
| Use | Integrated | True peak |
|---|---|---|
| Online reels and video | −14 LUFS | −1 dBTP |
| Podcast | −16 LUFS stereo | −1 |
| European broadcast (R128) | −23 LUFS | −1 |
| US broadcast (A/85) | −24 LKFS | −2 |
| Cinema | Mixed in a calibrated room | |
Measure: `ffmpeg -i file.mp4 -af ebur128=peak=true -f null -` or `python3 scripts/check.py file.mp4`.

## 14. Problems
Voice unclear: cut music, not raise voice. Thin: move nearer or add low body. Fake: add foley, room and small irregularity. Tiring: remove constant highs and constant music. Boom on phone lost: add a mid layer that small speakers can play.

## 15. Checks
- Every word understood on a phone speaker, at low volume, once.
- Eyes closed: place and action are still clear.
- Each contact has a sound, each cut has a reason in sound.
- No gap in room tone, no click at joins, sync within one frame or two.
- Loudness and peak measured on the final file.
