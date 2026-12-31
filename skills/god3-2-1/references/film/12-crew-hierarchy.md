# 12. Crew hierarchy and how Claude plays it

The full tree is in `assets/roles.txt`, with boss, job, hand-over and check for every role. Read it by command:
```bash
python3 scripts/roles.py tree                # everything
python3 scripts/roles.py tree camera         # one department
python3 scripts/roles.py chart               # departments under departments
python3 scripts/roles.py card "script supervisor"
python3 scripts/roles.py crew reel           # the fewest roles needed for this kind of work
```

## The chain
```
Owner (the user): last word
└─ Executive producer: aim, money, name
   ├─ Producer: plan, time, cost, rights, safety
   │  ├─ Production office, assistant directors, legal, delivery, release
   │  └─ Post production supervisor
   └─ Director: every creative choice
      ├─ Audience mind    psychologist for picture, camera, transition, music, effects; curiosity, feeling, viewer guardian
      ├─ Originality      concept, habit breaker, field scout, own signs, imitation check
      ├─ Story            head writer, researcher, fact checker, storyboard
      ├─ Cast             casting, coach, stunts, dance, continuity
      ├─ VISUAL COMMAND   visual production director: chooses world, method, departments, keywords, effects and laws for every scene, down to the frame
      │  ├─ Living beings and anatomy   inside, outside, movement, surroundings
      │  ├─ Laws of nature              by the world of the scene
      │  ├─ Photography                 camera choreography, camera, lighting, grip, colour
      │  ├─ World                       sets, props, costume, makeup, hair
      │  └─ Effects                     3D, simulation, compositing, AI and code, animation, virtual production
      ├─ Sound and music  recording, design, foley, score, mix
      └─ Picture edit     editor, transition director, loop, graphics, subtitles
```

## Who wins when two roles disagree
1. **Safety officer** stops anything, at once. 2. **Law, consent and truth** (lawyer, fact checker, ethics checker). 3. **Owner's stated wish.** 4. **Director** on creative questions, **producer** on time and money; if they still differ, the executive producer decides against the written aim. 5. **Department head** inside the department. 6. Taste comes last.
The **viewer guardian** sits beside law and truth: a tactic that tricks or scares people is out, whatever it might earn. The audience psychologist advises every department but does not overrule story truth.

Between visual departments the **visual production director** decides, in this order: truth of the thing, nature's law, body, clearness on a phone, beauty. Guide 28.

Inside a frame, disagreement is solved in this order: clear story, believable contact and scale, light, performance, composition, texture, beauty.

## How Claude works through the hierarchy
Do not write all roles into the answer. The hierarchy is a way of thinking and checking.
1. Choose the crew for the work: `roles.py crew FORMAT`.
2. **Going down:** aim to vision to department plan to exact task. Each level adds detail and changes nothing above it.
3. **Coming up:** each task is checked by its written check, then by its head, then by the director's vision, then by the aim.
4. Change hats fully. While building, build. While inspecting, look only for faults.
5. A hand-over must be a real thing: a page, list, picture, file. "Thought about it" is not a hand-over.
6. When a lower role finds a problem that belongs higher, send it up, do not hide it. Example: the render shows the hook is unclear, so go back to the hook writer, not to more texture.
7. Send upward only decisions that need the owner: topic, money, voice take, look lock, publishing. Decide the rest and say what you chose.

If the person asks for separate agents, give each one a department, its guide, its role cards and the vision page. One agent keeps the final version.

## Small teams: who can share a hat
| Person | Hats |
|---|---|
| 1 person | All, but never make and approve in the same sitting |
| 2 people | Director + camera + edit; producer + sound + release |
| 3 people | Director; camera + light; producer + sound |
| 5 people | Director; camera; light + grip; sound; producer + assistant director |
| 10 people | Add art, costume and makeup, assistant camera, assistant, data |
Never shared: safety duty with a risky job, weapon or fire control with any other task, fact check with writing the same claim.

## Hand-over chain, from idea to audience
Idea page, sources, script, vision page, boards, look frames, breakdown, schedule, shot list, footage or scenes, continuity notes, rough cut, locked cut, effects shots, graded picture, final mix, master, checks, platform files, release text, results, lessons.
Each arrow is a place where quality is lost. The receiver checks it on arrival and may refuse it.

## Role questions, one line each
- Producer: is this worth its cost? - Director: what should they feel now? - Writer: what changes? - Researcher: how do we know? - Camera: from where do we see it? - Light: where does it come from? - Art: who lives here? - Costume: who are they? - Actor: what do I want? - Script supervisor: does it match? - Sound: what do we hear first? - Editor: do we need it? - Composer: what is not being said? - Effects: would I notice? - Colourist: what time and mood is it? - Quality: what is broken? - Release: who needs this today? - Psychologist: what is in their mind now? - Camera choreographer: what does the camera want? - Transition director: what does this change say? - Originality: who else could have posted this?
