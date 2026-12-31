# 16. Colour grading for reels and Shorts

Lead roles: reels colourist, shot matching artist, skin tone keeper, look designer, phone screen checker. Tree: `python3 scripts/roles.py tree colour`. Rules: `python3 scripts/rules.py find grade`.

**General rule first: correct, match, protect, then style. A look on top of wrong shots only makes the mistakes louder.**
Long films and light on set are in `04-light-colour.md`. This guide is for vertical video of 15 seconds to 3 minutes, seen on a phone.

## Contents
1 What is different in a reel, 2 Who does what, 3 The order, 4 First frame, 5 Phone targets, 6 Matching shots, 7 Skin, 8 Memory colours, 9 Looks, 10 Colour as story in 60 seconds, 11 Captions and graphics, 12 By kind of source, 13 By subject, 14 The tool, 15 Export, 16 Common faults, 17 Checks

## 1. What is different in a reel
| Fact | So |
|---|---|
| Seen on a small screen, often outdoors or in bed | Clear middle tones; nothing important in the deepest shadow; no large white areas |
| 20 to 40 fast shots | Neighbouring shots must agree, or every cut flashes |
| The thumb decides in one second | Subject separates from background in frame 0, in brightness first, then colour |
| The app compresses hard | Clean shadows, little grain, no fine colour noise, no thin gradients |
| White captions sit on the picture | The caption area stays darker than the text |
| App buttons cover the right and bottom | Do not put the brightest or strongest colour there |
| The same viewer sees many of your reels | One steady signature look makes the channel known |

## 2. Who does what
| Role | Decides | Hands over |
|---|---|---|
| Colourist (head) | Final picture colour, with the director of photography | Approved graded film |
| Reels colourist | The whole grade of the vertical version | `grade.csv`, graded reel |
| Look designer | The signature look and its strength | Look recipe with do and don't |
| Shot matching artist | Shots agree with the hero shot | Matched shots |
| Skin tone keeper | True skin of every person, in every shot | Approved skin frames |
| Colour data manager | Tags, colour space, versions | Correct files |
| Phone screen checker | Judges on real phones, bright and dark | Pass or fault list |
The colourist never grades and approves in the same sitting. One person can wear all hats, with a break and a phone check between.

## 3. The order: never skip forward
1. **Lock the cut.** Grading an open edit is done twice.
2. **Technical base:** right colour space (BT.709), log footage converted, exposure, white balance.
3. **Hero shot:** choose the shot that carries the idea. Grade it first. The user approves this frame.
4. **Match** every other shot to it: brightness, then contrast, then white balance, then colour strength.
5. **Protect:** skin, sky, plants, food, known brand or monument colours.
6. **Guide the eye:** subject a little brighter or clearer, corners a little lower. If the viewer notices, halve it.
7. **Look**, 40 to 70% strength.
8. **Captions on**, check reading.
9. **Phone check**, all frames, then export and check again.

## 4. First frame
- Turn it to grey. Does the subject still stand out? If not, colour will not save it.
- Subject about 1 to 1.5 stops brighter or darker than what is behind it.
- One strong colour against calm ones. Not three.
- The first frame may be a little more contrasty than the rest, but from the same world.
- Compare it at 2 cm wide beside other reels.

## 5. Phone targets (0 = black, 100 = white on a waveform)
Starting points, not laws. Night, space and snow differ on purpose.
| Part | Aim |
|---|---|
| Deepest shadow | 3 to 8. True 0 only in tiny areas |
| Important detail in shadow | Above 12 |
| Average of the frame, day | 38 to 50 |
| Average of the frame, night | 20 to 32 |
| Lit skin, light | 65 to 75 |
| Lit skin, medium to brown | 50 to 65 |
| Lit skin, deep | 35 to 52 |
| Brightest useful area | 85 to 93 |
| Lamps, sun glint | Up to 98, tiny |
| Change of average between two shots of one scene | Under 5 |
| Change over a cut to a new place | Free, but meant |
The user's rule is strong contrast **without** glare: make contrast by lowering shadows and shaping middle tones, not by pushing whites. No white area larger than about 2% of the frame.

