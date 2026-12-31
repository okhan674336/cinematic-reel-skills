# The realistic look: materials, contrast, full places, real people, perfect hands

From the lift reel (24 December 2026). The user said the earlier pictures had no texture or contrast, empty surroundings, and light that "pinches the eyes". Later: the hand on the axe was hidden or wrong in a few frames. This chapter is what he then approved. **Use it for every new reel** unless he asks for another look.

1 Start · 2 His four rules, measured · 3 Materials · 4 Light and glare · 5 Full places · 6 Real people · 7 Hands on a tool · 8 Clothes, hat, beard · 9 Speed · 10 Checks

## 1. Start
```bash
PY S/scripts/new_project.py W name lift
cd W/name && PY get_assets.py          # once per project, about 2.5 minutes. Keeps its downloads in W/ext for the next reel. Ask before downloading
```

| File | What it is | For a new subject |
|---|---|---|
| `core.js` | The engine: materials, `Bag` geometry, ropes, `Person`, lens, grade | Keep |
| `scenes.js` | The places (`SC.hall`, `SC.ware`, `SC.mall`), their lights, props and people | Rewrite, keep the helpers |
| `film.js` | Moves everything for a moment in time; `DEF()` is the state of a shot | Rewrite the place functions, keep the rest (`window.film` too: the checks use it) |
| `head.js`, `body.js` | Text helpers; the shots. `asm.py` joins them into `shots.js` | Rewrite `body.js`. Never edit `shots.js` |
| `prep_mats.py`, `prep_people.py`, `prep_otis.py` | Make materials, skins, one dressed person | Add recipes |

This engine uses three.js standard physical materials. The older `kit/engine.js` look still serves the jet, Raptor and submarine examples. Do not mix them.

## 2. His four rules, measured
`PY look.py TIMES` after `still.py`, on every shot.

| Rule | Number (0–255) |
|---|---|
| Texture: a real colour, bump and roughness map on everything, matching what it is | none plain, except glass and lamps |
| Contrast | spread 45 or more; darkest 5% under 25; lightest 5% over 150 |
| No glare | under 0.6% of the picture above 250; average 60–115 |
| Scenery | no empty background from any camera |

Close shots of dark metal or a night room may miss one number. Look, then decide. The reel averaged 78 brightness and 48 contrast.

## 3. Materials
- Three maps each: `_c` colour, `_n` bumps, `_r` (dirt, roughness, metal). `mat('oak',{d:1.4})`: `d` is how many metres one tile covers. A wrong `d` is what makes wood look like plastic.
- Photo scans for wood, planks, metals, cloth, brick. `prep_mats.py` makes the rest: painted iron with chips down to rust, oily steel, concrete with board lines, twisted hemp and wire rope, carpet.
- Same thing, same material, in every shot. A steel that is right in daylight goes black in a dark hall: raise that material's colour, not the whole light.
- Edges and joins carry the realism: bolts, brackets, rounded corners, a hook that really holds the rope. In the lift reel the rope first ended in mid-air inside its ring, seen only on the cover at full size; it now goes round the ring and is bound with cord. Look at every joint in a close-up at full size before the render.

## 4. Light and glare
- One warm key from one side, a weak cool rim, dark fill. `S.li={key:.5,rim:.2}` changes one shot.
- `S.ex` 1.1–1.2, `S.env` .40 in the old hall, .72 in the mall. Lower these before touching anything else.
- **Glare is usually a mirror, not a lamp.** Glass at roughness .10 reflected a light as a white ball; .30 cured it. A polished axe blade did the same; it is now rougher and darker.
- Visible lamps glow gently (`emissiveIntensity` .4–1). The lit ceiling of a small cabin needs less than half of a street lamp.
- No hard-edged light beams, no haze over the subject.

## 5. Full places
List at least eight things per place before building: structure, floor, walls, roof, goods, plants, signs, people. The 1854 hall has iron columns, glass vault, galleries, cloth banners, show cases, statues, palms, a steam engine, a clock and a crowd. The mall has five floors of lit shops, railings, plants, shoppers.
- Turn the camera through every angle you will use. Holes appear at the top and behind.
- Shops, signs and exhibits are invented. No real brands or logos.

