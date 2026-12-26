# Higgsfield (via MCP) — notes for the Story Studio agents (25-26 Dec 2026)
Source: Mohammed's pasted notes from a promo Short ("Millionaire Cheat Code", Caleb_created, 25 Dec 2026, sponsored/affiliate style) plus public web pages. Treat the income claims in that video as promotion, not fact: YouTube Shorts pay about $0.03-$0.10 per 1,000 views (VidIQ), so $100/day needs roughly 1-3 million views a day.

## What it is
- Higgsfield MCP is an OAuth connector: you sign in to your Higgsfield account and it spends that account's plan credits. Works from ChatGPT or Claude chat (higgsfield.ai/mcp -> Add -> sign in). MCP requires a PAID plan; the Free plan cannot use it.
- It exposes many models (reported: Muse Video 2 by Meta, Kling 4, Seedance 2.5, Soul 2.0 characters, Nano Banana Pro / GPT Image 2 for images). Soul ID / Soul characters give a reusable face across clips.
- Reported test (third-party blog, unverified): the same shot cost 6 credits on Muse Video 2, 15 on Kling 4, 42 on Seedance 2.5. Credit price reported about $0.047-$0.0625. Clip length of that test not stated.
- Plan prices differ between sources ($15-$19/month Starter, ~$35 Creator, $47-$59 Plus). One source says Starter includes commercial use; another says commercial licence starts at Creator. CHECK the live pricing/licence page before any purchase: commercial rights matter for monetised channels.
- Auto-retry and credit quotes: the MCP may not show an exact price before it renders.

## How the studio uses it
- Higgsfield is ONE CANDIDATE video/face-consistency generator, tested against Veo 3.1 (Lite/Fast) and Wan 3.0 on the SAME two shots. Judge on: same faces and dress, same place, steady voice per character, scripted action actually happening, object counts, cost per usable second, commercial licence.
- It is a monthly subscription + chat-driven connector, not (yet) a pay-per-clip API we can call from GitHub Actions. If it has an API/CLI that can run unattended, Gemini investigates and reports; do NOT assume.
- Never subscribe or generate without Mohammed's explicit yes naming the action and amount (see Spending rule in AGENTS.md). Never ask him to paste passwords or keys in chat; he signs in himself.

## Guardrails copied from the pasted config (they match ours)
require explicit approval before any render; max 1 concurrent paid job; dry-run/shot list first; NO auto-retry on paid calls; start with batch size 1 to confirm face and voice before a bigger batch; report job IDs and costs.
Prompt phases: (1) plan with no paid calls, (2) shot list + credit estimate, (3) STOP and ask Mohammed to reply APPROVE with the amount.
