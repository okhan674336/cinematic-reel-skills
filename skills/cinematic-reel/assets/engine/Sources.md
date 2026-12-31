# Gol Gumbaz: phusphusahat 38 metre door kaise sunai deti hai?

Research and checks: 23 December 2026

## Facts used

| Line in the reel | Basis |
| --- | --- |
| Whisper heard 38 metres away | Inner dome diameter 37.9 m (ASI figure, reported by India Today, 13 December 2026). Raman (1922) quotes Henry Cousens: whispers carry from side to side, 124 ft 5 in inner diameter |
| 370 years old | Work stopped when Sultan Mohammed Adil Shah died in 1656. 2026 − 1656 = 370 |
| 1,400 times weaker in an open field | Calculation. Spherical spreading: intensity at 38 m against 1 m is 1/38² = 1/1,444. Ignores ground, wind and air absorption |
| Sound hugs the wall | Lord Rayleigh's explanation. Raman (1922) says the wave travels round the gallery again and again, not as an ordinary echo |
| Block in the middle: no effect. Two-inch strip at the wall: sound stops | Rayleigh's bent zinc strip (2 ft wide, 12 ft long), bird-call whistle and sensitive flame |
| A clap returns ten times | ASI: "a ten-fold echo can be obtained". Cousens, quoted by Raman, says about ten. Popular counts vary from 7 to 12 |
| C. V. Raman wrote a paper in 1922 | "On Whispering Galleries", Bull. Indian Assoc. Cultiv. Sci. 7, 159-172. He described Gol Gumbaz from Cousens and had not visited it |
| No record that it was planned | Reported by India Today. The reel says no record is found. It does not say it was definitely an accident |

## Links

- Raman 1922: https://dspace.rri.res.in/server/api/core/bitstreams/edc9cab1-95f2-43cb-b264-6e1743f9b6a5/content
- Rayleigh's experiment described, with history: https://arxiv.org/abs/1708.05500
- Royal Society paper, 1922, same kind of model: https://royalsocietypublishing.org/doi/10.1098/rspa.1922.0007
- Article of 13 December 2026 (syndicated copy read): https://khanlist.com/story/gol-gumbaz-the-tomb-where-a-whisper-crosses-38-metres-and-a-0ffb1651
- Gol Gumbaz dimensions: https://en.wikipedia.org/wiki/Gol_Gumbaz
- Photos viewed for proportions, not used in the video: Wikimedia Commons, "Gol Gumbaz, Bijapur 1.jpg", "Adil Shah's Tomb, Inside Gol Gumbaz", "Minar, Gol Gumbaz"

## Simulation (own code, sim/wave.c)

2D wave equation with rigid walls. Dome: 37.9 m circle, 900 Hz burst. Lab strip: 3.66 m semicircle, 2 cm wave.
Energy reaching the far end: open strip 100%, block across the middle 99.2%, two-inch lath on the wall 7.5%.
It is a simplified flat model. It shows the principle and is not a survey of the building.

## Illustrated, not documentary

The building, lab, flame, people and page are 3D illustrations in code. Wave motion is shown in slow motion and colour. The construction shot is an imagined timelapse. The page shows the real title, author, journal and year with unreadable filler lines.

## Sound

Voice: ElevenLabs, Aaditya - Rich, Deep and Suspenseful, eleven_v4, one take. The connected workspace is on the free plan. Check its commercial-use and attribution rules before monetised use.
Music: Beethoven, Piano Sonata No. 14, first movement (1802, public domain), new programmed performance. Effects synthesized. Echo spacing 0.2217 s = 76 m / 343 m/s.
