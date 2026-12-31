# Stages 9–11: render, cover, subtitles, delivery

## 9. Render
1. Quick motion check first, at 540 × 960 and about 15 frames a second for the hook, the event and the loop.
2. `rm -rf fr video.mp4`, then `asm.py 1080 1920 4`, then `render.sh 540`. Repeat `render.sh` until it prints ALL DONE. It draws only missing frames. Allow 25–75 minutes on two cores.
3. Changed one shot? Delete only its frames and `video.mp4`, then run `render.sh` and `fin.sh` again. Changed only sound? Run `mix.py` and `fin.sh`; the picture is not encoded again.
4. `sheet.py` makes `sheet.jpg`. Its last two pictures are the first and last frame; they must match.
5. `fin.sh master.wav NAME.mp4` encodes once and levels the sound in two passes, aiming at −2 dB so the result stays under −1 dB.
6. `check_reel.py NAME.mp4` must be true for video, timing, audio, sync, loudness and peak.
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
2. If his computer is connected, save to `Reels/<date> <topic>/`:
   - `Final` the MP4
   - `Thumbnail` the covers
   - `Audio` voice, music, effects and master
   - `Script` script, sources, subtitles, post text, links
   - `Source` the project files
3. Files up to about 75 MB copy in one go. A 105 MB file timed out: split it, join it there, compare checksums.
4. Google Drive's connector takes about 7 MB a file and turns pictures into Google Docs unless `disableConversionToGoogleType` is true. Upload covers and text; the MP4 must go through his browser or be dragged in by him.
5. Offer posting once. Then stop.
