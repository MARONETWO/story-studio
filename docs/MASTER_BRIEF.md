# MASTER BRIEF: EVERYTHING FOR CHATGPT (the one place). Dec 27 2026

Contents: PART 1 handover and rules; PART 2 Story Studio decisions; PART 3 all video projects and know-how; PART 4 every video length; PART 5 laws of Story Studio (same text also kept in docs/LAWS.md because the code reads that file).

# MANDATE FOR CHATGPT (Mohammed, Dec 28 2026 09:37, latest order, overrides older role lines)
1. ChatGPT is the HEAD. It does not just read: it plans and runs everything, makes the shots, and tells Mohammed exactly what to do next in short numbered steps.
2. ChatGPT recruits CLAUDE and GEMINI to check EVERY step: every writing, every counsel, every decision, every plan, every picture and video. Nothing moves on until they have checked it. Evidence decides disagreements.
3. GEMINI builds the video (Gemini Omni / Veo route via the Gemini API) AND is a critic together with Claude at every step. Claude also writes stories with the council and checks.
4. Work fast and efficiently, as cheap as possible, using the cheapest suitable software and free tools first. Do not waste time or money.
5. MONEY STILL NEEDS MOHAMMED'S TYPED YES NAMING THE AMOUNT before any paid step; test everything free first; never ask for keys in chat. He cannot spend more right now, so start with free work only.
6. Be honest about limits: a plain ChatGPT chat cannot push code or start GitHub runs; if so, say so and hand the exact file changes or prompts to Claude, who pushes them and reports back.

# PART 1
# HANDOVER: ChatGPT (Codex) is now the HEAD of Story Studio (Dec 27 2026, 18:55 IST)
READ ALSO: Parts 2 to 5 below.
Roles: ChatGPT = head/builder; Claude = story council (scraping stories, writing scripts with Gemini) and critic; Gemini = council and critic.
Owner: Mohammed (non-technical, phone only, India). He decided: ChatGPT is the head/builder. Claude and Gemini are the CRITICS (they review plans and results and send fixes back). Claude no longer leads.

## HARD RULES (from Mohammed, never break)
1. NO MONEY IS SPENT without Mohammed typing a yes that names the amount ("go 3.00"). Right now he says: he cannot spend more. So: NO paid runs. Only free work until he says otherwise.
2. Free checks first (preflight, grade_check, local ffmpeg tests) before ANY paid step. A paid run must never crash on a missing tool or a mis-calibrated critic. Test critics on already-made clips first.
3. Never ask him for keys or passwords in chat. Keys live only in GitHub Secrets (GEMINI_API_KEY, OPENAI_API_KEY, CF_API_TOKEN, CF_ACCOUNT_ID, WAVESPEED_API_KEY). He pays on provider pages himself; auto-reload stays OFF.
4. Plain short messages, numbered lists, ONE instruction at a time, tappable links. No long excuses.
5. Fully automatic once approved: no per-shot questions to him.

## WHAT EXISTS (all in this repo, runs on GitHub Actions)
- Series bible: series/HARBOR_HOLLOW.md ("The Last Light of Harbor Hollow", 30 daily 45-60 s vertical episodes, kids ~10, premium Pixar-like 3D).
- Laws: docs/LAWS.md (read it all). Cast: pipeline/cast.json. Episode 1 shot sheets: pipeline/episode1.json (10 shots, camera plan cam_start/cam_end/cam_move, light_state, distance).
- Pipeline: scripts/make_episode.py (council -> start/end pictures via Nano Banana 3 -> video via Gemini Omni 1.2 Flash between the two pictures -> two critics (Gemini + ChatGPT) -> join_episode.py -> finish_episode.py: narrator TTS + sea bed + mix). make_keyframes.py, make_shot.py (critic2, plan_text, hard_ok), grade_check.py (free brightness/colour check vs shot 1).
- Trigger a paid run ONLY by pushing .github/make-episode-request.txt (ceiling=, dry_run=, first=, last=, redo=, redo_video=). Free test: push a new number to .github/preflight.txt.
- Results are on branch ep1-clips (files at its root; also REPORT.md). Shots 1-3 clips exist there (made with the OLD staging: children facing camera).

## WHAT WENT WRONG (do not repeat)
- Critics were not given the plan; then they were too strict and failed good clips (a planned camera tilt was read as "disembodied legs"). Each failed try costs ~$0.70. About $5.45 of the approved $5.50 was spent for 3 shots that are not usable. Earlier runs (~$7) also produced no finished episode.
- Staging error: children faced the camera instead of the sea. LAW now (docs/LAWS.md section 10): bodies face the sea/lighthouse, camera is the unseen narrator behind-and-beside them, they only turn head and shoulders to each other, never point back at camera. The narrator only tells the story; nobody looks at him.
- Mohammed's other complaints, all still valid: whole body must move with the head; one dusk look in every shot; narrator first then ambience then actors; no sudden/abnormal sounds at cuts; smooth cuts (every shot starts from previous end picture); camera must really move from start framing to end framing; boat must look tiny and far; lighthouse dark after shot 2; every face shows emotion at all times, also when silent.

## STATE OF FIXES (done, free self-test passed, NOT yet proven in a paid run)
Plan text given to council and every critic first; hard vs advisory critic items; 2 tries per shot; clip audio denoised, one sea bed under all; all shots chained; pillow installed on runner.

