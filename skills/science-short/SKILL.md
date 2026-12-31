---
name: "science-short"
description: "Make and revise science Shorts. Use for a new ‘kyun?’ topic, a Hinglish reel script, cinematic 3D storyboard, voiceover, animation, captions, sound, thumbnail, SEO or an explicitly requested upload. Do not trigger on ordinary science questions outside video creation."
---

# Science Short

Serve the requested stages only. A topic in an active production request starts production. For a planning or script request, stop at that deliverable without spending credits. If the topic is missing, ask for it. For an upload of an existing master, identify the right file and skip regeneration. A request to make or deliver a Short alone never authorizes upload.

Track Script → Voiceover → Timing → Render → Music + mix → Thumbnail → Deliver → Upload (only on request) → Verify. Mark blocked, skipped and completed stages honestly. Continue independent work when a dependency is unavailable. Send reviewable video and thumbnail as each becomes available. Apply feedback before expensive work where possible.

Use the brand name, tagline, logo and colours the user gives. If none exist, use a plain wordmark and one accent colour. Output 1080 × 1920, 30 fps, 55–59 seconds, target 58 s and −14 LUFS integrated.

## Visual accuracy prompt for every reel and thumbnail

Act as the 3D animation director, cinematographer, engineering visualisation expert and scientific researcher. Make the real subject recognizable even with every caption hidden. Let lighting, camera movement and editing create drama while preserving the subject's identity and engineering. Prioritise visual accuracy, scientific correctness, storytelling and audience retention over production speed. The result should feel like a professionally produced miniature engineering documentary.

1. Reference research. Before storyboarding, identify the exact person, location, structure, machine or model and the relevant date. Inspect real reference images from multiple angles where available: the user's uploads first, then official photographs, satellite imagery, maps, engineering drawings, official documents or archival records. Record the sources, viewpoints and distinguishing features in the shot list. Never rely entirely on imagination when real references are available, and never claim to have inspected unavailable images.
2. One consistent model. Build one consistent 3D model or scene for all angles. Match silhouette, proportions, scale, materials, colours, markings, surroundings and orientation. Block out the large forms, compare the camera view with a reference, then add fine details. Animate moving parts around their actual joints with believable contact, weight, shadows and reflections. Keep the scale and placement of parts consistent through cutaways.
3. Real-world structures. Recreate an existing structure's actual appearance: geometry and alignment, pillar design and spacing, road width and lane markings, streetlights and barriers, construction materials and colours, surrounding coastline and environment, and the actual structural system. Never substitute a generic version. For Mumbai's Atal Setu, identify the exact stretch being shown. Compare an aerial reference for alignment and shoreline, a side view for pier shapes and spacing, and a road view for lanes, barriers and lighting. Do not invent towers or suspension cables. Keep a hypothetical India–USA crossing in a separate shot labelled “Concept”. Label unverified internal details “Simplified illustration”.
3a. Every real object, however small. Anything real that appears on screen (a banknote or coin, a logo, a device, a document, a vehicle, a tool, a product) must look exactly like the actual thing. Draw it in the reel's own animated 3D style, never as a pasted photo or an AI-generated picture, but keep its real design: colours, layout, proportions, markings and printed details, copied from real reference photos of the right version or edition (for example the current ₹10 note's back with its real chocolate-brown colour and Konark wheel motif). The photos are references to copy from, not footage. Never use a generic card, placeholder or rough drawing for a real object, and never use a “Simplified illustration” label as a reason to skip references that exist. If no reliable reference can be found, say so before rendering and ask the user how to show it.
4. Real people. Use a verified, appropriate reference from the period shown. Preserve facial features and proportions, skin tone, age, hairstyle, build, body proportions, period-appropriate clothing and distinctive features across every shot. For animation of a public figure, use only relevant source material uploaded by the user. If missing, ask for it and continue with the person's work, setting or equipment. Never present an invented face, action or quote as authentic.
5. Genuine 3D. Create genuine 3D environments whenever possible, with physically believable movement, realistic material textures, dynamic shadows and reflections, atmospheric depth, cinematic lighting, accurate mechanical movements, realistic water and weather simulation, and smooth camera acceleration and deceleration. Avoid slideshow-style animation, toy-like objects, unnecessarily blocky models and unrealistic geometry.
6. Purposeful camera. Choose moves that explain the story: drone flyovers, ground-level tracking, macro close-ups, cinematic orbits, underwater dives, X-ray transitions, engineering cross-sections, satellite map zooms and object-relative tracking. Every camera move must help the explanation.
7. Scientific accuracy. Every visible mechanism must behave according to real physics and engineering. Clearly label hypothetical projects, exaggerated movements and simplified illustrations.
8. Shot spec and quality control. For each shot specify the subject, reference view, details that must stay fixed, camera move, physical action, lighting and changes to avoid. Before the full render, compare a wide shot, a close-up, a frame during motion and the thumbnail against the references for geometry, proportions, identity, environment, materials, movement and continuity. Fix mismatches and identity drift before final rendering. If evidence is insufficient, use a clearly labelled schematic or request a specific missing view. Disclose any remaining approximation. Never claim an exact reconstruction without reliable references, and never pass off a generic substitute as the real subject.
9. Creative standard. Follow the cinematic explainer techniques in the visual direction guide below, with original branding, scripts, models and scenes.

