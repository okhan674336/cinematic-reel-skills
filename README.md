# Cinematic Reel Skills

Twelve skills for Claude that plan, write, build and check short films and vertical reels. They cover the whole job: topic, research, script, 3D scenes written in code, camera, sound, rendering, cover, final checks and posting.

They were made while producing real science and engineering reels, so most rules come from something that went wrong once and was fixed. Many examples are in Hinglish (Hindi in Roman letters) with English instructions.

![Contact sheet of the submarine example](skills/engine2/assets/example-submarine/contact_sheet.jpg)

## The skills

| Skill | What it does | Contains |
|---|---|---|
| [`god3-2-1`](skills/god3-2-1) | Newest film crew: directs and checks everything, from idea to finished film | 32 guides, 23 realism files, 28 tools |
| [`god3-2`](skills/god3-2) | Same crew, with a visual command department, anatomy and physics by world | Guides and tools |
| [`god3-1`](skills/god3-1) | Adds a story loop check for scripts and calmer camera moves | Guides and tools |
| [`god3`](skills/god3) | Adds camera choreography, transitions inside the scene, and originality checks | Guides and tools |
| [`god`](skills/god) | The first version: crew roles, film rules, realism library, colour grading | Guides and tools |
| [`engine2`](skills/engine2) | Builds a 3D machine reel in code | Four example projects |
| [`engine`](skills/engine) | First version of the machine reel builder | Three example projects |
| [`code-reel`](skills/code-reel) | One 3D reel from code, step by step | One example project |
| [`cinematic-reel`](skills/cinematic-reel) | Science reels with simulations and strong direction | One example project |
| [`science-short`](skills/science-short) | Science Shorts from script to upload text | Two templates |
| [`map-documentary`](skills/map-documentary) | Method for long history films told with maps | Method only, no engine |
| [`growth`](skills/growth) | Judges topic, first 3 seconds, upload and results | Checklists |

**Where to start:** `god3-2-1` to direct and check, `engine2` to build. The older versions are kept because some people prefer a smaller one.

## Install

Copy the folders you want into your skills folder:

```bash
git clone https://github.com/okhan674336/cinematic-reel-skills.git
mkdir -p ~/.claude/skills
cp -r cinematic-reel-skills/skills/god3-2-1 cinematic-reel-skills/skills/engine2 ~/.claude/skills/
```

In the Claude app, zip one skill folder and upload it as a skill, if your plan allows that.

Then ask for what you want, for example: *"Use engine2 to make a reel about how a ship's anchor holds."*

## Use the tools without Claude

The scripts are plain Python and run on their own:

```bash
cd skills/god3-2-1
python3 scripts/lib.py material "car paint"        # measured colour, roughness, IOR
python3 scripts/nature.py fall 1.5 --on moon       # how long a fall takes on the Moon
python3 scripts/rules.py find voice                # film rules about voice
python3 scripts/render.py demo look.png --size 270x338 --spp 8    # small path tracer, needs a C compiler
```

## What you need

- Python 3 and FFmpeg for most tools
- Node and Chromium (through Playwright) for the 3D reels
- A graphics chip helps a lot; without one, a full render can take an hour or more
- A voice service for narration. The guides use ElevenLabs; check its price and licence yourself

## Good to know

- The skills speak of "the user" as "he", because they were written for one person.
- The percentages in `growth` are starting targets from a small sample, not laws. No skill here can promise views.
- The skills ask before spending money or posting anything. Please keep it that way in changes.
- Product and company names in the examples belong to their owners. This project is not connected with any of them, or with Anthropic.

## Contributing

Corrections, new examples and translations are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

[MIT](LICENSE) for the work in this repository. Bundled fonts and data keep their own licences: see [THIRD_PARTY.md](THIRD_PARTY.md).