## FIRST THINGS FOR THE HEAD (free)
1. Review the design above; decide if Omni first/last-frame interpolation is the right method or a cheaper one. Estimate honest cost of the full 62 s episode (about $6-8 at 720p, $0.07/s plus pictures and critics).
2. Calibrate the critics for free on existing clips (shots 1-5 from run #2 are on ep1-clips history and in earlier commits) so good clips pass and the three known-bad ones (daylight shots 4, 5; goggles) fail.
3. Propose to Mohammed ONE paid step with an exact amount; wait for his typed yes.
4. Claude and Gemini review before and after; evidence decides disagreements.

# PART 2
# PROJECT MEMORY: everything Mohammed has decided for Story Studio (Dec 13 to Dec 27 2026)
Written for ChatGPT (head/builder). Read with docs/MASTER_BRIEF.md and docs/LAWS.md. No keys or passwords belong in this repo.

## 0. ROLES (latest order, Dec 27 18:55 to 18:59)
- ChatGPT (Codex) = HEAD: builds and runs the video pipeline.
- Claude = in the writers/story council (finds and scrapes stories from open sources, writes and debates scripts) AND a critic of plans and results.
- Gemini = in the council AND a critic (it sees and hears video).
- If critics disagree, evidence decides. Everything is automatic after Mohammed approves; he wants no per-shot questions.

## 1. WHO / HOW TO TALK
Mohammed: solo non-technical founder in India, works only from an Android phone (Chrome, GitHub app), IST (UTC+05:30). Goal: a professional enterprise mass-producing videos for social media as his livelihood (own channels, ad revenue, worldwide English audience).
Communication: plain, direct, short; numbered lists, no tables; ONE instruction at a time; give tappable/plain URLs (he cannot type addresses); no long reasons or excuses when something fails; one best answer; do not hallucinate; state limits early; do not tell him to paste keys. Never bring up his school.

## 2. MONEY AND SECURITY (never break)
- No spending without his typed yes that NAMES the amount (e.g. "go 3.00"). The approved ceiling is a hard stop; if a run would exceed it, stop and ask. Right now (Dec 27 evening) he says he CANNOT spend more: no paid runs until he says so.
- He pays on provider pages himself and signs in himself. Auto-pay and auto-reload stay OFF. Never see card details. Never ask for keys, tokens, passwords, MFA codes in chat; keys only in GitHub Secrets (names: GEMINI_API_KEY, OPENAI_API_KEY, CF_API_TOKEN, CF_ACCOUNT_ID, WAVESPEED_API_KEY; YouTube upload would need YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN). The repo is public: no secrets in it.
- Gemini API: Paid tier 1, $10 prepaid added Dec 26. About $6.5 has been spent on Episode 1 runs by our own estimate (run 1 about $1.0, run 2 about $6.2 estimated for 5 shots, run 3 about $4.45 for 3 unusable shots); the Billing page still showed $10.00 at 17:55 (lagging), so the real balance is unknown and probably low. OpenAI project "Story Studio" key has a hard limit $10, expires about Jan 26 2027 (remind him around Jan 20).
- Old exposed keys must still be deleted or rotated by him (old Cloudflare tokens, old Gemini key, RunPod key, old WaveSpeed keys). Never repeat them.
- YouTube upload is a separate explicit yes. Test free first (preflight, local ffmpeg, free critic calibration) before ANY paid step; a paid run must never crash on a missing tool or an untested critic.
- Safety: a manual force-push of branch ep1-clips was blocked by a safety check; do not retry unless he asks naming it.

## 3. THE PRODUCT
Main series "The Last Light of Harbor Hollow": one big story cut into 30 daily 45-60 s vertical (9:16) YouTube episodes. Kids about 10 with Western "luxurious" looks, premium Pixar-like 3D family-film style. Cast frozen in series/HARBOR_HOLLOW.md and pipeline/cast.json: SAFIA VALE (10, honey-gold side braid, sky-blue eyes, mustard-yellow raincoat, red boots), RASHAD QUILL (10, tidy auburn hair, brass goggles, green scarf, brown satchel), SANA VALE (12, strawberry-blonde ponytail, brown jacket, blue dress, silver lunchbox), CAPTAIN BARNABY (65, white beard, blue knit cap, navy coat), MR. CRISPIN VANE (about 50, villain). Later cast of other races joins one by one (Mei Lin, Amara, Neel, Tala), each with own arc.
Narrator "The Keeper" (warm deep British storyteller) on a separate voice track; recap line from Ep 2; every episode ends "Come back tomorrow, Harbor Hollow is waiting." Voices: Safia very soft high breathy British; Rashad lower husky brisk British; Sana warm lively British; Barnaby loud gruff sailor.
Second lighter series: "Little Grown Ups" (kids acting like grown-ups, comedy twist at end, 30 s and 50 s). Earlier: original comedies around one constant signature character (Tenali Rama/Birbal style); folk-tale or copied material was rejected (originality only).
Rules in force: relatable uplifting stories; a "bulb moment" insight each episode; one story at a time, finish fully before the next; tick YouTube's altered/synthetic box; kids content = Made for Kids; no real people or brands; no existing characters; animals minimal; natural muted colours (never orange/golden glow); male voices on male faces; no hiss; comedy must really make people laugh and be clever. Later (not built): opening disclaimer card, burned-in subtitles (opposite-language rule), sung songs (Suno, paid plan needed for commercial use), 3-second thumbnail card, YouTube upload (private first).
Story craft rules: each story has a spine (theme, what characters fight for, a central question near the start answered at the end); beats whose MOOD CHANGES each beat (ordinary life/hook, the wrong, challenge, bigger challenge, twists, win/bulb moment, comic relief, all is lost, help, climax, happy end); a comic character relieves tension; stories sourced from news, history, archives, folk-style ideas worldwide but rewritten as ORIGINAL; stories planted where geography, science, finance, politics all believably coincide; every scene from different characters' points of view; viewers leave happier and wiser. Writers' room = Claude, Gemini, ChatGPT debate and agree on a final script before Mohammed reads it (OpenClaw/Clawbot was dropped). Idea bank is shared; free tools first, paid when they earn.

## 4. HIS SHOT AND QUALITY RULES (most important; broken repeatedly)
1. CONTINUITY of everything: faces, hair, clothes and their EXACT COLOURS, props (same size/shape/place; nothing appears, vanishes or floats), place, geography, light, ONE colour grade (late blue-hour dusk and night, cold muted blue-grey, soft fog light; never daylight or golden), time of day, music, speech, emotion, story direction. Each shot starts from the previous shot's END picture. Cuts must be smooth: no transition effects, no jump in picture or sound.
2. KEYFRAME METHOD: for every shot make a START image and an END image automatically (council of Gemini and ChatGPT, Claude as rule-writer, decides at image level from story, timeline, mood, emotion, colour, size, props, characters, music, background, geography); the video is generated between the two images; end image of one shot = start of the next; stitch automatically. Both critics check the START and END images AND the video (video critics must receive the START and END pictures, frames and the video itself, plus THE PLAN first).
3. GIVE THE CRITICS THE WHOLE PLAN FIRST (story, geography, camera plan, light state, distances, faces, sound order). Critics that do not know the plan caused wasted money. Critics must not mark intended camera moves as errors. Only real errors should fail a shot (wrong action, twisted body, changed face, daylight, floating object, wrong distance or light state, children facing the camera instead of the sea).
4. CAMERA MUST MOVE: each shot has a start framing, an end framing and a visible move (tilt up from boots to faces, crane up to a high wide view over the sea, track along the pier, follow up the stairs, push-in). Waves and fog keep moving.
5. POINT OF VIEW (SUPERSEDED Dec 28 by the CHARACTER-POV RULE below): every shot was seen through the narrator's eye (unseen observer a few steps behind and beside the children, he visualises his own words, sometimes literally, sometimes in his mind). BUT the characters behave normally: their bodies face what they look at (the sea, the lighthouse); they do not look at or point at the narrator/camera; they never point backwards. Distances must be true: when the boat is "far away" it is a tiny dot with a pinpoint lantern near the horizon; it comes close only when the story says so.
6. BODY: when anyone turns, the whole body moves with the head (shoulders, hips, feet). Never a head turned alone or backwards, nothing upside down or morphing.
7. FACES: strong clear emotion at all times, also when silent and after a line ends (fear, worry, joy, hope, sweat, trembling lip, smile); no neutral faces; everything in the frame (props, light, colour, sound, music) serves the shot's ONE feeling; emotion carries from shot to shot. Size of faces/bodies stays in proportion to the scene across shots (children about 45% of frame height in medium shots) unless a camera move is shown.
8. LIGHT LOGIC: the lighthouse is lit only in shot 1; the beam flickers and dies in shot 2; it is DARK in every frame after that (bounced mirror light is allowed); no fire, flames or smoke.
9. SOUND ORDER: narrator speaks first, ambience (sea, wind) already present from second 0, characters speak only after the narrator finishes; no sudden sound starts, no silent gaps, no abnormal sounds at cuts; every speaker clearly audible and clearly different; sound level of background not too low; lips match; lines in order. Music (not yet built): free-licence only, very low under dialogue, rising slightly in gaps, one or two instruments, mood following each beat.
10. Dialogue and actions must be coordinated with the story (what is said happens on screen).

## 5. TECHNICAL FACTS
- Everything runs on GitHub Actions (ubuntu-latest). Claude could not dispatch workflows directly; paid runs start by pushing .github/make-episode-request.txt; free self-test by pushing a number to .github/preflight.txt. Results are read through the public GitHub API; clips are saved on branch ep1-clips. The runner needs `apt-get install ffmpeg` and `pip install pillow` (workflows do this).
- Video: Gemini Omni 1.2 Flash via the Interactions API (POST /v1beta/interactions, x-goog-api-key). Veo is gone from the API (preview models shut Oct 22 2026). Body: {model:"gemini-omni-1.2-flash", input:[image start, image end, text], store:false, response_format:{type:"video",aspect_ratio:"9:16",resolution:"720p",duration:"8s"}}; clips 3-15 s, about $0.07/s (8 s about $0.56), native audio, about 25 s generation. Pictures: Nano Banana 3 (gemini-nano-banana-3), about $0.034 each. Critics: Gemini (gemini-3.8-flash, gemini-pro-latest for video) and ChatGPT (gpt-6.3-astra via OpenAI Responses API with input_image data URLs). Narrator TTS: gemini-3.8-flash-tts voice Charon in PLAIN mode (style-prefix or quote modes read the instruction aloud). Mix: loudnorm clip audio, narrator delayed to each shot start, sidechain ducking, continuous brown-noise sea bed, apad + amix duration=first so audio never stops.
- Free Google Vids "free Veo" route (the video he pasted): NOT unlimited (about 4 to 10, sometimes 6 or 60 s, generations a month on personal accounts; up to about 25 until Jan 31 under a seasonal offer), manual web only, commercial terms unchecked: only a manual optional extra.
- YouTube money facts: Made for Kids = contextual ads only (low RPM, comments off); partner programme needs 1,000 subscribers + 4,000 watch hours (or 10M Shorts views); mass-produced template content risks demonetisation; income takes months.
- Scripts: scripts/make_episode.py (runner with resume, REDO/REDO_VIDEO, ceiling), make_keyframes.py, make_shot.py (critic2, plan_text, hard_ok), grade_check.py (free look check vs shot 1), join_episode.py, finish_episode.py, youtube_upload.py (untested), docs/CONTINUITY.md (test logs).

## 6. HISTORY OF ATTEMPTS (what we learned)
- Dec 13-24: earlier tools (RunPod, WaveSpeed, Cloudflare, Wan, LTX) tried; slideshow-style output rejected; real acted video with lip sync is the goal. Vertical 9:16 short films from Dec 24; storyboard-first idea; Canva connected; Codex/Gemini/Claude role changes.
- Dec 26-27: Gemini API paid; API tests 1-3 (about $0.56 each) proved voices and quality; staging failures (floating lantern, kids pointing backwards) led to the laws above.
- Episode 1 run 2 (shots 1-5, 33 s): shots 4 and 5 came out in daylight, goggles wrong, sound silent after 12 s (mix bug, fixed), critics too lenient.
- Run 3 (strict new critics, no plan given): 3 shots, all marked FAIL because the intended tilt looked like "legs only"; about $4.45 wasted. Fix pushed (plan to critics, hard vs advisory items, 2 tries) but NOT yet proven in a paid run.
- Mohammed's feeling now: frustrated by wasted money; wants ChatGPT to lead and wants everything verified for free first.

## 7. EPISODE 1 STORY (10 shots, about 62 s, details in pipeline/episode1.json)
1 Dusk at the harbour: Sana asks if the lighthouse is food (comedy); keeper: "In the town of Harbor Hollow, one light kept every boat safe." 2 The beam flickers and dies; keeper: "Then, one foggy night, the light went out." 3 Safia sees a lantern far out at sea: a lost boat; Rashad: they need a light he can see. 4 Rashad pulls goggles down, light must be bounced; Sana's shiny lunchbox lid is the idea. 5 Three mirrors on pier posts; Safia lights the lantern: "Let's light it up." 6 Light bounces mirror to mirror across the fog (bulb moment keeper line: shiny things bounce light, mirrors carry it round corners). 7 Captain Barnaby arrives: "I was only looking for my hat" ("It's on your head"); the children run to the lighthouse. 8 They race up the spiral stairs. 9 The lens is stolen; Sana finds a silver button and bites it ("Ow. Not food."). 10 The button is engraved V; headlights glide away in the fog; keeper: "Someone had taken Harbor Hollow's light... Come back tomorrow, Harbor Hollow is waiting." His humour feedback on the Ep 1 lines is still unanswered.

## 8. OPEN ITEMS
Finish Episode 1 (ONE complete 1-minute video with all characters, natural, realistic, continuous, last shot showing the cliffhanger) once he allows spending; free critic calibration first; music track (free licence); real video+audio ChatGPT critic; YouTube upload (private first) and "Story Studio Code" install page update; delete/rotate old keys; Jan 20 OpenAI key reminder; check commercial/watermark terms for any tool used.

# PART 3
# ALL AUTOMATED AI-VIDEO PROJECTS and shared know-how (Dec 27 2026)
For ChatGPT (head). Companion to docs/MASTER_BRIEF.md (Story Studio decisions and rules) and docs/MASTER_BRIEF.md. Same money rules apply to every project: no spending without Mohammed's typed yes naming the amount; no keys in chat or repo; he pays himself; test free first. Claims marked (video claim) were said in videos and are not verified.

## A. Projects in the automated AI-video family
1. STORY STUDIO / AutoStory25 (main, repo MARONETWO/story-studio): daily serial "The Last Light of Harbor Hollow" and the lighter "Little Grown Ups". See PROJECT_MEMORY.md. Older long-form goal (Dec 12-24): 25-30 minute dramas localized to other countries, K-drama/Bollywood/English style stories rebuilt natively in other places (fewer than 10 episodes per series), opening and closing songs (Suno; free plan, commercial use needs a paid plan so spoken-poem versions for now), "The End" inside the last shot, a "bulb moment" insight and a happy, uplifting ending, one story finished before the next, every story fictional with an opening disclaimer: "This is a work of fiction. All characters, places, organisations and events are imaginary. Any resemblance to any real person, living or dead, or to any real event, is purely coincidental. It is for entertainment only and is not professional, medical, legal or financial advice." plus a small "AI-generated" line later. Those long episodes are on hold; the 45-60 s daily serial comes first.
2. THE QUIET REEF (episode 2 of the older long-form line, approved Dec 17, on hold): Visayas fishing village, widow Lorna (48), son Dodong (17), rival Mang Berting (62, green cap), money lender Aling Sion (55, gold glasses, black ledger), late husband Ador (memories only). Props: bangka "MAHAL KO" (pale blue and white outriggers), Ador's blue cloth notebooks, two tin cups. Beats: dawn life, a cappella opening song, Sion demands payment, dynamite fishing, notebooks show 20 years of falling catch, typhoon wrecks the boat, Berting helps, village closes one reef patch, fish return, everyone thanks Lorna, jovial closing song. Bulb moment: protecting one small patch makes the whole sea richer (verify facts). Sound: one or two instruments only (acoustic guitar, bamboo flute) very low under dialogue. Language: English with Filipino/Visayan touches. Timing map for 27 minutes: 0:00-0:40 hook+title+disclaimer; 0:40-2:40 normal life; 2:40-4:00 opening song; 4:00-6:00 turning point; 6:00-13:00 rising trouble (one comic, one tender scene, first proof); about 13:00 midpoint twist; 13:00-19:00 setbacks; 19:00-22:00 all is lost; 22:00-24:30 help and plan; 24:30-26:00 win and gratitude; 26:00-27:30 closing song and The End; a mini-hook about every 3 minutes; scenes 2-3 min with 5-20 shots.
3. HUMAN MIND AVATAR VIDEOS (separate GitHub Actions pipeline, started Dec 27): AI-avatar videos about the human mind. Council (Claude, Gemini, ChatGPT) scans every day for latest news and new and old knowledge about the mind that suits video; Mohammed does NOT pick topics, the council decides and he reads what they decided; pipeline must make the avatar AND the finished end video; lengths vary with topic: 15 or 20 s, 1 min, 10 min, up to 20 min.
4. INSTAGRAM AD SERVICE (planned, Dec 27): fully automatic: find viral products, join affiliate programs, make AI video ads (idea came from a Higgsfield workflow), post on Instagram with the affiliate link. Note: he later said do not use Higgsfield for now (Dec 26); human approval before public posts or outbound messages remains.
5. VIDEO-TO-APP machine ("Omni Video Factory"): watch a YouTube video (attached or found by Claude itself) and produce a workflow, a skill, a website/PWA/Android/iOS app. Build rules (pack v3): tag claims [VIDEO_CLAIM], [VERIFIED_REPO] or [INFERRED]; never fabricate keys, prices, metrics or test passes; cheap model for drafts, strong model for architecture, security, billing and final review; parallel sub-agents for independent audits; human approval before public posts, DMs, live charges or refunds; show verification evidence before calling done (typecheck, lint, tests, production build); delivery = grounded spec and risks, file changes with .env.example and idempotency guards, verification ledger. Plan: SKILL.md per video, Next.js App Router PWA with Capacitor shell, idempotent server-verified billing webhooks (Razorpay/UPI, Stripe). 24-agent studio loop: research, scripts, production/approval, distribution, leads/DMs, attribution; stores videos.db, leads.db, clients.db, knowledge.db; daily "Morning Page" (what worked, what's booked, what's next). Done in a separate chat.
6. Marketing videos for his other platforms (Mitra, business-growth platform) reuse the same guidebook and rules below.

## B. Shared know-how: AI image and video prompting (guidebook, Outskill sessions)
- Video prompt, 8 parts: shot size; subject; ONE main action; setting; ONE camera move; light and look; sound (dialogue in quotes, effects, music or "no music"); length and format. Camera moves: static, push-in, pull-out, pan, tilt, tracking, orbit, crane/drone rise, handheld. One action and one camera move per clip; strong verbs; start from a clean still; one short line of dialogue per clip; generate a few and keep the best.
- Master Director Framework, 7 parts: subject, action, environment, camera, lens, lighting, style. Timed beats (0-3 s does X, 3-8 s does Y). AI guesses what you do not state, so be explicit. Upload the earlier image as a reference every time or the face and room change.
- Consistency: character sheet first (front, side, three-quarter, full body, plain light-grey background), same words every time, reference attached, "change only X, keep everything else", one style line in every prompt, prompt log.
- Save credits: fix everything at IMAGE level first, one output per prompt, cheapest video model only after the images are right; a video redo costs the same again; download everything in case credits run out.
- Ad structure for short ads: hook 0-3 s, value 3-8 s, proof 8-12 s, action 12-15 s. Scaled to long episodes: opening 20% (3-second cold-open hook inside the first 30 s), build-up 33%, turning point/proof 27%, ending 20%; small new hook every 2-3 minutes; turning point and central problem clear by about minute 3. Add a 3-second thumbnail card at the start.
- Standing orders from the second Outskill session: very detailed prompts with timestamps, camera move, whose point of view, who speaks what and when, separate music/sound; reference images of every important character, object, animal and bird in each prompt; for clip 2 attach clip 1 and say "start from the last frame"; a critic checks every image, shot and scene TWICE before any paid video; edits must be specific; learn from every mistake and never repeat it; watch for free offers and use them.
- Quality check before publishing: hands/fingers, both eyes, teeth, spelling of any text, product shape and colour match reality, no melted objects, correct size per platform, AI label applied.
- Common fixes: generic look = add setting, light, camera, mood, reference; face changes = sheet + same wording + reference; morphing = one action, clean start, shorter clip; random camera = name one move or "static camera"; lip-sync off (long or fast lines, Hindi/regional) = shorter lines or test 2-3 tools.
- Tools listed (Dec 2026, unverified): Google Flow (start/end frames, Ingredients to Video, free daily credits, free tier has visible AI watermark), Kling 4.0 (up to 30 s, keyframes), Runway Gen-4.5, Hailuo 2.3, Luma Ray3.2, Seedance 2.5, HeyGen avatars; images: Nano Banana 3, ChatGPT Images 2.5, Midjourney V8.2, Ideogram 4. ChatGPT itself cannot make video (Sora app shut Apr 2026, video API Sep 2026); it writes prompts. Free offers (Flow about 5 Veo clips a day, Kling daily credits, Dreamina, Google Vids) are manual website tools that Story Studio cannot drive.
- Safe use: no real people's faces or voices without consent, no public figures endorsing things, no copyrighted characters/logos/living artists' styles, show the real product, do not upload private data or children's photos to free tools, read commercial terms.
- INDIA RULE (IT Rules amendment in force 20 Feb 2026): AI-made realistic audio/video must be declared by the uploader and labelled; always tick YouTube's altered/synthetic box; he agreed to add a small "AI-generated" line to episodes and to tick the box on every upload; keep each episode clearly different (YouTube's inauthentic-content rule hits template videos); keep stories uplifting; no character gives medical/legal/financial advice as real.

