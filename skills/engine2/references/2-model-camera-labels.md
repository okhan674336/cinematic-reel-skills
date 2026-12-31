# Stages 4–5: model, camera, labels

## How the page works
`asm.py` joins the project's own `kit` folder (sky, light, ground, blur, bloom, soft shadows, smoke, text) with `model.js`, `film.js`, `overlay.js` and `shots.js` into `film.html`. It offers `film.render(seconds)`, `film.text(seconds)` (only the words, with their boxes), `film.OC` (the finished picture with captions), `film.DUR` and `film.SH` (the shots). The same second always gives the same picture; that is what makes stills, resumed renders and exact sync possible. So use `rnd()` or `h01(i)`, never `Math.random()`, and compute motion from the shot time, never by adding up between frames.

## 4. Build the machine
1. Work in metres with the engine centre at 0. `EY` lifts it above the ground (3.2 m for the jet).
2. Get the large outline right first. Take the side profile from a drawing and turn it round the axis: `rev([[radius, position], …])`. For a hollow wall, `rev(shell(inner, outer))`.
3. Add parts in this order: outline, large rings and housings, main moving part, pipes and cables, bolts, small boxes. Detail along edges is what stops it looking like a toy.
4. Useful pieces (see either `model.js`):
   - `Build`: `b.box`, `b.cyl`, `b.rod`, `b.pipe`, `b.ring`, `b.ball`, `b.add(geometry, x,y,z, material, colour, …)`, `b.mesh()`
   - `surf(f)`: a surface from a formula. The fan blade uses it: chord, twist and sweep change from root to tip.
   - `hose(curve, radius)`: a real pipe along a curve
   - `stage(...)`: a ring of small blades for compressors and turbines
   - `land`, `fillH`, `rocks`: ground, hills, stones and trees
5. Put every separately moving part in its own `Build` (jet: fan, one blade, hub, spinner, case, liner, shaft, stand, mount, truck, plane). Batch everything that stays still.
6. Give each surface a material number, and treat it in the shader: carbon weave, brushed steel, painted metal, hot metal, frost. Vary colour, roughness and bumps slightly; perfectly even surfaces look fake.
7. **Colour the hero part.** The jet's test blade is orange so the eye can follow it. Say in `sources.md` that the colour is ours.
8. Inside views: cut the solid with a moving plane (`S.cut`) and paint the cut faces in clear colours, like a museum engine. Outside is daylight; inside is a dark studio with lamps, so the viewer always knows which one it is.
   For a lit room, as in the MRI reel, set `U.uRm.value=1` in the render loop, then the light from above in `U.uA1` (about .3,.3,.3) and from below in `U.uA0` (about .09,.09,.1); set `uRm` back to 0 outdoors. Add `"shadow_offset": 0.015` to `short.json` for small objects near each other.
9. Fluids: streams of drops along the true path, one colour each, the same all film (blue oxygen, green methane, yellow hot gas).
10. Breakage and vibration, from the jet reel:
    - `rel(s, angle)` releases the blade, slides it out to the case and lets it run round, in slow-motion seconds
    - `S.bg` bulges the case at an angle, `S.wob` moves the unbalanced fan off centre, `S.quake` shakes the engine on its mounts, `S.boom` fires the flash and pieces
    - `S.blur` swaps the blades for a smeared disc at real speed

## 5. Direct the shots
1. Run `PY marks.py`. It prints each line with word numbers from 0 and times. Pick marks from that list, never by counting in your head.
2. A shot is `{t: start, go(k, s, t){…}}`: `k` runs 0–1, `s` is seconds in the shot, `t` is film time. `B[4]` is the start of line 5; `wd('test.17')` (jet) or `mk('pumps.5')` (Raptor) is one word.

```js
{t:wd('test.17')-.04, go(k,s,t){ rel(s*.5,TH,3.0); S.shake=3*Math.exp(-s*2.2);      // action
  cm(L3([.15,.12,2.75],[.1,.2,2.35],ez(k)), L3([.03,.1,0],[0,.2,0],k), 44);          // camera from→to, look at, lens
  S.simp='Slow motion'; }}                                                            // honest note
```
3. Plan 23–29 shots of 1.5–3 s. Cut 0.04–0.1 s **before** the word. One idea in each.
4. Order of views that worked: straight on the proof → pull back for size → beauty shot of the part alone → low tracking shot → inside cutaway → side-by-side comparison → the event in slow motion → the result → the machine at work → back to the first frame.
5. Ease every move (`ez`). Lens 30–38 for detail, 42–46 for wide. Keep `S.shake` at 0.5–2; the blast peaks at 3 and fades at once.
6. The last shot plays the first shot's camera backwards in time, so its final frame equals frame 0. If people or sparks run on a clock too, shift it (`S.pt=-DUR`) and wrap every repeat as `((x%1)+1)%1`: in JavaScript a negative number `%1` stays negative, and on the submarine reel that turned the sparks into white streaks.
   The opening must also **do** something from frame 0. The submarine's five pieces stood still for 2.3 s before they parted, just when people decide to swipe. Start in the middle of the action.
7. Keep the top (y 230–490) and the lower fifth calm. The subject sits between y 500 and 1330, or down to 1500 when there is no big number.

## On-screen text
Everything has a fixed place, so nothing collides:

| Height | What |
|---|---|
| y 240–280 | YOUR BRAND on the left, the honest note on the right |
| y 290–490 | captions; a phrase slightly too wide shrinks by itself |
| y 500–1330 | the machine, with labels at its sides |
| y 1330–1520 | big number, tag or bars. A `big` number goes at y 1440 or higher, because its small line sits 66 lower |
| below 1540 | nothing: the apps write there |

One of these at a time, starting on its own word:
- `S.lab`: label with a thin line to a 3D point
- `S.big` with a helper: `big` (large counting number and unit line), `tag` (yellow plate), `bars` (two-bar comparison), `clock` (15-second dial), `pull` (arrow), `two` (combine)
- `S.simp`: the honest note at the top right, large enough to read: "Simplified illustration", "Slow motion", "Size scale mein nahi", "Lachak badhakar dikhayi hai"

## Look at it
```bash
PY asm.py 540 960 4 && PY textcheck.py     # words against words, through the whole film, in seconds
PY mids.py                                 # times 60% through every shot; mids.py 0.95 gives the end of every shot
PY still.py TIMES 6                        # paste those times
PY pick.py close.jpg 9.4 18.5              # two or more of those stills, larger
```
`textcheck.py` lines starting FIX must be fixed. Lines starting "look" need your eyes. On the graphics chip stills are nearly free, so also take the start and end of each shot (`mids.py 0.05`, `mids.py 0.95`). Then open `m.jpg` at phone size. Check: is the subject clear in half a second? Does a label or caption cover the proof? Is anything washed out? Does a hidden part show through? Fix, then test the hardest shots (first frame, the event, the cutaway) at 1080 × 1920.

**Stop 2.** Send him `m.jpg` and the hardest shots. Say what the voice take will cost and what is left in the account. Ask one question: are the pictures right, and may the voice be made? Changing a shot is free before the voice and slow after it.
