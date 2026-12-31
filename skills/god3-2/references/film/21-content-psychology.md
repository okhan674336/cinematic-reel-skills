# 21. Content psychology

Head: audience psychologist, with a psychologist for picture, camera, transition, music and effects, a curiosity keeper, emotion curve designer, mental load checker, memory designer, share reason designer, cold viewer and viewer guardian.

**General rule first: do not ask "how do we hold them?" Ask "what are they wondering, feeling and able to follow in this second?"** The department works from the first idea to the last mix, and it may send any shot back.

## Contents
1 The promise, 2 Six jobs of the mind, 3 The attention plan, 4 Picture, 5 Camera, 6 Transition, 7 Music and effects, 8 Voice and words, 9 The feeling line, 10 Sharing, 11 What is proven and what is craft, 12 Never, 13 Checks

## 1. The promise
Every tactic is honest. The viewer guardian asks: **would the viewer thank us if they saw exactly what we did and why?** If not, it goes out. No tactic can promise views.

## 2. Six jobs of the mind
| Job | Second | Question in their head | Tactics |
|---|---|---|---|
| Stop | 0 to 1 | What is that? | moving at frame zero, something comes at me, broken expectation |
| Stay | 1 to 45 | How can that be? | open question, make them guess, wrong answer first, change and rest |
| Feel | all | What if that were me? | scale wonder, body memory, stakes, relief |
| Understand | 10 to 45 | Ah, because ... | signal, known ruler, cause then effect, one load at a time |
| Remember | 40 to 55 | So that is why | peak and end, the one line, own sign |
| Share | after | I must send this to ... | now I can explain it, you too, test it |
```bash
python3 scripts/craft.py mind              # 36 tactics: mind, picture, camera, sound, evidence, limit
python3 scripts/craft.py mind find silence
```

## 3. The attention plan
First the script passes `loop.py check` (guide 25). Names of questions are the same in both sheets; `loop.py match` compares them.
Made after the script and before any picture or credit.
```bash
python3 scripts/reelplan.py new WORK       # beats.csv, one line for each shot
python3 scripts/reelplan.py check WORK/beats.csv
python3 scripts/reelplan.py curve WORK/beats.csv
```
It checks: first question by second 3, something open until the answer, every promise kept, peak place, rest after the peak, something new every 3 s, variety of moves, brakes before cuts, eye jumps, number of transitions, true silence, tactics. A full worked plan is `assets/examples/beats_cooker.csv`; its facts still need sources before use.

## 4. Picture
- One thing wins the frame: by movement first, then brightness, then colour, then size, then face.
- Eyes and hands steer: a person looking at the thing sends the viewer there.
- Centre and upper centre are seen first on a phone. Text pulls the eye, so give it one place.
- Known plus strange in one picture. Only strange is confusing; only known is boring.
- Warm and near feels personal. Cool, wide and empty feels large or lonely. Red means stop only if the film teaches it.
- Rest the picture while the voice says the hard part.

## 5. Camera
| Feeling | Do |
|---|---|
| Pressure, importance | come closer slowly |
| Awe | low and slow, then find a person for size |
| Being there | small human sway, eye height |
| Danger | the thing comes at us, or the camera backs away |
| Loneliness, failure | leave fast, keep it small |
| Understanding | move exactly when the cause moves |
| Respect, sadness | do not move |
One experiment with 44 viewers found camera movement changed how involved they felt, not clearly their emotion. So the story carries the feeling and the camera strengthens it.

## 6. Transition
A camera transition (guide 20) works on three things at once: speed wakes, going *into* something real makes us curious, and a landing on a clear picture rewards. Flow when the thought goes on, a sudden turn when the thought turns. People store a film in pieces and cut where one piece ends, so a flight to a new place also marks a new chapter. Give the eye half a second after a fast landing before the next hard fact.

## 7. Music and effects
Full guide: `23-music-sfx-psychology.md`. In short: expectation is the engine, silence is the strongest sound, rising and nearing sounds hold attention, and the ear should reach the place before the eye.

## 8. Voice and words
- The strange word comes at the end of the line, then a breath.
- "Aap" and things from his viewers' day: train, cooker, lift, terrace.
- Short words, one number at a time, compared with a known thing.
- Ask, let them guess for about 1.5 s, then answer.
- Say why; let the picture say what.

## 9. The feeling line
Draw tension from 1 to 10 for each shot. A good 55 s: start at 6, fall to 4 while we enter, climb in steps with two small rests, peak 9 or 10 at 65 to 85%, fall by 3 or more, end at 5 to 7 so that the loop can climb again. A flat line at 7 is as dull as a flat line at 2.

## 10. Sharing
Instagram's head has named watch time, likes per reach and **sends per reach**, with sends most useful for reaching strangers. So write this sentence before the script: **"I am sending you this because ..."** Good endings: "you use this lift every day", "you asked me this once", "try it tonight". Weak ending: "nice animation".

## 11. What is proven and what is craft
| Claim | Strength | Source |
|---|---|---|
| Curious viewers waited longer and chose fewer spoilers in short drawing videos | One study with over 2,000 adults | Hsiung and others, PNAS 2023, doi 10.1073/pnas.2301974120 |
| Cutting on action hides a cut; movement after the cut matters most; without sound the effect went away | Small effect, film clips | Smith and Martin-Portugues Santacreu, Media Psychology 2017 |
| More camera changes inside one scene raised arousal and memory | TV messages, about 2000 | Lang and others, 2000 |
| Fast cutting **and** intense content together can lower memory | Older TV studies, read here only in a summary | Lang and others, 1999 |
| Rising sounds hold visual attention until they end | Laboratory | Glatz and Chuang, Scientific Reports 2019 |
| Awe, anger and anxiety are shared more than sadness | Newspaper articles, not reels | Berger and Milkman, 2012 |
| Camera movement changes involvement, not clearly emotion | 44 viewers | Yilmaz and others, Frontiers in Neuroscience 2023 |
| Reel tips such as "speed ramp at second 3 gives +18%" | Not shown; tool and marketing blogs | Do not repeat as fact |
Unfinished things are remembered better: this old idea is disputed, so use open endings for the loop, not as science. Most evidence is not from Hindi reels. His own retention curves are worth more than all of these.

## 12. Never
False danger or shame. A question the film does not answer. "Wait for the end" with nothing there. Fake counts or countdowns. Fear made for children. Anger or group against group. Hidden messages. Claims that a tactic controls people.

## 13. Checks
- [ ] Attention plan without STOP
- [ ] "I am sending you this because ..." is one true sentence
- [ ] Cold viewer: phone, one watch, thumb ready. Where would I leave?
- [ ] One hard idea at a time
- [ ] One hour later: which line and which picture are left?
- [ ] Viewer guardian said yes