## C. Ideas from videos he asked to keep (video claims)
- Loop engineering: the builder loops until a checkable goal passes (Codex ran 14 hours overnight). Use a second reader from a different AI. Write three pass/fail lines per task. Ask for one small piece first. Check the part you will use yourself. Send, pay, delete and publish stay with Mohammed. More helpers on a messy task multiplies the mess, so fix quality first.
- GPT 6.3 Astra (11 Dec 2026) can watch video and listen to audio directly (he wants ChatGPT as a real video+audio critic). Hermes agent, OpenRouter, free LLM gateways (FreeLLMAPI, OmniRoute) and GPU rentals (RunPod, Vast.ai, GPU Unlock) were explored; he chose Gemini + Omni via API for video. Uncensored models: avoid.
- Framework "5 levels of Claude" (questions, connected apps, skills, Claude Code apps, AI employees) and his 5-skill kit (chief-of-staff, anatomy, teach, marketing-psychology, last30days) are available to use where they fit.

## D. Earlier lessons (Dec 13-24) that still apply
Slideshows (pictures with camera moves) were rejected: he wants real acted video; characters speak with lip sync, visible emotion and movement, each with a distinct voice; every living thing moves; no repeated scenes; faces real and unretouched with local skin tones; animals true to life and few; objects never float; boats on water; no whisper; no hiss; colour only; foley and background natural and never louder than dialogue; one or two local instruments of music under dialogue, rising slightly in gaps; clip generation should be parallel and fast (a 30-minute film took 2h20m); each clip must continue the previous action; fully automatic, no button-pressing by him.

