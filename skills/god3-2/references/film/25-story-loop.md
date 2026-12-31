# 25. The story loop

Roles: loop architect, payoff keeper, curiosity keeper, head writer, hook writer, viewer guardian.

**General rule first: open a true question, let people wonder, give an answer that was worth the wait, and have the next question open before the last one closes.** People call it the "dopamine loop". The aim here is that a viewer wants the next second and is glad afterwards, not that anyone gets addicted.

## Contents
1 His request, 2 The four steps, 3 Write it, 4 The sheet and its checks, 5 Seven ways to hand over, 6 Kinds of payoff, 7 Picture, camera and sound, 8 Timing by length, 9 Worked example, 10 Faults and cures, 11 What science says, 12 Never, 13 Checks

## 1. His request (26 December 2026)
The user asked what the dopamine loop in storytelling is, and then asked for it as a check for **every script**, in a separate version of the skill: god3.1. So every script of every reel, Short, advert or film gets a loop sheet before he sees it.

## 2. The four steps
| Step | In the viewer's head | We do | Usual fault |
|---|---|---|---|
| 1 Trigger | "Wait, what?" | Show the strange true thing and leave out its cause | Greeting, title, explanation first |
| 2 Wait | "Is it because of ...?" | Give clues that bring them nearer. Each clue is a small reward | Silence of facts, or the answer given away |
| 3 Payoff | "Ohh, that is why!" | One clear answer, seen and heard at the same moment | Weak, vague or too early |
| 4 Next question | "But then how ...?" | The answer itself creates it, and it is already open | "Now let us talk about ..." |
Then step 2 again. The main question runs over the whole film; two to four small ones live inside it.

## 3. Write it
1. Write the **main answer** first, in one sentence. Is it surprising and true? If not, change the topic, not the hook.
2. Turn it round into the main question. Show its result in the first second.
3. Ask of each answer: **"what would a clever child ask now?"** That is the next question. Three or four such steps make the chain.
4. Order them so that each needs the one before, and each answer is a little bigger.
5. Move each new question **one line earlier**, so that it opens before the old one closes.
6. Give every long wait clues: a number that climbs, a wrong guess that fails, a part that starts to move.
7. Write the last line so that it runs into the first one.
Line pattern in Hinglish: `[strange fact]. Par kyun?` then `[clue] ... [clue]` then `Kyunki [answer]` then `Par agar [new situation], toh?`

## 4. The sheet and its checks
```bash
python3 scripts/loop.py new WORK                          # loops.csv, one line for each question
python3 scripts/loop.py check WORK/loops.csv              # on the script, before he sees it
python3 scripts/loop.py draw WORK/loops.csv               # time line of all questions
python3 scripts/loop.py match WORK/loops.csv WORK/beats.csv   # after the attention plan
```
| Step | STOP: repair the script | LOOK: give a reason or repair |
|---|---|---|
| Trigger | First question after second 3; bait such as "end tak dekhna" | After second 1 |
| Wait | More than 1.5 s with no open question | No clue or payoff for over 8 s; more than three open; under 1.5 s to wonder |
| Payoff | No answer, no source, or the main one is not the biggest | Same kind twice in a row; an answer smaller than the one before; main answer outside 55 to 93% |
| Next question | Leads to nothing, or to a question already answered; no line back to the hook | Opens after the answer; long tail |
| Rest | | None in a film over 25 s |
Read the script aloud with a clock for the seconds. After the real voice, put the real seconds in and run `check` and `match` again.
Show the user the hook, the chain of questions in one line, and the drawing, together with the script. Not the whole sheet.

## 5. Seven ways to hand over
| Way | Example |
|---|---|
| The answer has a cost | "Pressure khana jaldi pakata hai. Par yehi pressure cooker phaad bhi sakta hai?" |
| The answer breaks a rule | "Paani 100 par ubalta hai. Yahan nahi." |
| Deeper cause | "Brake ne pakda. Par brake ko kaise pata chala?" |
| Bigger size | "Ek jahaz ruk gaya. Agla 40 second mein aa raha hai." (use only a real number) |
| What if it fails | "Agar yeh wire toot jaaye?" |
| Then and now | "1850s mein yeh kaafi tha. Aaj 100 manzil par?" |
| Back to you | "Aapki lift mein yeh kahan hai?" |

## 6. Kinds of payoff
fact, number, reveal (we see inside), twist (the guess was wrong), test (it is tried in front of us), feeling (relief, awe), humour, sound (the noise finally makes sense). Change the kind each time. The most believable is **test**; the strongest at the peak is **twist** or **reveal**.

