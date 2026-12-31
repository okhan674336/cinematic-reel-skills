# 14. Same as the real world: places, things and people

Lead roles: real-world match supervisor, researcher, fact checker, modeller, realism inspector.

**General rule first: if a thing exists, it is not invented, it is measured. A real name on screen is a promise that the picture is that thing.** A viewer who has stood there must say "yes, that is it".

## Contents
1 Which level of match, 2 Reference pack, 3 Identity marks, 4 Measure, 5 Build and compare, 6 Places, 7 Machines and objects, 8 People, 9 Animals and plants, 10 Events and history, 11 When references are missing, 12 AI tools, 13 Tolerances, 14 Checks, 15 Finding photos, and standing where the photographer stood

## 1. Decide the level for every named thing
| Level | Means | Use for |
|---|---|---|
| **A. The real thing** | Real footage, real photo, scan, survey or official model, with rights | Living people, news, proof, close-ups of famous places |
| **B. Exact copy** | Rebuilt from measurements and many photos, passes the tolerances below | Monuments, machines, vehicles, instruments, streets that carry a name |
| **C. True type** | Correct for its kind, year and region, but not one exact example, and not named as one | "a refinery", "a village in Rajasthan" |
| **D. Imagined** | Invented, and clearly so | Fiction, future, concepts |

Never show C or D while the voice or caption names a real one. Write the level in `components.csv`.

## 2. Reference pack, before any modelling or prompt
Collect and save with link, date, owner and licence in `03_Refs/real_match.md`:
- At least 12 photos for a B-level subject: front, back, both sides, top, corners, near details, people beside it for scale, different hours.
- Drawings: plan, section, elevation, dimension sheet, maker's data, museum or survey record.
- Map and satellite view for a place: north, slope, neighbours, trees, water, roads.
- Colour under neutral light. Sunny evening photos lie about paint.
- **Date of each photo.** Buildings are repainted, machines change version, cities grow. Choose the date your story shows and stay with it.
- At least two independent sources for each size. Mistakes are copied around the internet.
- Beware of toy models, game models, AI pictures and wrong captions as references.

## 3. Identity marks
Write the 8 to 15 features that make it this one and no other, in order of importance. Count them.
| Kind | Look for |
|---|---|
| Building | Number of arches, domes, floors, windows a floor; order of bands; proportion of dome to base; stone colour; what stands left and right |
| Machine | Number of blades, bolts, cylinders, nozzles; pipe route; side of controls; name plate; maker's colour; version |
| Vehicle | Model year signs, lamps, grille, wheel pattern, doors, plate style, livery |
| Place | Skyline, slope, signs in the right script, tree types, road markings, lamps, light direction by compass |
| Person | Face shape and distances, eyes, brows, nose, ears, hairline, marks, height, build, posture, dress of that period |
| Animal | Species marks, pattern, proportions, gait |

A wrong count is worse than a soft texture. Counts are always exact.

## 4. Measure
- Known size gives scale: door, brick, step, person, wheel, rail gauge. `python3 scripts/lib.py sizes`.
- From one photo: find horizon and vanishing points, then lens and camera height. From several: photogrammetry if rights allow.
- Make a proportion table: every main part as a share of total height or width. Proportions travel better than guessed metres.
- Sun: for a dated outdoor scene, work out the sun's direction and height for place, date and hour. Shadows must fall to the true side.

## 5. Build and compare
1. Block in true proportions, grey. 2. Put the camera where a reference photo was taken, with the same lens. 3. Compare:
```bash
python3 scripts/match.py REFERENCE.jpg MADE.png --out compare.jpg
python3 scripts/match.py REFERENCE.jpg MADE.png --points points.csv --out compare.jpg   # same marks in both pictures
```
It makes side by side, blink overlay and outline pictures, and measures proportion and colour difference.
4. Correct shape before colour, colour before texture. 5. Compare again from a **second** angle; one angle can hide a wrong depth. 6. Then add wear seen in the photos, in the places seen. Do not invent damage on a real monument.

## 6. Places
- Right neighbours, right side of the road, right compass light, right season and river level.
- Signs, plates, uniforms, poles, plugs, kerbs and bins belong to that city and that year.
- Language: correct script and spelling. A Marathi board in Pune, Kannada in Vijayapura.
- Crowd dress and behaviour of that place and hour.
- Sound of that place, recorded there or honestly similar.
- Restricted sites, military, some plants and airports: public material only.
- National borders and maps: official version for the country of publication.

