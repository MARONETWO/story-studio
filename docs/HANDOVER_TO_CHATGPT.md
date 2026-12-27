# HANDOVER: ChatGPT (Codex) is now the HEAD of Story Studio (Dec 27 2026, 18:55 IST)
READ ALSO: docs/VIDEO_FORMATS_BY_LENGTH.md (15 s to 30 min formats), docs/ALL_VIDEO_PROJECTS.md (every video project and shared know-how), docs/PROJECT_MEMORY.md (everything decided in the whole chat and memory) and docs/LAWS.md.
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
