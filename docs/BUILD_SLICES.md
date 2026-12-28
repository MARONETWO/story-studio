# Story Studio: remaining work, slice by slice

Updated Dec 28 2026 (night). Replaces the earlier list. ONE slice per job. Do not read ahead and build later slices.
Roles: lead and builder AI = ChatGPT/Codex. Critic AIs = Claude, Gemini, Manus. The builder never approves its own slice.

## Rules for every slice
1. Read this section, then only your slice.
2. NO PAID CALLS. Slices 1 to 8 are free. Do not add or edit `.github/make-episode-request.txt` except where Slice 1 says so: any push that changes that file starts a run.
3. Work on a branch named `slice-N`, open a pull request, and stop. A critic AI reads the change and runs the checks before it is merged.
4. Change only the files your slice names. No secrets in the repo.
5. Finish with: what now works, what was tested (command and result), what is still open. If stuck twice on the same thing, stop and say so.

## Why the Dec 28 run failed (facts, from the code, the report and the script file)
- Shots 1 to 5 all failed and about 5.34 USD was counted in that run.
- `pipeline/episode1.json` holds two scripts at once: new action text and old leftover fields. The critics were given both, so some clips could not satisfy either.
- A critic that is down or gives an empty answer counts as PASS.
- Paid video is made even when both picture checks failed.
- Each run has a ceiling, but nothing adds up spending ACROSS runs.

---

## Slice 1: Stop unsafe spending
**Goal:** no paid step follows a failed or missing check.
**Context:** `scripts/make_shot.py` (`hard_ok`, `critic2`), `scripts/make_keyframes.py` (`make`), `scripts/make_episode.py` (`keyframes`, `video`, `main`). `tests/safety_check.py` already exists and fails today.
**Build:**
1. `hard_ok`: an answer passes only if every hard item number is present and none is FAIL. Empty or partial = not checked, never PASS.
2. `critic2`: remove the `VERDICT: PASS` written when the ChatGPT call crashes. One critic down: the other decides. Both down: the shot is "NOT CHECKED" and the run stops.
3. `make` returns True or False. `keyframes` returns False if the START or END picture failed. `main` then makes no video for that shot and stops the run, because the next shot starts from that END picture.
4. Save the picture result per shot, so a restart does not treat a failed picture as good just because the file exists.
5. An empty council plan stops the run before pictures.
6. In `.github/workflows/make-episode.yml` add a `concurrency` group so two runs can never overlap.
7. Set `dry_run=yes` and `ceiling=0` in `.github/make-episode-request.txt`. It is currently loaded with `dry_run=no` and `ceiling=5.50`. (This push starts one free dry run. That is expected.)
**Leave out:** script text, pictures, prices.
**Done when:** `python3 tests/safety_check.py` prints three PASS lines and exits 0.

## Slice 2: One spending record across all runs
**Goal:** a crash, re-run or double start cannot spend the same approval twice.
**Context:** `charge()` in `scripts/make_keyframes.py` only counts inside one run. Provider calls are in `make_keyframes.py`, `make_shot.py`, `make_episode.py`, `finish_episode.py`.
**Build:**
1. Request file gets two new lines: `approval_id=` and `approved_total=`. No id = no paid run.
2. Before each paid call, write a line to a spending record: approval id, shot, step, estimate, status "started". Store it on its own branch `spend-ledger` and push it before the call. If it cannot be saved, do not make the call.
3. After the call, add "done" with the counted cost where the answer reports usage. A call with no answer stays "unknown" and keeps its full estimate.
4. Retry only calls the provider clearly refused (429 or 503 before work started). Never repeat a call that was sent and got no answer.
5. Stop when the total for that approval id reaches `approved_total`.
6. `REPORT.md` shows estimate and counted cost per shot.
**Leave out:** a new website or dashboard.
**Done when:** a free test with fake providers shows: a second run with the same id continues from the old total; a failed record save makes zero calls; an unanswered call is not repeated.

