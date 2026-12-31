# 29. Living beings: inside, outside, movement, surroundings

Department: **Living beings and anatomy**. Library: `18-human-anatomy`, `19-animal-and-plant-anatomy`, `20-being-and-surroundings`, with 08, 11, 14. Tool: `scripts/being.py`.

**General rule first: build from the inside out, move from the mind outwards, and let the world answer every touch.**

## Contents
1 His order, 2 Order of work, 3 Card and sheet, 4 Inside, 5 Outside, 6 Movement, 7 With the surroundings, 8 Animals, 9 Inside a body as a subject, 10 Honest limits, 11 Checks

## 1. His order (26 December 2026)
"Anatomical internal and external structure of any being including humans to look perfect. Movement, appearance, environment interaction of every element with the being must be perfect." He had already sent hands back twice and rejected unnatural skin. The hand rules in `SKILL.md` stay the strictest.

## 2. Order of work
1. Name the being exactly: species, breed, sex, age, build, health, place. "A dog" cannot be checked.
2. Real photos: side, front, three-quarter, foot, face, and **a film of the movement**. Two sources for body facts.
3. `being.py card NAME`. No card: collect size, weight, foot, gait and typical mistakes first.
4. Choose the body: scanned or MakeHuman model for people; a true skeleton for animals. Code-built people only far away.
5. Skeleton and joints, then volume, cover, face, small life, movement, contact, light, weather.
6. `beings.csv` planned before the voice, proved before the preview.

## 3. Card and sheet
```bash
python3 scripts/being.py card "camel"          # inside, outside, movement, surroundings, pulse, breath, walking numbers
python3 scripts/being.py body 1.72             # lengths and landmarks of a person of 172 cm
python3 scripts/being.py age 6                 # heads in the height
python3 scripts/being.py gait 0.88 1.2 --on mars   # walking in another world
python3 scripts/being.py joints knee           # easy range and end range
python3 scripts/being.py new WORK "old woman, camel"      # 16 lines for each being
python3 scripts/being.py check WORK/beings.csv planned
python3 scripts/being.py pose WORK/pose.csv 30 # every angle in every frame: limits and jumps
```
Print the joint angles of the rig for **every** frame into `pose.csv` (frame, being, joint, degrees; `left knee`, `right knee`). Numbers can pass on a wrong picture, so look too.

## 4. Inside decides outside
- Bones give length and the points that never move under the skin. Muscles give the change. Fat rounds. Skin shows creases where joints bend.
- Arm above 90 degrees: the shoulder blade turns and the collarbone rises. Forearm turn: two bones cross, the wrist turns, the elbow does not. Knee and elbow go one way only.
- The working muscle is short and thick, its partner long and soft, the tendon stands up. All muscles tight at once looks like a statue.

## 5. Outside
- Skin, fur, feather and scale each have a direction, a thickness and thin places. Read `18` Fat, skin and vessels; `19` Mammal body, Wing and feather.
- Two sides differ. A group differs in age, size, build, colour, habit.
- Face: eyes meet at one point, lids have thickness and follow the look, the eyes smile before the mouth does.
- At each distance the next step of the ladder is ready: `lib.py topic ladder of a body`.

## 6. Movement
| Rule | Number or tool |
|---|---|
| Speed fits leg length and gravity; walk becomes run near half a Froude number | `being.py gait LEG SPEED --on WORLD` |
| Foot on the ground does not move, not one pixel in the world | `legs()` in `nature.js` |
| Weight stays over the feet, or the body is falling or turning | plumb line in three frames of each step |
| Body, then cloth, then hair, each later than the one before | `follow()` |
| Breath, blink, pulse differ between any two beings | `breath()`, `blink()` with another seed |
| A look takes: eyes, head 0.1 to 0.2 s later, trunk after | three key times |
| Big animal slow, small animal quick | `nature.py scale` |
| Low weight: long slow hops, forward lean. No weight: arms float, hands pull, nobody walks | guide 30, library `23-other-worlds` |
Order of an action: sees, decides, shifts weight, moves, touches, presses, reacts, recovers. Leave one out only on purpose.

## 7. With the surroundings
For each contact write **both sides** in `contacts`: what the being does to the thing, and what the thing does to the being.
- Ground: print, dust, bent grass, splash, contact shadow. Foot: spread, dirt, wetness.
- Hand and thing: pads flatten, nail pales, thing has weight in the wrist.
- Wind: one wind for hair, cloth, grass, smoke, from one call of `wind()`.
- Water: wet line, ripples, drops, clinging cloth. Heat and cold: sweat, flush, breath cloud, shiver.
- Light: same Sun on body and place, soft light through ears and fingers, one scene in both eyes, colour bounce from the ground.
- Other worlds: a being of Earth needs a suit or a cabin; suit, weight and light come from that world. An invented creature must fit its own: thick legs under high gravity, large wings in thin air.
- Others: makes way, shares a look, never blinks or steps in time with a neighbour.

## 8. Animals
Find shoulder, elbow, wrist, hip, knee, heel. The "backwards knee" of a horse or bird is the heel. Order of feet: walk is left hind, left fore, right hind, right fore. Fish and sharks beat the tail sideways, whales and dolphins up and down. For a gallop, a flight or a snake use a real film as pattern, frame by frame. No animal is shown frightened or hurt for effect.

## 9. Inside a body as a subject
- True place, size and side; name on screen; drawing colours said to be drawing colours (blue vein, glowing nerve).
- There is no light in a body: the light is a labelled window, a scope or a glass body.
- Wet, close-packed, moving with pulse and breath. `being.py card` gives the rhythm; blood, gut and lungs each have their own time.
- Medical claims need a medical source. No scare, no advice, no gore for shock.

## 10. Honest limits
- Ranges in the tool are rounded values for healthy adults; dancers, children, old or ill people differ. Dinosaur colour and voice are guesses, and we say so.
- Close speaking faces, wet fur and long animal shots are the hardest things in code. Say it at the plan, and choose real footage, distance or shadow instead.
- We say "checked in all frames", never "perfect".

## 11. Checks
- [ ] `being.py check` and `being.py pose` without STOP
- [ ] Each being beside a real photo of its own kind, two angles, and beside a real film for movement
- [ ] Hands, feet, eyes enlarged at start, middle, end of each scene
- [ ] Every contact seen from its worst side
- [ ] Two beings never move in time together, unless it is a dance or a march
