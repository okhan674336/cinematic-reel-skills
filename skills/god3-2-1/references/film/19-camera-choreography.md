# 19. Camera choreography

Roles: camera choreographer, move designer, speed curve artist, cut-point matcher, subject keeper, motion comfort checker, camera psychologist.

**General rule first: a camera satisfies when it wants something. It has a reason to start, weight while it moves, and it hands its movement to the next shot.** Then choose what this subject needs.

## Contents
1 What was wrong, measured, 2 The five parts of a satisfying move, 3 Choose the move by feeling, 4 Speed is the performance, 5 Out of one shot, into the next, 6 Rhythm for a 55 s reel, 7 The kit in code, 8 For 3D reels, 9 For AI video and real cameras, 10 Comfort, 11 Checks, 12 Easing: three faults of the train reel

## 1. What was wrong, measured
Five finished reels (Raptor, jet, MRI v2, lift, carrier) were measured on 26 December 2026 with the method in `scripts/motion.py`.
| Seen | Numbers | What it does to people |
|---|---|---|
| The camera brakes before the cut | Speed at the end of a shot is 45 to 60% of its middle, in all five | Every cut is a small stop, and each stop is a chance to leave |
| Shots start slowly | First moment has 52 to 76% of middle speed in four of the five; the carrier starts right | The new picture feels like the next slide |
| Movement does not go on | Only 17 of the 44 cuts between moving shots kept the direction, about 39% | The eye starts again each time |
| Little variety | 129 of 149 shots, 87%, go closer or slide sideways | One feeling for the whole film |
| Quite slow | The middle of a usual shot moves 0.3 to 0.8% of the width each frame | Calm, even when the voice is excited |
The reason was one habit: every shot used the same soft start and soft stop. It looks polite alone and dead in a row. This is a measurement of picture movement, not proof that it lowered views; the retention curve decides that.

## 2. The five parts of a satisfying move
1. **Want.** What does the camera try to find? Write it as "it wants to see ...".
2. **Anticipation.** A tiny move against the direction, or a breath of stillness, 3 to 6 frames.
3. **Weight.** Heavy things are followed late and swing a little past. Nothing real starts or stops in one frame.
4. **Discovery.** At least one thing appears that was not visible in the first frame: something passes in front, a second side, an inside.
5. **Arrival or hand-over.** Either it lands on a picture worth a poster, or it leaves at speed and the next shot catches it.
A move with no discovery is a zoom on a photo. Change it.

## 3. Choose the move by feeling
```bash
python3 scripts/craft.py moves                     # all 35, grouped: closer away around with across height hidden still
python3 scripts/craft.py moves find danger
python3 scripts/craft.py pick question inside      # move, transition and tactic for one moment
```
Write the feeling first, then the move. Two moves may be joined in one shot, for example a drop that becomes an orbit, if the join has a cause.

## 4. Speed is the performance
| Curve | Feels | Use |
|---|---|---|
| `E.carry` | steady, travelling | middle of a sequence, orbits, slides |
| `E.in_hot` | we burst in, then look | first shot after a cut, reveals |
| `E.out_hot` | something pulls us away | last part before a whip, dive, ramp |
| `E.breath` | rush, hang, rush | bullet freeze, hero moment |
| `E.swell` | thought grows | push in on a key line |
| `E.snap` | hit, tiny overshoot | crash zoom, answer |
| `E.settle` | complete stop | silence, end of a chapter. The old habit: at most a few times |
- **Fast needs calm.** The fastest shots should be at least six times quicker on the picture than the calm ones.
- **Dive in equal shares.** From 200 m to 20 cm, each second should shrink the distance by the same share. In equal metres it crawls and then slams.
- **Time may bend too.** `CAM.ramp([[0,2.2],[.6,2.2],[.8,.12],[1.6,.12],[1.8,3]])` runs machine and camera together: rush, hang on the contact, rush. Say "Slow motion" on screen where a viewer could be misled. Never bend time under a true counter.

## 5. Out of one shot, into the next
1. **Leave moving.** Speed at the last frame at least three quarters of the middle.
2. **Arrive moving.** The first frame already has 80% or more. Studies of cuts found that movement *after* the cut hides it more than movement before, and only together with sound.
3. **Same direction.** Most cuts keep left to right, down, or towards. `CAM.carry()` gives the new shot the old shot's movement and lets it fade in about 0.2 s.
4. **Or do not cut at all.** The strongest hand-over is a camera transition: guide 20.
5. **Same place.** The next subject stands where the eye was. `CAM.frame(camera, point, x, y)`.
6. **Break it on purpose** for a shock, a "no", or a full stop. Two or three times, never by accident.

