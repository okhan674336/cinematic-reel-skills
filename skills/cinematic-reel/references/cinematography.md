# Camera and light

## Shot patterns that worked

Each is a function in `assets/engine/shots.js`. Reuse the maths with new coordinates.

| Pattern | Shot | Use it for |
| --- | --- | --- |
| **Ride the cause** | 1 | Camera travels just behind the moving effect, wide lens in the middle, slight bank, true motion blur (`mb:5`) |
| **Clean section** | 3 | Put the near plane exactly through the subject (`near = distance − 0.75`). The building opens like a drawing, with people as scale |
| **Dolly zoom** | 9 | Move in while widening the lens so the subject stays the same size. Use once, on the question |
| **Straight-down map** | 10, 11, 13 | Look down with the roof clipped. Best view for paths, options and simulation fields |
| **Floor to crown** | 4, 21 | Low camera, slow roll, light shafts. Awe and sensory peaks |
| **Low hero, then crane** | 5 | First sight of the real place, on a hard hit |
| **Sun sweep** | 6 | Rotate the sun and sky together. Shadows race. Shows centuries in two seconds |
| **Rise from the ground** | 23 | Raise a clipping plane through the finished model |
| **Backlit silhouette** | 24 | Camera opposite the sun, low exposure, a quiet line |
| **Macro proof** | 15, 18 | Fill the frame with the one object that decides the question |
| **Return to frame one** | 25 | End on the exact position, lens and light of shot 0 |

Rules: keep the travel direction across cuts. Ease in and out. Give the subject clear space from captions (y 280 to 450) and labels (y 1100 to 1480). Put a person, door or tree in every wide shot for scale.

## Light

- Light each shot separately: `key` (one warm spot with shadow), `p1` and `p2` (cool rim or practical), `wl` (light carried by the effect itself), `amb` (keep 0.10 to 0.25 for drama).
- Make the cause the brightest thing. Let it light the wall and people near it. Dim everything else.
- Two-colour rule: warm for the subject and effect, cool for shadow, night and rejected ideas. Red only for wrong, green only for right.
- Contrast between shots matters: dark interior, then bright exterior, then dark lab. Avoid three similar exposures in a row.
- Volumetric shafts look good from far away. Close to the camera they look like solid tubes, so switch them off.
- The compositor adds light bloom, a vignette and a mild contrast curve. Do not use it to repair a badly lit shot.
- People: simple, dignified figures seen from behind or in profile, lit from the rim. Avoid front-lit close faces.

## Finish check

At 360 × 640, can you name the subject, the action and the light source in one second? If not, restage the shot.
