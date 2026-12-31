# 18. Lessons from making the reels

Everything the user corrected while real reels were being made, in one place, with the cure that worked. Collected from `god`, `engine2` and the reel folders up to 26 December 2026. Words he says later win.

## Contents
1 What he said and what it means, 2 Air and sky, 3 Water, 4 Skin, 5 Flicker, 6 Clearance, 7 Contrast, 8 Hands, 9 Small faults that cost time, 10 How to check, 11 Keeping this list alive, 12 Added by the train reel, December 2026

## 1. What he said and what it means
| His words | Real cause | Rule |
|---|---|---|
| The plane goes inside the ship's deck | It sank while the tail was over the deck; grey lay on grey | Measure the gap **and** choose an angle with empty space round the thing |
| The surface is flickering | Contact shading crawled on far walls; a fast pan had no blur | Shading fades with distance; fast shots get real blur |
| The water is not like the ocean | A flat sheet with a painted pattern | Water is moving shape with real wave physics |
| Contrast a little high, shadow too black | Steep curve, heavy vignette, weak sky light | You can always see what is in a shadow |
| The pilot's skin is not like a human | A pale green glove read as skin | Natural skin from a photo; no glove that can be mistaken |
| No atmosphere | Far things as dark and sharp as near ones | Haze, real sky, solid clouds, soft horizon |
| Hands must be perfect while holding (sent back twice) | Elbow folded backwards, elbows together, coarse hands | Arms first, then hands, on a model with real hand shape. Full method in `SKILL.md` |
| A worker's arm went through his chest at 52 s | Only the main person had been checked | Check every person |
| Real things must be the same as in life; every component defined | Shapes from memory | Guides 14 and 15 |
| The camera movement does not satisfy; transitions must be advanced (26 December) | Moves brake before cuts; every change was a hard cut | Guides 19 and 20 |
| Transitions look silly, like made by a child; I meant camera transitions, and they should be fast (26 December) | Editing effects were laid over cuts | The camera flies from shot to shot inside the scene, through real openings. Guide 20 |
| The camera transitions of god3 look a little too fast (26 December) | Travels of 9 to 15 frames were judged by the maker, who knew the way | god3.1: 12 to 20 frames and the follow test, guide 20 |
| He wants the four-step story loop as a check for every script (26 December) | Questions were planned only shot by shot, after the script | `loop.py` on the script, guide 25 |
| 48 render keywords must be in the library and used in every reel, together with the whole library (26 December) | Techniques were used by habit, never listed or checked | Guide 24, `real.py`, both parts compulsory |
| Many creators now use this visual format (26 December) | Same form, same camera, same build | Guide 22 |
| Make it on some most searched topic (26 December) | An idea was offered with no measured demand | Guide 26, topic gate |
| What do you mean by the Cheetah word? (26 December) | A helicopter's name is also an animal's | Every name is explained in its own sentence, guide 26 |
| The helicopter's surfaces do not look shiny (26 December) | Matt paint, nothing mirrored | Clear coat, sky in paint and glass, proved beside a photo, guide 24 section 11 |
| No helicopter shadow on the land (26 December) | The ground was never set to receive shadows | `RL.audit()`, then a picture of the shadow, preview gate |
| You did not upload the cover poster (26 December, said twice) | Facebook dropped it, and nobody looked at the live page | Guide 27, live gate |
| Share the reel to the Facebook story (26 December) | Only the cover picture had been shared | The reel itself goes into the story |
| Make a tree department at the top of the visual departments; choose effects and keywords for every scene, frame by frame (26 December) | Departments worked side by side, and keywords were chosen for the film, not for each scene | Visual command, `scene.py`, guide 28 |
| Inside, outside, movement and surroundings of any being must be right (26 December) | Bodies were checked for hands only | Guide 29, `being.py`, 16 lines for each being |
| Physics must be universal: Earth by Earth's rules, space, planets and moons by theirs (26 December) | The first calculators knew only Earth | World of each scene, `nature.py --on`, `on()` in nature.js, guide 30 |

## 2. Air and sky
- Each point fades towards the colour of the **bare air** behind it. Never sample the cloudy sky, or far things get streaks. Half faded at about 3.5 km on a normal day, a little already at 200 m over water.
- Sky from real scattering: blue from air, white from haze. Clouds with flat bases and lit domes. No cloud fills the frame behind the subject. Sun in the sky and sun in the light are the same direction.
- Sea and sky meet softly. A hairline there is a fault.
- Every place has its own air: dust and lamp glow in a hall, mist in a field, warm smoke in a street, blue shade between buildings, particles under water. Space has none, and there black shadow is right.

