# Stages 1–3: topic, research, script

## 1. Choose the topic
1. If he named a machine, use it. Check his channel and earlier folders so the same mechanism is not explained twice.
2. Otherwise compare three in a short table: how surprising the picture is, recent interest, Indian relevance, quality of evidence, how well it builds in 3D, and how many near-identical reels exist.
3. Look at each platform separately; the same reel can be weak on one and strong on another. Read current numbers.
4. Prefer a machine with a **strange true fact**: frost on something full of fire; a blade broken on purpose.
5. Tell him the choice and the reason in a few lines, then carry on.

## 2. Research
1. Write the answer in one sentence before anything else.
   - Raptor: the fuel runs through channels in the wall before it burns, so it keeps the engine from melting, and that cold makes frost outside.
   - Jet: a new design must prove that if a blade breaks at full speed, the engine keeps every piece inside, does not burn and stays attached.
2. Find the numbers in this order: regulator (EASA or FAA data sheets and rules), maker, research paper, trade press, encyclopedia.
3. Work out what no source gives, and keep the sum. Jet examples:
   - tip speed = π × 1.981 m × 3,894/60 = 404 m/s = 1,454 km/h
   - outward pull = 4.2 kg × (407.8 rad/s)² × 0.55–0.6 m = 390–420 kN, about 40 tonnes-force
   - 3,894/60 = 65 turns, so about 65 jolts a second
4. In `sources.md` write for each number: address, date read, units, sum, and **what is uncertain**. The 4 kg blade rests on one trade article, so it is marked that way.
5. Look at real photos from several angles and list what makes this machine recognisable: outline, proportions, colours, surface, surroundings. Use them as references only; never paste one in.
6. List what is not public. That becomes "Simplified illustration" on screen.

## 3. Script
1. Write three hooks under twelve words. Take the one the first frame can prove.
2. Fill ten beats:

| Beat | Job | Raptor | Jet |
|---|---|---|---|
| 1 | Impossible sight | Fire inside, frost outside | Blade broken on purpose |
| 2 | Meet it, with size | 1.5 tons, 250 tons of push | LEAP engine, 18 blades of 4 kg |
| 3 | A demand it must meet | 700 kg a second | Tip faster than sound |
| 4–6 | How it works, one part at a time | Pumps, burners, full flow | 40-ton pull, the test, the case |
| 7 | The danger | Steel melts at 1,500°C | 65 jolts a second |
| 8 | The secret or the rule | Cold methane in the wall | 15 seconds, no fire, still attached |
| 9 | The answer in one line | The fuel saves the engine | It must break and still save the plane |
| 10 | Half a sentence into the hook | "...bahar BARF jamti hai, jabki..." | "...udaan se pehle, har naye..." |

3. Use simple spoken Hindi with familiar English technical words. Compare size with something everyday ("bhara hua TRUCK latka ho").
4. Write `short.json`:
   - ten `ids`, ten Roman `lines`, ten `devanagari` lines
   - **each line needs the same number of words in both**, because timing is matched word by word; `timeline.py` stops if they differ
   - CAPS in the Roman lines turn yellow; words in `hero` are also drawn larger (numbers and the key idea)
   - write numbers as spoken ("साढ़े चौदह सौ"), and use the same word in both scripts
   - commas and full stops decide where captions break
5. Read it aloud for sense. Aim for 135–150 words, counting every caption word. Both reels had just under 150 and landed at 56–58 s after trimming.
