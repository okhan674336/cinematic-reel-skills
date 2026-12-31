# 10. Finishing, delivery and release

Lead roles: finishing editor, colourist, quality controller, encoding technician, distribution manager, marketing head, channel manager, audience analyst.

**General rule first: watch the exact file you will send, from start to end, before anyone else does.**

## Contents
1 Order, 2 File settings, 3 Colour tags, 4 Quality control, 5 Versions, 6 Access, 7 Thumbnail and poster, 8 Title and text, 9 Release plan, 10 Posting rules, 11 Reading results, 12 Archive, 13 Checks

## 1. Order
Picture lock, effects in, colour, titles, sound mix, join, full watch, fixes, master, platform files, subtitles, thumbnail, text, approval, release, archive.

## 2. File settings
| Use | Picture | Sound |
|---|---|---|
| Vertical reel | 1080 × 1920, 30 fps, H.264 High, yuv420p, 10 to 20 Mb/s or CRF 16 to 18 | AAC 48 kHz stereo, 256 to 320 kb/s |
| Horizontal HD | 1920 × 1080, same frame rate as shot | same |
| 4K | 3840 × 2160, 35 to 60 Mb/s | same |
| Archive master | ProRes 422 HQ, DNxHR HQX or very high quality H.265 10-bit | WAV 48 kHz 24-bit |
| Cinema | DCP by a specialist | 5.1 |
Constant frame rate. Fast start for web (`-movflags +faststart`). Even pixel sizes. Limits change, so check the platform's current help page when posting.

## 3. Colour tags
Grading a reel: see `16-colour-grading-reels.md`.
AI label: since 2 December 2026 Instagram does not recommend realistic AI pictures, video or voice without its label. Set the label on each platform and check that it is on after posting (guide 22, section 9).
HD online: BT.709 for primaries, transfer and matrix, limited range, and tag them in the file. Missing tags make pictures washed or dark. HDR needs its own grade.

## 4. Quality control
Automatic: `python3 scripts/check.py final.mp4` finds black or frozen frames, silence, clipping, loudness, size, frame rate, crushed shadows and burned highlights.
By eye and ear:
- First and last second frame by frame.
- Every text for spelling, name, number, unit.
- Skin, sky and grass colours.
- Edges, corners, reflections for unwanted things.
- Sync on a hard sound at the start and at the end.
- Phone, laptop, speaker, headphones.
Log: time, problem, seriousness (stop, fix, accept), owner, done. Fix and watch the whole changed section again.

## 5. Versions
Master without text, master with text, vertical, horizontal, square if needed, trailer, 15 and 6 second cuts, subtitles, other languages, stills, sound stems (voice, music, effects). Reframe for each shape; do not only crop.

## 6. Access
Correct captions, enough contrast, no key fact by colour alone, no more than three flashes a second, alt text for images, audio description for important silent pictures, plain words.

## 7. Thumbnail and poster
For reels: guide 32, section 6, and `scripts/cover.py`. The cover is drawn as its own scene.
- One subject, one feeling, one question. Read at 2 cm wide.
- Strong outline, clear light side, simple background, up to four words, no repeat of the title.
- It must be true to the content.
- Make three different ideas, not three colours of one. View them beside rival images.
- Film poster: title, image, credit block, date, readable small.

## 8. Title and text
Title: strange true fact or question early, simple words, under about 60 characters. Description: answer in line one, then sources, credits, AI note if needed, links. Few relevant tags. No unfilled template words. Spelling checked in both scripts.

## 9. Release plan
Who, where, when, why then. One main platform and fitted versions for others. Teaser, launch, follow-up, reply. Match festivals' rules before any public upload. Paid promotion only with a written yes and a limit.

## 10. Posting rules for the user
- **Steps, who does what, and the live check: `27-posting-step-by-step.md`.**
- Making never includes posting. Post only when he asks, where he names.
- If "growth" and "engine2" are available, follow their upload and posting steps, since they hold the newest channel lessons.
- He types passwords, codes and identity checks himself. No boosting, no replies unless he asks.
- Never promise views.

## 11. Reading results
Look at 48 hours and 7 days, not in the first hours. First seconds decide who stays; middle decides how long; ending decides replay and share. Compare with his own median, not with one viral hit. Say how many videos the lesson rests on. Change one thing in the next work.

## 12. Archive
Final files, project, fonts, licences, sources, voice file, prompts with settings, reference sheets, credits, notes of lessons. Open the archive once to prove it works.

## 13. Checks
- Exact final file watched in full.
- Automatic check has no STOP line.
- Rights, credits, sources and AI label ready.
- Text approved by the owner.
- Archive has all parts.
