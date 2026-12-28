# Story Studio: remaining work, one slice at a time

Roles: lead and builder AI = ChatGPT/Codex. Critic AIs = Gemini, Manus, Claude.

**Paste this above every slice prompt:**
> You are the builder AI for the public GitHub repo MARONETWO/story-studio. Read docs/BUILD_SLICES.md, docs/LAWS.md and docs/SCRIPT_STANDARD.md first. Do ONLY the slice below, then stop. Spend no money. Never change any .github/*.txt file (that starts runs). Never put keys in the repo. The slice is finished only when its "Done when" checks pass AND `python3 scripts/script_lint.py` and `python3 scripts/rehearse.py` both say OK. Then report in simple words: what works now, what is untested, what is next. If you are stuck after 3 tries, stop and say why.

## Already finished (Dec 28). Do not rebuild
- **Safety net:** stop after 2 failed shots in a row, cost cap per shot, dead critics never count as a pass, old pictures are never reused with a new script. Proved free by scripts/rehearse.py.
- **Script v3:** 13 shots, 60 s, one action and one camera move each. pipeline/episode1.json is the only script; docs/SCRIPT_EP1.md is printed from it.
- **Keeper's voice** is placed at the exact second written in the script.

## Slice 1: Run the free tests automatically
- **Goal:** a mistake is caught minutes after it is saved, before any money is spent.
- **Context:** the two free tests are scripts/script_lint.py and scripts/rehearse.py. They need ffmpeg and pillow, no keys.
- **Build:** .github/workflows/free-tests.yml that runs both on every push to pipeline/, scripts/ or docs/. In make-episode.yml run both before the step "Make the episode", so a failure stops the paid step. Change the default last_shot there from 10 to 13.
- **Leave out:** anything that calls a paid service.
- **Done when:** the workflow is green on main, and a branch with a deliberately broken shot sheet goes red.

## Slice 2: Honest cost counter
- **Goal:** the run stops on real cost, not on a guess.
- **Context:** kf.spent in scripts/make_keyframes.py is an estimate and was too low on Dec 28.
- **Build:** read the usage numbers returned by each API call, multiply by the provider's current published price (put prices in one file with the date checked), and keep the estimate beside it. The ceiling uses whichever is higher.
- **Leave out:** changing providers.
- **Done when:** store/REPORT.md shows "estimate" and "counted" for each shot, and rehearse.py has a new check that the run stops when "counted" passes the ceiling.

## Slice 3: One cheap test clip first
- **Goal:** a bad method costs under 1 dollar, not a whole run.
- **Context:** shot 7 (the lamp, the lid and the beam) is the hardest. Shot 1 is the opening.
- **Build:** a request line canary=yes that makes only shots 1 and 7 with their pictures and critics, writes store/CANARY.txt, and blocks shots 2 to 13 until it says PASS for the current script. Passed canary clips are reused, not bought again. Shot 7 must be able to make its own start picture here.
- **Leave out:** other shots.
- **Done when:** rehearse.py proves a full run refuses to start without a PASS and does not buy shots 1 and 7 twice.

## Slice 4: Repair a failed shot once
- **Goal:** a failed shot fixes itself once, then stops.
- **Context:** critic text is in store/shotN_critic.txt. scripts/script_director.py shows how to call ChatGPT.
- **Build:** scripts/repair_shot.py: takes one shot sheet and its critic text and returns a simpler sheet with the same words, props, start framing and end framing. It must pass script_lint.py. The runner uses it for the second try only.
- **Leave out:** other shots, new story ideas, a second repair.
- **Done when:** rehearse.py shows one repair, then a stop if it fails again.

## Slice 5: Exact sounds added afterwards
- **Goal:** the lever clunk, foghorn and engine land at the right second.
- **Context:** the video model cannot hit exact seconds. Times are in the shot sheet.
- **Build:** a "cues" list in the shot sheet (second, sound file, loudness) and mixing for it in scripts/finish_episode.py. Use only CC0 sounds and record each in media_bank/INDEX.csv.
- **Leave out:** music.
- **Done when:** a test mix has the clunk within 0.1 s of its written time.

## Slice 6: One music track
- **Goal:** quiet music under the whole episode. Today NO music is added, although the script describes it.
- **Build:** in finish_episode.py mix one licensed track of one or two instruments: very low under speech, slightly up in gaps, silent when the lighthouse dies in shot 3. Final loudness -14 LUFS, peak -1 dBTP. Record the licence.
- **Leave out:** songs and singing.
- **Done when:** every spoken line is clearly louder than the music and the loudness numbers are printed.

## Slice 7: Make the episode (paid, needs Mohammed's typed amount)
- **Goal:** the finished episode inside his ceiling.
- **Context:** the rough estimate is 7 dollars if every first try passes. Allow more for retries.
- **Build:** nothing new. After his yes with an amount: canary first, then first=1 and last=13.
- **Done when:** store/episode1_final.mp4 exists, or the run stopped on purpose with a report.

## Slice 8: Final check and private upload
- **Goal:** he watches one finished file and decides.
- **Build:** Gemini and Manus watch the whole film against docs/SCRIPT_EP1.md. Send him the film. After his separate yes, upload PRIVATE with the AI-content box ticked. Fix scripts/youtube_upload.py first: it says "not made for kids" while the series file says made for kids; ask him which is right.
- **Done when:** FINAL_CHECK.txt exists and he has the film.

## Slice 9: Episode 2 on the same machine
- **Goal:** a new episode needs a new script file and nothing else.
- **Context:** file names say episode1 in many scripts.
- **Build:** an EPISODE setting that picks pipeline/episodeN.json and its own store folder; reuse the same character and prop reference pictures.
- **Leave out:** writing Episode 2.
- **Done when:** rehearse.py passes for Episode 1 and for a 3-shot fake Episode 2.
