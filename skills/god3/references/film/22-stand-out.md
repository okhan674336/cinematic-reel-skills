# 22. Standing out

Roles: originality director, field scout, habit breaker, concept inventor, signature keeper, human proof finder, imitation checker.

**General rule first: the look can be copied in a week, a point of view cannot. Quality is the entry ticket. Difference comes from the question, the teller, the form, and something only we could give.**

## Contents
1 The situation, 2 Where difference lives, 3 What everybody does now, 4 The concept card, 5 Eight forms that fit science reels, 6 Our few fixed signs, 7 The human part, 8 Look at the field, 9 Platform rules that matter, 10 Test, do not guess, 11 Checks

## 1. The situation
The user saw on 26 December 2026 that many creators use the same format: real-looking 3D, cutaway, deep voice, yellow words, large music, loop. More polish inside that format makes us the best copy. So each reel must differ in form, while a few signs stay ours.

## 2. Where difference lives
| Layer | How fast others copy it | Use |
|---|---|---|
| Colours, captions, effects | A day | Keep clean, do not rely on it |
| 3D quality, true materials | Weeks | Entry ticket |
| Camera and transition ideas made for one subject | Hard to reuse | Main tool for each reel |
| Teller and form | They copy it as a trend, late | Change often, be first |
| Questions nobody asked, own tests, own sums | Cannot be guessed | Best use of research time |
| A real person, place, voice, community | Cannot be copied | Grow it slowly |

## 3. What everybody does now
Hook question over a hero object, slow push in, whoosh on each cut, hard cut to a cutaway, glowing parts, labels, epic score, answer, half-sentence loop. Our own list of habits is in `assets/used_ideas.csv`. **The habit breaker forbids three of them for each new reel.**

## 4. The concept card
Before the script:
```bash
python3 scripts/unique.py used                    # what we did
python3 scripts/unique.py ideas 3                 # fresh combinations
python3 scripts/unique.py ideas --axis teller     # all ideas of one kind
python3 scripts/unique.py check concept.csv       # template: assets/templates/concept.csv
```
Ten parts: question, teller, structure, camera idea, world change, look, sound idea, proof, human, ending. Pass: five or more differ from the common format, four or more from each of our last three. The tool compares words; judge the meaning yourself. Then ask: **does this form make the subject clearer?** If it only makes it stranger, choose again.

Show the user three concepts in this shape, with one recommended: one-line idea, first picture, the camera idea, the one great transition, why nobody else has it, honest difficulty.

## 5. Eight forms that fit science reels
| Form | What the viewer gets | Hard part |
|---|---|---|
| **Main hoon ...** | The drop, electron, bolt or signal tells its own journey; camera never leaves it | True path, clear that it is play |
| **Ek saans** (one breath) | One shot with no visible cut from street to atom and back | Hidden joins, the whole path built |
| **Teen kyun** | Three questions, each one size deeper | Three honest layers |
| **Galat jawab** | What most people think is built, tested, and truly fails first | Real simulation of the wrong case |
| **Asli time** | The film is exactly as long as the event | An event of 20 to 55 s |
| **Ulta** (backwards) | Result first, time runs back to the first cause, loops by itself | Clean chain of causes |
| **Ek part hatao** | Take away one part after another: which one kills it? | Sums for each case |
| **Aaj raat dekho** | Something to see, hear or try at home, then the hidden cause | Safe and tested |
Worked example of the first: `assets/examples/concept_cooker.csv` with `beats_cooker.csv`.

## 6. Our few fixed signs
People must know us in two seconds and still not know what comes. Keep at most five and never change them without his yes: the word **KYUN?**, Aaditya K's voice, caption style, and, if he approves, the **question drop** (guide 20) with one short sound of three or four notes. Everything else may change.

## 7. The human part
As perfect pictures become cheap, signs of a real person gain worth. Even without showing a face: his hand with the real object, two seconds from his phone, a real sound recorded where he lives, a viewer's comment as the question, his own test on a kitchen table, a paper drawing by hand. Ask him; never pretend that something made was filmed.

## 8. Look at the field
Before each topic, look at the first pictures of about ten strong reels on the same subject. Write date, first picture, teller, camera, ending. Then choose what none of them does. Technique may be learned from anyone. Shots, layouts, scripts, characters and sounds are not copied.

## 9. Platform rules that matter (read 26 December 2026, check again)
- **Instagram:** since 2 December 2026, realistic AI photos, video or audio without an AI label are not recommended to strangers, and repeated cases can affect the whole profile. The platform says the label itself does not reduce reach. Clearly animated work is outside the rule, but realistic voice and near-photo pictures may be taken as real, so label when in doubt.
- **YouTube:** videos that look made from one template with little change can lose earning rights ("inauthentic content"). AI tools are allowed; sameness is the problem. This is a second reason to change the form.
- **Signals:** watch time, likes per reach, sends per reach on Instagram; stayed to watch and percentage viewed on YouTube.

## 10. Test, do not guess
One big change at a time. For three reels keep topic lane and length alike and change the form. Compare with our own median at 48 hours and 7 days: stayed to watch, average time, sends, and the second where the curve falls. Three reels are a hint, ten are a direction. Add each finished reel as a line in `assets/used_ideas.csv` when this skill is next updated.

## 11. Checks
- [ ] At least one chain of camera transitions made only for this subject (guide 20)
- [ ] `unique.py check` has no STOP
- [ ] Three habits forbidden and really absent
- [ ] Logo and voice removed: would a follower still say your name? Logo added to another's reel: would it feel wrong?
- [ ] Something in it only we could give
- [ ] The form serves the subject
- [ ] Nothing taken from another creator's shots
- [ ] AI label planned for each platform
