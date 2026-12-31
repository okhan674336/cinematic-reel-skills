# 20. Camera transitions

Roles: transition director, world-bridge artist, match finder, speed curve artist, seam inspector, loop engineer, transition sound designer.

**General rule first: the camera itself makes the transition. It flies out of one shot and into the next, inside the 3D world, quick but easy to follow, through something real. Editing effects are not transitions.**

## Contents
1 His correction, 2 What it is and is not, 3 Speed, 4 Choose, 5 The finished example, 6 Build it, step by step, 7 Joining two scenes, 8 Blur, light and focus on the way, 9 Sound, 10 Plan for one reel, 11 Real footage and AI video, 12 Faults seen while making the example, 13 Checks

## 1. His correction (26 December 2026)
The first god3 answered "advanced transitions" with editing effects: slides, spins, circles, wavy pictures, black bars. He said: **"Transition looks very silly like it made by a child ... I was talking about advanced camera transitions"**, and then: **"camera transitions should be fast."** Those effects were removed from this skill. **Never offer them again**, not as a cheap version, not as a preview, not for finished footage.
After using god3 he said its camera transitions look **a little too fast, and in god3.1 they should be a little slower.** So every travel here is about a third longer than in god3. It is still a flight: never a slow drift, never a cut with an effect.

## 2. What it is and is not
| Yes | No |
|---|---|
| Camera rushes over the nose, through the cockpit glass, to the pilot's hand | Picture slides, spins, melts, wipes, circle opens |
| Camera follows the rope into a hole in the deck and comes out of a pipe in the room below | Black bar or blur layer over a hard cut |
| Camera dives into glowing liquid until all is orange and backs out of a glowing engine | Cross-fade of two pictures |
| Camera pulls from the tail to 250 m in half a second | Digital zoom on a flat picture |
Test: could a tiny, quick drone have filmed it with no cut? If yes, it is a camera transition.

## 3. Speed
- **Travel: 12 to 20 frames, 0.4 to 0.67 s.** A turn on the spot 8 to 12 frames. A flight with a 180 degree turn, a freeze, a scale journey or the loop may take up to 32.
- **Follow test:** after one watch at normal speed a new viewer can say what the camera passed: glass, rope, hole. If not, add 3 frames. If they feel a wait, take 3 away.
- Longer flights cost time. Use fewer flights, not shorter looks.
- **Look: 0.45 to 0.65 s in a quick chain**, 1.2 to 2.5 s where the voice explains.
- Speed shape: drift, burst, land. The fastest moment is in the middle, at the join. In the example the camera crosses about 300 m in two thirds of a second and lands in a slow drift, never in a dead stop.
- Distance may be huge; time stays short. Faster is good only if the landing picture is read at once: one big subject near the middle.

## 4. Choose
```bash
python3 scripts/transitions.py list              # 30 camera transitions and 4 plain cuts
python3 scripts/transitions.py pick inside hand  # or: below rope, heat, behind, huge, water, why
```
The story chooses: **through** (inside), **ride** (this causes that), **match** (this is like that), **swing** (look behind, answer), **scale** (how large, how small), **time** (exactly now, or then), **close** (again). Ask: what in A already touches or leads to B? The rope, the shaft, the heat, the hand. Fly along that.

## 5. The finished example
`assets/kit/example-journey/`: 8.3 s, six camera transitions, no cut, made in his carrier project. `sheet.jpg` shows it.
| Time | From | Camera transition | To | Join |
|---|---|---|---|---|
| 0.55 | Jet landing | through glass, 0.62 s | Hand pushes the throttle | none |
| 1.72 | Hand | up through the canopy, along the spine, tail flip, 0.73 s | Hook, sparks, wire | none |
| 3.00 | Hook | along the cable to the hole, 0.59 s, and out of the pipe to the machine, 0.56 s | Machine room below | deck hole to ceiling pipe |
| 4.65 | Wire drum | along the piston, 0.38 s | Liquid turns hot | none |
| 5.48 | Hot liquid | glow to glow, 0.75 s | Glowing engine, jet stopped | orange to orange |
| 6.65 | Jet | pull to the sky, 0.68 s | Whole ship at sea | none |
Every travel follows the machine: hand, engine, hook, wire, machine, heat. That is why it explains instead of showing off.

