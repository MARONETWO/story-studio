# CONTINUITY LAW — every Harbor Hollow episode (Mohammed, 27 Dec 10:54)
Must continue without a hitch: face, dress, place, light, colour, music, speech/voice, ideas, story thread, props, time of day.
## The chain (one episode)
0. WRITERS' ROOM (Mohammed, 27 Dec 11:00): Claude, Gemini and ChatGPT (and Clawbot once Mohammed says what it is) each propose an idea/script for the next episode from the bible. They read each other's drafts, argue (each must name what is weak in the others), merge the best parts, max 3 rounds. Scoring rubric: real laughs (>=5), original (no copying), clear for a worldwide audience, one true bulb moment, cliffhanger, cost to film. Evidence from the rubric decides ties. The agreed final script goes to Mohammed to read and approve. Text calls only; no video spend.
1. WRITE: Claude writes the script + shot list (7-part director prompts) from the bible. Narrator lines marked.
2. CRITIC 1 (before any paid step): Gemini checks script vs bible (cast, geography, props, laughs >= 5, bulb moment, cliffhanger, recap line). The second critic is ChatGPT (GPT-6.3 Astra, native video+audio understanding via OpenAI Responses API; Mohammed's order 27 Dec 10:55, replacing Claude Code as critic). Needs repo secret OPENAI_API_KEY, added by Mohammed himself. Fix, max 3 loops.
3. REFERENCES: frozen reference images per character + place + prop (front/side/full body; day, dusk, night versions of the lighthouse). Made once with Nano Banana 3, approved by Mohammed's eyes, then never changed.
4. BUILD: Gemini orchestrates Veo shot by shot. Each shot gets: the reference images, the continuity card (below), and the LAST FRAME of the previous shot as the starting frame (image-to-video), so place, light and faces carry over.
5. CRITIC 2 (after each clip, before the next is paid): Gemini watches and listens; checks the continuity card, hands, object counts, lip-sync, voice, no text glitches. Fail = remake that clip only, max 2 remakes, then stop and ask Mohammed.
6. ASSEMBLE: clips joined; Veo's own music muted; ONE continuous music track laid across the episode (same theme every episode, same key); Keeper narration as one separate voice track (same voice always); consistent loudness; recap line first, promise line last.
7. CRITIC 3 (whole episode): Gemini + ChatGPT watch the final film start to finish against the continuity card and the laugh list. Only after a pass is it shown to Mohammed.
8. Mohammed reads/watches, then says yes to publish. YouTube: altered/synthetic box ticked, made for kids = yes, upload PRIVATE then he taps Publish.
## Continuity card (updated after every episode; passed to every shot)
Location: Harbor Hollow pier / lighthouse (striped red-white, lamp room brass frame), fog level, time of day, weather.
Light: colour temperature, direction, beam on/off. Palette: muted natural, per-location list.
Characters: exact hair, outfit, colours, props, positions at end of last shot. Voices: pitch/age/accent note per character.
Open threads: clue found, who knows what, what the narrator promised.
Music: theme name, tempo, key, where it ended.
## "Previous scene in short" (Mohammed's rule)
Every shot request carries a 2-line summary of the previous shot + its last frame. Every episode starts with a 1-line Keeper recap and carries the card forward.
## Honest limits (unproven until the Veo test)
Veo 3.1 Lite has no Extension feature; continuity relies on last-frame-as-first-frame and reference images. Whether Lite accepts reference images and whether child voices stay the same between clips are NOT verified.

## SAME FACES AND VOICES — the ladder (Mohammed, 27 Dec 11:47: "must be the same no matter what")
No tool can promise this alone, so we use layers and fall down the ladder automatically when a check fails.
FACES: (1) frozen reference sheets per character (Nano Banana 3, up to 14 refs); (2) every shot starts from an approved STILL made with those references (image-to-video), clips only 4-6 s; (3) critic compares frames to references; fail = remake max 2; (4) fallback: use the approved still itself with slow camera moves, so the face is identical by construction.
VOICES: Plan A = Veo speaks (voice described identically in every prompt). Plan B = silent clips + one fixed text-to-speech voice per character laid over, dialogue placed in shots where lips are hidden or small. Plan C = The Keeper narrates and voices the kids, characters act in pantomime (guaranteed same voices). The Veo test decides A, B or C.
If a layer fails twice: drop to the next plan and tell Mohammed. Never publish an episode that fails the final critic.

## VEO TEST 1 RESULT (27 Dec 12:19, Google Flow free credits, Veo 3.1 Lite, 720p, 8 s, start frame = approved still)
Mohammed's ears/eyes: faces and clothes stayed the same; girl's voice a little harsh (fix: ask for soft, sweet, gentle girl's voice); boy's voice clearly different and boy-like; mouths moved with the words; words were correct; Veo added music even though told "no music" (plan: mute Veo music, lay our own track); waves, foghorn present; quality good enough for the finished film.
Not yet proven: SAME voices and faces in clip 2 started from clip 1's last frame. Next test: remake clip 1 with softer girl voice, then clip 2 from its last frame.
Name change (Mohammed 27 Dec 12:19): girl AURY is now SAFIA, boy JASPER is now RASHAD. Look unchanged.

## CRITICS CHECK EARLY (Mohammed, 27 Dec 12:22: "nip the problem in the bud")
Claude cannot hear or watch video, so Claude never judges video. Seeing and hearing is done by Gemini AND ChatGPT (GPT-6.3 Astra, the same model family Codex uses) at the EARLIEST point each time:
1. Script: before any picture, check script vs bible, laughs, names, voices written per character.
2. Reference/start still: check faces, clothes, props, count of objects, background BEFORE it is animated.
3. Every clip: watch and listen BEFORE the next clip is made (voices same as reference voices, mouth sync, words correct, no stray music or text).
4. Whole episode before Mohammed sees it.
Veo test 1 correction: no music was heard, only natural background sounds (waves, foghorn); so music is simply laid by us.
Name update: Pip is now SANA, Safia's elder sister (12). Third girl name: Sana.

## VEO TEST 2 (27 Dec 12:29): Rashad's voice was COMPLETELY MISSING (actions fine, Safia's voice present?). Also the wrong start picture was used (lamp-post version, not lantern-on-pier). Lessons: (1) speech from Veo can drop a speaker, so the clip critic must check EVERY character's voice is audible and remake if not; (2) the start still must be checked by a critic before animation; (3) prompt each speaker separately with timing ("Safia speaks first; after a short pause Rashad speaks, his voice clearly heard, mouth moving"). Rashad's hair changed to neat and combed, so a new start still is needed (edit the approved lantern still).

VEO TEST 3 (27 Dec 12:37): Rashad voice present, hair neat, Safia soft and British. Problem: boy and girl voices too similar. Next: raise contrast (Safia high, light, slow; Rashad lower, husky, brisk). If still similar after one more try, use Plan B (fixed text-to-speech voice per character).

VEO TEST 4 (27 Dec 12:42): voices clearly different (pass). Sound design good (waves, foghorn fit). PROBLEM: the lighthouse lamp is shown burning with smoke coming out, with no matching sound; the script says the lamp only flickers and goes dark. A clip critic must catch story-vs-picture mismatches. Fix in prompt: "the lamp simply flickers and goes dark, no flames, no smoke, no sparks". Free credits reset daily: remake clip 1 tomorrow.

## VEO TEST 5 — CONTINUITY PASS (27 Dec 12:53, Google Flow free credits, Veo 3.1 Lite)
Clip 2 was started from the SAVED LAST FRAME of clip 1 ("Save frame" button, then Start slot). Mohammed's eyes and ears: Safia and Rashad look the same and sound the same as clip 1; Safia soft and British; Rashad lower and different; no fire or smoke (the "no fire, no flames, no smoke" line worked). => PLAN A (Veo speaks) works across two chained clips with the frozen voice text + last-frame start. Flow free credits ran out after 5 videos (50/day, refresh daily). NOT yet proven: 10+ clips in a row, API route quality, Flow commercial terms and watermark.
Known drift to watch: Rashad's goggles slide down within a clip.

## API test 1 (27 Dec 13:40): gemini-omni-1.2-flash via Interactions API (Veo is gone from the API)
Cost 0.556 USD (46,336 video tokens at 12 USD per million), 26 s to make, 8 s 720p 9:16, text only (no start still). Mohammed: 3 children match the bible, premium 3D look, no fire/smoke, faces stable, voices clearly different (Sana, Rashad spoke; Safia did not speak in the clip), lines in order. Faults: waves and foghorn missing, background sound too low; Sana's lunchbox drifts slightly.
Next: test 2 with Safia speaking, louder named ambience ("clearly audible"), then start-still chaining.

## STAGING LAW (Mohammed 27 Dec 13:57, after API test 2)
Every shot must have ONE clear camera position and a believable geography. Characters look and point toward what the camera can see in that direction; they never point behind themselves while facing the lens unless the shot is meant as a direct address. Every light has a visible source (boat bow, pole, hook, hand, window); no floating lights. Write the shot as: where the camera stands, what is left/right/ahead, where each prop is. Critics check this at the script stage and on every start still and clip: "eye-lines, light sources and geography physically believable?"
API test 2 result: Safia soft and clear, Rashad clear, waves present, foghorn faint; faults were my staging (lantern floating in air, kids pointing backwards while facing camera).

## POINT OF VIEW AND SCALE LAW (Mohammed 27 Dec 13:59)
1. Every shot is told from one stated point of view: either the Keeper/quiet observer standing in the scene, or a named character's eyes. The shot sheet says whose view it is; the viewer sees and hears what that person would.
2. Face and body size stay in the same proportion to the scene in every shot of a scene. We fix a shot size per scene (for example medium-wide: whole body visible, about one third of frame height). No sudden big faces.
3. If the size must change, the camera movement must be written and visible (slow push-in, pull-back), never a jump. Default: camera still.
4. Critics check scale, point of view and camera movement on each start still and clip.

## API test 3 (27 Dec 14:05): staging and scale fixed; Mohammed's notes
Good: both voices clear, waves all through, lip sync good, boat with lantern believable, scale steady, still camera, faces match.
Fix list (now in prompts/ep1_shot1_test.txt): (1) children talk TO EACH OTHER: Safia turns to Rashad while pointing at the boat, Rashad answers looking at her; (2) lighthouse lamp stays completely dark all clip; (3) much thicker fog; (4) the boat very far away, tiny, as in the story; (5) lighthouse keeps its red-and-white stripes (test 3 turned black and white). Foghorn level not commented on.
Total spent on API tests: 3 x 0.56 USD = about 1.68 USD. Balance about 8.32 USD.

## EMOTION LAW (Mohammed 27 Dec 14:06: "faces are emotionless")
Every shot sheet carries an EMOTION line per character (what they feel, how the eyebrows, eyes, mouth and voice show it) and an expression change from line to line. Calm faces are allowed only when the scene is calm. Critics check: "does each face show the feeling the moment needs?" Test 3 faces were too neutral for a tense moment; fixed in the shot 1 prompt (Safia frightened and worried, Rashad alarmed then determined).

## ONE-FEELING-PER-SHOT LAW (Mohammed 27 Dec 14:06)
Every shot sheet names ONE emotion of the shot (for example: anxious worry with a spark of hope). Everything must serve it: faces, body language, every prop and background object, any animal, weather, fog, colour grade, light, camera speed, music, foley, ambience, voice tone, even the pauses. Nothing may pull against it (no cheerful colours or sounds in a tense shot). Critics check: "does every element and every sound serve the emotion of this shot?" and flag anything that contradicts it.