## 7. Machines and objects
- Exact model and version from the maker's papers. Say it in the sources.
- Correct working: which part turns, which way, how fast, what flows where. An expert will watch.
- Cutaways: show true inner parts from drawings; if unknown, simplify and label.
- Correct counts of bolts, blades, teeth, pipes, wheels, rows.
- Logos and names only as they really appear, with rights considered, and never suggesting approval by the maker.

## 8. People: right identity, with respect
The identity must be right or absent. A wrong or "similar" face under a real name is the worst mistake.
| Person | Do |
|---|---|
| **The user himself, or someone who gave clear permission** | Use their real photos or footage as reference. Keep face, hair, build, skin tone and marks the same in every frame. Do not beautify, thin or lighten |
| **Living public person** | Use real photos or footage with rights and correct date, or a clear drawing or graphic. Do not generate a realistic scene of them, new words, a new voice or actions that did not happen |
| **Private person** | Only with permission. Otherwise change them into an invented person |
| **Historical person with photos or trusted portraits** | Follow those sources: features, age, dress. Label it as a reconstruction. Words only from records |
| **Historical person with no reliable portrait** | Say that no true portrait is known. Show from behind, in silhouette, by hands and objects, or labelled as an artist's idea |
| **Religious figures** | Follow the community's own practice about showing them; when unsure, do not show |
| **Children** | Guardian's permission, no identifying details |
| **Invented people** | Specific and human, but not a copy of anyone |

Real people group fairly: true skin tones, ages, bodies, clothes of the region. No stereotype, no whitening.
When the exact face is not possible in the chosen method, tell the story with real photos, hands, back view, voice and place. That is stronger than a near miss.

## 9. Animals and plants
Species, subspecies, sex, age and season. Right number of toes, teeth pattern, wing shape, leaf arrangement, petals. Right plant for soil and place. Real behaviour only, or label it.

## 10. Events and history
Timeline with place, weather and light of the hour. Uniforms, weapons and flags of that exact year and side. Show size from records, with doubts. Real event footage must be of that event. Rebuilt scenes are labelled.

## 11. When references are missing
Say which parts are known, likely, and guessed. Keep guessed parts out of close-up, in shade, or simplified and labelled. Ask the user for his own photos if he has access. If the main identity marks cannot be confirmed, lower the level to C and remove the name.

## 12. AI tools and real things
AI image and video tools often change counts, faces, letters and proportions of real things. So:
- Start from a real, licensed reference image, not from the name alone.
- Compare every result with the identity marks, by count.
- Prefer real footage or 3D for level B subjects; use AI for sky, mood, unnamed background.
- Replace any wrong part, or reject the clip. Do not hope that nobody counts.

## 13. Tolerances for level B
| Thing | Pass |
|---|---|
| Counts (arches, blades, floors, fingers) | Exact |
| Main proportions | Within 2% |
| Position of secondary parts | Within 3 to 5% |
| Hue of main colour in similar light | Clearly the same family, colour difference under about 10 |
| Text | Exact letters |
| Order, side and direction of parts | Exact |
| Sun direction for a dated scene | Within about 10 degrees |

## 14. Checks
- [ ] Every named thing has a level, and no C or D carries a real name: STOP
- [ ] All counts are exact: STOP
- [ ] Compared with real photos from two angles
- [ ] Right version for the date shown
- [ ] Signs, side, script and neighbours are right
- [ ] Every real person is real footage or permitted or a labelled reconstruction: STOP
- [ ] Unknown parts are written in the delivery note

## 15. Finding photos, and standing where the photographer stood
Learned from the ore train, December 2026.
- **Wikimedia Commons: open the category, not only the search.** The search gave 6 photos of the locomotive, its category 46. Look also at the categories above and beside it.
- Download slowly, one after another, and write author, licence and page link down in the same moment.
- When no free photo of a part exists, write that down and lower the part to level C: "true type, not the exact one". Tell him in the delivery note. In the train reel: the brake, the cab lever and one wheel frame.
- **Count and load come from photos too.** Ore wagons are filled with low mounds almost level with the rim. Tall heaps, which everybody imagines, are wrong.
- **Camera of the photo:** mark 10 to 20 points that you know on the model, in the photo. Then
```bash
python3 scripts/photo_cam.py new points.csv
python3 scripts/photo_cam.py points.csv 3456 2304 cam.json     # width and height of the photo
```
It gives place, direction and lens for our camera, and for every point how many centimetres the model is off. Draw from there and use `match.py`. The locomotive of 23 m ended within about 11 cm on 17 points.
- **Lettering on a real thing:** redraw letter by letter from points in the photo; a similar font is seen as false.
- A source that does not open is not a source. Rest the claim on the one that was read, and say so.
