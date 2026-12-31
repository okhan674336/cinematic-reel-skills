# 3. Camera, lens and composition

Lead roles: director of photography, camera operator, first assistant camera, data wrangler.

**General rule first: the camera is a person watching. Decide who, how near, how calm, and why they move.**

## Contents
1 Shot sizes, 2 Angles, 3 Lenses, 4 Focus, 5 Exposure, 6 Motion and shutter, 7 Movement, 8 Composition, 9 Vertical framing, 10 Aspect ratios, 11 Special cameras, 12 Matching a real camera in code, 13 Kit and files, 14 Checks

## 1. Shot sizes
| Size | Frame | Says |
|---|---|---|
| Extreme wide | Place, tiny subject | Alone, small, epic |
| Wide | Whole body and place | Where and what |
| Full | Head to feet | Body language |
| Cowboy | Thigh up | Ready for action |
| Medium | Waist up | Normal talk |
| Medium close | Chest up | Attention |
| Close-up | Face | Feeling |
| Extreme close-up | Eye, bolt, drop | Secret, detail, tension |
| Insert | An object | Look at this fact |

Jump at least two sizes when you cut, so the cut feels meant.

## 2. Angles
Eye level: equal. Low: power, size. High: weakness, map view. Top: pattern, fate. Ground: speed, scale. Tilted: unease, use rarely. Over the shoulder: relationship. Point of view: we become them. From inside the object: secret view.

## 3. Lenses (full-frame numbers)
| Lens | Field of view, horizontal | Use |
|---|---|---|
| 14 to 20 mm | 104 to 84 degrees | Huge spaces, distortion, danger near lens |
| 24 mm | 74 | Place with person, energy |
| 35 mm | 54 | Natural story lens |
| 50 mm | 40 | Calm, honest |
| 85 mm | 24 | Faces, beauty |
| 135 mm | 15 | Isolation, layers pressed together |
| 200 mm and up | 10 or less | Watching from far, crowd compression, heat haze |
| 100 mm macro | 20 | Tiny worlds, very thin focus |

- Perspective comes from **distance**, not lens. Decide how far to stand, then choose the lens that frames it.
- Wide and near makes things big and dangerous. Long and far makes them flat, dense and dreamy.
- Keep faces off the edge of wide lenses.
- Field of view = 2 × atan(sensor size ÷ (2 × focal length)). Full frame is 36 × 24 mm.
- For another sensor, equal lens = focal length × crop factor. Same framing, not same blur.
- Vertical 9:16: a three.js camera uses the **vertical** field of view. For a 35 mm look in portrait, that is about 54 degrees vertical.

## 4. Focus
- The eye nearest the lens is sharp. On a machine, the part that explains.
- Depth of field grows with smaller opening, greater distance, shorter lens.
- Move focus on a thought, a look or a sound. Slow for discovery, fast for shock.
- Miniature warning: very shallow focus makes a huge thing look like a toy. For large subjects use deep focus.
- Macro: focus falls off in millimetres. For code, set focus distance to the true surface, then blur gently.

## 5. Exposure
Three controls: opening (blur of depth), shutter (blur of motion), sensitivity (noise). One stop doubles or halves light.
| Scene | Rough setting |
|---|---|
| Bright sun | f/16, shutter 1 over ISO |
| Open shade | 3 stops more |
| Overcast | 2 to 3 stops more |
| Lit room | 6 to 7 stops more |
| Night street | 9 to 11 stops more |

- Expose for what matters. Protect bright skin and sky; let unimportant shadow go dark, but keep some detail.
- Skin tones differ: place light skin about one stop above middle grey, medium skin near middle, deep skin about one to one and a half below, then judge by eye. Never "correct" deep skin to light.
- Zebra and false colour are measurements. Your eye on a bright screen lies.
- Highlight roll-off must be soft. Hard white patches look like video or cheap CGI.

