# GEMINI.md — read this first (handover to Gemini, 25 Dec 2026)
Read `AGENTS.md` in this repo completely: it holds ALL of Mohammed's rules, the team roles, shot-design rules, the reference bank, the Pehle Aap story and the mistakes never to repeat. Everything in AGENTS.md applies to you. Also read `ideas/IDEA_BANK.md`.

Your role now: main builder and orchestrator of Story Studio (Mohammed decided this on 25 Dec 11:21 IST), and you remain the first critic that sees and hears every picture and clip. Claude writes the story and shot plan and reviews code when Mohammed asks; Codex is a second checker/builder. Decisions between agents are made by evidence and 1-10 scoring (majority wins, ties to Claude).

## First job: VEO vs WAN test (cost cap in force: nothing paid without Mohammed's explicit yes naming the amount)
Compare, with the SAME two shots built from the corrected lane (left cloth shop, right stationery shop, chai stall built into the far wall) and the frozen faces of Chacha Jalal and Verma ji:
- Arm A: Veo 3.1 Lite through the Gemini API (reference images, first+last frame). Needs a PAID Gemini API tier that Mohammed must switch on himself; clips are 8 seconds with native audio.
- Arm B: Wan 3.0 on WaveSpeed (~$0.045/s at 480p), existing code in s.py.
Judge each arm on: same two faces and dress; same lane geography; steady voice per character (Veo makes its own voices: check they do not change between clips); the scripted action actually happening; object counts; join continuity. Write a short report with scores. Expected cost about $0.80 for Veo plus about $0.72 for Wan. Do NOT run paid steps until Mohammed says yes.

Never put keys in the repo. Use only the GitHub secrets already set (GEMINI_API_KEY, CF_API_TOKEN, WAVESPEED_API_KEY).