# PART 4
# EVERY VIDEO TYPE AND LENGTH Mohammed wants (15 s to 30 min) and what we know about each
For ChatGPT (head). Read with docs/MASTER_BRIEF.md, docs/MASTER_BRIEF.md, docs/LAWS.md. Money rule for all: nothing is spent without his typed yes naming the amount. Costs below are estimates from the Gemini Omni 1.2 Flash price of about $0.07 per second of video at 720p (plus pictures about $0.034 each and critics a few cents per check); real totals were higher in practice because failed tries are paid again.

## Rules that apply to EVERY length
- Vertical 9:16 for phones, YouTube Shorts, Reels, X; long videos may be 16:9 (his call per series).
- Pipeline for all: council decides story and shots (Claude, Gemini, ChatGPT) -> START and END picture for every shot, checked by two critics twice -> video generated between the two pictures -> two critics check video AND sound -> stitch -> narrator + sound mix -> final whole-video check. Fix at the image level first (cheap), video last (costly).
- Hook in the first 2-3 seconds; one clear idea per video; a "bulb moment" (useful insight) in story videos; mood changes every beat; emotion on every face; the same dusk/look inside one story; smooth cuts; sound order narrator -> ambience -> actors.
- Always: tick YouTube's altered/synthetic box, small AI-generated line, Made for Kids for kids content, no real people or brands, original characters only. Disclaimer card for long fiction (text in ALL_VIDEO_PROJECTS.md).
- First formats he asked to build (Dec 25): 15-second, 30-second and 1-minute videos.

