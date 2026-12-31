# SEO pattern (Hindi science Shorts)

The audience searches in three ways at once: Roman Hinglish with loose spellings ("jahaj pani me kyu nahi dubta"), Devanagari Hindi ("जहाज पानी में क्यों नहीं डूबता"), and English textbook terms ("archimedes principle", "why ships float"). Every field covers all three.

## Title (max 100 chars, aim 70-95)
`<Hinglish question as said in the Short> <1 emoji> <same question in Devanagari> | <English textbook keyword>`

Examples:
- `Lohe Ka Jahaaz Doobta Kyun Nahi? 🚢 जहाज़ पानी में क्यों नहीं डूबता? | Archimedes Principle`
- `Taare Timtimaate Kyun Hain, Par Grah Nahi? 🤯 तारे क्यों टिमटिमाते हैं? | Atmospheric Refraction`
- `Toota Tara Asal Mein TARA Nahi! 😱 Geminids Meteor Shower 2026 | टूटता तारा क्या है?` (event Shorts put the event + year in the keyword slot)

## Description (aim 900-1,200 chars)
1. **Line 1 (shows in search):** the question in Devanagari + the answer in Hinglish, naming the concept in Hindi and English (e.g. "Buoyancy, Upthrust / उत्प्लावन बल").
2. `Is Short mein jaaniye:` and 4 bullets, one per beat of the script, each with a searchable noun (INS Vikrant, Titanic, density…).
3. The home test line with 🧪 (copy the CTA line from the script).
4. One line repeating the concept names in English ("Science ka favourite sawaal (Archimedes' Principle, Buoyancy, Density) — ab 60 second mein samjho!").
5. Channel block:
   ```
   <your tagline>
   🔔 Subscribe karo: <your channel>
   📺 <your playlist, if any>
   ```
6. `Facts:` 2-3 sources you actually used (site names, no links needed).
7. `Voiceover: ElevenLabs (elevenlabs.io)`: always include this. The free ElevenLabs plan requires attribution and is non-commercial; tell the user that before the channel is monetised.
8. 5-7 hashtags on the last line: topic hashtag in Hinglish CamelCase, the concept, `#ScienceInHindi`, one proper noun, `#Shorts`. YouTube shows the first 3 above the title.

## Tags (15-20, under 500 chars; run scripts/check_meta.py)
In this order: 3 Hinglish spellings of the question → the Devanagari question → 2 English questions → concept "in hindi" + Devanagari concept → 2-4 concept/proper-noun tags → `science in hindi`, `physics in hindi` (or space/engineering) → a "science experiment at home"-type tag when there is a home test → your channel name.

## Studio fields (same every time)
- Playlist: yours, if you use them. Adding a second playlist in the upload dialog can fail to save: add it afterwards from the video's edit page.
- Audience: No, it's not made for kids.
- Show more → Altered or synthetic content: **Yes** (AI voice + AI thumbnail).
- Paid promotion: No. Remixing: allowed.
- Tags: paste comma-separated with a trailing comma.
- Video language and caption language: **Hindi**. Category: **Education**.
- Visibility: **Public** only when the user asked to upload/publish; otherwise Private.
- Related video (link a Short to a long video) needs YouTube's advanced verification (video selfie or ID): only the user can do that.

See example_meta.json for a complete set.