## Slice 3: Never reuse or lose saved work
**Goal:** old pictures, clips, voices and plans are not reused after the script changes, and old work is not destroyed.
**Context:** `make_episode.py` reuses any file that exists, including old council plans in `store/ledger.json`. `finish_episode.py` reuses `keeperN.wav`. The workflows force-push a fresh `ep1-clips` branch, which removes its history.
**Build:**
1. Save a fingerprint beside each result, made from that shot's sheet, `cast.json`, and the pictures used. Reuse only when it matches. For keeper voice use the line and voice name.
2. When a shot's END picture changes, the next chained shot is out of date too.
3. Before saving `ep1-clips`, copy the current branch to `ep1-clips-backup-<run number>`. Keep the last 5.
**Leave out:** changing the script.
**Done when:** a free test shows that changing one word in shot 3 remakes shot 3, and shot 4 if its start picture changed, and nothing else; a backup branch exists before the new save.

## Slice 4: One script, one truth
**Goal:** no field in the script contradicts another.
**Context:** `pipeline/episode1.json`, `pipeline/cast.json`, `docs/LAWS.md`. The newest action text wins. The person who owns the project decided: characters do not turn to the camera or to each other, the camera moves, the narrator is only a voice.
**Build, in `episode1.json`:**
1. Shot 1: light is cool from the start; remove "warm" from `continuity` and `mood_track`. Delete `the rise from ankle` leftovers.
2. Shot 2: the narrator line is spoken 0 to 2 s, then about 1 s of quiet. Remove "No narration". The beam falters while he speaks and is dark by about 2 s.
3. Shots 2 to 10: time is the same late blue-hour dusk. Remove "night", "moonlight" and "moon glow".
4. Shot 3: add SANA to `characters`. She is in the action, but her reference picture is not attached.
5. Shot 4: goggles stay on the forehead. Remove "goggles down" from `makeup` and `summary`. The lunchbox rests on the rail shelf.
6. Lantern: one description everywhere. Brass electric lamp, bolted above the centre of the rail shelf, hood pointing straight down. Remove "hangs on a bracket on the left pier post".
7. Shot 5: the lunchbox is on the shelf and Sana steadies it. Remove "Sana stands at the left post holding", "small hand mirror" and "warm glow".
8. Shot 6: the light bounces once, off the lid. Remove "mirror to mirror", "golden" and "one bright straight path across the thick fog".
9. Shot 8: starts on the upper landing. Remove "raced up", "open door at the foot" and running looks.
10. Shot 9: Sana points at the button. Remove "sniffed" and "Sana holding the button".
11. Shot 10: nobody touches the button. Remove "Safia holds" and "Safia's single word". Safia puzzles over the V; she does not recognise it.
12. Every shot: `cam_move`, `camera` and `shot_size` agree with `cam_start` and `cam_end`. Move `changes_v2` history out of the file into `docs/SCRIPT_HISTORY.md`; it is being sent to the critics.
**Build, in `cast.json` and `LAWS.md`:**
13. Remove "they turn only the head and shoulders a little toward each other", "his unseen view" and "the camera is still unless".
14. Lighthouse: on a headland ahead and to the left. `LAWS.md` section 10 still says the shore side.
15. Delete rules marked superseded from `LAWS.md` instead of leaving both versions.
**Leave out:** new story ideas, new lines, shot timing.
**Done when:** `script_lint.py` passes and a critic AI, reading only the final file, finds no two statements that disagree.

