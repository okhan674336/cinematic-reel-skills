# 27. Posting, step by step

Roles: channel manager, quality controller. Written from posting the helicopter reel on 26 December 2026. Websites change: look at the page in front of you, and trust it over this text.

**General rule first: "posted" means that reel, cover and label were seen on the live page of each platform. Not that a button was pressed.**

## Contents
1 Before, 2 Who does what, 3 YouTube, 4 Facebook, 5 Instagram, 6 Stories, 7 After, 8 When something is wrong, 9 Checks, 10 Text, voice credit, files: learned from the train reel

## 1. Before
- His clear yes, with the platforms, and public or scheduled. Show title and text first, unless he leaves them to you.
- Ready in one folder: final file, `cover.jpg`, `.srt`, `post_text.md`. `gate.py check gates.csv final` is open.
- He has watched and **heard** the whole final file. Nobody else in this crew can hear.
- Tell him at the start, in one message, everything he will have to do himself.
- Which browser? He signs in himself. If he says "my browser", use his Chrome.

## 2. Who does what
| The user | Claude |
|---|---|
| Signs in, types codes | Title, text, hashtags, language |
| **Picks the video file.** The browser tools take at most 10 MB, a reel is 60 to 100 MB | Cover and subtitles (small files) |
| Says yes | AI label, audience, settings, Post, checking, links |

Ask for the file **in the first message**, with the full path in a copy box, and offer to show the file in its folder so he can drag it. Never shrink the reel below 10 MB to avoid this step. When he wrote "why are you not uploading in facebook", the reason was that this had not been clear enough.

## 3. YouTube
Title, description, cover, Hindi subtitles, not made for kids, AI use yes, Hindi, Education, one related video, no playlist. Wait for the upload **and** the copyright check, then publish. Open the Short.

## 4. Facebook
Audience public, AI label on, boost off, caption in, subtitles in.
**Cover, the step that failed:** the cover was chosen while the video was still uploading, and the live reel showed the plain first frame. Afterwards four of Facebook's web editors were opened and none could change it.
1. Wait until the video has finished uploading.
2. Add the cover. Wait until its picture shows **and** Next or Post is active again.
3. Go one step forward and back, or look at the preview. Is the cover still there?
4. Only then Post.
Meta Business Suite kept the cover for the Instagram reel that day. It has not yet been tried for a Facebook cover, so check there too.
Facebook may refuse a web address in the caption when the page has "0 links left". Then write "Voice: ElevenLabs".
If it offers "Always share posts" to Instagram, choose this post only, unless he wants it for all.

## 5. Instagram
Sharing from Facebook was switched on, and the reel **never arrived**. So:
1. After the Facebook post, open the Instagram profile grid. Look again after about five minutes.
2. Not there? Post it on its own with Meta Business Suite, Instagram only. He picks the video file once more. Cover as in section 4.
3. That form had no AI label. Open the live reel on Instagram, Edit, switch on "Add AI label", Done. Reload and see that label, caption and cover are all there.
4. The cover is cut at top and bottom in the grid. Look at it there.
Better: tell him before the start that he may need to pick the file a second time.

## 6. Stories
Ask once, together with the posting yes: "also to stories?" Sharing the **reel** itself is what he means; a cover picture alone was not enough for him.
- Facebook: open the live reel, Share, Your story. "Reshare to story" in Business Suite gave no sign and no story appeared.
- Instagram: share the reel to the story if the site offers it, otherwise he does it on his phone in a few seconds. Say which.
- Open the story and look. It ends after 24 hours.

## 7. After
- Open every post. Table for him: platform, link, cover seen, label seen, story.
- Write links and date into `post_text.md` and the plan. One line in memory: topic made, where posted.
- Close the tabs you opened.
- Look at numbers at 48 hours and 7 days, not before.

## 8. When something is wrong
- Say it before he finds it. He had to point out the missing cover himself, twice.
- A fault on a live post: look for a repair on the web, then on the phone app. Deleting and posting again loses the views and needs his clear yes; one repost on YouTube can look like spam.
- Never write "live on all" while one platform is still "arriving".

## 9. Checks
```bash
python3 scripts/gate.py check WORK/gates.csv post     # before Post
python3 scripts/gate.py check WORK/gates.csv live     # before telling him it is done
```

## 10. Text, voice credit, files: learned from the train reel
- **Voice credit in the title.** The help page of ElevenLabs, read on 27 December 2026, says that sound made on the free plan is not for commercial use and that the title must include "elevenlabs.io" or "11.ai". So: YouTube title, and the first line on Facebook and Instagram. Read the page again each time: https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform
- If his channel earns money, a free-plan voice does not fit. Tell him before he posts; it is his decision.
- **The post text is part of the film.** Check each fact again. "The motor runs backwards" sounded nice and was wrong.
- Say in the description what was simplified, and the honest limit of the claim. Here: over the whole trip the loaded train still uses more than it gives back.
- Open every link. A page that refuses the script may still open for people: look in a browser before removing it.
- Two files: the big one to post, the phone copy only to watch. Say which is which, with the full path.
- A yes to the film is not a yes to post. A yes to one platform is not a yes to the others.
