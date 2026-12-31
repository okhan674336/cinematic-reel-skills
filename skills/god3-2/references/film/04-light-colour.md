# 4. Light and colour

Lead roles: director of photography, gaffer, key grip, colourist, 3D lighting artist.

**General rule first: light tells the time, the place, the shape and the mood. Know where it comes from before you place anything.**

## Contents
1 Five questions, 2 Key, fill, back, 3 Ratios, 4 Portrait patterns, 5 Hard and soft, 6 Recipes by situation, 7 Real source values, 8 Lighting materials, 9 Night, 10 Outdoors, 11 Light in 3D, 12 Colour basics, 13 Colour story, 14 Grading, 15 Checks

## 1. Five questions for every setup
1. Source: what in this world makes the light? 2. Direction: which side, how high? 3. Size: hard or soft? 4. Strength: how much brighter than the rest? 5. Colour: warm or cool against what?

Then a sixth: what stays dark? Darkness is part of the design.

## 2. The parts
Key makes shape. Fill decides how deep shadows are. Back or rim separates. Background light gives depth. Practical lamps give reason. Kicker adds shine. Bounce adds truth. Black flags add contrast by taking light away.
Build in that order, one at a time, and switch others off while you look.

## 3. Ratios, key side to shadow side
| Ratio | Stops | Feel |
|---|---|---|
| 1:1 to 2:1 | 0 to 1 | Clean, comedy, beauty |
| 4:1 | 2 | Natural drama |
| 8:1 | 3 | Strong, serious |
| 16:1 and more | 4+ | Noir, threat |

The user's 3D reels want strong contrast without glare. Start near 4:1 to 8:1, with detail in both ends.

## 4. Portrait patterns
Butterfly: above and in front, beauty. Loop: small nose shadow, friendly. Rembrandt: cheek triangle, serious. Split: half face, conflict. Broad: lit side to camera, wider face. Short: shadow side to camera, slimmer and deeper. Under: fear, fire, screens.
Light usually comes from the far side of the face from the camera. That one habit makes most close-ups look like cinema.

## 5. Hard and soft
Softness is the size of the source **as seen from the subject**. The sun is huge but far, so it is hard. A cloud makes the whole sky the source, so it is soft. Bring a source nearer and it becomes softer and falls off faster. Light fades with the square of distance: twice as far is a quarter as bright.

Shadow edge: sharp at the contact, softer as it goes away.

## 6. Recipes
| Situation | Build |
|---|---|
| Sunrise machine yard | Low warm key across the surface, cool sky fill, long shadows, thin haze |
| Workshop | Shaft from high window, dusty air, warm lamp at the bench, dark corners |
| Refinery at night | Sodium or white lamps as pools, wet ground, steam lit from behind, flare as moving orange |
| Control room | Low cool screens on faces, small warm lamps, dark ceiling |
| Hospital | Even top light, slight green or blue, one warmer human light |
| Village evening | Fire or bulb near faces, deep blue sky, smoke layer |
| Product | Big soft strip for long highlight, black cards to cut edges, small hard light for sparkle |
| Metal | Light what it reflects, not the metal. Large soft shapes with dark gaps |
| Glass | Light the background. Dark edges on bright ground, or bright edges on dark ground |
| Water | Back or side light. Dark behind splash |
| Food | Soft back-side light, small fill, highlight on moisture |
| Face, presenter | Large soft key 45 degrees, weak fill, gentle rim, depth behind |
| Space | One hard sun, almost no fill except planet or craft bounce |
| Underwater | Top light rays, blue-green fall-off, near lamp for true colour |
| Rain | Backlight every drop, dark behind |
| Smoke and dust | Side or back light, never flat front |

## 7. Real source values
Use `python3 scripts/lib.py lights` for a table. Quick set: candle 1850 K, tungsten bulb 2700 to 3200 K, sunrise about 3000 K, noon sun 5500 K, overcast 6500 K, blue sky 10,000 K. Sunlight can be about 100,000 lux, a bright office 500, a street at night 10 to 20, full moon under 0.3.

## 8. Lighting materials
- Texture: rake light from the side. Flat front light kills it.
- Shine: move the light until the highlight describes the shape.
- Black things: show edges with rim and reflection, do not raise exposure.
- White things: shade one side and keep the bright side below white.
- Transparent things: give them something to bend.
- Skin: large source, slight warmth in shadow edge, keep natural shine.
- Mixed scene: each material must answer the same light differently.

## 9. Night
Night is not black and not all blue. Choose a reason: moon, street, window, fire. Moon as large soft cool back light. Wet the ground. Keep faces 1 to 3 stops under normal, with bright small sources in frame. Leave shapes readable.

## 10. Outdoors
Plan by the sun: use a sun map for date and place. Shoot wide when the sun is best, close when it is not. Put the sun behind or beside, fill by bounce. Midday: go under shade, use top diffusion, or make harshness the story. Clouds: watch for changes between takes.

## 11. Light in 3D, code and generated work
1. Start black. One key. Get shape right with only that.
2. Add sky or room as environment light, low. 3. Real bounce, or a weak coloured fill from floor side. 4. Contact shadow and creases. 5. Rim only where a source could give it. 6. Haze for depth. 7. Expose like a camera.
- Work in linear light, output through a filmic curve. Turn on energy-correct materials.
- No light without a reason. No glow on things that do not glow.
- Reflections need a room: use a detailed environment, not a flat colour.
- Limits the user set: strong contrast, no over-bright light that hurts the eyes. Check with `scripts/check.py`.

## 12. Colour basics
Hue, saturation, brightness. Warm comes forward, cool goes back. Schemes: one colour, neighbours, opposites, three spaced, one accent on neutral. Use about 60% main, 30% second, 10% accent. Real surfaces are rarely pure: base colours stay away from 0 and 1.
Skin, sky, grass, blood and food are memory colours. Viewers notice small errors there first.

## 13. Colour story
Make a strip: one small swatch per scene, in order. It should show the emotional path with no pictures. Give a character, place or idea a colour, use it rarely, change it at the turn. Culture matters: white, red, green and saffron carry different meanings in different places.
Named shades with codes: `python3 scripts/lib.py colour "brick red"` or `python3 scripts/lib.py near a03020`.

## 14. Grading, in this order
For reels and Shorts use the full guide `16-colour-grading-reels.md` and `scripts/grade.py`.
1 Fix exposure. 2 White balance. 3 Contrast curve with soft ends. 4 Match shots to a chosen hero shot. 5 Skin. 6 Separate subject and background. 7 Look. 8 Small local fixes. 9 Grain and texture. 10 Check on a phone, in a bright room and in a dark one.
Watch waveform, vectorscope and histogram. Skin of every tone falls along nearly the same hue line. The look must survive with half the strength.

## 15. Checks
- Time, place and source are clear with no words.
- All shadows agree. Contact shadows exist.
- Darkest areas hold shape, brightest hold colour.
- Materials read differently.
- Shots match across the cut.
- Colour helps the story and is not noticed first.
