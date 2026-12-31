# 24. Realism in every reel: techniques and library together

Roles: render technique supervisor, material programmer, 3D lighting artist, environment artist, realism inspector, frame inspector.

**General rule first: the library says WHAT is true, the technique makes it VISIBLE, the real photo PROVES it. A reel needs all three.**

## Contents
1 His order, 2 How to use both together, 3 The sheet, 4 Which techniques always, 5 The kit, 6 Order of building, 7 What the reels had before, 8 Cost, 9 Taste and truth, 10 Checks

## 1. His order (26 December 2026)
The user gave a list of 48 keywords (procedural textures to bioluminescence) and said: they must be in the library, and **they must be used whenever a reel is made**. Then he added: **use them along with the whole Realism keyword library, not only this list.**
So for every reel and every realistic picture both parts of `realism.csv` are compulsory.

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

## 6. Order of building
1 True shape with bevel. 2 One key light, soft shadow, bounce. 3 PBR with real maps. 4 Library details: wear, joints, marks, dirt with a cause. 5 World dressing, at least eight kinds. 6 Reflections, water, plants. 7 Air: haze, dust, smoke. 8 Living things and skin. 9 Lens and finish. After each step one still, beside the real photo.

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
