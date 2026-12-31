# 24. Realism in every reel: techniques and library together

Roles: render technique supervisor, material programmer, 3D lighting artist, environment artist, realism inspector, frame inspector.

**General rule first: the library says WHAT is true, the technique makes it VISIBLE, the real photo PROVES it. A reel needs all three.**

## Contents
1 His order, 2 How to use both together, 3 The sheet, 4 Which techniques always, 5 The kit, 6 Order of building, 7 What the reels had before, 8 Cost, 9 Taste and truth, 10 Checks, 11 Proof before the preview, 12 First reel with all of them, 13 Second reel with all of them: the train

## 1. His order (26 December 2026)
The user gave a list of 48 keywords (procedural textures to bioluminescence) and said: they must be in the library, and **they must be used whenever a reel is made**. Then he added: **use them along with the whole Realism keyword library, not only this list.**
So for every reel and every realistic picture both parts of `realism.csv` are compulsory.

Newest: which keywords and effects belong to **which scene and frame** is decided by visual command, guide 28. `realism.csv` proves the whole reel, `scenes.csv` proves each scene. A technique planned here but living in no scene is a STOP there.

## 2. How to use both together
Take one visible thing at a time and write one line in three steps:
| Step | From | Example: hook on the deck |
|---|---|---|
| What is true | Library: `lib.py topic`, `lib.py search`, subject guides 01 to 16 | tool marks, bright bare steel where it drags, rubber smear, salt |
| What shows it | `real.py find` | roughness map, normal map, dynamic reflections, contact shadow, sparks as particle system, motion blur |
| What proves it | Real photo (guide 14) | hook of the same aircraft from two sides |
A technique without a library detail is a demo. A library detail without a technique stays a word.

## 3. The sheet
```bash
python3 scripts/real.py new WORK "outdoor sea ship aircraft metal people engine"   # scene words: real.py kinds
python3 scripts/lib.py topic Metals ; python3 scripts/lib.py search "salt spray"
python3 scripts/real.py find reflection
python3 scripts/real.py check WORK/realism.csv
```
- **Part T, his 48 techniques:** each is `use` (with shot, code or setting, and proof) or `no` (with a true reason). Those that belong to every scene cannot be `no`.
- **Part L, the library:** light, shadow, surface response, shape, texture, colour, age, physics, air, camera, contact, stage of age, material, place and thing are always there; water, sky, people, signs, effects, history and others come with the scene. At least three details for each, in the library's own words.
- **Fill it twice.** After the attention plan: what is planned. After the stills: proof, such as `still 12.4 s, crop of hook`. Proof means looked at, not intended.
- No long render and no voice take while a STOP is open. Show the user one line only: how many techniques and library details are in, and what is honestly missing.

## 4. Which techniques always
PBR materials, roughness map, normal map, procedural textures, photoscanned assets, bevel + subdivision, world dressing, key light, global illumination, soft shadows, ambient occlusion, dynamic reflections, particle system, per-object motion blur, depth of field, filmic tone mapping, bloom + color grading, cinematic finish.
The others come by scene: a street needs interior mapping, procedural architecture, parallax and cascaded shadows; plants need leaf translucency, alpha-cut and instanced foliage; the sea needs scattering, animated normals, volumetric clouds, displacement; an engine needs heat haze and volumetric smoke.

