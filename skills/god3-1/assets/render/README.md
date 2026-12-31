# The image maker: photo-real stills from code

A path tracer follows light the way it really travels: bounce, soft shadow, reflection, lens blur, haze. Shapes are written as distance functions, so there are no 3D files to download.

## Files
- `render.c`: the light simulator with ready shapes, noise, wear helpers and materials. Leave it alone unless a new kind of material is needed.
- `scene_demo.h`: a finished refinery pipe joint. Copy it and change it.
- `scene_studio.h`: glass, copper, steel and varnished wood under two lamps. Start here for a product or indoor scene.
- `example.jpg`: what the demo looks like when finished.
- `../../scripts/render.py`: builds, renders, cleans noise and applies the film finish.

## A scene file must contain
| Name | What it is |
|---|---|
| `STEP` | Safety of the ray step: .92 for clean shapes, .6 to .7 if thin parts show holes or bumps are strong |
| `TMAX` | How far rays go, in metres |
| `BOUNCE` | 5 is good; 7 for glass or a closed room |
| `HAZE` | Air thickness per metre: 0 in space, .01 clear, .03 dusty evening, .08 fog |
| `CAM` | position, target, lens in mm (36 mm on the long side), focus distance in metres, f-number (0 = everything sharp) |
| `SUN` | direction to the sun (length 1), colour and strength, half angle (.005 real, .012 softer). Strength 0 turns it off |
| `NLAMP`, `LAMP[]` | rectangle lamps: centre, two half edges, brightness. They shine to the side where the camera target is. Keep one dummy when `NLAMP` is 0 |
| `sky(d)` | colour of the sky or room in direction d, linear light. Do not draw the sun here |
| `map(p,&id)` | distance in metres to the nearest thing, and which material it has |
| `surface(p,&n,id,view,&m)` | the material at that point; may bend the normal `n` |

## Shapes ready to use
`sdSphere sdBox(p, half size, corner) sdCylR(rad, along, r, half length, edge) sdTorusR(rad, along, R, r) sdHex(u, v, along, half width, half height, edge) sdCapsule(p, a, b, r) smin(a, b, k)` melts two shapes together, like a casting. `mx(a, -b)` cuts b out of a. `slice(&u, &v, n)` repeats a thing round a circle and returns its number, so each bolt can differ.

## Materials ready to use
`paint(p, n, colour, wear 0..1, edge size) steel(p) rust(p) concrete(p, n, wet 0..1) mat(colour, roughness, metal)`, joined with `mixm(a, b, amount)`. Extra fields: `coat` and `coatRough` for lacquer or a water film, `glass=1` with `ior` for clear things, `emit` for glow. Helpers: `edgeAt` (outside edges, for wear), `gapAt` (corners, for dirt and shadow), `bump` (small relief), `fbm` and `noise`.
Colours are **linear**, not screen colours. `python3 scripts/lib.py material brass` and `lib.py near a03020` print linear values.

## Way of working
1. Write sizes from a real drawing or `lib.py sizes`. 2. `--size 270x338 --spp 8`: shape and frame only. 3. One light. 4. Plain materials. 5. Wear: edges, gaps, top dust, streaks below bolts. 6. Second look at contact: stain, moss, chips, oil. 7. Background in haze. 8. `--size 540x675 --spp 32`. 9. Final 100 to 200 samples with `--keep light.npy`, then change exposure and grain with `--raw light.npy` without rendering again.

## Speed
Each part of `map` runs thousands of millions of times. Use the "cheap far away, exact near" pattern from the demo: when a point is far from a group, return a simple safe distance. Never return a distance larger than the truth, or holes appear. Two processor cores need roughly 10 to 25 minutes for a final 1080 × 1350 picture; `render.py` prints an estimate from every preview.

## Problems
| You see | Cause | Do |
|---|---|---|
| Holes, torn edges | Distance too large | Lower `STEP`, or multiply the bent shape by .7 |
| White dots | Tiny mirror hits | Raise roughness a little, more samples |
| Grey plastic metal | Nothing to reflect | Richer `sky`, darker gaps, lamps with edges |
| Toy look | Wrong texture size or too much blur | Real units, higher f-number, finer noise |
| Leopard spots | Noise threshold on one scale | Mix two scales and use edge or gap masks |
| Flat picture | Light from the camera side | Move the sun to the side or behind |
| Everything same shine | One roughness | Change roughness with `fbm` in every material |

## Limits
Good: machines, products, buildings, rooms, stone, still water, space. Weak: faces, hands, hair, fur, trees, cloth, long films. Say this before starting.
