# 32. From the first picture to the finished film

Roles: producer, frame inspector, realism inspector, finishing editor, thumbnail designer. Written on 27 December 2026 from the train reel "Pahaad ki Bijli": 23 scenes, 1,789 frames, one voice take. It went from topic to finished film, cover and texts; posting had not been done when this was written.

**General rule first: a fault that shows only at full size must be found before he says yes to the small preview. And while the computer draws, he never has to ask how far it is.**

## Contents
1 What went wrong, 2 Full size before the preview, 3 Long drawings, 4 Little memory, 5 Talking while it draws, 6 The cover is its own scene, 7 Finishing, 8 Plants and trees, 9 A hand on a lever, 10 Things to download, 11 Checks

## 1. What went wrong, why, and the cure
| Seen | Cause | Cure |
|---|---|---|
| Trees and plants too coarse; **he had to say it** | Simple shapes, made without studying the species | Section 8 |
| Sparks like strings of beads. In the preview already, found later | Drawn as points along the path; the small picture hid it | Thin lines, placed relative to the thing they fly from. Look at 1080 |
| Hot air bent steel bars like rubber | The shimmer was doubled and moved the whole area | Hot air bends only what is **behind** it. Mask by depth |
| Ore looked like smooth cloth, then like fur | No grain; then grain that was too strong and too long | Fine, even grain, low mounds as in the photos, a shorter shutter for that one second |
| Dotted line down each finger, knuckle lines too strong | Two joints each owned half of the skin, so the crease jumped between them | Blend over the joint; lines at about half strength |
| Second train seemed to float. **Same fault as the helicopter** | Shadow existed but fell where the camera could not see it | Turn the light, darken under the vehicle, look from the camera of the shot |
| Camera let go of the train too suddenly, stopped dead, then stood still 4 s inside the motor | Stops planned as stills | Ease out over 0.5 s or more; a slow push instead of standing; `motion.py` before the preview |
| Numbers cut at the edge while they counted | Only the last value was tested | Test the widest value of every counter |
| Brightest coils became flat yellow patches | Glow too strong | The brightest part must still show its shape |
| Aurora hidden | Haze was painted over the sky | Haze belongs to distance, the sky keeps its own |
| Empty cab behind the driver, wheels of the wagons not turning, roof parts too dark | Not on the component list | Every visible thing on the list, with "moves or still because" |
| Drawing stopped twice, and he had to write "carry on" | Session ended while the computer was drawing | Section 3 |
| Text said a motor "runs backwards" | Loose wording in the post text | Facts in title and description are checked like the script |

## 2. Full size before the preview
The preview may be small; the **judging** may not. For each scene draw two or three frames at 1080 x 1920 and cut pieces out of them:
```bash
python3 scripts/draw.py crops FULLFRAMES crops.jpg "430:300,700,500,500; 1412:200,900,500,500"
```
1. Hands, faces, sparks, smoke, thin lines, grain, lettering, glowing parts, fast close passes: always.
2. Look at 100%, never made smaller. Ask of each piece: what is it made of?
3. **Every effect that was changed is seen again at full size and in movement**, not only the still that was repaired. The hot air was right in a still and wrong in motion.
4. Thin lines, sparks and fur also as 12 neighbouring frames.
5. The sheet goes into `gates.csv` as proof of the line "full size". After the preview only the size may change. If something else must change, he is told.

## 3. Long drawings
- **Measure first:** 10 frames from the calm, the full and the fastest scene. In this reel 2 s a frame at 720 wide and 4.3 s at 1080: about 1 and 2 hours. Tell him the time from the measurement only.
- **One file for each frame, written under another name first and then renamed.** So a stop never leaves half a picture, and nothing drawn is lost.
- **Starting again skips finished frames.** `redo` only for a named range. Write the exact command into `PROGRESS.md` before starting.
- **Captions are a separate layer** laid on the drawn frames, so a changed word costs seconds and not hours.
- A fresh page or process after about 400 frames keeps memory low.
- Repaired parts are drawn **first**, looked at, and only then the rest.
- Test the finished part while the rest is drawn:
```bash
python3 scripts/draw.py status FRAMES 1789      # done, missing, time left, stopped?
python3 scripts/draw.py test FRAMES 0 600       # repeats, jumps, one-frame light changes
python3 scripts/draw.py sheet FRAMES sheet.jpg 0 600 --step 5
```
- Ask the app to keep the computer awake if there is a tool for it. The lid stays open and the app open; say so.
- **After every interruption: `status` first.** Is another drawing still running? Only then start again. Two at once can fill the memory.
- `PROGRESS.md` in the reel's folder: what is approved, what is done, what is next, the commands. Update it at each step, because a long talk gets shortened and forgets.

## 4. Little memory
His computer had 0.4 to 1.5 GB free while drawing.
- One drawing at a time. No sound work, no second browser test beside it; both became slower.
- On Windows use PowerShell when Git Bash cannot start. Read and write text as UTF-8, or Hindi breaks.
- A script that edits code is run **once**. Better: it always starts from the untouched original, or stops when the change is already there. Here a whole platform was put in twice.
- After an edit, look for the old sheet, a missing bracket and a name used twice before blaming the picture.

