# 13. Final checks

Look at the real output, at full size and phone size. Mark each line yes, no or not relevant. Every "no" goes back to the role named. Do not deliver with a STOP line open.

## Story
- [ ] One question and one change (head writer)
- [ ] `scripts/loop.py check loops.csv` shows no STOP with the real voice times: STOP (loop architect)
- [ ] Every question the film opens is answered, truly and with a source: STOP (payoff keeper)
- [ ] First second shows the strange or strongest thing (hook writer)
- [ ] Every number, name and date has a source: STOP (fact checker)
- [ ] It ends when it should (editor)

## Picture
- [ ] Main light has a reason and one direction (lighting)
- [ ] All shadows agree, contact shadow exists: STOP
- [ ] Shadow has colour and shape, bright areas keep detail, no painful glare
- [ ] Metal reflects a world, not a flat colour
- [ ] Each material shines in its own way, roughness changes inside each surface
- [ ] Edges are rounded and catch light
- [ ] Texture size is true: STOP
- [ ] Nothing repeats
- [ ] Wear has a cause and sits in the right place
- [ ] Something gives the scale
- [ ] Background is filled and belongs to the place
- [ ] Haze, blur, grain are gentle
- [ ] Reads at thumb size

## Techniques and library together (guide 24)
- [ ] `scripts/real.py check realism.csv` shows no STOP: STOP
- [ ] Every technique in use was seen in a crop, and in movement if it moves

## Same as the real world (guide 14)
- [ ] Every named place, thing and person is level A or B: STOP
- [ ] Counts, order, side, version and signs are exact: STOP
- [ ] Compared with real photos from two angles, proportions within 2%
- [ ] No similar-looking face under a real name: STOP

## Every frame (guide 15)
- [ ] Every visible component is on the list and marked passed by another role than the maker
- [ ] Every frame was seen on sheets from `scripts/frames.py`: STOP
- [ ] No jump, flicker, repeat or odd single frame without a reason
- [ ] First and last states agree between shots

## Colour, reels and Shorts (guide 16)
- [ ] First frame stands out in grey and at thumb size
- [ ] `scripts/grade.py measure` shows no unplanned jump inside a scene
- [ ] Skin and known real colours are true: STOP
- [ ] No large white area, no lost detail in important shadow
- [ ] Captions were added after the grade and are pure
- [ ] A person looked on a real phone, bright and dark

## People
- [ ] Five fingers, real grip, joints bend correctly: STOP
- [ ] Eyes meet one point, equal reflections, wet edge
- [ ] Skin has pores and uneven colour, teeth are not white blocks
- [ ] Feet carry weight, cloth obeys gravity
- [ ] No clones, no shared rhythm
- [ ] Permission or invention: no real person faked: STOP

## Water
- [ ] Looks the right size
- [ ] Wet edge, ripples, broken reflection, depth colour

## Movement
- [ ] Starts, carries weight, settles
- [ ] No sliding, passing through, popping or melting
- [ ] Camera has a reason and real weight
- [ ] Screen direction and eyelines match

## Camera and transitions (guides 19, 20)
- [ ] `scripts/motion.py` was run; each LOOK is fixed or has a reason
- [ ] Shots leave and arrive moving; most cuts keep the direction or the eye place
- [ ] Transitions are camera flights inside the scene, 12 to 20 frames, along a real link; no editing effect: STOP
- [ ] Each join of two scenes is fully covered and shows no fault at half speed
- [ ] At most three strong flashes in any second: STOP
- [ ] The loop joins without a stop

## Mind and originality (guides 21, 22, 23)
- [ ] First question by second 3, every question answered: STOP
- [ ] One peak, a real rest, one to three true silences
- [ ] "I am sending you this because ..." is one true sentence
- [ ] `scripts/unique.py check` has no STOP; three old habits are absent
- [ ] Viewer guardian said yes: STOP
- [ ] AI label is planned for each platform: STOP

## Text
- [ ] Every word spelled correctly in every language: STOP
- [ ] Readable on a phone, away from app buttons, not over proof

## Sound
- [ ] Every word clear on a phone speaker
- [ ] Contact sounds, room and silence are present
- [ ] Loudness and peak are measured

## File and duty
- [ ] `scripts/check.py` shows no STOP
- [ ] Watched from start to end
- [ ] Rights, licences, credits, labels complete: STOP
- [ ] Safe for viewers: no hard flashing, no dangerous act shown as easy
- [ ] The owner said yes to spending and posting: STOP
- [ ] What could not be checked is written in the delivery note

## If only five minutes remain
Watch the first three seconds. Read all text. Look at hands, eyes and contact. Listen on a phone. Run the checker.
