# Stage 12: posting, only when he asks

He names the places and the time. "Upload" means post it now unless he says draft or schedule. Read each page before acting, because menus change. If something stalls, look for a finished or scheduled post before trying again, so nothing goes out twice.

## Prepare the text
- **YouTube title**: the hook as a question, under about 70–100 characters, "11.ai" while the voice uses free credits, main search word included. Raptor: "Andar 3000°C Aag, Bahar BARF Kyun? 🚀 रॉकेट इंजन पिघलता क्यों नहीं? | SpaceX Raptor 3 | 11.ai".
- **Description or caption**, one version per platform:
  1. the hook in the first line, because only that shows
  2. two to four plain lines with the answer and two numbers
  3. one Hindi (Devanagari) search question
  4. one easy question for comments ("Window seat ya aisle?")
  5. on Instagram also save and share lines
  6. "3D animation, simplified illustration", then voice and music credits
- **Hashtags**: 3–5, specific first (#JetEngine #Aviation #ScienceInHindi).
- Save the text in his `Script` folder.

## Files
`social.py FINAL.mp4 UPDIR` makes a lighter copy of about 36 MB and cuts it into pieces for the browser tool. Run `check_reel.py UPDIR/upload.mp4`. For YouTube, use `social.py FINAL.mp4 UPDIR keep` to send the full-quality file.
If he can upload the file himself, that is quicker; do the settings while it processes.

## The browser
Use his own Chrome when connected, because he is signed in there: search the tools for `claude-in-chrome` before ever saying it is unavailable. List the tabs first, work in a new one, and never touch his other tabs. `assets/browser/upload.js` explains, in its first lines, how to pass a large file. He does passwords, codes and identity checks.

Text boxes on these sites ignore plain typing of long text. On YouTube, focus the box, select all, then `document.execCommand('insertText', false, text)`. On Meta, send a paste event to the focused box:
```js
const d=new DataTransfer(); d.setData('text/plain', text);
document.activeElement.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d,bubbles:true,cancelable:true}));
```
Read the box back afterwards and compare it with the prepared text.

## Facebook and Instagram together
He wants both done **at once from Facebook**, not separately on Instagram. Use Meta Business Suite → Create reel.
1. Post to the Facebook Page and the linked Instagram account. Check both names.
2. Give it the video. Wait for the upload and the copyright check: "No issues found".
3. Cover: upload the cover file for both.
4. Turn on "customise for each platform" and enter the two captions.
5. Facebook: up to five search tags. Check each after adding; "aviation" became "Business Aviation & Private Jets" and was removed.
6. Hindi subtitles: the `.hi_IN.srt` file. On a scheduled post they may not carry over (the jet reel lost them), so check after it is live and upload them again if needed. Remixing allowed. Share to story if he likes.
7. Leave off: audio optimisation (it strips engine sound and music), poll, playlist, boost.
8. Schedule or publish. Confirm the date, time and **time zone**. 7 pm usually beats 5 am, so say so once, then follow him.
9. Open the Scheduled list. Both rows must show the right time and Public.
10. Instagram's AI label is not offered here. Turn it on after the reel is live: open the reel → ⋯ → Edit → AI label.

## YouTube
Studio → Create → Upload videos. Then:
- title, description; related video (a similar Short)
- playlist only if he uses them; not made for kids
- Show more → AI use: Yes; tags up to 500 characters; language Hindi; category Education; subtitles file
- frame or thumbnail if the page offers it (Shorts covers are chosen in the phone app)
- checks page: wait for "No issues found"; then Public or Schedule
- never press Escape in the upload window; it closes it. The draft can be reopened from Content.
- after saving, open Details again and confirm every field

## After it is live
Offer a check a few hours later and set it with a scheduled message in the same chat if he agrees or already asked for after-upload work.
1. Open each public link. Confirm it plays, exactly one copy, right cover, caption and subtitles.
2. Turn on Instagram's AI label.
3. Save the links in his `Script` folder and send them to him.
4. Suggest he answers comments in the first hours, pins a good question and shares to stories. 

## Log the results
This is how the next reel gets better. Read the numbers at about 6 hours, 24 hours and 7 days, with his agreement to look, and add one row for each platform:
```bash
PY S/scripts/results.py add --reel "Jet engine blade-off" --platform instagram --hours 24 --length 56.4 --views 1000 --avg-seconds 30 --saves 9 --shares 4 --drop "3 s: 70%, 20 s: 45%" --hook "Jet engine ka BLADE..."
```
- Type only what the platform shows. Leave out anything it does not show; never guess a number.
- `--drop` is the retention curve in words: where people leave. It is the most useful line, because it points at a shot. Match those seconds with `marks.py` and tell him which line lost people.
- The log is `Reels/Results/results.csv` in the home folder, which opens in Excel. It starts with one made-up example row; delete it.
