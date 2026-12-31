# 15. Frame by frame: every component, in every frame

Lead roles: frame inspector, visual effects supervisor, script supervisor, animator, compositor.

**General rule first: a frame is finished when every single thing in it has been named, decided and looked at.** Nothing is in a frame by accident. What is not listed is not allowed in.

## Contents
1 Component list, 2 Definition card, 3 Three depths of detail, 4 Frame states, 5 Between frames, 6 Inspection passes, 7 Tools, 8 Faults that live in single frames, 9 Fixing without breaking, 10 Honest perfection, 11 Checks

## 1. The component list: `02_Script/components.csv`
Before making a shot, list everything in it, from big to small and from near to far:
main subject and each visible part; people, each one; hands and what they hold; props; ground; walls; background layers; sky; water; plants; vehicles; dust, smoke, sparks; light sources; shadows and reflections as items of their own; text; marks and labels; lens effects.
A 3D reel shot normally has 15 to 60 lines. A shared set is listed once and used again by name.

| Column | Meaning |
|---|---|
| shot, id, component, parent | Where it is and what it belongs to |
| real_level | A, B, C or D from guide 14, with reference file |
| count, size_m, position | Exact |
| material, colour, roughness, texture_scale | From the library or measured |
| wear_and_where | Cause and place |
| light_and_shadow | Which light hits it, where its shadow falls, what it reflects |
| contact | What it touches and what that does |
| motion | Start, path, speed, end; or "still because..." |
| frames_visible | First and last frame |
| status, checked_by | todo, made, passed; the checker is another role than the maker |

## 2. Definition card for each important component
Name. Purpose in the story. Shape and true size. Material in one line. Three identity marks. Wear. How it behaves. What it must never do. Example:
> **Hex nut, M30.** Holds the flange. 46 mm across flats, 24 mm high. Zinc steel, dull, roughness about 0.4. Bright at corners, rust at the foot. Turns clockwise to tighten, stops hard. Never floats, never all at the same angle.

## 3. How deep to define
| Distance | Define |
|---|---|
| Near and main | Everything: shape, bevel, threads, scratches, print, dust, reflection |
| Middle | Shape, joints, material, main wear, contact, movement |
| Far | Outline, value, colour, rhythm, haze, no clones, no empty hole |
Far things may be simple. They may not be wrong, repeated or missing.

## 4. Frame states
For each shot write what is true at the **first, key and last frame**: position of camera and subject, hand position, open or closed, water level, smoke amount, light, expression, text on screen. The last state of a shot must agree with the first state of the next one in the same scene.

For shots with fast action, add a line each time something changes: "frame 38: blade root cracks; 39: first gap; 41: blade leaves; 44: hits casing".

## 5. Between frames
- Movement has a curve, not a jump. Check distance travelled per frame: it grows, holds and shrinks smoothly.
- Nothing changes size, number, colour, side or pattern unless the story does it.
- Contact stays locked: feet, hands, wheels, tools, water line.
- Noise, grain and textures stay on their object. They do not swim.
- Light changes only with its source.
- Things that leave the frame can return in the state they left.
- Blur fits the speed; still things are sharp.

## 6. Inspection passes
Look at **every** frame, not samples, in this order. One pass, one question.
1. **All frames small**, in sheets: missing frames, jumps, black, flicker, wrong shot order.
2. **Outline pass:** is every shape right and complete?
3. **Count pass:** fingers, bolts, wheels, people, windows, letters.
4. **Contact pass:** each meeting point enlarged.
5. **Light pass:** shadow side, reflections, glare.
6. **Edge pass:** cut lines, halos, passing through.
7. **Text pass:** letter by letter, at first, middle and last frame.
8. **Corner pass:** four corners and borders, where faults hide.
9. **Play forward, backward, half speed, mirrored.**
10. **Phone size, with sound.**
Write each fault as: shot, frame, component, fault, rule number, fix, owner.

## 7. Tools
```bash
python3 scripts/frames.py film.mp4                      # every frame on sheets + list of cuts, jumps, flicker, repeats
python3 scripts/frames.py film.mp4 --from 120 --to 150 --big           # a run of frames, large
python3 scripts/frames.py film.mp4 --from 120 --to 150 --zoom 400,900,300,300   # follow one spot, such as a hand
python3 scripts/match.py REAL.jpg frame.png --out compare.jpg          # against the real thing
```
Read every sheet it makes. A long film is inspected shot by shot, and only changed shots are inspected again.

## 8. Faults that live in single frames
One-frame flash or black, object appearing a frame late, blinking shadow, texture crawl, hand passing through a tool for two frames, foot slip, finger count change, eyes crossing, letter change, clipped part at the edge, repeated frame, wrong frame at a cut, smoke jumping, reflection missing, label drifting off its part, last frame not joining the first.

## 9. Fixing without breaking
Fix the cause, not the frame, when a fault is on many frames. Fix by paint or replacement when it is on one or two. After any fix inspect the shot again from pass 1, plus the shots before and after. Keep the older version.

## 10. Honest perfection
Aim: **no known fault above level 6, zero STOP lines, and every component marked passed.** Do not claim "perfect". Say what was inspected, how, and what could not be, such as real speakers or a fact with one source. If time or method cannot reach this level, make fewer things in the frame, fewer shots or a shorter film. Ten perfect components beat sixty loose ones.

## 11. Checks
- [ ] Every shot has its component list, and nothing unlisted is visible
- [ ] Every component has size, material, light, contact, motion or a reason for being still
- [ ] First, key and last frame states are written and agree with neighbours
- [ ] All frames were seen on sheets: STOP
- [ ] Hands, text, counts and contacts were enlarged: STOP
- [ ] Fault list is empty above level 6
