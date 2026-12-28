# Story Studio: remaining work, slice by slice

One merged list (Dec 28 2026, 23:30). It replaces both earlier lists. ONE slice per job.
Roles: lead and builder AI = ChatGPT/Codex. Critic AIs = Claude, Gemini, Manus. The builder never approves its own slice.

## Prompt to start any slice (change only the number)
> Read docs/BUILD_SLICES.md in MARONETWO/story-studio. Build Slice 1 only, following "Rules for every slice". Open a pull request, show the test results, then stop.

## Rules for every slice
1. Read this section, then only your slice. Do not build later slices.
2. No paid calls in slices 1 to 6. Never edit `.github/make-episode-request.txt`: a push that changes it starts a run.
3. Work on a branch named `slice-N`, open a pull request and stop. A critic AI runs the checks before it is merged.
4. Change only what your slice needs. No secrets in the repo.
5. These three must pass before and after your work: `python3 scripts/script_lint.py`, `python3 scripts/rehearse.py`, `python3 tests/safety_check.py`. They are free and need no keys.
6. Finish with: what now works, what was tested, what is still open. If stuck twice on the same thing, stop and say so.

## Finished on Dec 28. Do not rebuild
- **Unsafe spending stopped:** missing, partial or crashed critics never pass; failed pictures never lead to paid video; empty plan stops the run; two runs cannot overlap; the start file is set to a free dry run; free tests run before any paid step.
- **Old work never mixed in:** each shot has a fingerprint of its script page. Changed pages are remade, old files are kept in store/old. The clips branch is backed up before each save.
- **One script, one truth:** pipeline/episode1.json is the only script (v3: 13 shots, 60 s). docs/SCRIPT_EP1.md is printed from it. Contradicting laws were removed.
- **Shots a video model can make:** one action, one camera move, at most two character lines, about 600 to 750 words per prompt instead of 2,000.
- **Keeper's voice** starts at the second written in the script.

---

## Slice 1: Free tests on every change
**Goal:** a mistake is caught minutes after it is saved.
**Build:** `.github/workflows/free-tests.yml` runs the three free tests on every push and pull request. Needs ffmpeg and pillow only.
**Leave out:** anything that calls a paid service.
**Done when:** it is green on main, and red on a branch where one shot sheet was broken on purpose.

## Slice 2: One spending record across all runs
**Goal:** a crash, re-run or double start cannot spend the same approval twice.
**Context:** `charge()` in `scripts/make_keyframes.py` only counts inside one run, and it is an estimate that was too low on Dec 28. Provider calls are in `make_keyframes.py`, `make_shot.py`, `make_episode.py`, `finish_episode.py`.
**Build:**
1. Two new request lines: `approval_id=` and `approved_total=`. No id = no paid run.
2. Before each paid call, save a line (approval id, shot, step, estimate, "started") on a branch `spend-ledger`. If it cannot be saved, do not make the call.
3. After the call, add "done" and the cost counted from the usage the provider returns. No answer = "unknown", and it keeps its full estimate.
4. Retry only calls that were clearly refused (429 or 503). Never repeat a call that was sent and got no answer.
5. Stop when the total for that approval reaches `approved_total`.
**Leave out:** a dashboard.
**Done when:** free tests show: the same id continues from the old total; a failed save makes zero calls; an unanswered call is not repeated.

## Slice 3: Free picture and clip checks
**Goal:** plain code catches cheap mistakes before a paid critic is called.
**Context:** in the old run, shots 2, 4 and 5 had START and END pictures that were almost the same, so the camera barely moved.
**Build:** START and END nearly identical = remake the END picture once. Check each clip for length, sound, frozen picture, black picture and a jump cut inside the clip. Run the colour check on pictures too.
**Leave out:** new AI critics.
**Done when:** rehearse.py catches each fault made on purpose.

## Slice 4: Sounds and one music track
**Goal:** timed sounds land correctly, and there is music. Today NO music is ever added, although the script describes it.
**Build in `scripts/finish_episode.py`:** a cue list per shot (second, sound, loudness); then one quiet track of one or two instruments, very low under speech, silent when the lighthouse dies in shot 3. Final loudness -14 LUFS, peak -1 dBTP. Free commercial licence only, written in `docs/SOUNDS.md`.
**Leave out:** songs.
**Done when:** the lever clunk is within 0.1 s of its cue, and every spoken line is measured louder than the music.

## Slice 5: Repair once
**Goal:** a failed shot gets one simpler second try, then stops.
**Build:** `scripts/repair_shot.py` reads the shot and `store/shotN_critic.txt` and returns a simpler sheet. It may not change words, characters or the START and END pictures. The result must pass script_lint.py.
**Leave out:** a third try, other shots.
**Done when:** rehearse.py shows one repair, then a stop.

## Slice 6: Cheap test shot first
**Goal:** a bad method costs under 1 dollar.
**Build:** a request line `canary=yes` that makes only shot 7 (lamp to lid to sea), with its own two pictures. Shots cannot be bought in a full run until it has passed for the current script. A passed clip is reused.
**Done when:** rehearse.py shows a full run refused without the pass, and shot 7 not bought twice.

---
### Paid gate. Slices 7 and 8 each need a new typed yes from Mohammed with an amount. The earlier "go 10" must not be reused.

## Slice 7: Test shot, then the full episode
**Goal:** the finished episode inside the approved total.
**Context:** the rough estimate is 7 dollars if every first try passes. Report the real cost of the test shot and give a new estimate before the rest. If critics fail it, simplify the script, not the critics.
**Done when:** `store/episode1_final.mp4` exists with first=1 and last=13, or the run stopped on purpose with a report.

## Slice 8: Final check and private upload
**Goal:** Mohammed watches one finished film and decides.
**Build:** Gemini and Manus watch and hear the whole film. After his separate yes, upload PRIVATE with the AI-content box ticked. First settle one contradiction: `scripts/youtube_upload.py` says "not made for kids", `series/HARBOR_HOLLOW.md` says made for kids.
**Done when:** `FINAL_CHECK.txt` lists each shot as good or to redo, and he has the film.

## Slice 9: Episode 2 on the same machine
**Goal:** a new episode needs a new script file and nothing else.
**Build:** an EPISODE setting that picks `pipeline/episodeN.json` and its own store folder, reusing the same character and prop pictures.
**Leave out:** writing Episode 2.
**Done when:** rehearse.py passes for Episode 1 and for a 3-shot fake Episode 2.
