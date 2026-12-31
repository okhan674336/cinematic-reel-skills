# 9. Visual effects, 3D, code and AI pictures

Lead roles: visual effects supervisor, computer graphics supervisor, AI visual director, code scene builder, realism inspector.

**General rule first: match the real world's light, scale, contact and imperfection. The viewer forgives simple. They do not forgive wrong.**

## Contents
1 Choose the method, 2 Plan effects, 3 On-set data, 4 3D from start to end, 5 Materials, 6 Animation, 7 Simulation, 8 Water, 9 People, 10 Compositing, 11 Code-only stills, 12 Code-only films, 13 AI images, 14 AI video, 15 Keeping things the same, 16 Fake test, 17 Honesty

## 1. Choose the method
| Subject | Best | Why |
|---|---|---|
| Machine, metal, stone, space, cutaway | Code or 3D | Exact, repeatable, can be opened |
| Product, building | 3D or photo | Control of light |
| Map, chart, text | Code graphics | Correct words and numbers |
| Real place, news, proof | Camera or licensed footage | Must be true |
| Wide natural view, mood shot | AI clip or footage | Rich detail for low cost |
| Human close-up with emotion | Camera, then AI with care | Code faces look CGI |
| Hands using a tool | Camera or real motion data | Contact must be right |
| Large water, fire, smoke | Footage, simulation, AI | Hard to fake in simple code |
Mix them. Say the limits plainly before starting: which parts will look real, which will look illustrated.

## 2. Plan effects
List each effect shot: number, length in frames, what is real, what is added, method, risk, owner, status. Remove half by framing. Do the hardest one first, small. Lock design, then movement, then light, then detail. Never polish a shot that may be cut.

## 3. On-set data for joining later
Camera and lens, height, tilt, distance, focus, shutter, clean plate, grey and chrome ball or 360 light photo, colour chart, measured set, tracking marks, notes on moving lights, reference object where the 3D will stand.

## 4. 3D pipeline
Reference, block in true size, silhouette check, model with thickness and bevel, unwrap or procedural mapping, materials, rig, animate, light, render test, fix, final render, composite.
- Units are metres. One wrong scale breaks light, blur and physics together.
- Bevel every man-made edge, 0.3 to 3 mm on small things, more on castings.
- Make copies different: turn, scale 2 to 5%, dirt, lean.
- Spend detail where the lens is near. Far things need shape and value only.

## 5. Materials
Techniques, code and the compulsory sheet: `24-realism-in-every-reel.md`.

For each surface set: base colour, metal or not, roughness, refractive index, bump or displacement, layer on top (paint, clear coat, water, dust), and a map for each kind of wear.
- Metal: colour lives in the reflection. Base colour of painted parts is not metal.
- Non-metal reflects about 4% straight on and nearly all at a grazing angle.
- Roughness variation does more for realism than colour detail.
- Base colours: darkest soot about 0.03, brightest snow about 0.85. Avoid 0 and 1.
- Two sizes of noise at least, plus one large slow change.
- Measured values: `python3 scripts/lib.py material gold`. Look of each material: `references/realism/04-material.md`.

Layer order: base, making marks, finish, edge wear, touch polish, scratches, stain, dirt in gaps, dust on top, water.

## 6. Animation
Twelve ideas that always help: squash and stretch (tiny for hard things), anticipation, staging, pose to pose or straight ahead, follow through, ease in and out, arcs, secondary action, timing, exaggeration, solid drawing, appeal.
- Heavy starts late, stops late. Light reacts fast.
- Machines: correct ratio, direction, play in joints, vibration that grows with speed, parts that lag.
- Real numbers: falling 1 m takes 0.45 s, 5 m takes 1 s. More: `python3 scripts/lib.py speeds`.
- Feet locked, hands locked, eyes first.
- Large things move slowly in the frame. If a giant moves fast it becomes a toy.

## 7. Simulation
Real scale and real gravity first. Test at low detail until the movement is right. Smoke: turbulence of many sizes, lit from side, casts shadow. Fire: bright inside, thin at edges, lights surroundings. Dust hangs, debris arcs. Breakage: crack, open, pieces, dust, settle. Cloth: thickness, air drag, friction. If time is short, use a short real clip or a well-made card far from the lens.

