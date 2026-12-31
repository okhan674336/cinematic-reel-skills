# Lessons from making it

## Picture
- **Stair-steps in gas or gradients**: this software renderer does not smooth float textures. Blend neighbouring samples by hand in the shader.
- **Striped or wavy shadows**: the shadow test uses the bumped surface. Offset along the smooth surface instead, by about 1.5 cm for small objects (`n*.09` in the kit suits large scenes). Shrink the shadow area to the subject.
- **Visible seams in the ground**: tuck the joint behind a wall or object.
- **Everything looks flat**: check colour variation, roughness, bump and contact shadows before adding more parts.
- **Bright scenes wash out**: lower `S.ex` for that shot. Sand, sky and lamp spots need it most.
- **Two suns**: a large drawn Sun must cover the sky's own Sun. Put both in the same direction.
- **Labels over the proof**: look at the middle and the end of each shot, not just the start.
- **Too much shake** looks like a fault. Cut it to a third of what seems right.

## Timing
- Miscounted word marks are the commonest mistake. Print each line with its word numbers before finishing `shots.js`, and fix `sfx.py` and `music.py` when a mark changes.
- Do not render the full film before the real voice timing is in, unless you want a preview. Every frame changes.

## Sound
- Noise multiplied by noise can go silent or explode if its average is not zero. Remove the average first.
- The final AAC file can peak higher than the WAV. `fin.sh` aims at −2 dB so the result stays below −1 dB.

## Working here
- Background jobs may pause between messages. `render.sh` waits in the foreground; call it again until it says ALL DONE.
- Use full paths; a leading `cd` changes later commands.
- Render about 15 frames a second at 540 × 960 for a quick motion check before the full render.