## 5. Talking while it draws
He asked "are finished or are working?". That question is our fault. So:
- When a long job starts: what runs, how long by measurement, what he must leave on, what happens next without him.
- When it was interrupted: say it first, with frame numbers, and what was not lost.
- Never "almost ready". Give done of total.
- One question at the end, and only if it is his decision. Short answers such as "yes" mean exactly what that last question named, nothing more.
- If sending a file fails, say where it lies and offer to send it again.

## 6. The cover is its own scene
A frame of the film is composed for movement. The cover is a poster.
1. Draw it with its own camera in the film's world, at 1080 x 1920: one subject, half the picture or more, lit for this picture, calm space for the title.
2. **Three really different ideas**, for example the machine, the inside, the place. Title up to four words, not a repeat of the post title.
3. Title and brand name with `cover.py`, then look at all ideas as people see them:
```bash
python3 scripts/cover.py A.jpg "TRAIN YA" "BIJLIGHAR?" cover_A.jpg --font Poppins-Bold.ttf
python3 scripts/cover.py look cover_A.jpg cover_B.jpg cover_C.jpg ideas.jpg
```
4. The title lies inside the 3:4 crop of the Instagram grid. The channel name may be cut there.
5. A thing that shows what cannot be seen, such as current in a wire, may glow. Draw it as one unbroken line, not as dots, and tell him it does not glow in real life.
6. Afterwards put the film's own build back, or the next drawing uses the cover's.

## 7. Finishing
```bash
python3 scripts/deliver.py join FRAMES master.wav reel_final.mp4 --frames 1789
python3 scripts/check.py reel_final.mp4 --reel
python3 scripts/motion.py reel_final.mp4
python3 scripts/deliver.py phone reel_final.mp4 reel_phone.mp4      # under 28 MB; sending stops at 30
python3 scripts/srt.py words.json hindi.txt reel.hi_IN.srt
python3 scripts/gate.py check WORK/gates.csv final
```
- Tell him which file is for watching and which is for posting.
- Voice: up to about 4.5% faster at the same pitch was approved; a true silence of about 0.75 s after the biggest line. The untouched take stays in the folder.
- Voice at least 7 dB over music and effects in the speech band, in **every** line, not on average.

## 8. Plants and trees
He asked for more work here. What he then approved:
1. **Real photos of that species in that season and place first.** Here: mountain birch in winter. Write down bark, branching, height, lean, what grows between.
2. **Near the camera: grown in 3D** down to the twig, trunk, branch, side branch, twig, each thinner and with its own bend. Within about 16 to 21 m here.
3. **Far away: pictures taken from the same 3D plants**, colour and surface direction, so that light still falls on them and near and far are the same species. A soft change between the two.
4. **Three heights at least:** trees, saplings and bushes, grass. Several shapes of each, size, turn and lean different.
5. They stand as nature sets them: groups and gaps, lower with height, none on the track or a cliff.
6. Each throws a shadow on the ground and has snow, dust or moss where it would lie.
7. Thin twigs never get thinner than about a pixel; let them fade instead, or they flicker.
8. Look at one near tree at full size beside the photo, and at the whole slope at phone size.
Working code to read: `assets/kit/example-train/trees.js` (62,000 plants). It uses helpers of its own project; take the method, not the file.

## 9. A hand on a lever
The rules of `SKILL.md` stay. Added by this reel:
- All five fingers close, side by side; the little finger does not stand off. **All three joints** bend, not only the knuckles.
- The resting model is slim: about 1.6 mm more flesh on each side of the fingers looked right. Skin never enters the grip, it is pressed aside: under 1 mm at the fingers, up to about 4 mm in the soft palm.
- The old sleeve of the body model is removed, or it comes through the new cuff.
- Crease lines, veins and shadow in the skin are checked at 1080. They looked fine at 540.
- The lever moves **with** the hand, and the arm follows.
`assets/kit/example-train/hand_grip.py` finds the whole grip by calculation from a MakeHuman body (CC0) and prints every gap.

## 10. Things to download
Ask once, with name, source, licence, size and what it is for, and say what happens without it. Then take only the files that are needed. Write author and licence down at the moment of the download. A figure of a child may name its hand bones differently: test every figure in movement.

## 11. Checks
- [ ] Two or three full-size frames of every scene looked at in pieces **before** he sees the preview: STOP
- [ ] Every changed effect seen again at full size and in movement: STOP
- [ ] `PROGRESS.md` is up to date and holds the command to go on
- [ ] He was told a measured time and what must stay switched on
- [ ] `draw.py test` over all frames; every jump is a planned cut: STOP
- [ ] Final file, phone copy, cover, subtitles and texts lie in one folder
- [ ] `gate.py check gates.csv final` shows no STOP: STOP
