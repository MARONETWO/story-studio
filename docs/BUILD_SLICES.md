# Story Studio: remaining work in slices (one prompt at a time)

Roles: lead AI = ChatGPT, builder AI = ChatGPT/Codex, critic AIs = Gemini, Manus, Claude.
Rules for every slice: read docs/MOHAMMED_WORDS.md and docs/LAWS.md first. Never put secrets in the repo. Never start a paid run without the ceiling in .github/make-episode-request.txt. Do one slice, check it, report in simple words, then stop.

## Slice 1: Safety net check (already built, verify only)
Goal: a run can never keep spending on the same flaw.
Context: scripts/make_episode.py has a circuit breaker (stop after 2 shots in a row do not pass) and SHOT_CAP (default 1.40 USD).
Build: nothing new. Read the code, write a short test using dry_run that proves both stops work.
Leave out: video, pictures, scripts.
Done when: dry-run shows "CIRCUIT BREAKER" and "SHOT CAP" lines for a fake failing shot, and nothing is charged.

## Slice 2: Honest cost counter
Goal: the report shows estimated and real cost per shot.
Context: kf.spent in scripts/make_keyframes.py is an estimate and was too low on Dec 28.
Build: log each API call's token or second count and multiply by the real price; keep the estimate too; show both in REPORT.md.
Leave out: changing prices of providers.
Done when: REPORT.md has "estimate" and "counted" per shot and the run stops if "counted" passes the ceiling.

## Slice 3: Cheap test clip gate
Goal: before a full run, make one 3-second clip of the hardest shot (shot 1 first half) and stop if critics fail it.
Context: Omni 1.2 Flash about 0.07 USD per second; make_shot.py makes clips; critic2 judges them.
Build: a request line canary=yes that makes only shot 1 at 3 s, writes CANARY.txt, and blocks the full run until CANARY says PASS.
Leave out: any other shot.
Done when: dry-run prints the canary plan and cost under 0.40 USD; the full run refuses to start without a PASS.

## Slice 4: Self-repair once
Goal: when a shot fails, ChatGPT rewrites only that shot into simpler words and one camera move, and the shot is tried once more.
Context: critic text is saved per shot (store/shotN_critic.txt); scripts/script_director.py shows how to call ChatGPT.
Build: scripts/repair_shot.py: reads the shot sheet and critic text, returns a simpler shot sheet; the runner uses it for the second try only.
Leave out: changing other shots; more than one repair.
Done when: a fake failing shot gets one rewrite and then stops if it fails again.

## Slice 5: Script fixes (the 8 loopholes)
Goal: script version that avoids the known traps.
Build, in pipeline/episode1.json (then run scripts/script_lint.py):
1. Replace exact-second light and flash events with "around 2 to 3 s".
2. Split shot 1 into 1a (about 5 s, Sana's joke) and 1b (about 5 s, Safia notices the boat); keep total 60 s.
3. Describe the mirror as "a flat polished tin tray tilted like a ramp".
4. Give the Keeper line in shot 2 times: 0 to 2 s, then 1 s of quiet.
5. Change "Safia recognises the V" to "Safia puzzles over the V".
6. Make the opening streak look like a glowing pancake on the lunchbox.
7. Remove tiny details (cuff hovering, hand beside switch) from the video prompts; keep them in notes.
8. Check Barnaby's cap and boat colours against pipeline/cast.json.
Leave out: new story ideas.
Done when: lint passes, total is 60 s, and every shot start picture equals the previous end picture.

## Slice 6: Sounds placed in the mix
Goal: exact clicks and flashes sounds are added in post at the right second.
Build: in scripts/finish_episode.py add a small cue list (time, sound file or generated tone) read from the shot sheet; mix at the given second.
Leave out: music.
Done when: a test mix has the click at the stated second (checked with ffmpeg).

## Slice 7: Pictures and videos run
Goal: make the episode inside the ceiling Mohammed typed.
Build: nothing. Push .github/make-episode-request.txt with the ceiling, first=1, last=10.
Done when: episode1_final.mp4 exists or the run stops on purpose with a report.

## Slice 8: Whole-episode critics and delivery
Goal: Gemini and Manus check the final video; Claude sends it to Mohammed.
Done when: FINAL_CHECK.txt exists and the final mp4 is sent to him.