## 6. Real people
Microsoft Rocketbox: scanned-style people and recorded movement, MIT licence. They are generic models. Never say they look like the real person, and label such scenes "Illustration".
```js
const A=inScene('hall',new Person('Business_Male_04','m_idle_breathe_01'));
A.at(x,y,z,yaw); A.setClip('m_cheer_01'); A.pose(t); A.look(V3(..),.75);
```
- Skins are upside down unless the texture is loaded with `flipY=false`.
- Give two people beside each other different models and different start times.
- Order inside a frame: `at` → `setClip` → `pose` → turn the spine (`turnW`) → `look` → `hold` last.

## 7. Hands on a tool
This was his correction, so it is a gate: **no voice take until `gripcheck.py` shows no LOOK.**

`P.hold(side, point, dir, pole, r, roll)`: `point` on the handle, `dir` along it, `pole` where the elbow should point, `r` handle radius. It does what a person does:
1. solves arm and wrist from the hand's true axes, read from the rest pose, not guessed
2. pushes the shoulder forward if the arm is too short
3. closes each finger joint by joint until it touches the bar, so nothing passes through and nothing floats
4. wraps the thumb round the other side

Rules for the pose:
- **Choose the tool's path first, then the body.** Swing beside the working shoulder, never through the head or hat.
- Two hands sit 12–40 cm apart on a long handle, with the end sticking out below the lower hand. A short handle looks like a toy.
- Lean and turn the body into the blow. Arms alone look weak.
- At rest the tool has a place: the axe lies on his shoulder with one hand low on the handle. Do not let it hang or vanish.
- Frame it so the hands and the tool's head are both inside the picture whenever he holds it.
- If both hands cannot reach, run `sweep.py`: it tries hundreds of poses and prints the best.

`PY gripcheck.py` tests every second frame. Pass: gap at the wrist under 1.2 cm, bend under 65°, handle more than 17 cm clear of the head. `film.dg()` gives the numbers for one moment. Then look at close-up crops of the hands from three moments; a number cannot see an ugly thumb.

### Every other person too
The first finished lift reel passed the axe check and still had a worker in a blue suit whose right arm went **through his own chest**, because only Otis was being tested. The user found it. Rules since then:
- **Reach with the arm on the same side as the thing.** Something on his left is for his left hand. If the pose needs the other hand, turn the whole body first.
- Give every close person a real job: a hand that grips something (`hold`) and a tool in the other. An arm stretched towards nothing looks broken. The worker now stands on the box, turned to the ropes, left hand round one, right hand with a spanner (`TECH`, `SPAN` in the example).
- `hand` only places a wrist. Use `hold` for rails, ropes and tools, or fingers end up behind the rail or through the glass.
- Nobody walks through the machine. Keep walking people out of its floor area, and look at what is under a moving part at its lowest point: the pit springs once came up through the lift floor.
- Signs and posts must not cut across faces. Move the thing or the camera until the face is clear when it matters.

| Check | What it finds |
|---|---|
| `bodycheck.py` | Any arm inside its own body, for every person the camera sees. The bad pose measured 11 cm; the limit is 2 |
| `standcheck.py` | People standing in objects, sunk into the floor, or inside each other |
| `gripcheck.py` | Fingers, wrist and tool of the main person |

All three must print 0 to look at. They test bodies as simple shapes, so still look at every shot with people at full size, one by one.

## 8. Clothes, hat, beard
- Recolour the photo skin instead of building clothes (`prep_otis.py`: linen shirt, wine waistcoat).
- Beard: eight copies of the face, each pushed 1–2 mm further out, with a soft see-through map. Hard cut-out edges look like pixels.
- Hats and skirts are simple shapes tied to a bone.

## 9. Speed
Without a graphics chip a full-size picture takes about 2.5–7 s; half size about 1.5 s. Work at 540 × 960 and do hands and glare at full size. Merge everything that does not move with `Bag`; one object per material.

## 10. Checks before Stop 2
`textcheck.py`, `gripcheck.py`, `bodycheck.py`, `standcheck.py`, `look.py`, then every still with your own eyes, then the hands enlarged. Tell him what was measured and what was only looked at.
