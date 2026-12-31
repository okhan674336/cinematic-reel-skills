# Stages 9–11: render, cover, subtitles, delivery

## 9. Render
1. Run `pw.py` to see who draws. On the graphics chip go straight to full size (about 5 minutes). On the processor, make a quick motion check first, at 540 × 960 and about 15 frames a second for the hook, the event and the loop.
2. `asm.py 1080 1920 4`, then `render.py 540` (the number is how many seconds it may run). Repeat until it prints ALL DONE, which it does only after counting every frame. It draws only missing frames and starts a crashed worker again. On the processor allow 25–75 minutes on two cores, more for a scene with people and film light. Where a long background job survives, `render.py 7200` in the background is simpler.
3. Changed one shot? Run `asm.py 1080 1920 4`, then `render.py --redo FROM TO` with that shot's start and end in seconds, then `finish.py`. If the film changed and you forget, `render.py` stops and asks, so old and new pictures never mix. Changed everything? `render.py --fresh`. Changed only sound? Run `finish.py`; the picture is not encoded again.
4. `framecheck.py` tests every frame and makes the pictures you must look at: `opening.jpg`, `closing.jpg` and `review_*.jpg` (start, middle and end of every shot). A "look" line is a jump away from any cut: a planned flash, or a fault. Zoom into anything odd at full size. `sheet.py` still makes one small sheet of everything.
5. `finish.py voice.mp3 NAME.mp4` checks the trims and the text, mixes, measures how clear the voice is, joins picture and sound, and checks the finished file. It stops at the first problem and names it.
6. The same steps can be run alone: `mix.py voice.mp3`, `fin.py master.wav NAME.mp4`, `check_reel.py NAME.mp4`. The last must be true for video, timing, audio, sync, loudness and peak.
7. Look for black or frozen parts:
   ```bash
   ffmpeg -hide_banner -i NAME.mp4 -vf "blackdetect=d=0.1,freezedetect=n=0.001:d=0.5" -an -f null - 2>&1 | grep -E "black_start|freeze_start"
   ```

## 10. Cover and subtitles
1. Try three or four moments. Pick one strong subject caught in the act: half fire and half ice, or the orange blade leaving the fan.
2. `cover.py SECONDS "WHITE LINE," "YELLOW LINE?" ["badge"]`. White line first, larger yellow line second, lower fifth free of text.
3. Look at `cover_small.jpg` (phone size) and `cover_grid.jpg` (what the Instagram profile shows). The title must survive both. `--high` puts the title higher and is only for places that never crop.
4. `srt.py NAME.hi_IN.srt` writes the Hindi subtitles. The `.hi_IN` part is what tells Facebook the language.

## 11. Deliver
1. Send the MP4 and cover together with length, hook, loudness, what is approximate and what was not checked.
2. If the reel was made on his computer, or it is connected, save to `Reels/<date> <topic>/`:
   - `Final` the MP4
   - `Thumbnail` the covers
   - `Audio` voice, music, effects and master
   - `Script` script, sources, subtitles, post text, links
   - `Source` the project files
3. Anything over 30 MB does not reach his phone. `social.py FINAL.mp4 phone.mp4 phone` makes a copy that does; say it is only for watching.
4. Files up to about 75 MB copy in one go. A 105 MB file timed out: split it, join it there, compare checksums.
5. Google Drive's connector takes about 7 MB a file and turns pictures into Google Docs unless `disableConversionToGoogleType` is true. Upload covers and text; the MP4 must go through his browser or be dragged in by him.
6. Offer posting once. Then stop.