## 6. Matching shots
- Put hero and shot side by side. Match one thing at a time: average, black, white, then warm or cool, then green or pink, then strength.
- Grey things tell the truth: concrete, asphalt, steel, white shirt, clouds. They should look the same grey in the same light.
- Judge neighbours **across the cut**, playing, not only as stills.
- Sources mixed in one reel (3D, AI, stock, phone): also match black level, sharpness, grain and highlight softness. Usually soften the sharpest one.
- When two shots cannot match, put a different shot between them, or make the change a clear change of time or place.
- A flashback, simulation or X-ray view gets its own look, always the same one.

## 7. Skin
- All human skin, light to deep, lies near one narrow hue line between red and yellow. Brightness and strength change, hue hardly does.
- Keep the person's real tone. Never whiten. Never turn brown skin orange or grey.
- Look at skin after every look is added; pull the look out of skin by half or more.
- Shadow side of a face may be cooler, not green. Lips, ears and nose stay a little redder.
- Same person, same skin in all shots, unless light in the story changes.
- Teeth and eye whites are never pure white.

## 8. Memory colours: the viewer knows these
| Thing | True range |
|---|---|
| Indian sky, clear winter | Pale blue, warmer at horizon. Deep postcard blue is false in city haze |
| Grass and leaves | Yellow-green, never neon |
| Water | Takes sky colour, darker below |
| Fire | Yellow-white core, orange edge |
| Blood, meat, food | Slightly muted, never pink or neon |
| Gold | Brown-orange shadows, pale highlights |
| Steel | Neutral, takes colour from its surroundings |
| Concrete, road | Grey with a small warm or cool lean |
| Saffron, national flag, uniforms | Exact known colours |
| A real monument or machine | As in dated photos, neutral light. See `14-real-world-match.md` |

## 9. Looks
One main look per reel. Name it, write it, reuse it. Strength 40 to 70%.
| Look | Shadows | Highlights | Contrast, colour | Use |
|---|---|---|---|---|
| `signature` | Slightly cool, deep | Slightly warm, soft end | Strong contrast, natural colour | Default for 3D machine and science reels |
| `natural` | Neutral | Neutral | Gentle | Proof, people, real places |
| `industrial` | Cool steel | Warm lamp | Strong, muted | Refinery, factory, tools |
| `golden` | Warm brown | Honey | Medium | Morning, evening, village, travel |
| `night` | Blue, still readable | Warm lamps kept | Medium, muted | City night, control room |
| `space` | Deep neutral | Clean, slightly cool | Very strong, muted | Orbit, planets, launch |
| `history` | Warm, lifted a little | Cream | Soft, muted | Period scenes, old stories |
| `medical` | Clean, slightly cool | Neutral | Gentle, precise | Body, lab, hospital |
| `underwater` | Blue-green | Pale aqua | Soft | Sea and river below surface |
| `monsoon` | Green-grey | Soft grey | Medium, muted, greens kept | Rain, floods, forest |

Rules for looks: do not fight the light that is already in the shot. Orange and teal is one tool, not a default. Fashion looks age fast; clean pictures do not. Do not use a downloaded LUT blindly: it was made for another camera and another exposure.

## 10. Colour as story in 60 seconds
| Time | Grade idea |
|---|---|
| 0 to 3 s, hook | Highest separation, one strong colour |
| 3 to 15 s, place | True, calm colour |
| 15 to 30 s, wrong idea or danger | A little cooler or less strong |
| 30 to 45 s, reveal and mechanism | Clearest, most neutral: the viewer must read the parts |
| 45 to 55 s, peak | The warm or strong colour returns |
| Last frame | Same as frame 0, so the loop is invisible |
Changes stay small, about 5 to 10%. Use one clear accent colour for "look here", and never use it for anything else. Colours that mean something (hot red, cold blue, oil amber, flow arrows) stay the same in the whole reel and are not altered by the look.

## 11. Captions and graphics
- **Grade the picture first, then add text and labels on top.** A look must not turn white captions cream or change label colours.
- Picture behind text stays under about 55, or give the text a soft dark edge.
- Text to background contrast at least 4.5 to 1.
- Graphics that live inside the 3D scene get the grade; graphics on the glass do not.