## 3. Water
- Waves come from a measured sea spectrum for a wind speed (about 8 m/s for a lively sea) and travel at their true speed. Several patch sizes hide repeats. The surface truly rises and falls.
- Colour is mostly mirrored sky, more at a low angle; deep blue from inside; greener in thin crests; the ship mirrored beside it.
- Tiny far waves become roughness, so distance does not sparkle. Foam is lace, thick at the stern, thinner behind, whitecaps only where a wave folds.
- Rivers need direction, lakes need lower wind and shorter waves. Compare with a photo of that water.

## 4. Skin
- Start from the model's photo skin, then move it to a natural tone. Never one flat colour. Indian people: natural browns, with a range in a group.
- Faint warm light in the shade, softer shine than cloth (roughness about 0.5), pinker palms, knuckles and ears.
- Grey, green, blue or orange skin is always a fault unless the story is about it.
- Gloves and masks: clearly cloth or leather, visible cuff. Animals: true pattern of the species, wet eyes, right bare skin.
- An open cockpit, cab or window has a person in it.

## 5. Flicker
| Look | Cause | Cure |
|---|---|---|
| Dark smudges crawl on far ledges | Contact shading on far things | Fade it out with distance (14 to 44 m worked), more samples |
| Shadow edges crawl | Shadow map moves by part of a pixel | Move its light in whole shadow pixels |
| Background stutters in a pan | Over 12 pixels a frame with no blur | Average 3 to 9 moments inside the frame |
| Two surfaces fight | Same depth | Move one 1 to 3 cm |
| Rails sparkle | Thinner than a pixel | Thicker, or leave out far away |
Stills cannot show flicker. Watch and measure a clip of every fast shot.

## 6. Clearance
Measure every point of the moving thing against the solid thing through the whole film. Then look as a stranger: if two shapes of one colour overlap, it still reads as a crash. Something falls only after its last part has left the edge.

## 7. Contrast
He asked once for more and later for a little less. Stay in the middle, change in small steps. Outdoors in daylight: average 80 to 160 of 255, darkest 5% between 15 and 85, lightest 5% under 226, glare at most 0.6%. Indoors: spread 45 or more, average 60 to 115, darkest 5% not under 15. These win over the older "strong contrast" numbers in guide 17.

## 8. Hands
The full order, limits and look are in `SKILL.md` under "A person holding a tool". It is the strictest version; use it for every person who holds anything.

## 9. Small faults that cost time
- Judge the largest area first: sea, sky, floor. A good ship hid bad water.
- What a viewer sees counts, not what was meant. The green glove was correct for a pilot and still wrong.
- A label covered the thing it named; one pointed at the wrong part; one came 0.05 s before the cut. Labels stay at least 0.8 s.
- A colour going from blue to orange passes through purple. Go through a pale colour.
- A new camera angle shows what the old one hid. Look at everything again.
- A sheet made from a clip still being written comes out black. Wait for the file.
- With 8 GB of memory draw with one worker. Two ran out of memory and one frame came out black.
- The final file can peak higher than the sound master. Measure the final file.

## 10. How to check
1. Beside a real photo: is there air in it, does the water move like water, would I shake that hand? 2. Every person at full size. 3. Each fast shot as a clip. 4. `scripts/motion.py` on the preview. 5. Every camera transition at full and half speed.

## 11. Keeping this list alive
Lessons are often added to `god` while a reel is being made. Before planning, run:
```bash
python3 scripts/context.py god        # what changed in god since god3.2.1 was built
python3 scripts/context.py engine2    # the same for engine2
```
Anything new there is a wish of the user. Follow it, tell him in one line, and offer to add it here. Never change `god` or `engine2` from here.

## 12. Added by the train reel, December 2026
The full table with cause and cure is in guide 32, section 1. In one line each:
- Plants and trees: he asked for more. True species, 3D near, same plants far, bushes and grass between.
- **A vehicle without a clear shadow happened again**, after the helicopter. A shadow that exists but cannot be seen from the shot's camera is a missing shadow.
- Near snow, sand and soil need crust, lumps and prints; smooth ground looks like paint.
- Haze over the sky hides the sky. Haze belongs to distance.
- Look into every window: driver, seat, wall behind.
- Everything with wheels has all its wheels turning, also the tenth wagon.
- Repair scripts run twice put things in twice. Start from the original each time.
- Faults he would see at full size are searched at full size, before the preview.