## 1. Script and storyboard

Check the latest channel list and accessible project history for duplicate questions. Distinguish new mechanisms from repeated answers. Use the next free sNN project directory in the available workspace. Preserve existing work.

Research before drafting. Prefer authoritative primary sources. Record URLs, relevant conditions, units, calculations and uncertainty for each material claim in sources.md. Verify comparisons under the same conditions. Never use another reel as technical proof.

Read the visual direction guide included at the end of this file before scripting or rendering. Use its cinematic approach by default. Follow explicit alternative style requests. Write three hook candidates, select one with a reason, and build ten spoken beats with a shot list. Write matching Roman Hinglish and Devanagari versions, spelling numbers and units naturally for speech. CAPS mark Roman emphasis only. Read aloud before generating.

Use accessible project helpers when present. Check their actual input formats first. Do not assume another computer's paths, scripts, fonts, project access or renderer are available. When starting fresh save short.json with ordered ids, Roman lines, Devanagari speech, marks as [scene, name, line, word, occurrence], and cta_chips for any proof steps. Use zero-based scene and line indices, one-based occurrences unless the existing parser specifies otherwise. Keep shot cues linked to marks. Preserve project files for later revision.

## 2. Voiceover

Use ElevenLabs for authorized narration. List voices live with creative_list_voices and resolve Aaditya K by exact name. Check eleven_v4 availability, pronunciation, plan permissions and cost before spending. Use estimate_only when supported. Follow current tool requirements. If unavailable report the exact issue and continue a timed visual draft. Ask before changing voice, model or provider.

Join the ten Devanagari lines with spaces. Generate exactly one ElevenLabs audio take per request to save credits. A single call can produce multiple paid outputs. Set generations_count=1 when permitted and verify that the estimate or tool settings confirm exactly one output before spending credits. If multiple takes are required or the count is unclear, pause and ask the user before spending. Submit one paid creative_generate_speech request using the verified settings and voice. Save generation identifiers immediately. Poll the same run, recover via creative_get_generations and use supported export to save vo_t1.mp3. Never regenerate on timeout, failed download, unclear result or routine revision. Reuse the take. For a new take require the user's explicit authorization. Check required attribution and commercial eligibility for the actual plan before publishing or monetization.

## 3. Timing

Use vo_timing.py segments vo_t1.mp3 then build vo_t1.mp3 if available. Otherwise align the recorded words to the script using timestamps or forced alignment. Check all ten boundaries against speech, especially numbers and repeated words. Correct groups by hand as needed. Save vo.wav and timeline.json with scene boundaries, word spans, shot frames and marks. Include any 150 ms lead-in once across all tracks. Tighten pauses first, then use pitch-preserving tempo up to about 1.06×. Recalculate cue times after changes. Let proof shots breathe if short. Never truncate speech. Flag provisional timing.

## 4. Render

Use Blender Eevee with AgX and subtle motion blur when available. Alternatively use a real 3D web scene with deterministic frame capture. Give the scene a render(t) function, review stills, then capture 1080 × 1920 at 30 fps. Keep Hindi narration separate. Check asset licenses and save credits. Ask before installing software on the user's PC. If full 3D is unavailable, disclose a layered 2.5D fallback and animate components independently with depth, contact and occlusion.

Drive actions from timeline marks. Composite captions and overlays after camera effects. Inspect a five-column contact sheet and a short motion preview. Check the hook, fastest cut, hardest mechanism, label positions and loop. Fix errors before full rendering. Render resumable per-shot files via temporary names and rename on success. Encode H.264 CRF 18, yuv420p, constant 30 fps with AAC audio and faststart.

## 5. Music + mix

Prioritize intelligible speech. Use nonmusical location sounds, air movement on fast passes, mechanical contact on impact and restrained ticks on measurements. Use quiet before a reveal. Sync effects to visible events. Avoid repetitive effects on every edit.

