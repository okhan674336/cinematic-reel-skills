# 26. Before the making: topic, names, voice account, first second

Roles: researcher, audience analyst, script editor, AI voice operator, hook writer.

**General rule first: a perfect reel on a topic nobody looks for, or with a word nobody understands, is lost before the first render.**

## Contents
1 Why this guide exists, 2 Demand, 3 Crowding, 4 What to show him, 5 Names, 6 Voice account, 7 First second, 8 Checks

## 1. Why this guide exists
On 26 December 2026 the first idea offered was a metro line with a hidden hill. Nothing showed that people look for it, and the user had to ask for "some most searched topic across the social media platforms in my niche". Later he asked what the word "Cheetah" meant, and the voice take was refused because the priced account had 97 credits and needed 778. All three could have been seen before.

If the `growth` skill is available, it also judges the topic (its gate 1). Its newest channel numbers win over this guide.

## 2. Demand: measure, then propose
1. List 8 to 15 subjects that fit the channel: familiar machine, visible strange fact.
2. **Suggestions:** type each into YouTube and Google search for India and read what is completed. That shows the words people really use, not how many.
3. **Google Trends:** India, YouTube search, last 90 days, five subjects at a time, with **one subject kept in every group** so groups can be compared. Scores are relative, 0 to 100, never a number of people.
4. **Separate the meanings.** "Helicopter" also holds cartoons, toys and crash news. Read the related searches and say what part is not science.
5. **Is it a peak from bad news?** If people search because of a real accident, do not show, name or hint at it.
6. Instagram and Facebook do not publish search numbers. Say so. Never fill the gap with a guess.
No tool open? Say "demand not measured" beside the idea. Do not call it popular.

## 3. Crowding
Search YouTube for the topic in Hindi and Hinglish with "3D" and "Shorts". Note how many fresh ones there are, their views, and which question they all answer.
| Demand | Crowded | Do |
|---|---|---|
| High | No | Best choice |
| High | Yes | Only with a question nobody asked, for example why the pilot makes it fall |
| Low or unknown | No | Say honestly that few videos may also mean few viewers |
| Low | Yes | Leave it |

## 4. What to show him
One small table: topic, score, crowding, the strange fact. One recommended. One line on what could not be measured. Never promise views.

## 5. Names: clear at first hearing
A listener cannot look back. Before the script goes to him, list **every** name, short form, foreign word and number unit.
- Could the word mean something else in Hindi or daily life? Cheetah is an animal, Lama a monk, Raptor a bird, MCB nothing at all to many.
- If yes, the sentence itself says what it is, before or with the name: "Yahi helicopter India mein bhi bana. Naam? CHEETAH!" and the label on screen reads "HAL Cheetah helicopter".
- A person's name comes with who they are, or with what they did in the same line.
- A name that does nothing for the story is cut.
- Test: read only that line to someone who has not seen the script. What do they picture?

## 6. Voice account, before asking for the yes
1. Estimate the price without making anything.
2. Read the credits left **in the same account**. If two accounts are connected, look at both and name the one you mean.
3. Read the plan: is commercial use allowed, and is a credit line needed? A free plan was non-commercial by his notes of December 2026; check again.
4. Ask with all of it in one message: account, price, what is left after, licence. A yes for one account is not a yes for another.
5. One take. Then check every word by transcript. Claude cannot hear tone: name the two or three hardest words and ask him to listen to them.

## 7. First second: with a pass mark
Make two different first pictures as stills before the voice take, look at both at phone size, keep the stronger one. On the preview make the strip:
```bash
ffmpeg -v error -y -i preview.mp4 -vf "select='eq(n,0)+eq(n,15)+eq(n,30)+eq(n,60)+eq(n,90)',scale=360:-2,tile=5x1" -frames:v 1 opening.jpg
```
Nine points (30 fps). **All nine pass, or he is told plainly which one is weak and decides.** The first one can never fail.
1. Made for the full vertical frame. 2. One subject, about half the frame or more. 3. Bright and apart from the background. 4. Known at once, or clearly impossible. 5. Already moving at frame 0. 6. New view by 2 to 3 s. 7. One text, up to four words. 8. Question heard and seen by 3 s. 9. Works with no sound.

After posting, read "stayed to watch" on YouTube at 48 hours and 7 days: under 60% the opening failed, 60 to 70% usable, 70% or more good (starting levels from `growth`).

## 8. Checks
```bash
python3 scripts/gate.py new WORK
python3 scripts/gate.py check WORK/gates.csv script     # before he sees the script
python3 scripts/gate.py check WORK/gates.csv voice      # before anything is spent
```
