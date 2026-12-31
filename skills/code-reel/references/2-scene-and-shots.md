# Scene, camera and labels

## How the page is built
`asm.py` joins the shared kit (sky, light, terrain, materials, blur, bloom, soft shadows, smoke) with `model.js`, `film.js` and `shots.js` into `film.html`. The page offers `film.render(seconds)`, `film.OC` (the finished 1080 × 1920 canvas with captions) and `film.DUR`. The same second always gives the same picture, which is what makes stills, resumable rendering and exact sync possible. Use the seeded `rnd()` or `h01(i)`, never `Math.random()`.

## Useful pieces (see `film.js` and `model.js` for real use)
- `Build`: `b.box`, `b.cyl`, `b.lathe`, `b.rod`, `b.ball`, `b.add(geometry, x, y, z, material, colour, …)`, `b.at(x,y,z,turn)`, `b.mesh()`. Batch everything that does not move separately.
- `rev(profile)`: a solid from an outline turned round an axis (bells, housings, pipes, bottles). `surf(f)`: a surface from a formula. `hose(curve, radius)`: a real pipe along a curve.
- `land(shader)`, `fillH(height)`, `rocks(list)`, `dome()`, `flame(...)`, `puff(x,y,z,size,opacity,seed,light)` for ground, stones, trees, sky, fire, steam and smoke.
- `lit(...)`: the shared light for custom materials, with roughness and metal. Give each material small colour changes and fine bumps; perfectly even surfaces look like toys.

## Building the subject
1. Work in metres, from published dimensions. Get the large outline right against a photo before any detail.
2. Make moving parts separate, turning about their true axis.
3. For an inside view, cut the solid with a moving plane (`S.cut`) and paint the cut faces in clear colours, like a museum engine. Outside is realistic daylight; inside is a dark studio with lamps, so the viewer always knows which they are seeing.
4. Show flow as streams of drops along the real path, one colour per fluid, and keep that colour all film (blue oxygen, green methane, yellow hot gas).

## Shots
About 20–26 shots, one idea each. A shot is `{t: start, go(k, s, t){…}}`: `k` runs 0–1, `s` is seconds in the shot, `t` is film time. Start times come from the voice: `B[3]` is the start of line 4, `mk('pumps.5')` is word 5 (from 0) of the line with id `pumps`.

```js
{t:mk('pumps.5')-.06, go(k,s,t){ S.inside=1; S.cut=0; S.spin=9; S.fl={oc:1};
  cm(L3([-.42,3.05,1.12],[.12,2.98,.98],ez(k)), [0,2.73,0], 30);          // camera from, to, look at, lens
  S.lab=[{p:[.1,2.66,0], x:990, y:1290, t:'Oxygen pump', al:'r', c:'#4db4ff', a:(t-mk('pumps.7'))/.4}]; }}
```
- Slow, eased moves (`ez`) that reveal something. Mix wide, low, detail, cutaway and matched comparison.
- Cut 0.05–0.1 s before the word it belongs to.
- Keep camera shake tiny (`S.shake` 0.5–2 at the supplied scale).
- Leave the caption band (y 300–480) and the lower fifth calm. The subject sits between y 500 and 1500.

## On-screen text
- `S.lab`: label with a thin line to a 3D point. `S.big`: a large yellow number with a white unit line. One of these at a time.
- Captions, the brand mark and the progress line are drawn by `overlay()`. Change the small icon riding the progress line to suit the topic.
- `S.inside=1` prints "Simplified illustration".