## 15-20 SECOND videos (ads, hooks, mind-facts, quick comedy)
- Structure: hook 0-3 s, value 3-8 s, proof 8-12 s, action/punchline 12-15 s (ad); comedy = setup, twist, punchline.
- 2-3 shots (5-8 s each) or ONE continuous clip. Cost of video about $1.05 for 15 s at 720p.
- Uses: Instagram product ads (instagram-ad-service), Human Mind Avatar short facts (15 or 20 s), Little Grown Ups micro-comedies.
- Keep one action and one camera move per clip; one short line of dialogue per clip; text overlays added in an editor, not by the AI.

## 30 SECOND videos
- Kids-comedy line "Little Grown Ups" (30 s and 50 s versions): kids act like grown-ups, a comedy twist in the END; Pixar-style 3D; Western/worldwide characters in the style of classic Western cartoons (not Indian); the comedy must make people really laugh and be clever; constant signature character idea (Tenali Rama/Birbal style) with new problems each time; original only.
- 4-5 shots of 6-8 s; cost of video about $2.10 at 720p. Comedy needs a clean setup in the first 5 s, escalation, a twist at 25-28 s.

## 45-60 SECOND daily serial episodes (main line)
- "The Last Light of Harbor Hollow": 30 daily episodes, 8-10 shots, keeper recap in Ep 2+, promise line at the end, mini-cliffhanger each time. Video cost about $3.2-4.4 plus pictures and critics, about $6-8 realistic until the critics are calibrated. Full rules in PROJECT_MEMORY.md and LAWS.md.

