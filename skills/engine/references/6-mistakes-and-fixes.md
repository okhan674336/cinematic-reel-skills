# What went wrong on these reels, and the fix

## Picture
- **Stair-steps in fire or gradients**: this software renderer does not smooth float textures. Blend neighbouring samples in the shader.
- **Striped or wavy shadows**: offset the shadow test along the smooth surface (about 1.5 cm for small machines), not the bumped one. Shrink the shadow area to the subject.
- **Flat, toy-like machine**: check colour variation, roughness, bumps, contact shadows and edge detail (bolts, flanges, cables) before adding big parts.
- **Bright shots wash out**: lower `S.ex` for that shot.
- **Weave or fine pattern shimmers far away**: fade the pattern with distance, as the carbon case does.
- **Fan looks frozen or runs backwards**: at real speed 30 fps cannot show blades. Use the smeared disc, or label "Slow motion".
- **Hidden part shows through a cutaway**: switch off parts that shot does not need (`S.only`, `S.standOn`, `S.bell`).
- **Label over the proof**: look at the middle and the end of each shot, not only the start.
- **Too much shake** looks like a fault. Cut it to a third of what seems right.
- **Cover title cut in the Instagram grid**: the grid trims top and bottom. Check `cover_grid.jpg`.

## People and film look (MRI reel)
- **Figures built from code** made the whole reel look cheap. He asked for real human models. Use `scripts/people.sh`.
- **Face like plastic wrap**: rough surfaces were mirroring the room sharply. `cine.py` fades the mirror out as roughness rises; keep skin at .68 or rougher.
- **Skin turned solid red** under red neon: lower `S.nI`, raise `S.key`, add a small warm `S.flash`.
- **Feet and hands through the blanket**: check the whole length of a person, not only the face. Widen or lengthen the cloth.
- **Pointing finger bent double**: the clip already bends the fingers. Call `hands0()` first.
- **Bright neon tube across the picture**: aim the camera so tubes sit at the edge, or lower `S.nI`.
- **Person blocks the proof in the hook**: only the arm and hand come in from the side.
- **Brand mark behind a big number**: hidden while `S.big` is on.
- **Winding lines missing on flat faces of `rev`**: v is constant there. Use the radius and axis position instead.
- **Glow materials** need alpha 1, not 0, or they vanish.
- **Shader error "function is undefined" in the vertex part**: vertex programs drop the shared lighting block, so anything `fog()` calls needs a stand-in there (`cine.py` adds one for `hz`).

## Timing
- Miscounted word marks are the commonest mistake. Use `marks.py`, and recheck `sfx.py` and `music.py` when a mark changes.
- Two trims made from transcript times cut speech. Use `cuts.py`, then `--check`.
- Do not render the full film before the real voice timing is in. Every frame changes.

## Sound
- Noise multiplied by noise can go silent or explode if its average is not zero. Remove the average first.
- The final AAC file can peak higher than the WAV. Measure the final MP4.
- You cannot hear the result here. Say so, and give the measurements instead.

## Working here
- Background jobs may pause between messages. `render.sh` waits in the foreground; call it again.
- Use full paths; a leading `cd` changes later commands.

## Working with him
- He was told "I can't control your Chrome" when the tools were only not loaded. Search for the tools first, then answer.
- He asked for Facebook and Instagram together "like the Raptor one", and a separate Instagram draft was started. Do both from Facebook.
- He sometimes adds the file himself while you work. Look at the page again before continuing, and use what he added.
- Short messages such as "ok" or "schedule" continue the last task; they do not start a new one.