## 6. Motion and shutter
| Frame rate | Feel or use |
|---|---|
| 24 or 25 | Cinema |
| 30 | Online, news |
| 50 or 60 | Sport, smooth live, half-speed at 24 to 30 |
| 120 and up | Slow motion: divide by playback rate |

180-degree shutter: shutter time = 1 ÷ (2 × frame rate). Smaller angle is sharp and nervous. Under 50 Hz lamps in India use 1/50 or 1/100 to avoid flicker. Slow motion needs more light: two times the rate needs one stop.
In code, average several moments inside the open-shutter time, or movement looks like stop motion.

## 7. Camera movement
This is the short table. The full method, 35 moves, speed curves and code are in `19-camera-choreography.md`; use that for every reel.
| Move | Meaning |
|---|---|
| Push in | Realisation, pressure |
| Pull out | Loss, reveal of size |
| Pan, tilt | Look from one fact to the next |
| Track beside | We go with them |
| Arc | Weight, decision, show form |
| Crane up | End, scale |
| Handheld | Presence, worry |
| Dolly zoom | The world shifts |
| Whip pan | Energy, hidden cut |
| Locked | Confidence, comedy, dread |

- Every move has a start frame, an end frame and a reason. Compose both ends first.
- Real cameras have weight: ease in, ease out, tiny drift, slight overshoot. Speed never changes instantly.
- Parallax sells depth. Put something near the lens and slide past it.
- Move about as fast as a person or a real rig could. A drone path through a wall says fake.
- Do not zoom and move with no reason. Two motions together only when they make one feeling, such as a dolly zoom or a rising spiral.

## 8. Composition
- One main subject, second reading, background. In that order of contrast.
- Tools: thirds, centre for power, leading lines, frames within frames, triangles, diagonals for energy, horizontals for calm, repetition with one break, negative space, odd numbers.
- Contrast pulls the eye: bright on dark, sharp on soft, colour on grey, moving on still, face on anything.
- Horizon on a person's neck is ugly. Lift or drop it.
- Check borders and corners. Remove bright spots, poles behind heads and half-cut objects.
- Squint test: does it read when blurred? Thumb test: does it read very small?
- Leave air. A real photo is not filled perfectly.

## 9. Vertical framing (9:16)
- Stack: sky or context on top, subject in the middle, action or ground below.
- Main subject fills about half the frame. Faces and proof stay in the central area.
- Keep important text and proof away from the top bar, the right-hand buttons and the bottom caption area. Areas change by app, so check a current safe-area guide. As a cautious default for 1080 × 1920 keep inside left 60, right 150, top 220, bottom 420.
- Use depth and height moves more than sideways moves.
- Never paste a horizontal clip in a vertical frame.

## 10. Aspect ratios
9:16 phone, 4:5 feed picture, 1:1 square, 16:9 video and TV, 1.85:1 cinema, 2.39:1 wide cinema, 4:3 old and intimate. Choose before the first frame. A change of ratio must mean something.

## 11. Special cameras
Drone: law, wind, people, battery first. In India check the current civil aviation rules and maps. Underwater: colour goes with depth, bring light near. Macro: vibration is the enemy. Time lapse: interval by subject speed, lock exposure. Slow motion: check lamps for flicker. Thermal, night, X-ray and microscope looks: copy how those devices really show things.

## 12. Matching a real camera in code or AI
Say sensor, lens, distance, height, tilt, focus point, opening, shutter, frame rate and film look. In code use real units: metres for place, millimetres for lens and sensor. Then add, gently: lens blur, soft corners, slight colour edge, grain, vignette, bloom only from real bright sources. If you notice the effect, halve it.

## 13. Kit and files
Before: batteries, cards, sensor clean, lens clean, time synced, white balance set, slate ready. After: two copies on two devices, checked, then one away from the building. Name: project_day_camera_card. Never delete a card on the same day.

## 14. Checks
- Subject reads in one second at phone size.
- Lens and distance fit the size of the thing.
- Focus is on what matters.
- Skin and highlights keep detail.
- The move has a reason and a real camera's weight.
- Screen direction and eyelines cut together.