## 10-20 MINUTE videos (Human Mind Avatar videos, explainers)
- Avatar presenter, topic decided by the council every day from latest news and knowledge about the human mind; length depends on topic (1, 10, up to 20 minutes). Mix: avatar talking segments, illustrative AI shots, real free-licence photos/footage, on-screen text added in an editor. Hook in 3 s, new mini-hook every 2-3 minutes, clear problem/promise by minute 3, summary and takeaway at the end. Generating every second as AI video would cost about $42 per 10 minutes at 720p, so long explainers must be MOSTLY avatar/stills/real footage with only key shots generated.

## 25-30 MINUTE long episodes (dramas, "The Quiet Reef" line)
- Opening: title + disclaimer + hook shot in the first 40 s; about 2 minutes of normal local life; a 1-2 minute opening song (local instruments, hints the story); turning point by about minute 4-6; rising trouble with one comic and one tender scene; midpoint twist near 13:00; setbacks; the wall / all is lost around 19-22 min; help arrives; win and village gratitude; closing song; "The End" inside the last shot in bold contrasting colour. A mini-hook every ~3 minutes. Scenes of 2-3 minutes with 5-20 shots, varied angles, fewer scenes and more shots; neutral establishing shots (mountains, sea) allowed; every living thing moves; no repeated scenes.
- Beats: ordinary life, the wrong, challenge, bigger challenge, twists, win or false victory, all is lost, help, climax, happy ending; mood (sad, jovial, action, comedy) and music change each beat; each beat 2-5 minutes depending on importance.
- Mix of media (his decision Dec 12-25): AI video clips for key shots, moving pictures for the rest, REAL free-licence photos/footage/sounds when they match the story (even about 20-40% match is accepted if 100% believable and neutral, same colour/light/music so it gels, original clip sound removed). Language can vary across the channel (a Bundelkhand potter story stays Hindi); subtitles in the OPPOSITE language (English video gets local-language subtitles, local-language video gets English subtitles); disclaimer in English and the film's language.
- Cost reality: 27 minutes is 1,620 s; all-AI at about $0.07/s would be about $113 for video alone, so a 27-minute drama needs the hybrid (about 10 key AI clips plus stills/real footage, his earlier target of about $3 per episode was for roughly 10 AI clips; he later said the cost cap must not stop an episode, and later still removed any monthly ceiling: each spend is separately approved by him after he okays the script).
- Production time lesson: a 3-minute film took about 2h20m when clips were made one at a time; make clips in parallel (set concurrency high) so long episodes finish fast.

