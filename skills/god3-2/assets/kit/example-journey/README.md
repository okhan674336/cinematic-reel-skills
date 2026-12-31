# Finished example: six camera transitions, no cut, at god3.1 speed
The same flight as in god3; each travel is about a third longer (`NOW` in `path.js`), 8.3 s instead of 6.8 s.
Made on 26 December 2026 in the user's carrier project (engine2 package `engine2_air_sea_skin`, example `carrier`). `sheet.jpg` shows the flight.
- `path.js`: the camera keys (K1 on the jet and deck, K2 in the machine room, K3 from the engine to the sky), the lengths of looks and travels (`NOW`), and the two joins that were built: a rimmed hole in the deck and the pipe in the ceiling below.
- `shotlist.js`: three shots of the project, one for each scene part. It sets machine, light, focus, near plane and blur for each moment of the flight.
How it was used: a copy of the project, `body.js` = the helper lines above `const SH=[` + `path.js` + `shotlist.js`, `timeline.json` with `dur` set to the sum of `NOW`, no captions. Blur limit in `film.js` raised from 9 to 20 moments. In the copy, the two ropes that go up to the ceiling were bent into the pipe, so that one rope crosses the join.
The functions `pch` and `fly` in `path.js` are the first version of `CAM.journey` and `CAM.retime` in `../camera.js`. Use those for new work. In `path.js` the lean `r` has the opposite sign.
Do not reuse this flight for another reel. Reuse the way it was built: looks first, real link, openings, keys, then speed.
Rendering without a graphics chip: 2 to 40 s a frame. Preview at 270 x 480 without blur: half a second a frame.