## 7. Picture, camera and sound
| Step | Picture | Camera | Sound |
|---|---|---|---|
| Trigger | Strange thing already happening, big and alone | Moving at frame zero, or question drop | Begins inside the action |
| Wait | Something fills, climbs or comes nearer | Comes closer, or rides along the cause | Layers join; phrase stays unfinished |
| Payoff | One clear picture, one label | Lands and holds long enough to read | Silence just before, then the full sound |
| Next question | The new odd thing is already in the frame | A camera transition carries us **towards the next question** | New sound starts under the last word |
Best place for a camera transition: between payoff and next question. Speed as in guide 20: 12 to 20 frames.

## 8. Timing by length
| Film | Questions | Main answer | A clue or payoff at least every |
|---|---|---|---|
| 15 to 25 s | main + 1 | 60 to 85% | 5 s |
| 45 to 60 s | main + 2 to 4 | 65 to 85% | 5 to 8 s |
| 3 to 10 min | main + 1 for each part | 75 to 90% | 20 to 45 s |
| Long documentary | main, one for each chapter, small ones inside | last quarter | 45 s |
Craft targets. His own retention curves decide: when people leave at a payoff, the next question opened too late.

## 9. Worked example
`assets/examples/loops_cooker.csv` fits `beats_cooker.csv`: whistle (main), inside, why 120 degrees, limit, why we count. Five questions, nine clues, no STOP. Its facts still need his sources before it becomes a reel.

**A finished reel, checked afterwards:** `assets/examples/loops_carrier.csv` is the INS Vikrant reel with its real voice times (the sizes are a judgement). No STOP: the hook, the growing answers, the place of the main answer and the replay line are good. Four LOOK:
| Found | Repair for next time |
|---|---|
| "Raaz deck ke NEECHE" opens 1.2 s after "240 se ZERO" is answered | Put it on the same line: "... ZERO! Par itni taakat gayi kahan?" |
| "Chook gaya toh?" opens 1.1 s after "garmi" | "... garmi ban jaati hai. Agar hook ne pakda toh!" |
| No quiet place in 56 s | About one second with only wind and sea after the stop |
| 6 s after the last answer | Shorten the last line |
These are chances to improve, not proof of why anyone left. Only his retention curve shows that. The finished reel stays as it is.

## 10. Faults and cures
| Seen | Cure |
|---|---|
| People leave right after an answer | Open the next question one line earlier |
| "Is that all?" | The hook is bigger than the answer: lower the hook or find the deeper cause |
| Middle feels long | Add a clue that moves: number, wrong guess, part in motion |
| Confusing | More than three questions open: close one |
| Tiring | Same loud reward again and again: one quiet moment, another kind |
| Feels like a list | Questions do not come out of the answers: go back to the clever child |

## 11. What science says
| Claim | Strength | Source |
|---|---|---|
| Curious people learned the answers better, and reward areas were active **while they waited** | Small laboratory study with trivia questions | Gruber, Gelman, Ranganath, Neuron 2014, doi 10.1016/j.neuron.2014.08.060 |
| Dopamine cells answer most to rewards that are better than expected; to a fully expected reward they stay at rest | Strong, mostly animals and simple rewards | Schultz, Dialogues in Clinical Neuroscience 2016, PMC4826767 |
| In music, waiting for the peak and the peak itself both released dopamine, in different places | Small study with music people loved | Salimpoor and others, Nature Neuroscience 2011, doi 10.1038/nn.2726 |
| A reel with this loop gives viewers dopamine, or addicts them | **Not shown** | Do not say it |
So: waiting well matters, and surprise matters. The seconds in this guide are craft, not science. No loop promises views.

## 12. Never
"Dopamine addiction" as a claim or a goal. "Wait for the end". A question whose answer is not in the film. An answer that is not true, or smaller than its promise. False danger. Loops aimed at children. A hidden part 2; a named next part is fine when this film has already paid its own main question.

## 13. Checks
- [ ] `loop.py check` has no STOP, each LOOK has a reason
- [ ] `loop.py match` agrees with the attention plan
- [ ] A stranger, stopped at any second, can say what they are wondering
- [ ] A stranger can say the main answer in one sentence
- [ ] They feel "worth it", not "is that all?"
- [ ] Last words and first words make one sentence
- [ ] Checked again with the real voice
