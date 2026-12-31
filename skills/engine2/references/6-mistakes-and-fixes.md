# What went wrong before, and the fix

## Picture
- **Stair-steps in fire or gradients**: this software renderer does not smooth float textures. Blend neighbouring samples in the shader.
- **Striped or wavy shadows**: offset the shadow test along the smooth surface (about 1.5 cm for small machines), not the bumped one. Shrink the shadow area to the subject.
- **Flat, toy-like machine**: check colour variation, roughness, bumps, contact shadows and edge detail (bolts, flanges, cables) before adding big parts.
- **Bright shots wash out**: lower `S.ex` for that shot.
- **Weave or fine pattern shimmers far away**: fade the pattern with distance, as the carbon case does.
- **Fan looks frozen or runs backwards**: at real speed 30 fps cannot show blades. Use the smeared disc, or label "Slow motion".
- **Hidden part shows through a cutaway**: switch off parts that shot does not need (`S.only`, `S.standOn`, `S.bell`).
- **Small text under a big number fell below the safe line** in both reels (y 1500 and 1470), and the brand mark almost touched it. The layout is now fixed by height and `textcheck.py` checks it.
- **Honest note too small and too low to read**: it now sits at the top right.
- **A room looks lit by a blue sky**: turn on the room light (`uRm`), see guide 2.
- **Label over the proof**: look at the middle and the end of each shot, not only the start.
- **White streaks instead of sparks in the closing shot** (submarine): a repeat that ran on negative time. Wrap it as `((x%1)+1)%1`. No measurement caught it; only looking at the last shot at full size did.
- **An opening that stands still**: `framecheck.py` compares the first two seconds with the rest and says WEAK. Fix the action, not the camera shake.
- **Flat, "computer" look; people like dolls**: see guide 7. What helped most, in order: one clear light source, warm against cool, people with real tools, worn surfaces, blur.
- **Something passes in front of the caption**, like the falling locomotives: check the start of a shot, not only its middle.
- **Too much shake** looks like a fault. Cut it to a third of what seems right.
- **Cover title cut in the Instagram grid**: the grid trims top and bottom. Check `cover_grid.jpg`.
- **No texture, low contrast, empty rooms, light that hurts** (lift, first try): The user stopped the work. Guide 8 is the answer; measure with `look.py`.
- **A hand hidden in the hat, fingers through the handle, straight thumbs** (lift): the arm had been aimed at the tool without closing the hand on it. Use `hold`, check with `gripcheck.py`, and look at enlarged hands before showing anything.
- **The tool vanished between two shots**: give it a resting place, and check a still from every shot where he should be holding it.
- **An arm through a man's own chest** (lift, found by the user in the finished film at 52 s): he reached to his left with his right hand, and only the main person was being checked. Run `bodycheck.py` and `standcheck.py` on every person, then look at each one.
- **A shopper walked through the lift, springs came through its floor, hands went through the glass**: `standcheck.py` and a full-size look found them. Do both before the render, not after.
- **White ball in a glass cabin**: a lamp mirrored in glass that was too smooth. Roughen the glass; dimming the lamp did nothing.
- **People with upside-down faces**: load their textures with `flipY=false`.
- **Rail or post in front of the proof**: move the camera, or leave that part out for one shot.
- **Black frames in a finished render** (lift, 5 of 1,761): the computer ran out of memory while two workers drew. `framecheck.py` finds them; delete those files in `fr/` and run `render.py 300 --workers 1`.
- **A cut rope folded into a sharp corner**: bend it as an arc of fixed length (`film.js`), not between loose points.
- **A pointer line across the caption**: `textcheck.py` does not test lines. Look at `review_*.jpg`; point at something below the caption.

## Timing
- **Voice file cannot be downloaded in the cloud** (the host is blocked): the word times are still in the run status, so render with trims placed in the middle of the word gaps. Moving a trim inside the same gap later does not change the film. Ask him to attach the MP3 or put it in his Google Drive, which can be read from the cloud when it is connected. Then run `finish.py`.
- Miscounted word marks are the commonest mistake. Use `marks.py`, and recheck `sfx.py` and `music.py` when a mark changes.
- Two trims made from transcript times cut speech. Use `cuts.py`, then `--check`.
- Old and new pictures can mix after a change to one shot. `render.py` compares the film with the frames and refuses; use `--redo FROM TO`.
- Do not render the full film before the real voice timing is in. Every frame changes, and labels that were clear at the estimated times may not be.

## Sound
- Noise multiplied by noise can go silent or explode if its average is not zero. Remove the average first.
- AAC made the sound slightly longer than the picture on the MRI reel. `fin.py` stops it 0.03 s early.
- The final AAC file can peak higher than the WAV. Measure the final MP4.
- You cannot hear the result here. Say so, and give the measurements instead.
- **"Free generations are busy"** from ElevenLabs: nothing started and nothing was charged. Check the usage, write it in `take.json`, do other work, and try the same single take later. It is not a second take.

## Working here
- **Hours of rendering were promised where minutes were enough**: nobody had tried the graphics chip. Test the fast way before suggesting the cloud.
- PowerShell silently drops an empty argument, so `cover.py 3.15 "A" "B" "" out.jpg` prints "out.jpg" as a badge. Leave trailing options out and rename the file afterwards.
- Background jobs may pause between messages in a cloud workspace. `render.py` works in the foreground and stops cleanly; call it again.
- Use full paths; a leading `cd` changes later commands.

- Windows reads text as cp1252, which breaks Hindi, and has no `/tmp`. The scripts handle both through `base.py`; import it first in any new script.
- `scripts/look.py` replaced a version that needed OpenCV, which the workspace does not have by default.

## Working with him
- A famous quote or story detail may be a legend. "All safe, gentlemen" and Barnum paying Otis are repeated everywhere, but not in the reports of the time. Leave such things out, and correct yourself if you already said them.
- He was told "I can't control your Chrome" when the tools were only not loaded. Search for the tools first, then answer.
- He asked for Facebook and Instagram together "like the Raptor one", and a separate Instagram draft was started. Do both from Facebook.
- He sometimes adds the file himself while you work. Look at the page again before continuing, and use what he added.
- "Act as a top director" means decide: choose light, lens and staging, show the result, and say in a few lines what changed. It is not a request for options.
- Short messages such as "ok" or "schedule" continue the last task; they do not start a new one.
