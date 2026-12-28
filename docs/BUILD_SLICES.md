# Story Studio: build plan in slices
One slice at a time, one fresh job per slice. Builder AI = Codex. Critic AIs = Gemini and Claude. A slice is finished only when its checks pass.

This is the ONE plan. It replaces the plans made in the other chats.

## Finished on Dec 28 (tested with fakes; the first paid run is still to come)
A. Money guard: one door, booked before each paid call, limits per shot, day and approval.
B. Free checks before paid critics. C. Critics that can never pass by being absent. D. One script (v3, 13 shots, 60 s, frozen prop pictures) with a contradiction checker.
E. Runner that repairs, stops at the first bad shot, keeps good work and continues later. F. Safe saving with a backup. G. Upload lock.

## Paste this at the top of EVERY prompt
> Repo MARONETWO/story-studio. Read AGENTS.md (section PIPELINE v3), docs/SCRIPT_STANDARD.md and docs/LAWS.md first. Do only this one slice. Do not spend money, do not start paid runs, do not change .github/make-episode-request.txt, scripts/guard.py or any limit. Never put keys in the repo. Run python3 tests/test_safety.py before you finish; all tests must pass and you may not weaken them. Work on a new branch and open a pull request. Report in 5 short lines what works, what is untested.

## Slice 1: Exact sounds in the mix
**Goal:** the lamp lever, the foghorn and the far truck engine are heard at the right second.
**Context:** the event, foley and light_state of each shot in pipeline/episode1.json say what should be heard. scripts/finish_episode.py makes the final sound. Lamp lever = shot 7, foghorn = shots 3 and 4, truck = shot 13.
**Build:** 1. A field cues in the shot sheet: sound name, start second, loudness. 2. Those three sounds made with ffmpeg only. 3. finish_episode.build adds them. 4. script_lint checks that a cue fits inside its shot and is not on top of a spoken line, except the foghorn.
**Leave out:** music, voices, pictures.
**Done when:** a test film has the lever sound within 0.1 s of the written second and no sound is louder than the voices.

## Slice 2: One music track
**Goal:** one quiet track runs under the whole film. Today no music is added at all.
**Context:** slice 1 is finished. Each shot has a music line in words. At most two instruments.
**Build:** 1. The mixer accepts media_bank/music/episode1.wav if it exists. 2. Music goes down under every voice and comes up a little in the gaps. 3. media_bank/INDEX.csv must hold the licence of the file, or the mixer refuses it.
**Leave out:** choosing or making the music.
**Done when:** with a test tone the music is at least 12 dB under speech, and a file without a licence line is refused.

## Slice 3: Subtitles and AI label
**Goal:** the film has readable subtitles and the small AI-generated label.
**Context:** all words and times are in lines and keeper_lines in the shot sheets.
**Build:** 1. An .srt file from the shot sheets. 2. Subtitles drawn in the film, large, inside the safe area of a phone. 3. "AI-generated" small in a corner for the first 3 seconds.
**Leave out:** translations.
**Done when:** a test film shows each line at its time and no text leaves the frame.

## Slice 4: Real cost beside the estimate
**Goal:** the report shows the estimate and the real use for each paid call.
**Context:** guard.py books an upper estimate before each call. The answers from the services carry a usage field.
**Build:** 1. Save the usage field of each answer in store/usage.json. 2. A price list file with the date and web address of each price. 3. REPORT.md shows both sums for each shot, and a warning when real is higher than booked.
**Leave out:** changing guard.py or its limits.
**Done when:** a fake answer with known usage gives the right sum in the report.

## Slice 5: Script helper for a failed shot
**Goal:** when a shot fails, the builder AI suggests a simpler version of that one shot.
**Context:** store/shotN_critic.txt holds the reasons. The script may only change before a run, never during it.
**Build:** scripts/suggest_shot.py: reads the shot and the reasons, asks ChatGPT once through scripts/paid.py, writes suggestions/shotN.json. It must pass script_lint in a copy of the script.
**Leave out:** changing pipeline/episode1.json by itself.
**Done when:** with a fake ChatGPT a good suggestion is saved and a contradicting one is refused.

## Slice 6: Episode 2 without new code
**Goal:** the program makes any episode, not only Episode 1.
**Context:** names like episode1.json, episode1_final.mp4 and branch ep1-clips are fixed in the code. The prop names in script_lint.py and the place name for the colour check in make_episode.py are fixed too.
**Build:** 1. episode= in the request file picks pipeline/episodeN.json and its own saved branch. 2. The prop names and the checked place come from the episode and cast files. 3. Episode 1 still gives exactly the same prompts.
**Leave out:** writing Episode 2.
**Done when:** all tests pass for Episode 1 and for a small fake Episode 2.

## Slice 7: Health check each day
**Goal:** a broken key or missing model is found before a run day.
**Context:** the workflow preflight is free.
**Build:** 1. preflight runs once a day. 2. When it fails it opens one GitHub issue, and closes it when all is well again.
**Leave out:** any paid call.
**Done when:** a forced failure opens exactly one issue and a good run closes it.

---
## Paid steps: only after Mohammed types an amount
**P1. Test shot.** A new approval of 2.50, first=1, last=1. One shot with voice and critics. Report the real cost.
**P2. The film.** A new approval with an amount that fits the real cost of P1, first=1, last=13. Passed shots are kept, never bought twice.
**P3. Upload.** A separate yes. Private, AI box ticked, only if the whole-episode check passed.