## 5. The kit
`assets/kit/realism.js` for three.js r160, tested; `assets/kit/realism-sheet.jpg` shows every part drawn by it.
```js
import {realism} from './realism.js'; const RL = realism(THREE); RL.softShadows(.02);   // before the first material
const car  = RL.flakePaint({color:0x7d0a10, flake:.003});
const wall = RL.pom({map, normalMap, height, depth:.05, repeat:[3,3], light:sunDirection});
RL.weather(steel, {rust:.6, dirt:.3, scale:2});  RL.wet(road, {amount:.8});  RL.caustics(seabed, {level:0, light:sunDirection});
const grass = RL.foliage({geometry:RL.cross(.75,.55), material:RL.leaf({map:RL.leafTex('grass'), light:sunDirection}), count:1500, at:(i,r)=>({x:.., z:..})});
const lake = RL.water({size:[40,40], drops:[[0,2,1.2,1]]});  lake.time(t);  lake.mirror(renderer, scene, camera);
const fog  = RL.volume({kind:'fog', linear:true, size:[26,4.6,26], density:.2});       // or smoke, cloud
const draw = RL.compose(renderer);  draw(scene, camera, [fog], [(pic,depth)=>RL.rays(pic, depth)]);
```
- Everything depends only on time `t`, so frames can be drawn in any order and by several workers.
- In a project with its own picture pipeline (the lift and carrier projects) use the materials as they are, pass `linear:true` to water, volume, interior, sdf and facade, and call `mirror()` before each moment of the frame. Its own fog, blur, focus and grade stay in charge; do not run `compose()` as well.
- Copy the file into the reel's own project. Never change `engine2`.
- Wide street or ship: `CSM` from `three/addons/csm`, or the project's shadow box that follows the camera.
- Cube camera for a hero object that must mirror moving things; redraw it for each frame.

## 6. Order of building: all 48, step by step
Build in this order, for **every** visual. Each of his 48 stands in exactly one step. At each step take its techniques one by one: use it (`real.py find NAME` gives code, setting, mistake), or write the true reason why this scene has none. Do not go to the next step before that.

| Step | His techniques | Look at |
|---|---|---|
| **1 Shape** | Bevel + Subdivision · Displacement mapping · Signed distance fields · Procedural architecture · Instancing | grey model beside the real photo |
| **2 Light and shadow** | Key light · Global illumination · Soft shadows · Cascaded shadow maps · Ambient occlusion | `RL.audit()`; shadow seen on the ground |
| **3 Surfaces** | PBR materials · Roughness map · Normal map · Procedural textures · Photoscanned assets · Parallax occlusion mapping · Clearcoat flake shader · Alpha mask | crop beside the real photo |
| **4 Reflection and glass** | Dynamic reflections · Planar reflection · Glass transmission | the mirrored sky or room can be pointed at |
| **5 Living things** | Subsurface scattering · Alpha-cut foliage · Leaf translucency · Instanced foliage | skin and leaves against the light |
| **6 Filled world** | World dressing · Interior mapping | eight kinds of things; near, middle, far |
| **7 Water** | Animated normals · Ripple simulation · Flow maps + mist · Caustics | a moving clip, not a still |
| **8 Air** | Atmospheric scattering · Volumetric fog · Volumetric clouds · Volumetric smoke · Volumetric lights · God rays · Particle system · Heat haze distortion | on and off beside each other |
| **9 Things that glow** | Emissive lighting · Emissive material · Emissive + bloom · Bioluminescence | the glow also lights what is near it |
| **10 Lens and finish** | Per-object motion blur · Depth of field · Filmic tone mapping · Bloom + Color Grading · Cinematic finish | twelve neighbouring frames; phone size |

Library details (wear, joints, marks, dirt with a cause) go in at step 3 and 6. After each step one still, beside the real photo.
**When:** all ten steps are planned before the voice take, and finished before he sees the preview. In the helicopter reel most of them came only after he had asked, and the whole film was drawn a second time.
**The checker holds this:** `gate.py check gates.csv voice` stops until all 48 are answered in `realism.csv`, and `gate.py check gates.csv preview` stops until `real.py check` is clean. A `no` is right when physics says no; it is never right because of time.

## 7. What the reels had before
Read from the code of the finished carrier project: about half of the 48 were there: PBR, roughness and normal maps, procedural deck grain, scanned materials, skin scattering, key light, bounce from the sky, occlusion, soft shadows, moving sea shape, scattering in the air, clouds, sparks, motion blur, focus, tone curve, bloom and grade.
**Not there:** flake paint, parallax joints, planar and dynamic reflections (only a fixed sky mirror), true glass bending, heat haze behind the engine, volumetric smoke (only flat puffs), volumetric light and god rays, drop ripples, caustics, cascaded shadows, leaves with light through them, plant fields, rooms behind windows, procedural buildings, liquid by distance fields.
First gains for a machine reel: **dynamic reflections, heat haze, volumetric smoke, glass transmission, volumetric light in halls.**

