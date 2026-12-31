# Lessons

## Picture
- **Subject cropped in the top view.** Fit the width first: a 9:16 frame is narrow. Test the widest object at the start and end of the move.
- **Labels on captions.** Captions own y 280 to 450. Put labels inside or below the subject.
- **Solid-looking light tubes.** Turn volumetric cones off within about 8 m of the camera.
- **Everything orange.** Lower the key, raise a cool rim, and let the effect be the warm source.
- **Stepped shadow edges.** Something small near the lamp is casting them. Move the lamp below cornices, or raise `normalBias`.
- **Bright triangle on the ground.** The shadow frustum is too small. Raise `sh`.
- **Trees or models cut strangely in a clip reveal.** Start the clipping height above the low scenery.
- **Faceted blobs.** Use an indexed sphere, not an icosahedron, before computing normals.
- **Curved overlay cutting into a dome.** Build it from the same profile as the surface, slightly inside.
- **Page or paper through the desk.** Lift the lowest point above the pile.
- **HTML symbols broken.** Keep `<meta charset=utf-8>`.

- **First frame too dark.** Judge frame 0 alone at thumbnail size, with its caption already visible.

## Simulation
- Check that energy goes where intended before exporting. A phase sign error sends the beam backwards.
- Compare a number between runs, not only pictures. Gol Gumbaz lab strip: open 100%, block in the middle 99%, two-inch strip on the wall 7.5%.
- Keep the brightness scale fixed through time, so fading is real.

## Workflow
- Kill only your own old `render.py` workers and clear `frames/lock_*` before restarting. Two sets of workers waste an hour.
- A clap or hit can push the encoded true peak above −1 dBTP even when the WAV is fine. Measure the MP4, and lower the limiter in `mix.py`.
- Passing the loudness check is not a balanced mix. Print voice, music and effects levels per caption. Music 10 to 14 dB under the voice, and no wordless effect louder than the voice except one planned hit.
- Word times mark the end of a sentence late. Never let the last caption run over the next sound moment.
- Build the timeline from the returned word times, so the picture can render before the audio file arrives.
- The computer link drops often. Deliver in chat first and save to the PC later.
- Send the topic early, one request at a time, and no repeated asks. Never ask again for a file that is already attached.

## Honesty
- Do not decorate a real paper with an invented diagram.
- "No record that it was planned" is different from "it was an accident". Say the first.
- If you cannot listen to the mix, say so.