## 12. By kind of source
| Source | Do first |
|---|---|
| 3D or code render | Filmic curve, soft whites, less saturation, a touch of grain. Render colours are usually too clean |
| AI clip | Reduce over-strong colour and sharpness, bring blacks to the family, watch colour drift inside the clip |
| Phone video | Lower sharpening and local contrast, correct mixed white balance, watch changing exposure |
| Log camera footage | Correct conversion for that camera, then exposure, then look |
| Stock or archive | Match black and white level; do not hide its age |
| HDR phone file | Convert to normal BT.709 properly, or colours look washed or burnt |
| Screen recording | Leave neutral, lower white to about 90 |

## 13. By subject
- **Machine:** neutral metal, one body colour, warm heat, dark gaps with detail.
- **Cutaway:** least look of all. Colours are information.
- **Fire and launch:** hold the core below white, let surroundings go darker.
- **Water:** protect blue-green steps, avoid banding.
- **People at work:** skin first, high-visibility clothing below neon.
- **Food:** warm middle, clean white, fresh green.
- **Night:** lift middle tones, not blacks. Keep lamp colour.
- **Smoke, fog, sky:** little contrast, add fine grain against banding.
- **Devotional and historical:** respect true colours of cloth, stone and symbols.

## 14. The tool
```bash
python3 scripts/grade.py measure reel.mp4                    # every shot: levels, warm/cool, strength, jumps between shots
python3 scripts/grade.py looks reel.mp4 --at 1.5             # one frame in all looks, side by side
python3 scripts/grade.py plan reel.mp4 --look signature       # writes grade.csv: one line a shot, with careful match values to the hero shot
python3 scripts/grade.py apply reel.mp4 grade.csv out.mp4    # one pass; sound is copied untouched
python3 scripts/grade.py phone out.mp4 --at 0                # how it looks on a phone: small, in sun, in bed, in grey
python3 scripts/grade.py cube signature --strength 0.6 look.cube   # the look as a LUT for CapCut, Premiere, DaVinci Resolve
```
`grade.csv` has one line per shot: `start, end, exposure` (stops), `black` (0 = same, .05 removes grey haze), `contrast` (1 = same), `warm` (plus is warm, minus is cool), `tint` (plus is pink, minus is green), `sat` (1 = same), `look, strength, note`. Change by hand while looking. Good steps: exposure 0.1, contrast 0.05, warm 0.1, tint 0.1, sat 0.05.
Put `hero` in the note of the hero shot and plan again to match to it.
The planned match is only a first guess. It limits itself on purpose, because a night shot must not be pulled to look like day. Shots of different places should be set back to 0.
Work on the version **without captions**. Reels made with `engine2` have the captions drawn into each frame. Do not change that skill for this: get colour right in its own light and exposure settings, and use this tool on such a finished reel only gently, look `none` or strength up to 0.3, saying that text changes a little too.

## 15. Export
H.264, yuv420p, BT.709 tags on primaries, transfer and matrix, limited range, 1080 × 1920, 30 fps, high quality (CRF 14 to 17), since the app compresses again. Upload the original file, not one sent through a chat app. After upload, look at the published version on a phone; if it looks washed, check tags first.

## 16. Common faults
| Seen | Cause | Fix |
|---|---|---|
| Flash at each cut | Brightness not matched | Average within 5 inside a scene |
| Grey, washed | Lifted blacks, wrong tags | Set black near 4 to 6, check BT.709 |
| Heavy, muddy | Everything lowered | Raise middle tones, keep black |
| Eyes hurt | Large whites, strong bloom | Lower whites to 90, soften |
| Plastic 3D | Too strong colour, even light | Strength down 10 to 20%, small grain, more shadow shape |
| Orange people | Look on skin | Take look out of skin, lower warm |
| Stripes in sky | 8-bit and strong curve | Less contrast there, fine grain |
| Dirty blocks in dark | Compression | Cleaner, slightly higher shadow |
| Captions look cream | Graded after text | Grade under text |
| Every reel looks different | No signature | One look, written recipe |

## 17. Checks
- [ ] Hero frame approved before the rest
- [ ] First frame reads in grey and at 2 cm
- [ ] `grade.py measure` shows no unplanned jump between shots of one scene
- [ ] Skin true for each person, no whitening: STOP
- [ ] Real places and machines keep their real colours: STOP
- [ ] No white area over about 2%, detail in important shadow
- [ ] Meaning colours are the same everywhere
- [ ] Captions pure and easy to read
- [ ] Last frame matches the first
- [ ] Seen on a real phone in bright light and in a dark room, by a person
- [ ] Final file tagged BT.709