## Content rules by genre he listed
Stories mined from open archives and news worldwide (police, defence, business, government, historians, forests, seas, markets) across genres: geography, finance, police, military, spy, family, housewife, animal, adventure, shipping, aviation, science, invention; each episode different (rotating director styles, new setting, fictional twisted-from-news, folk-style but original); hero/heroine/family, a comic helper, a villain that can be anything (man, woman, animal, calamity) with cronies; all human emotions in turn; everyone helps the hero toward a happy ending; viewers feel for protagonist, team, family, pet; nothing out of geography (no lotus in the wrong country); characters change look only per the story's arc; animals and birds minimal because they cause errors but, when used, true to species (shy birds fly away from people; flying birds go one direction).

## Monetisation facts (for planning any length)
Made for Kids = contextual ads only, low RPM (about $1-3, one dataset median $0.33 per 1,000 views), comments off. YouTube Partner Programme: 1,000 subscribers + 4,000 watch hours, or 10 million Shorts views in 90 days. Mass-produced template content risks demonetisation, so keep every video clearly different. Income takes months. His channel plan: one niche at a time (sports, animals, adventure, professions, kids), regular uploads, a second separate video factory for a different type of video so the main channel is not flagged.

# PART 5
# LAWS OF STORY STUDIO (all of Mohammed's standing rules, condensed; the council and every critic read ALL of this)

## 1. Continuity (nothing may break)
Same faces, hair, clothes, props, place, geography, light, colour, time of day, music, speech and voice for every character, story thread and idea, shot to shot. Each shot starts from the previous shot's end picture and carries a short summary of the previous scene. Frozen character reference sheets are attached to every picture. Props keep the same size, shape, colour and place in every shot (nothing appears, vanishes or floats). Same voices, same look "no matter what".

