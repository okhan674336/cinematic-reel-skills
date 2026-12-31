# Realistic people and the neon film look

The user asked for both after the first MRI cut: figures built from code lowered the quality of the reel. **Never build a person from code shapes again.** Use the characters below, or leave people out.
Start from `assets/example-mri`; it holds everything here in working form (`people.js`, `cine.py`, its own `asm.py`, and `film.js` with the state fields).

## Get the people
Microsoft Rocketbox: 118 rigged characters and several hundred motion-capture clips, MIT licence (commercial use allowed, keep the licence text). Credit it in `sources.md`.
```bash
bash $S/scripts/people.sh $W                                            # the nurse, the patient and three clips
bash $S/scripts/people.sh $W --list medical                             # find names; also: walk, construction, talk, idle
bash $S/scripts/people.sh $W --look Male_Adult_05                       # look at the picture before choosing
bash $S/scripts/people.sh $W "Male_Adult_05" "m_idle_breathe_01 m_walk_neutral_01"
```
Pick faces and clothes that suit an Indian audience and the place. Do not give a character a real person's name or claim it is one.

## Use them
In `film.js`: `await clip('f_idle_breathe_01')`, then `PPL={nurse:await person('Medical_Female_01')}`. In a shot set `S.ppl={nurse:p=>{ …pose…; p.bake().place(matrix) }}`. Only people named in `S.ppl` are drawn. A pose is worked out afresh from the film time in every frame.

| Call | Does |
|---|---|
| `p.play(clip, seconds)` | recorded human movement at that moment. Start from this for standing, breathing and looking around |
| `p.reset()` | the rest pose (arms out), for a pose set completely by hand |
| `p.aim(bone, childBone, [x,y,z])` | point a bone. The person faces +z, y is up, their left is +x |
| `p.orient('R', direction, across)` | point the hand, then roll it so index-to-little lies along `across`. The forearm takes part of the twist, so the wrist does not pinch |
| `p.hands0()` | open the fingers to rest. Call it after `play` and before `curl`, or the clip's own bend adds up |
| `p.curl('R', [index,middle,ring,little], thumb)` | bend fingers, radians per joint: relaxed .16–.32, holding a bar .6–.78, closed about 1 |
| `p.spin(bone, axis, angle)`, `p.look(x,y)`, `p.blink(0–1)`, `p.jaw(a)` | small turns, eyes, eyelids, mouth |
| `p.at(bone)` | where a bone is, after `bake()`. Use it to bring the hand to the object |
| `p.place(matrix, clipped)` | put the person in the room; `clipped` cuts them with the cutaway plane |

Bones: `Head, Spine, Spine2, L_UpperArm, L_Forearm, L_Hand, L_Finger0…4, L_Finger11, L_Finger12, L_Thigh, L_Calf, L_Foot, L_Toe0, LEye, REye, MJaw`, and the same with `R_`. Finger0 is the thumb.

**Contact is what makes a hand believable.** Pose first, `bake()`, read the fingertip or palm with `p.at`, then move the whole person so it lands exactly on the button or handle. See `PULL` (grips a plug) and `PRESS` (reaches, then presses) in `shots.js`.
**Nobody stands frozen.** Every person needs breathing, a blink and a small eye movement; a reach needs a start and an end, upper arm first, hand last.
**Skin:** roughness .68–.86, plus a faint sheen. Shinier looks like plastic wrap. A close-up face needs its own soft warm light: `S.flash=[x,y,z,strength,[1,.86,.7]]`, about .03 at 20 cm.
**Best distance:** faces hold up well in close-up. The hair is a painted cap, so avoid the back of the head up close.

## Neon and film look
`cine.py` patches the shared kit; every shot chooses a mood that fits what is said:
`teal` (teal and orange, normal room), `violet`/`blue` (magnetism, wonder), `red`/`alarm` (danger), `amber` (coils, warmth), `fire` (melting), `ice` (cold), `green` (signal).

| Field | Meaning |
|---|---|
| `S.mood` | the pair of neon colours |
| `S.nI` | neon strength: 1.5 normal, 0.3–0.6 where skin is close or walls are pale |
| `S.key` | strength of the normal light: .42 moody, .6–1 when a face or hand must read naturally |
| `S.haze` | glow in the air round the tubes |
| `S.foc=[x,y,z]`, `S.dof` | what is sharp, and how soft the rest is |
| `S.nP` | own tube positions for a shot |

Reflections do the work: the neon tubes shine along metal and in the glossy floor. "A little glowing" is the brief, so captions and the subject stay clearer than the lights.

## Preview before the long render
He wants to see frames first. A render takes about 1.5–2 hours with people in the film.
```bash
python3 asm.py 1080 1920 4 && python3 still.py $(python3 mids.py) 10            # every shot, m.jpg and s_TIME.jpg
python3 asm.py 720 1280 4 && python3 seg.py 0 1 mo 0-1.7 45.4-49.0              # only these seconds, into mo/, to judge movement
```
Send one sheet of all shots, one close-up sheet of faces and hands, and 6–8 seconds of movement. Render the film only after he says yes.