## 8. Cost
| Cheap | Middle | Dear |
|---|---|---|
| maps, flake, weather, leaf, instancing, dust, interior, heat | parallax, caustics, water, rays, glass, soft shadows, focus | mirror (scene drawn twice), cube camera (six times), volumes over the whole picture, many moments for blur |
Draw volumes only where they are seen. Time three real frames before promising anything.

## 9. Taste and truth
- **Used does not mean visible as an effect.** The viewer should say "real", not "nice fog".
- Physics decides: no glow on what does not glow, no god rays without a bright source, no wet floor on a dry day, no bioluminescence in a machine hall. That is a correct `no`.
- His limits stay: contrast in the middle, open shadows, no glare, natural skin, no flicker, nothing passing through anything.
- Real things are matched to photos before any effect is added.

## 10. Checks
- [ ] `real.py check` shows no STOP
- [ ] Every main object has library details **and** the techniques that show them
- [ ] Each technique was looked at in a crop, and in movement if it moves
- [ ] Switched off, is something missed? If not, it was not needed
- [ ] Beside the real photo: which one is made? Repair the first answer

## 11. Proof before the preview
A rule in a list did not stop the faults of 26 December 2026: The user himself found paint with no shine and a landing with no shadow, and hard black blades were found only after the full render, so about 310 frames were drawn again. So these are **shown in pictures before he sees anything**, and `gate.py check gates.csv preview` stops without them.

| Prove | How | It passes when |
|---|---|---|
| Shine | Crop of paint, glass and bare metal beside a real photo in like light | You can point at the Sun's highlight and at mirrored sky; the base colour is still right; deep parts stay dark |
| Ground shadow | Still at 3 moments: high, near, touching | Shadow on the land itself, on the side away from the light, sharper as it nears, meeting the feet at contact |
| Spinning parts | Twelve neighbouring frames of **every** shot with a blade, wheel or gear; list of moments and speed for all frames | Same softness in all twelve; no frame with fewer than 3 moments while something spins; 12 when it fills the picture |
| Effects | Same moment with the effect on and off, and the difference | It is visible, and it helps; otherwise change or remove it |
| Close-ups | Average brightness of the crop | Hand and tool can be read on a phone. 83 to 95 of 255 worked for the lever; his first ones were darker |

Ask the scene itself, before the first still:
```js
console.log(RL.audit(scene, {renderer}).join('\n'));   // large surfaces without shadow, things that throw none, shiny things with nothing to mirror
```
It cannot read hand-written shaders; it names them, and you look by eye. A change after the preview (new effect, new camera) means these proofs are made again for the changed shots.

## 12. First reel with all of them
`assets/examples/realism_helicopter.csv` is the sheet of the helicopter reel: 47 of his 48 in use, with place and setting, and one true `no` (bioluminescence, bright daylight). Read it for the method; do not copy the scene. It was made before the library had anatomy, being and surroundings, laws of nature, resolution ladder and other worlds, so `real.py check` rightly shows STOP for those new areas: nobody proved them in that reel. The faults it met now stand in the mistake line of each technique: `real.py find leaf`.
**Plan them before the preview.** There, most were added after he had approved the preview, which meant a second full drawing.

## 13. Second reel with all of them: the train
`assets/examples/realism_train.csv`, with `scenes_train.csv`, `beings_train.csv` and `loops_train.csv` beside it: sheets of a finished and approved reel, all planned before the voice. Read them for the method, not for the scene. Their proof pictures lie in the reel's own folder, not here.
What it added to section 11: proof pictures made from the **small** preview passed, and faults were still found at 1080. So the proofs for sparks, heat, grain, skin and glow are cut from full-size frames: guide 32, section 2.
An effect that is made stronger for the final is a new effect. On and off, in movement, once more.