For music use user-uploaded audio within scope or an identified eligible public-domain score and edition at least 95 years old. Record source and adaptation. Do not compose a new score or copy reference audio. Ask for missing audio if a specific track is required. Otherwise deliver voice and effects alone when no suitable music is available. Confirm rights covering composition, arrangement, edition and recording before public distribution. Duck under speech. Use two-pass loudness normalization, target −14 LUFS integrated and ≤ −1 dBTP. Measure the encoded file.

## 6. Thumbnail

Use Google Flow when accessible. Prefer Nano Banana 3, 2K, Thinking High, portrait 9:16, x1. Check current availability and cost. Do not assume zero credits or substitute a paid service. If blocked, prepare an original cover from the rendered scene and identify the fallback.

Show the unresolved question in one strong image. Keep a short, bold, two- or three-line Hinglish headline above one clear subject. Use a small brand wordmark and one optional verified number badge. Match the film's light and palette. Inspect spelling, branding, edges and phone-size legibility. Use an authorized clean export or original rendered cover. Save thumb_sNN.jpg. Include a usable matching frame in the video for mobile frame selection.

## 7. Deliver

Share ShortNN_Topic.mp4 and thumb_sNN.jpg as each is ready. Give duration, hook, style, actual measured loudness and any limitations. Distinguish previews from masters. Keep editable timing, source notes, shot list and credits. Stop before upload unless requested. Always run local verification.

## 8. Upload only when requested

Confirm the intended master and channel from context. Verify publishing rights and plan restrictions. Prepare meta.json with a truthful searchable Hinglish question title, direct description, sources, required voice and asset credits and relevant tags. Aim for about 17 only if useful. Validate current platform limits. Use supported Studio upload controls. Check existing uploads before retrying. Never enter passwords or OTPs. Leave identity checks to the user.

Use the playlist the user names, if any, Hindi language, Education, synthetic content Yes, and the channel's usual not-made-for-kids setting if accurate. Check what thumbnail or frame controls are actually available. Report any mobile step. Check restrictions and processing before publishing. Use Public for an explicit channel publication request unless instructed otherwise. Keep drafts private when requested. If visibility intent is unclear, clarify before making public.

## 9. Verify

Probe final resolution, frame rate, duration, audio and loudness. Check playback at phone size, captions against speech, muted comprehension and the loop three times. Record any check that could not be performed.

After publication independently confirm the correct video ID, Public and Published in Studio and visibility on the public Shorts page. Reopen details and verify title, description length, tag count, thumbnail, playlist, language, audience and synthetic disclosure. Return the link, a compact SEO table, public screenshot when possible and any unsaved settings. For stale save dialogs or disconnects, inspect Content in a fresh tab before retrying. Avoid duplicate posts. Record the published topic and ID in the project history.

# Direct the explanation

These are common visual techniques of short 3D explainers. Create original wording, staging, assets, camera paths and branding.

## Choose the opening that fits the science

| Technique | What it shows | Use when | Original shot idea |
|---|---|---|---|
| Scale | A vertical dimension spans the valley. Misty wide shots give way to an angled road view. | Size or distance changes the viewer's intuition. | Follow a lift up a tower, pull through the wall and reveal the counterweight travelling down. |
| Prediction | The place is seen from above. A few seconds later the camera sits at water level in the narrowing gap. | The viewer can predict a consequence. | Track a suitcase heading into an airport conveyor bend. Drop to belt height as the wheels reach the curve. |
| Hidden detail | Grazing sunlight and a measuring tool reveal the raised paint. A rainy night view changes the context. | A tiny feature looks pointless until conditions change. | Skim along an umbrella seam in sunlight. Match the line to a bead of water moving along the seam in rain. |

Choose one main question. Write the one-sentence answer first. Decide which visible change would convince a sceptical viewer. Storyboard that change and the final return to the opening before drafting narration. Cut any detail that would require a second explainer.

## Write ten spoken beats, then divide them into shots

Aim for natural conversational Hindi/Urdu in Roman script, with familiar English nouns. Write three hooks under 12 words. Pick the one that matches the first visible action and fits about 2.5 seconds aloud. A number earns its place by changing the viewer's prediction. Avoid a forced statistic, an intro, generic suspense or a spoken subscription request.