## 8. Water
Read `references/realism/05-water.md` first. Size decides everything: small has surface tension, big has mist, foam and slow motion. Always build the wet edge, ripples round objects, broken reflection and depth colour.

## 9. People in 3D and generated work
Order of danger: eyes, mouth, hands, skin, hair, walk. Use scanned or licensed models and captured movement. Fix contact by hand. Keep distance, back view, protective gear, silhouette or hand insert when quality is not enough. The user wants real human models and no code-made figures in 3D reels.

## 10. Compositing: joining layers
Match in this order: perspective, scale, light direction, contact shadow, black level, white level, colour, focus, motion blur, grain, lens flaws, haze. Edge should be neither sharp nor dark. Add light wrap gently. Check each colour channel alone. Flip the picture sideways to see mistakes.

## 11. Code-only stills: the bundled image maker
`assets/render/` is a small path tracer in C: true bounce light, soft shadows, measured-style materials, layered paint, rust, dust and water film, lens blur, haze and film finish. It needs only gcc and Python with Pillow and numpy.

```bash
python3 scripts/render.py demo out.png --size 540x675 --spp 32          # quick look
python3 scripts/render.py demo out.png --size 1080x1350 --spp 160       # final
python3 scripts/render.py my_scene.h out.png --size 1080x1920 --spp 160
```
How to work:
1. Copy `assets/render/scene_demo.h`. Write the shape in real metres. 2. Render tiny with 8 samples until shape and frame are right. 3. One light. 4. Materials. 5. Wear and contact. 6. Then haze, blur, grain. 7. Look at the picture at full size and at thumb size, run `scripts/check.py`, fix, render once.
See `assets/render/README.md` for the full guide. It suits machines, products, buildings and still water. It does not suit faces, fur, trees or long films.

## 12. Code-only films
- If the skill "engine2" is available, use its kit for 3D reels; it holds the approved look. "cinematic-reel", "code-reel" and "engine" are older variants. This skill supplies direction, roles and realism.
- For animated explainers use the session's video skill if there is one.
- Otherwise: Three.js in a hidden browser, one exact time per frame (never real-time clocks or unseeded random), save frames, join with ffmpeg. Average sub-frames for motion blur.
- Preview one still per shot, then a small moving draft with sound, then the full render.
- Work out render time from three real frames before promising anything.

## 13. AI images
Order of words: subject and action, place and time, light, material details, imperfection, camera and lens, medium, colour, mood, shape of frame. General block first, then exact subject details, then avoid list. Build with:
```bash
python3 scripts/lib.py prompt "an old steam engine" --place "Jodhpur railway yard" --time "late afternoon" --kind machine
```
- Five to ten exact details beat one hundred words. "8K, ultra realistic, masterpiece" adds little.
- Say what is there, not what is not. Put unwanted things in the avoid box if the tool has one.
- One strong idea per image. Fix small errors by editing the area, not by rolling again.
- Exact text, logos, numbers and diagrams: add them yourself.
- Look at full size: hands, teeth, eyes, ears, text, cable ends, shadows, reflections, repeated faces.
- Check that the user wants the tool's visible watermark handled as his saved rule says, and still label AI use where a platform asks.

## 14. AI video
One shot, one action, one camera move. Start from a chosen still. Say what moves, how fast, what stays still, what the camera does, and how it ends. Keep clips short and cut on motion. Reject: melting parts, sliding feet, extra fingers, changing clothes, breathing walls, text that crawls. Add real sound, grain and colour match afterwards. Estimate credits and ask before spending.

## 15. Keeping things the same
Make a sheet for each person, object and place: front, side, back, close detail, palette codes, sizes, three fixed describing sentences. Use the same sentences and same reference picture in every prompt. Change one thing at a time. Compare side by side.

## 16. Fake test
Run through `references/film/13-final-checks.md`, part "Picture". One person looks only for: light, contact, scale, repeat, edge, hand, eye, text, weight.

## 17. Honesty
Label simulations, reconstructions and cutaways. Never present made pictures as evidence. No fake disaster, document, quote, or real person. If something cannot look real by the chosen method, say so and suggest the better one.