## 6. Rhythm for a 55 s reel
| Seconds | Camera job |
|---|---|
| 0 to 3 | Something comes at us or we fall towards it, then the "kyun" move |
| 3 to 12 | One long travelling shot of 3 to 5 s that enters the world |
| 12 to 30 | Three or four short ones, one hold, again. Change side, height and size each time |
| 30 to 40 | One hold of a second for the hard idea |
| 40 to 46 | The peak: freeze, chase or dive, the film's best shot |
| 46 to 55 | Wider, calmer proof, then back to speed for the loop |
At least one shot is a **hero shot** nobody expects: planned first, tested first, given the most time. Shot count follows from this; 40 even cuts are weaker than 18 to 28 that travel.

## 7. The kit in code
`assets/kit/camera.js`: no library, same answer for the same time, tested against the three.js camera.
| Part | Names |
|---|---|
| Moves | `glide dive orbit dollyzoom chase thread freeze reveal whip` |
| Camera transitions | `journey retime upJ`, finished in `example-journey/` |
| Joining | `carry frame speed see` |
| Life | `hand hit up` |
| Speed and time | `E flow ramp path` |
`node assets/kit/camera.js test` proves it works here.
```js
const use = c => cm(c.p, c.t, c.fov, CAM.up(c));          // cm() is the project's own camera function
const A = CAM.glide({from:[-3,1.6,7], to:[2,1.6,7], look:[-2,1.2,0], look2:[2,1.2,0], ease:CAM.E.out_hot});
const v = CAM.speed(A, .99, 1.4, [2,1.2,0]);              // how A leaves: 1.4 s long, measured on its subject
const B = CAM.carry(CAM.orbit({at:[0,1.2,0], r:3, az:20, az2:70, h:.5}), 2.1, v, [0,1.2,0]);
// shot A: go(k,s,t){ use(CAM.hand(A(k), t, .5, k)) }     shot B: go(k,s,t){ use(B(k)) }
```

## 8. For 3D reels
- `engine2` builds by its own instructions and is never changed. Copy `camera.js` into the **reel's own project folder** and put its text before `film.js`. Take care that the global name `CAM` is free.
- Loop shot: use the same function for the first and last frame, and let `hand()` fade at the ends (it does).
- A travelling camera sees more. Build the whole path, both sides, and what is behind it. Clearance rules of guide 18 apply to the camera too: it never goes through a solid thing by accident.
- Blur: over 12 pixels a frame needs several moments averaged. The carrier project has `shoot()`; older projects do not.
- Test each move as a 540-pixel clip before the voice take. A contact sheet cannot judge a move.

## 9. For AI video and real cameras
**AI:** one move per clip, said as start picture, path, speed and end picture. Make the last frame of A the first frame of B when the tool allows it. Ask for longer than needed and cut into the moving part.
**Phone or camera:** start moving before the action and keep moving after it, so there are handles. Slider, gimbal, or the body: knees soft, elbows in. Whip out of A and into B in the same direction.

## 10. Comfort
One steady thing stays in view in every fast shot. Roll under 15 degrees except in a planned spin. No strong shaking over half a second. Not more than three fast shots without a calm one. A viewer in bed at arm's length should not feel sick.

## 11. Checks
- [ ] Feeling and "it wants to see ..." are written for each shot
- [ ] `python3 scripts/reelplan.py check beats.csv` has no STOP
- [ ] `python3 scripts/motion.py preview.mp4`: each LOOK is fixed or has a reason
- [ ] The hero shot is the best thing in the reel
- [ ] Watched without sound: do I want to know what comes next?
Targets here are craft targets set from his own reels. Compare them with the retention curve after posting and correct them.

## 12. Easing: three faults of the train reel
| Fault | Seen as | Cure |
|---|---|---|
| Camera let go of the moving train within a few frames | the train jumps away | Give speed back over 0.5 s or more; `CAM.carry()` |
| Stopped dead on the brake | a hole in the ride | Arrive in a slow drift, never at zero |
| Stood still for about 4 s inside the motor while the voice explained | a slide with a voice | A slow push or a quarter orbit over the whole line, with one thing that appears on the way |
Plan the calm shots like the fast ones: path, speed, discovery. Then run `motion.py` on a small moving version **before** building the details. Its note "calm and fast are close in speed" is a real one: make the calm slower or the fast faster, not both the same.