| Seconds | Story job | Camera and action |
|---|---|---|
| 0–2.5 | Ask why something unexpected happens. | Start in motion, close to the evidence. Show a yellow keyword by 0.3 s. |
| 2.5–6 | Establish where we are and what we expect. | Pull back to reveal a familiar object for scale. |
| 6–12 | Make the likely explanation feel plausible. | Follow the moving part from the viewer's perspective. |
| 12–18 | Show the detail that explanation misses. | Match cut on shape or direction into a close-up. |
| 18–26 | Isolate the first cause. | Show one variable changing, anchored to a fixed reference. |
| 26–34 | Trace the effect through the system. | Follow the motion across a cutaway, then restore the exterior. |
| 34–42 | Answer the opening question in plain language. | Replay the opening action from an angle that reveals why. |
| 42–49 | Change one condition and ask what changes. | Match the framing and alter only the relevant variable. |
| 49–55 | Show proof. | Compare outcomes side by side or demonstrate a safe observation. |
| 55–58 | Connect the answer back to the first image. | Match lens, position, direction and light. Let the next loop complete the thought. |

Use natural cause and effect. Let “par”, “isliye” or “tabhi” connect ideas where they sound spoken. Every 8–12 seconds give the viewer a new prediction, clue or answer. Use at most two spoken follow-up questions. A counterexample must teach the limit of the same principle. Avoid unsafe home experiments or a fabricated twist. Use an onscreen comparison instead.

## Worked example for planning only

A spoon in water. Verify the science and topic history before producing. The following is a short storyboard excerpt, not a timed master.

| Picture | Roman captions | Matching speech |
|---|---|---|
| Slide sideways until the spoon appears offset at the waterline. | Seedha chammach TEDHA kyun dikhta hai? | सीधा चम्मच टेढ़ा क्यों दिखता है? |
| Lift the spoon clear without cutting. | Baahar nikaalo, toh bilkul SEEDHA. | बाहर निकालो, तो बिल्कुल सीधा। |
| Return to the same view. Freeze the handle and reveal the ray path. | Toh muda kya? ROSHNI ka raasta. | तो मुड़ा क्या? रोशनी का रास्ता। |
| Trace light from the submerged tip through the surface toward the eye. | Paani se hawa mein aate hi, roshni ki DISHA badalti hai. | पानी से हवा में आते ही, रोशनी की दिशा बदलती है। |

For this oblique ray, bend away from the normal on exit. Extend the outgoing ray backwards with a dashed line to show the apparent position. Keep the physical spoon rigid. End by lowering it along the opening trajectory. Show the difference between the solid object and its appearance even with captions muted.

## Camera, motion and compositing

- Build one believable location. Establish foreground, subject and background with distinct distances. Use real geometry for intersections, occlusion and parallax. Choose morning, dusk, daylight or rain according to what makes the mechanism readable. Use warm edge light on silhouettes, cooler fill and restrained depth haze. Reserve orange for energy and red for genuine hazards.
- Plan roughly 20–26 shots across ten beats. Usually allow 1.5–3 seconds each. Hold longer for a comparison. Use one camera intention per shot. Start with a fast 30–45 frame approach, slow to a stable view at the reveal. Use a 20–40 degree orbit for depth, a ground-level track for speed, an overhead for direction, a macro slide for texture. A locked comparison is fine when the object moves.
- For each shot record beat, start/end frames, spoken cue, lens or view, camera start/end, subject motion, evidence revealed, overlay, sound cue and exit match. Keep screen direction and relative size consistent. Animate contact, inertia, shadows, reflections and secondary motion. A moving camera cannot substitute for a working mechanism.
- Cut on action or the spoken cause. Prefer straight cuts. Use a brief whip only across a motivated turn. Reveal hidden components by fading a shell over 12–18 frames while preserving object position. Return to the real view after explaining. Keep effects off captions. Avoid constant glow, random shakes, floating text cards and decorative diagrams.
- Every 3–5 seconds reveal evidence through movement, a scale comparison, a growing leader line, a measurement or a matched before/after. Use one device at a time. Anchor the pointer in 3D, project to screen, keep the label still and clear. Allow 8 frames for line growth and 18–24 for a count if useful. Display units, measured endpoints and final value long enough to read. Label diagrams that distort scale.
- Compose at 1080 × 1920. Keep key evidence below the caption band and above y=1540, away from the right-side controls. Use high-centre captions at y=365, maximum width 900 px, Poppins or Inter Bold 64 px, hero up to 84 px. Group 1–3 words by meaning, white with one emphasized word in #FFD714. Prioritize numbers in yellow. Reveal each word on its actual onset over up to 6 frames, lifting 14 px and clearing blur. Keep previous words visible until phrase change. Add a soft black shadow and a thin outline only when needed.
- Use the brand name alone at x=64, y=1530, 34 px, 55% white. Draw a 6 px yellow progress bar at y=1914 with a tiny subject silhouette riding it. Keep the final wrap clean. For explicitly requested legacy neon or earthy layouts use y=1370 captions and top wordmark, never duplicate them.