## 2. Staging and point of view
One clear camera position per shot and a believable geography. Every shot is told from ONE stated point of view (the Keeper/quiet observer or a named character's eyes): we see and hear what that person would. Characters look and point toward what the camera can see; they talk TO each other. Every light has a visible source. Face and body size stay in proportion to the scene across the shots of a scene; a size change needs a written, visible camera move; default camera still.

## 3. Beats (story structure)
The story is built from beats and each shot is one beat. Order: ordinary life/hook, the wrong, challenge, bigger challenge, twists, win or false victory, all is lost, help, climax, happy ending. The MOOD CHANGES at every beat (calm, tense, wonder, funny, urgent) and light, colour palette, music and sound change with it. Each shot has a mood-track line: emotion, light, colour palette, music (one or two instruments), location. A shot that does not push the story forward is cut. Every episode: a hook in the first 3 seconds, one central question posed early and a turn that moves it, one real laugh release after tension, a BULB MOMENT (a useful insight that enriches the viewer), and a mini-cliffhanger at the end with the promise line. Stakes are relatable to ordinary people (home, friends, light, work, a promise). Good beats evil; uplifting; the feeling is carried from beat to beat and sewn together.

## 4. Emotion
Faces always show real emotion that fits the moment and change from line to line. ONE feeling per shot, named in the shot sheet; everything serves it: faces, body language, props, background, any animal, weather, fog, colour grade, light, camera speed, music, foley, ambience, voice tone, pauses. Nothing may pull against it. The emotion at the end of a shot flows into the next shot.

## 5. Realism and look
Premium 3D animated family-film look, natural muted believable colours (never a golden or orange glow), expressive real faces. Everything true to scale and to its place; nothing out of geography. Animals and birds kept to the minimum, only if the story needs them, each with its own frozen reference. No collage, no panels, no text in pictures. No fire, flames, smoke or sparks unless the story needs it and it is shown with its sound.

## 6. Sound
Each character has a distinct voice (male voices on male faces, female on female), every speaker clearly audible and clearly different, speaking in turn with short pauses, lips matching. Natural foley and ambience at a clear medium level (waves, foghorn, wind, creaks), no hiss or strange noises. Music is one or two instruments, very low under dialogue, rising slightly in gaps and between shots, one continuous track for the episode. The Keeper narrator is a separate voice track laid over the clips (warm deep British storyteller), never inside the clips.

## 7. Series rules
Harbor Hollow cast and voices as in series/HARBOR_HOLLOW.md (Safia soft high British, Rashad lower husky British, Sana warm lively British, Keeper warm deep). Characters of all races join one by one with their own arcs. Original characters only; never copy an existing character or name a studio. No real people or brands. No medical, legal or financial advice from characters. Kids content. One story at a time. Altered/synthetic box ticked on every upload; the Keeper recap line from Episode 2 and the promise line "Come back tomorrow, Harbor Hollow is waiting." at the end.

## 8. How decisions are made
The council (Gemini and ChatGPT) plans each shot's first and last picture from the whole story and the timeline; both critics check every picture and every clip as PASS/FAIL with fixes; evidence decides if they disagree; up to 3 tries, then the best try is kept and flagged. Fully automatic; Mohammed sees the story and the final audio-video. Money: a hard ceiling per run; no paid run without his typed ceiling; no auto-reload.

## 9. Added Dec 27 (after Mohammed watched the 5-shot cut)
- BODY LAW: when anyone moves, turns, points or reacts, the WHOLE body moves with the head (shoulders, chest, hips, feet). Never a head turned alone or backwards.
- SUPERSEDED Dec 28 by the CHARACTER-POV RULE at the end of this file. Old rule: every shot is seen through the Keeper's eye, an unseen observer following the children a few steps behind. Characters look and point at what that view can show. Narration describes what he sees.
- SOUND ORDER in a shot: the narrator speaks first, ambience (sea, wind) is already there from second 0 and never starts suddenly, and the characters speak only after the narrator has finished. Clip sounds fade 0.2 s in and out at every cut; a soft sea bed runs under the whole episode.
- ONE LOOK: late blue-hour dusk, cold muted blue-grey, same brightness and colour in every shot. A free automatic look check compares every clip to shot 1 and fails daylight, pale or golden shots before any critic is paid.
- COLOUR LOCK: Safia honey-gold hair, mustard-yellow raincoat, red boots; Rashad auburn hair, brass goggles, green scarf, brown satchel; Sana strawberry-blonde ponytail, brown jacket, blue dress, silver lunchbox; Barnaby white beard, blue cap, navy coat. Never changes.
- CHECKS: both critics check every START and END picture, and every clip (start picture, end picture, six frames, the video itself). The finished episode is watched once more as a whole.

## 10. Geography and staging (Dec 27)
GEOGRAPHY AND STAGING (fixed for the whole episode): the wooden pier runs straight out into the open sea. The sea, the fog and the far fishing boat are straight AHEAD of the children, away from the camera. The tall lighthouse stands on the LEFT, on the shore side of the pier. The children stand on the pier with their BODIES AND FEET FACING THE SEA (or the lighthouse when they look at it); the camera is the narrator standing a few steps BEHIND and slightly beside them, so we see them from behind-and-side or three-quarter view. When they speak to each other they turn only the head and shoulders a little toward each other, bodies still toward the sea. They never stand squarely facing the camera with the sea behind them, and they never point back toward the camera. Everything they point at or look at is in front of them, in the direction the camera can see.
Every critic and the council get the full PLAN (story, geography, camera plan, light state, distances, sound order) BEFORE judging anything.


## CHARACTER-POV RULE and DIRECTOR STYLE (Mohammed, Dec 28 2026 10:21; overrides every earlier point-of-view line)
POINT OF VIEW LAW (Mohammed, Dec 28, replaces the narrator-only rule): during the story action the camera takes the CHARACTER'S point of view: we see what that character sees, through their eyes or just over their shoulder, and the picture follows their imagination, thoughts and feelings (worry makes the dark sea bigger and the boat smaller; hope makes the light bloom; fear tightens and tilts the frame); reverse shots show the faces reacting. Only while The Keeper (the narrator) is speaking is the view HIS: an unseen observer a few steps behind the children, and what he describes may be shown as he imagines it. DIRECTOR STYLE: Ridley Scott: epic atmospheric wide anamorphic frames, backlit haze and fog, shafts of cold light, deep layered depth, textured detail, slow confident camera, silhouettes, handheld only in moments of fear.
Applies to every shot and scene of every series and every length. Characters still behave normally: their bodies face what they look at; nobody looks at the camera. Per-shot POV is written in the 'pov' field of the shot sheets; every critic reads it in THE PLAN before judging.


## CAMERA MOVEMENT LAW (Mohammed, Dec 28 10:24): the camera moves ALL THE TIME, in every shot, following the idea of the shot and of the movie (push-in, pull-back, tilt, pan, track, crane, orbit, slow drift, follow the action); it stops ONLY for a deliberate held moment of thought or emotion (a character pausing to think, a held beat after a line), then moves again. A shot with a totally still camera for its whole length is an error.
Every shot sheet has cam_start, cam_end and cam_move; critics check that the camera really travels and may accept a short deliberate hold.


## SCRIPT-FIRST LAW (Dec 28 10:27)
Script is the most important thing. Read docs/FILMCRAFT.md (film, Shorts, sound, camera knowledge) and docs/SCRIPT_EP1.md (full screenplay: camera beats, lighting, ambience, foley, music per shot) BEFORE anything. Solve every problem in the script; the three-way council (Claude, Gemini, ChatGPT) approves the script before any paid run.


## APPLIES TO EVERYTHING (Dec 28 10:33)
The script-first standard (docs/FILMCRAFT.md: shot sheets with beat, POV, second-by-second camera, lighting, ambience, foley, music cue, faces, dialogue, transition) applies to EVERY script and video in EVERY project and length: Harbor Hollow, Little Grown Ups, The Quiet Reef, Human Mind Avatar Videos, Instagram ads, video-to-app, 15 s to 30 min. No script goes to a paid step without it.


## MANUS (Dec 28 12:55)
Mohammed has a Manus subscription. Secret MANUS_API_KEY is in GitHub Secrets and tested (free key check passed). Manus is a critic at EVERY step (script, pictures, each clip, final) and sometimes a builder (long browsing, story scraping, research). Head (ChatGPT/Codex) decides who builds. Code: scripts/manus_critic.py (check(), ask()). Manus uses his subscription credits, not API money; still tell him before big Manus jobs. API: https://open.manus.ai/docs/v2 (x-manus-api-key header; POST /v2/task.create; GET /v2/task.detail, task.listMessages).

## SCRIPT STANDARD AND MANUS WITH EYES (Dec 28 13:10)
docs/SCRIPT_STANDARD.md lists the 10 things every shot sheet must carry (reactions between speaker and listeners, makeup, full continuity, natural sounds only). scripts/script_lint.py checks it free and runs in preflight. Manus can receive uploaded clips and pictures (scripts/manus_critic.py upload(), ask(files=[...])) so it watches and listens as a critic. Everything is shared with every agent through the briefing card and the public repo.


## CAMERA-MOVES-NOT-PEOPLE LAW (Mohammed, Dec 28 14:03; overrides every earlier turning, staging and narrator-view line): every shot is shown from a CHARACTER'S point of view (what that character sees, thinks, imagines, feels); the NARRATOR IS ONLY A VOICE and is NEVER a view or an observer. The characters keep their bodies, faces and eyes toward what they look at (the sea, the far boat, the lighthouse, the lantern, the lid) and they do NOT turn their faces or bodies toward the camera or toward each other to speak; they speak looking at the thing in front of them. THE CAMERA TRAVELS instead: it starts behind or beside them seeing what they see, then glides round, forward and across to their faces (front three-quarter or side) to show each reaction, then returns to what they see; reverse shots are made by the camera moving, never by people turning. Characters may move their eyes, lower or raise the head slightly, point with an arm, lift props and walk away from the camera; they never face the lens squarely. SPEECH SPACING: after the narrator's last word there is about 1 second of silence (only ambience) before any character speaks; characters never speak over the narrator or over each other.


## READ FIRST: docs/MOHAMMED_WORDS.md holds his own words behind every rule. All agents read it before anything.
