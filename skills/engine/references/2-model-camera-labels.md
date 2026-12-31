# Stages 4–5: model, camera, labels

## How the page works
`asm.py` joins the shared kit (sky, light, ground, blur, bloom, soft shadows, smoke) with `model.js`, `film.js`, `overlay.js` if present, and `shots.js` into `film.html`. It offers `film.render(seconds)`, `film.OC` (the finished picture with captions), `film.DUR` and `film.SH` (the shots). The same second always gives the same picture; that is what makes stills, resumed renders and exact sync possible. So use `rnd()` or `h01(i)`, never `Math.random()`, and compute motion from the shot time, never by adding up between frames.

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
9. Fluids: streams of drops along the true path, one colour each, the same all film (blue oxygen, green methane, yellow hot gas).
10. Breakage and vibration, from the jet reel:
    - `rel(s, angle)` releases the blade, slides it out to the case and lets it run round, in slow-motion seconds
    - `S.bg` bulges the case at an angle, `S.wob` moves the unbalanced fan off centre, `S.quake` shakes the engine on its mounts, `S.boom` fires the flash and pieces
    - `S.blur` swaps the blades for a smeared disc at real speed

## 5. Direct the shots
1. Run `python3 marks.py`. It prints each line with word numbers from 0 and times. Pick marks from that list, never by counting in your head.
2. A shot is `{t: start, go(k, s, t){…}}`: `k` runs 0–1, `s` is seconds in the shot, `t` is film time. `B[4]` is the start of line 5; `wd('test.17')` (jet) or `mk('pumps.5')` (Raptor) is one word.

```js
{t:wd('test.17')-.04, go(k,s,t){ rel(s*.5,TH,3.0); S.shake=3*Math.exp(-s*2.2);      // action
  cm(L3([.15,.12,2.75],[.1,.2,2.35],ez(k)), L3([.03,.1,0],[0,.2,0],k), 44);          // camera from→to, look at, lens
  S.simp='Slow motion'; }}                                                            // honest note
```
3. Plan 23–25 shots of 1.5–3 s. Cut 0.04–0.1 s **before** the word. One idea in each.
4. Order of views that worked: straight on the proof → pull back for size → beauty shot of the part alone → low tracking shot → inside cutaway → side-by-side comparison → the event in slow motion → the result → the machine at work → back to the first frame.
5. Ease every move (`ez`). Lens 30–38 for detail, 42–46 for wide. Keep `S.shake` at 0.5–2; the blast peaks at 3 and fades at once.
6. The last shot plays the first shot's camera backwards in time, so its final frame equals frame 0.
7. Keep captions (y 300–480) and the lower fifth calm. The subject sits between y 500 and 1500.

## On-screen text
One of these at a time, starting on its own word:
- `S.lab`: label with a thin line to a 3D point
- `S.big` with a helper: `big` (large counting number and unit line), `tag` (yellow plate), `bars` (two-bar comparison), `clock` (15-second dial), `pull` (arrow), `two` (combine)
- `S.simp`: the small honest note under the brand mark: "Simplified illustration", "Slow motion", "Size scale mein nahi", "Lachak badhakar dikhayi hai"

## Look at it
```bash
python3 asm.py 540 960 4 && python3 still.py $(python3 mids.py) 6        # 60% through every shot
python3 still.py $(python3 mids.py 0.95) 6                                # the end of every shot
```
Open `m.jpg` at phone size. Check: is the subject clear in half a second? Does a label or caption cover the proof? Is anything washed out? Does a hidden part show through? Fix, then test the hardest shots (first frame, the event, the cutaway) at 1080 × 1920 before paying for the voice.
