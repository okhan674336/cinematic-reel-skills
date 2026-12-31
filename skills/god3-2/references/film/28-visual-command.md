# 28. Visual command: how every scene is chosen, down to the frame

Department: **Visual command**, above camera, light, art, costume, makeup, colour, visual effects, AI and code. `roles.py tree visual command`, `roles.py chart`.

**General rule first: no picture is started before its scene has a written answer to six questions: where in the universe is it, what is seen, how is it made, who makes it, which true details, which laws.**

## Contents
1 His order, 2 The tree, 3 From topic to frames, 4 Choosing the method, 5 Choosing keywords, 6 Choosing effects, 7 Scene card, 8 Frames, 9 When departments disagree, 10 Quality ladder, 11 Checks

## 1. His order (26 December 2026)
The user asked for a department at the top of all visual departments which, once a topic is picked, chooses for each scene how the visual is made and which effects and keywords of the Realism library are used, frame by frame. He also asked for every visual department to work harder: quality, cinema, realism, nature's rules, from the smallest level to the largest.

## 2. The tree
| Sub-department | Head | Its question |
|---|---|---|
| World | World keeper | Whose nature holds here: Earth, Moon, orbit, inside a cabin? |
| Scene | Scene breakdown artist | What is seen, and by which method? |
| Keywords | Keyword librarian | Which true details are visible here? |
| Effects | Effects planner | Which technique makes each detail visible? |
| Frames | Frame planner | What is the state of everything in frame n? |
| Interaction | Interaction planner | What touches, lights, wets, moves what? |
| Judgement | Visual quality judge | Would a stranger believe it, near and far? |
Beside it: **Living beings and anatomy** (guide 29) and **Laws of nature** (guide 30). Both can stop a scene.

## 3. From topic to frames
```bash
python3 scripts/scene.py suggest "fisherman pulls net on a boat, rain, morning"   # departments, beings, effects, laws, library details
python3 scripts/scene.py new WORK WORK/beats.csv      # one line for each beat, times taken over
python3 scripts/scene.py fill WORK/scenes.csv         # suggestions, marked ?
python3 scripts/scene.py check WORK/scenes.csv planned
python3 scripts/scene.py frames WORK/scenes.csv 30    # frames.csv: every frame with its values
python3 scripts/scene.py check WORK/scenes.csv        # after making: proof for each scene
```
1. Write `words` in simple scene words, and `see` as one sentence a child understands.
2. `world` is filled for every scene: `nature.py worlds`. Everything after it depends on it.
3. `fill` proposes. **It matches words, it does not see.** Read each suggestion with the scene in mind: keep, change, delete. A `?` left standing is a STOP.
4. Real voice times come in: correct the seconds, run `frames` again.
5. Everything planned in `realism.csv` must live in at least one scene, or the check stops.

## 4. Choosing the method
| Scene shows | First choice | Why |
|---|---|---|
| Machine, inside of a thing, impossible camera | Code 3D | exact and repeatable |
| Named place or person | Real photo or footage with rights, or measured 3D | truth |
| Person speaking or acting near the lens | Real footage, or scanned human model in a wider shot | faces are the hardest |
| Inside a body, cell, molecule | Labelled 3D in the look of the real instrument | nobody can film it so |
| Large nature: sea, mountains, storm | 3D with measured waves and height data, or footage | size is felt in movement |
| An idea, a number, a comparison | Two real things side by side; drawing last | the eye believes things |
Hardest scene first as one small rough picture. If the method cannot reach "real" at the needed distance, change distance, light or method, not the standard.

## 5. Choosing keywords
- 8 to 16 for each scene, from at least three guides: **one thing, one surface, one light, one contact, one movement, one air, one sign of time**.
- With a living being: three or more from guides 08, 11, 14, 18, 19, 20.
- Each keyword must be **seen**: point at the place in the frame. Not visible, delete it.
- Conflicts: wind or haze without air, hanging hair without weight, wet and dusty, noon and long shadow, new and worn, still air and streaming hair. The conflict judge removes one.
- Next scene: at least a third new. Something new to see keeps people.

## 6. Choosing effects
For each keyword ask: which technique makes it visible? `real.py find WORD`. Order of the ten steps in guide 24. An effect without a keyword is decoration; a keyword without an effect stays a word. Then the price: what costs most and is seen least goes out, with a true reason.

## 7. Scene card: one line of scenes.csv
| Column | Example |
|---|---|
| words | outdoor aircraft people desert |
| world | earth |
| see | the red helicopter settles, dust runs outward |
| method | code 3D |
| effects | Particle system; Heat haze distortion; Planar reflection |
| keywords | contact shadow; dust ring; bent grass; hot exhaust shimmer; ... |
| laws | Gravity; Lift costs air pushed down; Inertia |
| contacts | skid on gravel; rotor wind on grass; pilot's hand on lever |
| changes | height m 6>2>0; rotor rpm 300>220>120; dust 0>1>0.4 |
| join | camera rises through the dust into the sky |
| proof | frames 1100 to 1290 on sheet L2; clip at half speed |

## 8. Frames
- `changes` are the numbers of the scene. `frames` gives each one a value for **every** frame on a smooth way that neither jumps nor brakes at the keys. The scene code reads the same numbers (`curve()` in `assets/kit/nature.js` gives the same result).
- Between scenes a number goes on where it stopped. A real jump (time cut, other place) is written as `jump: reason`. A change of world is written as `world: what shows it`.
- `enlarge` gives each group of five frames one thing to look at closely, so that over the reel every contact, keyword and being is looked at near. Write `yes` in `seen` only after looking.

## 9. When departments disagree
Truth of the thing, then nature's law, then body, then clearness on a phone, then beauty. The visual production director decides within one test picture, not by talk. The director may overrule taste, never truth.

## 10. Quality ladder for every scene
| Level | You have | Next step |
|---|---|---|
| 1 Reads | right shape and place | contact, one light |
| 2 Stands | shadow, weight, scale | true materials beside a photo |
| 3 Convinces | uneven shine, wear with cause, filled world, air | life: small movements, answers between things |
| 4 Lives | bodies, wind, water, light agree in every frame | micro step under the visible one, lens and finish |
| 5 Could be footage | a stranger beside a real photo hesitates | stop; use the time for the weakest scene |
Judge the **weakest** scene, not the best. Under level 4 a scene goes back; if it must stay, the user is told which and why.

## 11. Checks
- [ ] `gate.py check gates.csv voice` : scenes and beings planned
- [ ] Hero frame and weakest frame shown side by side to ourselves
- [ ] `frames.csv`: no unplanned jump, `seen` filled truly
- [ ] `gate.py check gates.csv preview` : scenes, beings, laws, ladder proved
