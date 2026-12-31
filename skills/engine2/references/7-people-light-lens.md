# People, tools, cinema light and lens

**For a new reel start with guide 8**, which has real human models and the look the user approved later. This guide still explains film light and lens, and the submarine example.

From the submarine reel. The first pictures were clean but flat. The user asked for realistic people, hands, faces, movement and tools, and lighting "like a cinematographer". This is what answered that. Start from `new_project.py W name submarine` to get all of it working, and copy pieces from there into another subject.

The people look like good 3D animation, not filmed humans. Say so before the user expects a photograph.

1 Switching it on · 2 People · 3 Tools and surroundings · 4 Light · 5 Lens · 6 Speed · 7 Honesty

## 1. Switching it on
- `"cinema": true` in `short.json` adds the window pattern, three film lights and the film grade to the shaders. Without it the picture is as in the jet and Raptor reels.
- `film.js` must then set `uGob`, `uKP`, `uKC` and `gr` for every frame. The submarine `film.js` does; the other two do not.
- `asm.py` adds `people.js` when the project has one.

## 2. People
`people.js` sculpts one worker from simple rounded solids, at two levels of detail, and gives it 22 bones. Arms and legs are solved from where the hands and feet must be, so a hand really reaches the tool. Up to 15 people at once.

In a shot, list who is there. Metres, floor at `y:0`, `r` is the way they face:
```js
S.men=[{a:'weld',   x:3.74, y:3, z:0, r:-1.5708, s:6, q:[-.05,1.3,.62]},   // q: the point being welded, in the person's own space
       {a:'walk',   x:7.2, z:33, r:3.1, s:3, v:1.1},                       // v: metres a second
       {a:'inspect',x:3.8, y:3, z:-5.35, r:-1.5, s:3, q:[.12,1.5,.55]}];
```

| `a` | What they do | Extra |
|---|---|---|
| look, tab, point, signal, radio | look around, read a tablet, point, guide a crane, talk on the radio | `ty` height to point at; `pi`, `ya` tilt or turn the head |
| walk, push | walk, push a load | `v` speed, `t0` start time |
| weld, kneel, grind, wrench, inspect | work on a point | `q` the point; the tool appears in the hand by itself |

- `s` is the person's number. It sets skin, clothes, helmet, height and rhythm, so the same `s` is the same person in every shot. Two people side by side need different numbers, or they move together.
- Small things sell it: breathing, weight moving from foot to foot, blinks, eyes that look somewhere, fingers closed round the tool, a dark patch under each boot.
- Leaving `S.men` out in the hall gives the standard crew. `S.crew=0` gives an empty floor.
- **Close-ups**: turn the person side-on, camera at eye level, lens 40. From behind or above there is only a helmet. One or two close shots are enough to make the whole film feel peopled.
- **Boots must not slide.** Speed × time on the ground has to equal the step length. If you change either, look at six frames 0.13 s apart.
- **People give scale.** Put someone beside every large thing in its first shot.

## 3. Tools and surroundings
- Give each job its tool (torch, grinder, wrench, radio, lamp, tablet) and somewhere to stand (`plat`, a scaffold).
- Fill the floor: gas bottles, cable reels, cabinets, hoses, cones, tripod lamps. Real workshops are untidy.
- No bare paint: rust in the corners, scratches on edges, oil marks. Round the edges with `soft()`; perfectly sharp corners look like a computer.
- `multiplyScalar` on a matrix also scales its last number and puts the tool half a metre from the hand. Use `makeScale(q,q,q)`.

## 4. Light
Decide where the light comes from before placing anything, as on a real set.
1. **One reason for light**: tall windows on one side. `S.gob` (0–1) is how strongly their pattern falls on things, `S.key` is the direction.
2. **Three film lights** follow the camera: warm main light from one side, cool edge light from behind, soft fill. `S.kl=[main,edge,fill]` changes them for one shot. Close-ups of people used `[2.6,1.5,4]`; most shots `[1,1,1]`.
3. **Haze** makes the beams visible: `S.vol` about .36, and .55 for the opening. More turns grey.
4. **Contrast of colour**: cool shadows, warm light. The grade does it; do not also tint the materials.
5. **Welding** lights the scene by itself: people with `weld` or `kneel` make sparks and a flickering blue light. `S.arc` is the strength.
6. Wet patches on the floor mirror the machine. Keep a bright window reflection away from the big number by turning `S.key` for that shot.
7. The usual fault is **too much**: too bright, too hazy. Lower exposure, main light and haze first.
8. At sea a low sun looks better than noon, but a view from straight above then needs `S.ex` up to about 1.75.

## 5. Lens
- `S.ap` is blur: .012 normally, .02 for wide openings, .03 for a close shot.
- `S.foc` is the sharp distance in metres. Without it, whatever the camera looks at is sharp. Moving it during a shot leads the eye: in shot 10 it goes from the operator to the press.
- `S.hand` is a slight hand-held breath. It fades out at both ends of the film so the loop stays clean.
- Keep a foreground object at the edge of some shots for depth, but never in front of the caption.

## 6. Speed
On a graphics chip none of this matters much. When the processor has to draw, as in a cloud workspace, these took a picture from about 30 s to 4–8 s:
- draw depth first, then light only what can be seen (`twoPass`, `zpass`)
- one small shader per material (`split`, `byMat`), because the processor runs every branch
- an indoor version of the shaders without sky, sea and distance haze (`indoor`)

## 7. Honesty
- Invented workers, faces and halls: say so in `sources.md`. Never copy a real person, or present an invented workshop as a real company's.
- If the real job is done differently, write it down. In the reel an inspector with a lamp stands in for the X-ray crew; in reality people leave the area.
- Any shot with an invented inside gets "Simplified illustration", **the opening and closing shots too**. The submarine reel missed those two.