## 6. Build it, step by step
1. **Write the chain of real things** from first to last picture. No link, no flight.
2. **Fix the looks first.** For each stop: camera place, target, lens, seconds. Make a still of each. These are the pictures people remember.
3. **Find the openings.** Glass, hole, gap, pipe, shadow. If the real thing has none, use a labelled cutaway or build a true-looking guide pipe or hatch.
4. **Add two to four keys on the way:** just before the opening, in it, just after. In a 180 degree flip one key looks sideways.
5. **Give keys to the right frame of reference.** On the jet while it flies, on the ship after leaving it, in the room below. `CAM.journey` accepts functions as places.
6. **Look at a sheet with a frame every 0.07 s**, 270 pixels wide, no blur. It takes under a minute and shows every wrong turn, clipped wall and empty floor. Repair and repeat.
7. **Set the time last** with `CAM.retime(old, new lengths)`: set the travels to 12 to 20 frames, keep the looks readable.
8. **Full-size stills** in the middle of each travel, then the real render.
```js
const J=(x,y,z)=>()=>onJet(x,y,z);                       // a place on the moving machine
const path=CAM.journey([
 {t:0,  p:J(-4.3,-1,6.4),  l:J(3.5,.3,0),  f:55},        // look 1, drifting
 {t:.52,p:J(-3.5,-.8,5.3), l:J(3.5,.4,0),  f:55},
 {t:.72,p:J(-1.3,1.7,2.5), l:J(4.2,1,0),   f:60, r:8},   // over the nose, leaning
 {t:.85,p:J(1.95,1.8,.55), l:J(4.4,1,.1),  f:60},        // in front of the glass
 {t:.98,p:J(3.5,1.44,.02), l:J(4.17,.97,.26),f:55},      // inside: the hand
 {t:1.48,p:J(3.7,1.32,.05),l:J(4.15,.95,.27),f:48}]);
go(k,s,t){ /* place the machine first */ const c=path(t); cm(c.p,c.t,c.fov,CAM.upJ(c)) }
```
The machine must be put in its place **before** the camera asks for points on it.

## 7. Joining two scenes
- End A and begin B with the picture **100% covered** by the same thing: black hole and dark pipe, orange liquid and orange engine cell.
- Same direction and nearly the same speed on both sides. If the camera falls into the hole, it falls out of the pipe.
- **One thing crosses the join.** In the example the rope enters at the bottom of the picture on both sides; before that was fixed, it jumped from bottom to top and the trick was visible.
- Covered for one to three frames, not longer.
- Near plane: 0.05 m in a cockpit, 0.003 m when touching a surface, 1 m or more in the sky. It changes with the flight.
- Each scene is its own shot in the list, so that blur never mixes pictures of two scenes.

## 8. Blur, light and focus on the way
- Real shutter blur: 12 to 20 moments inside each fast frame. Nine were not enough beside near objects and showed steps.
- Exposure may move with the camera, as an eye does: a little brighter in the cockpit and under the wing. No jump, no white flash.
- Shadow box follows the camera, so near things have sharp shadows.
- A little lens blur when landing on a hand or hook, none while flying.
- Smoke in front of the lens turns the landing picture grey. Thin it out.
- Contrast, air, sea, skin and hand rules stay the same as in guide 18.

## 9. Sound
One rush for each flight, shaped by the place: roar, dull cabin, wind along the back, steel hum along the rope, ring of the pipe, hot hiss, open engine, wind. **The change of room is the real effect:** the outside drops in the frame where the glass or deck is passed. A real contact sound on landing. Not the same whoosh six times.

## 10. Plan for one reel
| Part | Use |
|---|---|
| 0 to 3 s | First camera transition by second 1.5 to 2.5: from the strange sight into it |
| Whole reel, 55 s | About 7 to 12 camera transitions, more in the first and last third |
| One chain | Three or more in a row with no cut, once: the peak or the opening |
| Hard idea | Camera stays, voice explains |
| Between them | Carried cuts, action cuts, eye cuts |
| End | fly home into frame zero |
Not the same one three times. Numbers are a starting point; the retention curve decides.
Show him moving tests of the chain at small size before the voice take. A sheet of stills cannot sell a flight, and it cannot hide a bad one either.

## 11. Real footage and AI video
**Filmed:** plan the join while filming. Go into a dark sleeve, pocket, box or object with the phone and come out of another at the same speed; whip out and in by the same side; move past a pillar. It cannot be added later.
**AI video:** ask for one unbroken flight with start picture, the opening it passes, and end picture. Use the last frame of clip A as the first of clip B. Check each frame in the opening.
**Finished footage without such joins:** use good cuts on movement. Do not cover it with effects. Say honestly that a camera transition needs the scene.

## 12. Faults seen while making the example
| Seen | Cause | Cure |
|---|---|---|
| Rope jumped at the join | It entered from the other side of the picture | Same place and direction in A and B |
| Engine rim drawn as separate rings | Too few moments in the frame | 20 near big close things |
| Heat did not fill the picture, red wall showed | Camera stopped 7 cm away | 5 cm, near plane 3 mm |
| Hook picture grey | Tyre smoke in front | Smoke fades before landing |
| Machine cut off at the edge | Target was between parts | Target tied to the moving part |
| Ship half out of the picture in the last look | Chosen by numbers | Vertical frame wants the ship from bottom to top |

## 13. Checks
- [ ] A small quick drone could have filmed it
- [ ] Each flight follows something real and has its reason
- [ ] Travels 12 to 20 frames, follow test passed, landing readable at once
- [ ] Join fully covered, one thing crosses it, not over 3 frames
- [ ] No wall, body or machine is passed through except by a real opening or labelled cutaway
- [ ] Watched at full speed, half speed and frame by frame
- [ ] Blur smooth beside near objects, no white flash
- [ ] Sound changes room at the join
- [ ] No editing effect anywhere
