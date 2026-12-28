> **READ FIRST: docs/MASTER_BRIEF.md** (the one place for everything: ChatGPT is the head; Claude and Gemini are critics; no spending without Mohammed's typed yes naming the amount).

# AGENTS.md — read this first (handover to Codex, 24 Dec 2026)

Owner: Mohammed (solo, non-technical, India, Android phone only). He cannot run commands, copy-paste or press buttons repeatedly.
GOAL: Story Studio (`s.py`, one Python file) makes AI-dramatised story videos FULLY AUTOMATICALLY in GitHub Actions. He only (1) reads each story, (2) approves the still pictures, (3) says "yes" to a named dollar amount before paid video.

## Non-negotiable rules
- Relatable, uplifting stories. English speech with local flavour. Natural muted COLOUR only. "The End" only at the finish.
- Consistent faces, dress, props, animals, geography in every shot. Faces local, real, unretouched.
- Male voices on male faces, female on female, distinct voice per character. No hiss. A useful insight ("bulb moment") per episode.
- ONE story at a time; he decides when the next starts. Cheapest providers. Tick YouTube altered/synthetic box on uploads.
- No character gives medical/legal/financial advice as real. He reads each story BEFORE it is made.
- Never spend his money or upload anywhere without his explicit yes naming the action and amount. Auto-pay stays OFF.
- Never ask him to paste keys/tokens in chat. Keys only in GitHub Settings > Secrets (GEMINI_API_KEY, CF_API_TOKEN, WAVESPEED_API_KEY; CF_ACCOUNT_ID is hardcoded in the workflow). Repo is public: never commit keys.

## Sanaeline (see `mini()` in s.py, workflow `.github/workflows/make-film.yml`)
- Free test: touch `.github/test-run.txt` (limit $0). Paid run: touch `.github/go.txt` (limit $5) — ONLY after his explicit yes.
- STORYBOARD FIRST (his order, 24 Dec): make one still picture per shot, he reviews and lists what is wrong, fix only those, THEN make video from approved pictures (image-to-video). Do not go to paid video before he approves the pictures.
- Faces via Cloudflare flux (free), voices via Edge-TTS, critics via Gemini (vision+audio), video via WaveSpeed Wan 3.0 (r2v/i2v, ~$0.045/s at 480p). Vertical 9:16, 720x1280.
- Each shot starts from the last frame of the previous shot. Every picture is checked twice before video.

## Critics and arbitration (his order)
Builder builds; Gemini (and Codex) check pictures, sound, video. Each critic must give evidence visible in the picture. Two against one wins; a tie goes to Mohammed. Add a COMMON-SENSE check before accepting any picture: Could this place exist? Is anything standing where it physically cannot (a shop/table in the middle of a road)? Are object COUNTS right (one samosa = one samosa)? Is every character who belongs in the scene present (Bablu behind the stall counter)?

## Current film: "Pehle Aap" (1-minute vertical comedy, Dec 24)
Chacha Jalal (62, tailor: white embroidered cap, cream chikankari kurta, black waistcoat, white moustache; voice en-IN-PrabhatNeural) and Verma ji (45, stationery shop owner: round glasses, thick moustache, checked half-sleeve shirt; voice en-GB-RyanNeural) hate each other. They arrive at Bablu's chai stall (Bablu, 15, apron; voice en-US-GuyNeural), both reach for the ONLY samosa, freeze, then absurdly say "After you, Chacha" / "No, no, Verma ji. You first." until Bablu brings fifty samosas; they laugh and clink samosas. "The End".
CORRECT GEOGRAPHY: narrow old stone lane, middle clear. LEFT: Jalal's cloth shop. RIGHT: Verma's stationery shop. FAR END: Bablu's chai stall built INTO the wall (counter under a tin awning). Nothing stands on the lane floor.
Shots: 1 wide lane; 2 sweeping/fanning dust feud; 3 Jalal alone angry ("Thirty years, and he has never once said good morning!"); 4 Verma alone angry ("That tailor sells torn cloth at double the price!"); 5 both walk toward the stall from opposite sides; 6 hands meet on the single samosa, freeze; 7 Verma "After you, Chacha. Please."; 8 Jalal "No, no, Verma ji. You first."; 9 bowing, pushing the plate; 10 Bablu: "Chacha, Verma ji! A fresh batch of fifty samosas!" then they laugh and clink.

## Mistakes already made — never repeat
1. Put a table/stall in the middle of the road (place picture approved twice by Gemini — critic missed it).
2. Two samosas in shots that should show one.
3. Bablu missing from stall shots.
4. Video model did not perform scripted actions (too many actions per 6 s shot). Keep ONE simple action per shot.
5. Wasted money remaking shots for tiny action details. Remake only when face or place breaks.
6. Deleted a helper (`ck_join_score`) during refactor and crashed a paid run — run an undefined-name check before any paid run.
7. Did not tell him early that the builder cannot hear. Be honest about limits.

## How to report to him
Plain, direct, numbered lists, no jargon. Honest results, even bad ones. Say money spent and balance. WaveSpeed balance about $7 on 24 Dec.

## Shot design rules (Mohammed, 24 Dec 23:51) — many short shots, fast, perfectly continuous
- Break every scene into as MANY short shots as possible (about 2-4 seconds each, one simple action each). Cost is per second of video, not per shot, so more shots do not cost more, and a failed short shot is cheap to redo.
- Every shot gets a CONTINUITY CARD written before anything is drawn: place map (what is left/right/far/near), time and light, who is in frame and where, what each person wears and holds, object COUNTS (e.g. exactly one samosa), direction and speed of movement, the exact start state and end state of the shot.
- FAST + CONTINUOUS: draw one still KEYFRAME per shot boundary first (parallel, free). Check every keyframe (Gemini twice, Codex, Claude). Then make all clips IN PARALLEL, each clip from its start keyframe to the next keyframe (image-to-video with first and last frame). Do not chain clips one after another unless the parallel method fails a small test.
- Test the first-frame + last-frame method on 2 clips (cheap) before trusting it for a whole film.
- All agents work as one team and aim for what human film crews would make. Agents rate every keyframe and clip; the majority decides; the final report lists any doubts.

## Reference bank and continuity over time (Mohammed, 24 Dec 23:54)
- Before any shot, build a REFERENCE BANK once per story: for every character a face close-up AND a full-body picture (front, plus one side view) in their exact dress; for every location a master picture (and a second angle); for every important prop its picture. Each reference is checked by all critics and then FROZEN (never redrawn mid-story).
- EVERY shot card lists which references it uses, and they are attached to that shot's image/video request. When a character, place or prop returns after several shots, the SAME frozen references are attached again, plus the last approved frame where that character appeared, so look, dress, face, body, colour, light and location do not drift.
- Continuity covers: look, dress, colour, lighting, location and geography, face and facial features, body, emotion on faces, mood, dialogue, idea, feel and the story's direction. A shot that breaks any of these fails.
- Keep animals and birds to the MINIMUM (they cause many problems). Use them only when the story needs them, and then with their own frozen reference pictures.
- MOOD TRACK: write one line per beat: emotion, light, colour palette, music (one or two local instruments), location. Light, colour, music and background must all match that beat's mood and move the story forward. A shot that does not push the story ahead is cut.
- The model accepts only a few reference images per call, so each shot card must pick the 2-4 most important references for that shot, not all of them.

## Update 25 Dec 11:21 IST
Mohammed chose the direction: test Veo 3.1 (Gemini) AND keep Wan 3.0 in the same test; Gemini (via Gemini CLI GitHub Action, existing GEMINI_API_KEY) becomes main builder/orchestrator. See GEMINI.md for the first job. Veo facts: reference images, first/last frame and extension exist in the Gemini API but need the PAID tier; clips are 8 s with native audio; one developer report says reference images returned 'not supported' in some regions; voice consistency per character across clips is unproven.

## Update 25 Dec 11:55 IST — Business mode + real-media bank + idea scraping
Mohammed's goal: an enterprise making many videos for social media as his livelihood (own channels, mixed content, worldwide English). First formats: 15 s, 30 s, 1 min vertical. Make the 1-min film first and cut the 15 s and 30 s versions from the same shots (each cut gets its own hook and ending). Monthly spend ceiling: not yet stated by him — NEVER spend without his explicit yes naming action and amount. "Free-first" is dropped: pick the best tool per job on quality per dollar.
YouTube (July 2026) demonetises channels that look mass-produced/repetitive, off-putting, or use AI personas on sensitive topics. So: several channels, each with its own characters, place and theme; every video has its own story and insight; no template look.

### Real-media bank (Mohammed chose: real FREE-LICENCE media mixed with AI shots)
Use real photos, footage and sounds ONLY from sources whose licence allows reuse: Wikimedia Commons, Pexels, Pixabay, Internet Archive public-domain items, NASA, Freesound (CC0 only unless credit is given in the description). For every item saved, record in media_bank/INDEX.csv: file, source URL, licence name, licence page URL, date, author. Re-read the licence page when downloading; terms change. No identifiable real people, brands, logos or news footage. Never rip clips or audio from other people's videos, TV, or paid sites. Gemini critic checks every real item fits the shot (place, light, season, culture) before use.

### Idea scraping and bank (all agents)
Agents search public, open sources (public web pages, open datasets, public-domain stories, trend lists) for story ideas, then REWRITE as new original fiction. No real people, victims, politicians, parties or brands. Add each idea to ideas/IDEA_BANK.md with scores 1-10 (relatable, uplifting, fresh, believable, doable in 15/30/60 s vertical, real-media fit). Highest total builds next; ties go to Mohammed. Critic (Gemini) reviews the story BEFORE anything is made.

## Spending rule (Mohammed, 25 Dec 11:55 IST) — applies to ALL agents
No monthly ceiling. Flow per video: idea chosen -> Gemini critiques -> Mohammed reads and okays the script -> agent sends ONE short message naming the exact action, tool and amount -> Mohammed answers yes -> only then paid steps run. If a run would exceed the approved amount it stops and asks again. YouTube/social upload is a separate explicit yes (tick the altered/synthetic box). Auto-pay stays OFF; keys only in GitHub secrets; Mohammed pays on provider pages himself.

## ORIGINAL COMEDY ONLY (Mohammed, 26 Dec 22:24 IST)
Do NOT adapt folk tales, reels, TV, films or books. Write our OWN comedies around ONE constant signature character (see series/RUBBER_BAND_RAGHU.md): same look, same catchphrases, same cast, new problem each episode. Rejected: Dadi's Password, the transplanted folk tales. Every comedy needs at least 5 real laughs listed by the critic. Cheapest production first (one location, 3 characters, one action per shot).
Publishing: see docs/PUBLISHING.md. NEVER upload without Mohammed's explicit yes naming the video and platform; always declare altered/synthetic content.

## Kids comedy series (Mohammed, 27 Dec 10:37): see series/LITTLE_GROWN_UPS.md. Main tools: Gemini + Veo. Scripts first; no spend without his yes naming the amount.

## Main series now (Mohammed, 27 Dec 10:40): series/HARBOR_HOLLOW.md — The Last Light of Harbor Hollow, 30 daily episodes of 45-60 s, kids about 10, Western look. LITTLE_GROWN_UPS stays as a second, lighter series.

## Narrator rule (27 Dec 10:49): every Harbor Hollow episode has THE KEEPER, one fixed warm narrator voice recorded as a separate track; recap line from Ep 2; cast joins faster (Mei Lin Ep3, Amara Ep6, Neel Ep9, Tala Ep12).

## Critics (27 Dec 10:55): writer = Claude (now) / Gemini (when builder works); critics = Gemini AND ChatGPT GPT-6.3 Astra (both see and hear). Claude Code removed as critic. Evidence decides disagreements.

## Writers' room (27 Dec 11:00): ideas and scripts come from Claude + Gemini + ChatGPT debating (max 3 rounds, rubric decides), then Mohammed approves. See docs/CONTINUITY.md step 0.

## PIPELINE (27 Dec 2026, built after API tests)
Video model: gemini-omni-1.2-flash via Interactions API (Veo is gone from the API). About 0.07 USD per second at 720p. Shot sheets: pipeline/episode1.json, cast and frozen voice text: pipeline/cast.json. Workflow make-shot (one shot per run, needs approved_usd >= estimate, dry_run=yes is free), critic = Gemini (gemini-3.8-flash) automatically, ChatGPT video critic still to build. Clips saved on branch ep1-clips. join-episode workflow joins them (free). Narrator (TTS model gemini-3.8-flash-tts) and one music track are the next to build. Laws in docs/CONTINUITY.md: staging, point of view and scale, emotion, one feeling per shot, same faces and voices. No paid run without Mohammed's yes naming the amount.
KEYFRAME METHOD (Mohammed 27 Dec 14:23): per shot make a START picture and an END picture first (Nano Banana 3, gemini-nano-banana-3, about 0.034 USD each), critics (Gemini + ChatGPT) check and fix them up to 3 tries, then the video model animates start to end (Omni first-frame/last-frame input). The END picture of shot N is the START picture of shot N+1. Character reference sheets are made once and passed to every image. Workflows: make-keyframes, then make-shot.

## Build order (Dec 28 22:55): remaining work is in docs/BUILD_SLICES.md. Give the builder ONE slice at a time, check it, then the next. Free tests before anything else: scripts/script_lint.py and scripts/rehearse.py. The Episode 1 script is v3, 13 shots; older shot rules above that ask for many camera beats are history.