## Slice 5: Make the shots possible for a video model
**Goal:** each shot asks for one clear event and one camera move.
**Context:** Slice 4 is merged. Clips failed on exact times, six-part camera moves and a mirror the model drew wrongly.
**Build:**
1. Split shot 1 into two 5 s shots: the streak and "Is it food?" joke; then Safia noticing the boat. The episode becomes 11 shots, numbered 1 to 11, still 60 s. Update the defaults and texts that say 10 shots, in `make_episode.py` and `make-episode.yml`.
2. The hook must explain itself: the light streak on the lunchbox looks like a pale round pancake for a moment, so "Is it food?" is funny.
3. In video prompts replace exact seconds with order: first, then, last. Keep exact times only in the sound cue list (Slice 7).
4. One continuous camera move per shot, in one sentence. Keep `cam_start` and `cam_end`. The camera still always moves.
5. Describe the mirror simply: "the lunchbox lid, open halfway like a ramp, its shiny outside facing the lamp and the sea". Keep angles and hinge details only in notes.
6. Leave tiny details (hovering cuff, buckle, hand beside switch) out of video prompts.
7. Every START picture text equals the previous END picture text, except where `chain_exception` explains a cut.
**Leave out:** changing dialogue words, except to fit the time.
**Done when:** lint passes; the total is 60 s; every spoken line fits its shot at a calm speed with about 1 s after the narrator; Gemini, Manus or Claude has read it once. Maximum 3 review rounds, then stop.

## Slice 6: Free checks before paid checks
**Goal:** cheap mistakes are caught by plain code.
**Context:** `scripts/script_lint.py`, `scripts/grade_check.py`, `make_episode.py`. Shots 2, 4 and 5 had START and END pictures that were nearly the same, so the camera barely moved.
**Build:**
1. Lint also fails on: a character named in the action but missing from `characters`; banned leftover words from Slice 4; a START text that differs from the previous END text; a wrong total length; the same shot number twice.
2. Compare START and END pictures. Nearly identical = remake the END picture before any video.
3. Check each clip for length, sound present, not frozen, not black, before any critic is called.
4. Run the look check on pictures too, not only on clips.
**Leave out:** new AI critics.
**Done when:** a test copy broken on purpose in each way is caught, with zero paid calls.

## Slice 7: Exact sounds in the final mix
**Goal:** clicks and other timed sounds land on the right moment.
**Context:** `scripts/finish_episode.py` already places the narrator. It starts every narrator line 0.3 s into its shot, whatever the script says; shot 10 needs about 0.6 s.
**Build:** a small cue list per shot (time, sound, level), including the narrator start time. Mix sounds at those times. Use only sounds with a free commercial licence and note the source in `docs/SOUNDS.md`.
**Leave out:** music.
**Done when:** a test mix has the switch click and the narrator within 0.1 s of the listed times, measured with ffmpeg.

## Slice 8: Repair once
**Goal:** one failed shot gets one simpler second try, then the run stops.
**Context:** critic notes are in `store/shotN_critic.txt`. `scripts/script_director.py` shows how ChatGPT is called. Today the second try only adds the complaints to an already long prompt.
**Build:** `scripts/repair_shot.py` reads the shot and critic notes and returns a shorter shot with one action and one move. It may not change the story, lines, characters, START picture or END picture. Its cost goes through the Slice 2 record.
**Leave out:** a third try, or changes to other shots.
**Done when:** a fake failing shot gets one rewrite, then stops.

---
### Paid gate. Slices 9 to 11 need a new typed yes from Mohammed with an amount. The earlier "go 10" has mostly been used and must not be reused.

## Slice 9: One cheap test
**Goal:** prove the hardest idea for little money before the whole episode.
**Build:** make only the light-bounce shot (lamp to lid to sea) with its two pictures, then stop. If critics fail it, simplify the script, not the critics.
**Done when:** the shot passes and its counted cost is reported, with a new estimate for the full episode based on that real cost.

## Slice 10: Full episode
**Goal:** all 11 shots inside the approved total. No new code.
**Done when:** `episode1_final.mp4` exists, or the run stopped on purpose with a report.

## Slice 11: Final check and delivery
**Goal:** Gemini and Manus watch and hear the whole film. Mohammed receives the video.
**Done when:** `FINAL_CHECK.txt` lists each shot as good or to redo. Publishing always needs his separate yes.

## Prompt to start any slice (change only the number)
Read docs/BUILD_SLICES.md in MARONETWO/story-studio. Build Slice 1 only, following "Rules for every slice". Open a pull request, show the test results, then stop.
