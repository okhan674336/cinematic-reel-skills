# 23. Music and sound effects: what they do to the mind

Roles: music psychologist, sound effect psychologist, transition sound designer, with the composer, sound designer and mixer of guide 8.

**General rule first: the mind listens for what comes next. Music makes a promise and keeps, delays or breaks it. Effects tell the body where to look and how heavy the world is.**

## Contents
1 Six powers, 2 The sound plan of one reel, 3 Music by story job, 4 Effects by attention job, 5 Silence, 6 Near and far, 7 Matching sound and picture, 8 The channel's sound sign, 9 Avoid the template sound, 10 The kit, 11 Checks

## 1. Six powers
| Power | How | Use |
|---|---|---|
| Expectation | An unfinished phrase, a rising line, a steady count | Hold the question open |
| Release | The phrase ends on its home note, layers open | The answer |
| Prediction broken | The beat that should come does not | "Lekin ..." |
| Body | Slow deep pulse, breath, heart, cloth | Danger, being there |
| Size | Low and long is large; high and short is small | Scale without words |
| Meaning | One sound belongs to one thing | The ear knows the cause before the eye |

## 2. The sound plan of one reel
| Part | Music | Effects | Mind |
|---|---|---|---|
| Hook, 0 to 3 s | Almost none, or one tone | The strange thing's own sound, already running | What is that? |
| KYUN | Stops | Silence 0.3 to 0.4 s, one low note | It opens |
| Enter | Small pulse, few notes | The place gets near and rich | I am there |
| Build | One layer for each new fact | Each part has its own sound | It fits together |
| Wrong answer | Promising tone, dies | Dry crack | Oh, not that |
| Hard idea | Thins out | Only the working part | I can follow |
| Before the peak | Climbs, then nothing | Suck, silence up to 0.5 s | Hold breath |
| Answer | Home, widest | Real sound at full | Yes |
| Proof and loop | Calm, unfinished last bar | Leads into frame zero | Again |

## 3. Music by story job
- **Tempo** near walking for explaining (90 to 110), faster only when the picture is faster. Speed the feeling with more notes, not only more loudness.
- **One motif** of 3 to 5 notes for the cause. Hide it early in a small sound, play it full at the answer. People feel "of course".
- **Layers** are progress: each fact adds one. At the peak take most away, then give all.
- **Key:** staying away from the home note keeps a question open. Save home for the answer.
- **Never fight the voice.** Few notes between 1 and 4 kHz while he speaks.
- **New for each film.** Music in code or old free works, as before. Change instruments with the subject: steel, wood, water, breath.

## 4. Effects by attention job
| Job | Effect |
|---|---|
| Look left | Sound starts left, 2 to 4 frames early |
| It is coming | Louder, brighter and closer together. Rising sound holds attention until it ends |
| It is heavy | Low body, slow start, long tail, a small thing that rattles after it |
| It is exact | Short dry click with no echo |
| It is alive | Breath, cloth, uneven steps |
| Count this | The same small sound for each, 18 blades, 18 ticks |
| Remember this | The one sound that returns |

## 5. Silence
The strongest effect and the cheapest. It works only if there was something before it. Two or three times: after KYUN, before the peak, for the one line. True silence is 0.3 to 0.8 s; longer feels like a broken file. Keep it clean:
```bash
python3 scripts/sound_kit.py silence mix.wav out.wav 34.70 0.5
```

## 6. Near and far
Close sounds make the viewer lean in: skin, thread, drop, breath. Far sounds make space. Change nearness when the camera changes nearness. Inside a thing the outside is dull and low; crossing the border opens or closes the sound at the same frame.

## 7. Matching sound and picture
- Contact: within one frame, or the picture feels fake.
- Announcing: 2 to 8 frames early.
- Direction, size and speed agree. Rising pitch with rising things.
- Far events in life are seen before they are heard. Use it for scale.
- Watch once with eyes closed: where am I, what is large, what just changed?

## 8. The channel's sound sign
Offer the user one mark: the hit, silence and low note of the question drop, plus 3 or 4 notes that belong only to this channel. Under one second, always the same, always after the first strange picture and never as an opening jingle. He listens and decides.

## 9. Avoid the template sound
A whoosh on each cut, a deep boom on each number, a riser before each line, the same epic strings, stock "suspense". Each of these is fine once. Ask first: what does this subject itself sound like?

## 10. The kit
```bash
python3 scripts/sound_kit.py list                               # 13 sounds made in code, free to use
python3 scripts/sound_kit.py make suck a.wav --len 0.6
python3 scripts/sound_kit.py track cues.csv sfx.wav --len 55     # time = where the peak must land
```
They are helpers. Real recorded sounds with a free licence are usually better for contact, people and places. Claude cannot hear: give loudness and timing numbers, and ask the user to listen once on his phone speaker.

## 11. Checks
- [ ] Music has a job in each part, and changes when the story changes
- [ ] The answer lands on the home note
- [ ] One to three true silences
- [ ] Each transition sound peaks on its cut
- [ ] Fewer than half of the cuts have an added effect
- [ ] Subject has its own sound
- [ ] Voice clear on a phone at low volume
- [ ] Final file measured with `scripts/check.py`
