# Stages 1–3: topic, research, script

## 1. Choose the topic
1. If he named a machine, use it. Check his channel and earlier folders so the same mechanism is not explained twice.
2. Otherwise compare three in a short table: how surprising the picture is, recent interest, Indian relevance, quality of evidence, how well it builds in 3D, and how many near-identical reels exist.
3. Run `results.py show` and use it. Compare rows from the same platform at the same age. Look at which hooks and machines held people longest (watched time divided by length) and which were saved, not only at views. Say how few reels the comparison rests on. If the `growth` skill is installed, use its topic gate too; where the two disagree, `growth` is newer and wins.
4. Prefer a machine with a **strange true fact**: frost on something full of fire; a blade broken on purpose; a boat built in five open pieces.
   "How is it built" works when there is a trick to reveal. The submarine reel is not a list of steps: it asks why it is built in pieces, and the answer (the engine does not fit through the hatch) comes only at beat 6.
5. Tell him the choice and the reason in a few lines. He approves it together with the script, at Stop 1.

## 2. Research
1. Write the answer in one sentence before anything else.
   - Raptor: the fuel runs through channels in the wall before it burns, so it keeps the engine from melting, and that cold makes frost outside.
   - Jet: a new design must prove that if a blade breaks at full speed, the engine keeps every piece inside, does not burn and stays attached.
2. Find the numbers in this order: regulator (EASA or FAA data sheets and rules), maker, research paper, trade press, encyclopedia.
3. Work out what no source gives, and keep the sum. Jet examples:
   - tip speed = π × 1.981 m × 3,894/60 = 404 m/s = 1,454 km/h
   - outward pull = 4.2 kg × (407.8 rad/s)² × 0.55–0.6 m = 390–420 kN, about 40 tonnes-force
   - 3,894/60 = 65 turns, so about 65 jolts a second
   - Submarine: 1,025 kg/m³ × 9.81 × 350 m = 3.52 MPa = 359 tonnes on one square metre, or 2.9 locomotives of 123 t. One familiar object per number.
4. In `sources.md` write for each number: address, date read, units, sum, and **what is uncertain**. The 4 kg blade rests on one trade article, so it is marked that way.
5. Look at real photos from several angles and list what makes this machine recognisable: outline, proportions, colours, surface, surroundings. Use them as references only; never paste one in.
6. List what is not public. That becomes "Simplified illustration" on screen.
7. For defence or other closed subjects, mark each fact as: stated for this very machine, stated for a similar one, or our own conclusion. Kalvari's ring-making and X-rays came from a US yard, and the hatch from inference. Tell the user which is which at Stop 1. Say when an official page would not open.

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
5. Read it aloud for sense. Aim for 135–150 words, counting every caption word. The three reels had 146 to 149 and landed at 56–58 s after trimming.
6. **Stop 1.** Show the three hooks with your pick, the ten lines, and anything uncertain in the sources. Ask one question: may this script go ahead? Change it until he says yes.
