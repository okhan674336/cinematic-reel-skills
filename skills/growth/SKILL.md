---
name: "growth"
description: "Growth and quality check for a short vertical reel. Use when the user says \"growth\" or \"/growth\", or alongside engine2, engine, code-reel, cinematic-reel or science-short when choosing a topic, checking the first 3 seconds, uploading, reviewing results, or asking why views are low."
---

# Growth: the quality check for short reels

The production skills (engine2, engine, code-reel, cinematic-reel, science-short) make the reel. This skill decides whether the topic, opening and upload are good enough, and learns from the result.

Use it at four gates:

| Gate | When | Question |
|---|---|---|
| 1. Topic | Before the script | Is this worth a reel? |
| 2. Opening | On stills before the voice take, and again on the finished file | Will a stranger stop in the first second? |
| 3. Upload | When the user asks to post | Is it set up correctly, everywhere? |
| 4. Review | 48 hours and 7 days after posting | What does the next reel change? |

Talk in short, plain English. Show the gate result as a small table: check, pass or fail, fix.

Everything in the production skills still stands: one voice take, honest claims, approval stops, posting only when asked.

**About the numbers here.** The percentages are starting targets from one small set of Shorts. Treat them as hints, not laws, and replace them with the user's own numbers as soon as there are ten reels to compare.

"Stayed to watch" (the share who did not swipe away) usually follows views more closely than average percentage viewed. So the opening gets the most care.

## Gate 1: topic

Good lanes for this method:

| Lane | What works |
|---|---|
| A. Machine cut open in 3D | A strange true fact you can see: fire inside and frost outside, a blade broken on purpose |
| B. Dated sky event | Something the audience can see soon. Post 2 to 9 days before the date |
| C. Now and then | A familiar local thing with an impossible twist |

The topic must pass all five:
1. A person who knows no science recognises the main object in one second.
2. The strange fact can be **shown** in the first frame, not only said.
3. The question fits in under ten words.
4. The channel has not explained this mechanism before. Check the live list.
5. The facts have solid sources.

If the user names a topic that fails, say which check fails in one line, offer a stronger angle on the same topic, then follow their choice.

## Gate 2: the first 3 seconds

This is the most important gate. Make a strip of the opening at 0, 0.5, 1, 2 and 3 seconds and look at it:

```bash
ffmpeg -v error -y -i reel.mp4 -vf "select='eq(n,0)+eq(n,15)+eq(n,30)+eq(n,60)+eq(n,90)',scale=360:-2,tile=5x1" -frames:v 1 opening.jpg
```

The frame numbers are for 30 fps. Before the voice take, use still frames from the preview at the same times. Fixing the opening is cheap then and expensive after the full render.

### Openings compared

| Kind | First 3 seconds |
|---|---|
| Strong | The machine fills the frame in daylight, flame already on, camera pushing in, hard cut to the opposite at 3 s, one short caption |
| Strong | A vehicle everyone knows drives at the camera, and the impossible part appears by 2 s |
| Strong | One large bright object in the centre with a puzzling number on it. Little motion, but the puzzle is instant |
| Weak | A small unfamiliar machine low in a dark brown frame, slow drift, question not asked by 3 s |
| Weak | Dark empty scene, no subject, three texts competing |
| Weak | Poster title and then a caption repeating it, nothing for scale |
| Weak | Horizontal clip pasted into a vertical frame |

### Pass or fix

| Check | Pass | Fix if it fails |
|---|---|---|
| Full vertical picture | Made for 9:16, no bars, no pasted horizontal clip | Rebuild the shot. **Never publish it as it is** |
| One big subject | Fills roughly half the frame or more, clear at thumb size | Move the camera in, remove other objects |
| Bright and separate | Subject stands out from the background | Daylight or a strong rim light. Avoid dark brown and grey |
| Known at once | A stranger can name it, or it shows something clearly impossible | Start on the familiar part, or add a person or vehicle for scale |
| Already happening | Action or camera is moving at frame 0 | Start later in the action |
| New view by 2 to 3 s | A cut, a reveal or a big change | Bring the reveal forward |
| One text at a time | One caption, up to four words | Delete the second text and any repeat |
| Question lands by 3 s | The strange fact is said and seen | Shorten the hook. No scene-setting first |
| Works on mute | The picture alone makes you ask "how?" | Change the first shot |

The first check is a hard stop. If any other fails, fix it before the voice take, or say plainly what is weak and let the user decide.

Make two different first shots as stills whenever the choice is not obvious, look at both at phone size, and use the stronger one.

### The rest of the reel

- Aim for 70% or more average percentage viewed.
- A high hold cannot rescue a weak opening.
- Give something new every 2 to 3 seconds: angle, scale, number or question.
- End as soon as the answer lands, on a half sentence that runs into the hook. No goodbye, no spoken "subscribe".
- If the story is finished at 40 seconds, stop at 40. Length is not a goal.

## Gate 3: upload

Only when the user asks, only where they name. Show the title and description first unless they are already approved.

After any post, check whether a platform is missing and say so.

| Setting | Value |
|---|---|
| Title | The hook as a question, strange fact in the first 40 characters, and any credit the voice plan requires |
| Description | Answer in the first line, then sources and credits. No unfilled template text such as [Title] or [link] |
| Audience | Set truthfully; "not made for kids" only when that is accurate |
| AI use | Label it where the platform asks |
| Language, category | The language spoken, Education |
| Related video | A strong Short or long video on a close topic |

- Do not delete a weak Short and upload it again; it can look like spam. Make a better one with a new angle.
- Never buy views.
- One Short a day at most. Never fill a day with extra uploads.

## Gate 4: review

**Do not judge a Short on its first day.** Some are flat for half a day and then climb. Read the numbers at 48 hours and at 7 days, with the user's agreement to look.

Read: views, stayed to watch, average percentage viewed, average view duration, subscribers, and the retention curve.

| What you see | What it means | Next reel |
|---|---|---|
| Stayed under 60% | The opening failed | Change the first shot. Leave the script alone |
| Stayed 60 to 70% | Usable opening | Test a stronger first frame |
| Stayed 70% or more, viewed under 55% | Good opening, slow middle | Find the second where the curve drops, and cut or speed up that line |
| Both high, few views | Often just early | Wait for day 7, then look at topic size |
| Both high, many views | A winner | Make two or three more with the same kind of opening and a **new** mechanism |
| Strong on one platform, weak on another | Normal gap, or a weak opening there | Compare stayed to watch before blaming the platform |
| Many views, few subscribers | People do not know what the channel repeats | Stay in the chosen lanes |

**Log it.** Add one row per platform to a results file. If engine2 is available, use its `scripts/results.py add`. Type only numbers the platform shows. Never guess one.

Before choosing the next topic, read the log and say in one or two lines what it suggests and how few reels that rests on. After every 10 reels, compare the medians. Keep what rose and drop the weakest format.

## Honesty

- Never promise views or say a reel will go viral.
- Never fake a danger, number, footage or reaction to win the first second.
- Say what could not be checked.
- When a new reel proves a rule here wrong, say so and offer to update this skill.
