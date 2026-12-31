# 30. Laws of nature, in every world

Department: **Laws of nature**. Lists: `assets/laws.txt`, `assets/worlds.txt`. Library: `21-laws-of-nature`, `23-other-worlds`. Tools: `scripts/nature.py`, `assets/kit/nature.js`.

**General rule first: name the place in the universe, take its numbers, then let the same law hold for everything in the frame.**

## Contents
1 His order, 2 World first, 3 What changes and what never changes, 4 For each scene, 5 Numbers before animation, 6 Worlds not in the list, 7 In code, 8 Things that are forgotten, 9 Breaking a law, 10 Honest limits, 11 Checks

## 1. His order (26 December 2026)
The visuals follow every rule of nature. And: the physics must be **universal**, for any phenomenon, being and thing: on Earth by Earth's rules, in space by the rules of space, on any planet, moon or part of the universe by the rules of that place.

## 2. World first
```bash
python3 scripts/nature.py worlds                    # 27 places: planets, moons, orbit, space station, deep space, under water, stars
python3 scripts/nature.py world moon                # weight, air, sound, Sun, sky, ground, what must look different
python3 scripts/nature.py laws --on moon            # laws that act there, and the ones that do not
```
Column `world` in `scenes.csv` is never empty. Write `earth`, `earth@12000` (metres up), `underwater`, `moon`, `mars inside` (cabin with normal air, Martian weight), `orbit` (outside), `spacestation` (inside), `space`. **Each scene has its own.** When the world changes from one scene to the next, `join` says what shows it: `world: the dropped spanner stops falling`.

## 3. What changes and what never changes
| Same in the whole universe | Changes with the place |
|---|---|
| Mass; every push has a counter push; energy is not free | Weight, time of fall and swing, height of a jump, walking |
| Speed of light; colour of a thing at a given heat; mirror and bending rules | Strength and size of the Sun, sky colour, haze, softness of shadow edges |
| Atoms, crystals, how iron or rock is built | What is solid, liquid or gas there; whether water can exist |
| How deep a thing floats (two densities) | How fast waves run and drops fall |
| Bodies need warmth, air and pressure | Whether a person can stand there without a suit |

| If there is no air | If there is no weight |
|---|---|
| no sound outside, wind, haze, blue sky, smoke rolls, flame, light beam, rotor lift | nothing falls, hangs, pours, settles, swings or stands |
| dust in clean arches; feather falls like a hammer; very dark shade; wide engine plume | things drift until something stops them; water makes balls; flames are round; people pull themselves along |

## 4. For each scene
1. World. 2. `nature.py laws "scene words" --on WORLD`: choose at least two laws that carry the scene. A law that does not act there is a STOP. 3. What must be **seen** because of each? Put it into keywords and contacts. 4. Find the law most in danger and test it first in a grey clip.

## 5. Numbers before animation
Add `--on WORLD` to every line. Without it the answer is for Earth.
| Question | Ask |
|---|---|
| How long does it fall, with air | `nature.py fall 12 --for person --on mars` |
| Where is the thrown thing; how high is a jump | `nature.py throw 9 40 --on moon` · `jump 0.4 --on moon` |
| How fast do drops fall, and is there rain at all | `nature.py drop 2` · `drop 9 --on titan` |
| How slowly does the hook, lamp, rope swing | `nature.py swing 8 --on moon` |
| How long does the vehicle need to stop | `nature.py stop 60 wet` |
| How fast do waves run; how deep does it float; when does water boil | `wave 12 3` · `float 917` · `boil --on earth@8848` |
| How does a body of this leg length walk | `being.py gait 0.88 1.2 --on mars` |
| How slow must the large thing look | `nature.py scale 1.7 40 --on moon` |
| Where is the Sun, how long and soft is the shadow | `nature.py sun 28.6 80 9` · `shadow 10 --on mars` |
| How pale is the far hill; when does the bang arrive | `haze 3 12` · `sound 700 --on mars` |
| Way round a planet; delay of light and radio | `orbit 400` · `light 225000000` |
| Same everywhere: blur, pixels, size of detail, glow | `spin 350 3` · `move 20 15 40` · `see 0.6 30` · `glow 1300` |
Write the result into `changes` or beside the law. A number spoken in the voice still needs a source.

## 6. Worlds not in the list
`--on "planet mass=5 radius=1.6 rho=3 t=40 gas=44 day=30 au=0.8"`: mass and radius in Earths, density of its air, temperature, gas weight (air 29, carbon dioxide 44, hydrogen 2). Or `g=12` directly. What is not given is taken as on Earth, so give it or say so. An invented world is built this way too, once, and keeps its numbers for the whole film. On screen: "artist's view" or "assumption".

## 7. In code
`assets/kit/nature.js` depends only on time, so frames can be drawn in any order, and two scenes with two worlds can stand in one reel:
```js
import {on, follow, breath, blink, curve} from './nature.js';
const E = on('earth'), M = on('moon'), X = on({g:19.2, air:3});
stone.y = E.fall(t - 3.2, 12);   hammer.y = M.fall(t - 9, 1.5);          // same code, other world
const w = E.wind([x,y,z], t, {speed:5, gust:.6});                        // one wind for grass, cloth, hair, smoke; 0 on the Moon
E.legs(t, {kind:'walk4', leg:1.4, speed:1.6}).forEach((f,i) => foot[i].position.set(f.x, f.lift, z[i]));
hair.rotation.x = follow(s => head(s), t, 1.6, .3);                      // later than the head, swings past it
chest.scale.z = 1 + .02*breath(t, {rate:16, seed:3});  lid.set(blink(t, {seed:3}));
rotor.speed = curve([350,300,120], part);                                // same numbers as frames.csv
```
Walking without weight gives an error on purpose. Let the body float.

## 8. Things that are forgotten
Reaction of the ground to wind and weight. Delay of heavy things. Second movement after a stop. Edge ring of drying water. Light of a lamp on its neighbours. Shadow of steam and smoke. Slower big waves. Thinner stream of poured water. Dust that stays when the stones are down. Tired bodies. Sound that arrives late. Away from Earth: slow straps, silent machines, sharp far hills, small Sun, the glow of a planet in the shade, radio delay.

## 9. Breaking a law
Allowed for a labelled dream, slow motion, thought test, cutaway or drawing. Then break **one** law, clearly, and keep all others. Slow motion is one speed for everything in the frame, sound included. Engine sound in space may be used as the pilot's inside sound or as music, never told as fact.

## 10. Honest limits
- Planning values. Planets come from NASA's fact sheets, moons and small bodies are rounded common values. Hills, storms, seasons and height change them.
- Black holes, neutron stars, the inside of stars and speeds near that of light do not follow Newton's sums, so `fall`, `throw` and the like refuse there. `nature.py hole 10 60` gives size, shadow and slowed time of a black hole; `nature.py fast 0.9` gives time, length and colour at high speed. For the picture itself use published science and label it.
- Surfaces nobody has seen are assumptions, and we say so.

## 11. Checks
- [ ] Every scene has its world, and nothing in the frame follows another one
- [ ] Speeds, times and shadows of main events were calculated with `--on`, and the frame count agrees
- [ ] One wind, one Sun, one gravity, one scale in the whole frame
- [ ] A change of world is seen on one familiar thing
- [ ] Watched at half speed: what moves without a cause, stops without a cause, touches without an answer?
