# SCRIPT STANDARD (every script, every project, every length). Shared with ChatGPT/Codex, Gemini, Manus, Claude.
All the critique and all the fixes are made at SCRIPT level first. A shot sheet is incomplete (and blocked by scripts/script_lint.py) unless it has:
1. beat and pov (whose eyes)
2. action + dialogue, in turn, never overlapping; narrator first
3. faces: each character's emotion
4. reactions: how EACH other character emotes while one speaks, and after the line ends (speaker and listeners both act)
5. makeup/look: skin, hair, outfit state, wet/dust/sweat, identical across shots unless the story changes it
6. camera: start framing, end framing and exactly ONE slow move that lasts the whole shot (proved on Dec 28: six moves in one 5 s clip came back as a still camera or a jump cut)
7. lighting + light_state: sources, direction, colour; continuity of brightness and grade
8. continuity: time of day, colour grade, brightness, speech, dialogue, story, camera link to the neighbouring shots
9. ambience + foley: the sound of every visible movement (what moves, what shakes); NATURAL SOUNDS ONLY, no extra or invented sounds, no music inside the clip
10. music cue (mixed later) and transition_out
Everything here is read by every agent before judging. Critics judge the finished picture or video against these fields.

11. ONE action per shot, at most two character lines, each line with a start and end second; the Keeper's words live only in keeper_lines, never in action.
12. pipeline/episode1.json is the only script. docs/SCRIPT_EP1.md is printed from it by scripts/render_script.py.
13. Every prop that matters has one frozen description and one reference picture (cast.json, props).
