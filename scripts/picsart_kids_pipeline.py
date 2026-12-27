#!/usr/bin/env python3
"""
Kids Shorts ideation + optional Picsart job submission.  (stdlib + requests)

SAFE BY DEFAULT: running it only prints 5 original concepts and the request it WOULD send (dry run).
A paid job is submitted only when ALL of these are true:
  1. you pass --submit
  2. PICSART_API_KEY and PICSART_VIDEO_WORKFLOW are set (keys come from GitHub secrets / your shell, never from chat)
  3. PICSART_APPROVE=YES  (Mohammed's explicit yes for this run)
  4. the number of jobs does not exceed PICSART_MAX_JOBS (default 1)
Failed paid jobs are NEVER retried automatically.

Endpoints used are the ones in the handoff spec and Picsart's API reference:
  POST {base}/workflows/{workflow}/submit   -> response.id
  GET  {base}/workflows/{workflow}/{id}/result -> response.status in ACCEPTED|IN_PROGRESS|COMPLETED|FAILED
Parameter names differ per Picsart model/workflow. The defaults below (prompt, aspectRatio, duration, generateAudio) are a
GUESS; set PICSART_PARAMS_JSON to override them for your chosen workflow (check the model page / `gen-ai models info`).
"""
import argparse, json, os, sys, time
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List
try:
    import requests
except ImportError:
    requests = None

PICSART_API_BASE = "https://api.picsart.com"
PICSART_MCP_URL = "https://api.picsart.com/gen-ai/mcp"

# Everything the source video said is kept as UNVERIFIED metadata. Nothing here is a financial promise.
SOURCE_BRIEF: Dict[str, Any] = {
    "video_url": "http://www.youtube.com/watch?v=8a6NtyzOl7M",
    "creator": "hannah banana",
    "published_date": "2026-12-04",
    "unverified_claim": {
        "hourly_rate": "$90/hour",
        "income_tier": "5 figures",
        "time_commitment": "~1 hour/day on a laptop",
        "note": "Marketing claims from an affiliate-style Short. Not evidence of earnings.",
    },
    "video_examples": ["The Dancing Baby Animals", "The Fruit That Came Alive", "Two otters sharing an orange (3D-style preview)"],
    "monetization_guardrails": {
        "ypp_requirements": "1,000 subs + 4,000 watch hours (365 d) OR 10M Shorts views (90 d)",
        "made_for_kids_limits": [
            "no personalized ads",
            "no comments / notifications / miniplayer / save-to-playlist",
            "mass-produced or template AI kids channels risk YPP rejection or suspension",
        ],
    },
}

COMPLIANCE_CHECKLIST = [
    "MADE FOR KIDS: set 'Yes, it's made for kids' on every upload (API: status.selfDeclaredMadeForKids = true). Expect no personalised ads and no comments.",
    "ALTERED/SYNTHETIC: declare AI-generated content on every upload (API: status.containsSyntheticMedia = true).",
    "ORIGINALITY (visual): own characters and own scenes; no copied cartoon characters, no look-alikes of known characters or brands.",
    "ORIGINALITY (audio): original or properly licensed music and voice only; no popular nursery-rhyme recordings; no cloned real voices.",
    "NOT TEMPLATE SPAM: each Short teaches one different, true thing; no identical structure repeated with swapped pictures; vary format weekly.",
    "ACCURACY: every fact is checked by a human before upload; nothing scary, violent, or unsafe to imitate; no health or safety advice presented as expert advice.",
    "KID SAFETY: no children's faces or real children, no personal data, no links to chat, no calls to action to leave the platform.",
    "COST GUARDS: dry run first; get a price quote (Picsart CLI: `gen-ai pricing <model>`) before spending; one job at a time; PICSART_MAX_JOBS cap; no auto-retry; log every job id and credit amount.",
    "HUMAN GATES: Mohammed reads each concept and says yes to the exact amount BEFORE any paid job; and says yes BEFORE any upload.",
]

@dataclass
class ShortConcept:
    title: str
    hook: str
    duration_sec: int
    educational_takeaway: str
    visual_prompt: str                      # 7-part director prompt flattened
    director7: Dict[str, str] = field(default_factory=dict)
    made_for_kids: bool = True
    contains_synthetic_media: bool = True
    audio_note: str = "Original gentle music and one warm voice; no copyrighted songs."

def d7(subject, action, environment, camera, lens, lighting, style) -> Dict[str, str]:
    return dict(subject=subject, action=action, environment=environment, camera=camera, lens=lens, lighting=lighting, style=style)

def concept(title, hook, secs, takeaway, parts) -> ShortConcept:
    flat = "; ".join(f"{k}: {v}" for k, v in parts.items()) + "; 9:16 vertical"
    return ShortConcept(title, hook, secs, takeaway, flat, parts)

def build_kids_concepts() -> List[ShortConcept]:
    """Five ORIGINAL, educational, kid-safe concepts. One simple true lesson each."""
    return [
        concept("Why Do Otters Hold Hands?", "Can you guess why these two are holding paws?", 28,
                "Sea otters hold paws while resting so they do not drift apart; kelp can also help keep them in place.",
                d7("two sea otters floating on their backs", "they gently hold paws and drift together",
                   "calm kelp-forest water at sunrise", "slow gentle camera drift", "35mm soft focus",
                   "warm golden morning light", "warm 3D storybook animation")),
        concept("Count the Colours", "Can you find red, yellow and green before the chime?", 24,
                "Naming three colours and counting to three.",
                d7("a strawberry, a banana slice and a kiwi slice", "each one pops onto the plate as the voice counts one, two, three",
                   "a bright wooden kitchen table", "fixed front camera", "50mm clean", "soft window light", "clay-style stop-motion look")),
        concept("Shape Detective", "Look around the kitchen: where is the circle?", 26,
                "Spotting circles, squares and triangles in everyday objects.",
                d7("a friendly magnifying glass", "it glides over a plate, a window and a slice of toast and each shape lights up",
                   "a tidy kitchen counter", "slow push-in", "40mm", "even daylight", "simple flat-colour 3D animation")),
        concept("Sink or Float?", "Will it sink or will it float? Say your guess!", 28,
                "Some things float and some sink: a leaf and an apple float, a stone and a coin sink.",
                d7("a clear water tub with a leaf, an apple, a stone and a coin", "each item is dropped in one by one and floats or sinks",
                   "a sunny garden table", "steady side view of the tub", "50mm macro-light", "bright natural daylight", "clean educational 3D style")),
        concept("Mix Two Colours", "What colour do we get if we mix yellow and blue?", 24,
                "Yellow and blue paint mix to make green.",
                d7("two paint puddles, one yellow and one blue", "a round brush swirls them together and the mix turns green",
                   "a white drawing page on a desk", "overhead camera, slow zoom", "35mm", "soft even light", "bright paper-craft animation")),
    ]

class PicsartWorkflowClient:
    def __init__(self, api_key: str, base_url: str = PICSART_API_BASE):
        self.api_key, self.base_url = api_key, base_url.rstrip("/")
    def _h(self): return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
    def submit(self, workflow: str, params: Dict[str, Any]) -> str:
        r = requests.post(f"{self.base_url}/workflows/{workflow}/submit", headers=self._h(), json={"params": params}, timeout=30)
        r.raise_for_status()
        return r.json()["response"]["id"]
    def poll(self, workflow: str, job_id: str, every=5.0, max_wait=300.0) -> Dict[str, Any]:
        end = time.monotonic() + max_wait
        while time.monotonic() < end:
            r = requests.get(f"{self.base_url}/workflows/{workflow}/{job_id}/result", headers=self._h(), timeout=30)
            r.raise_for_status()
            resp = r.json().get("response", {})
            if resp.get("status") in ("COMPLETED", "FAILED"): return resp
            time.sleep(every)
        raise TimeoutError(f"job {job_id} not finished in {max_wait}s (it may still be running and billed; check Picsart before resubmitting)")

def build_params(c: ShortConcept) -> Dict[str, Any]:
    override = os.getenv("PICSART_PARAMS_JSON", "").strip()
    if override:
        p = json.loads(override); p["prompt"] = c.visual_prompt; p.setdefault("duration", c.duration_sec); return p
    return {"prompt": c.visual_prompt, "aspectRatio": "9:16", "duration": c.duration_sec, "generateAudio": True}  # GUESSED names

def run(submit: bool) -> List[Dict[str, Any]]:
    concepts = build_kids_concepts()
    key, wf = os.getenv("PICSART_API_KEY", "").strip(), os.getenv("PICSART_VIDEO_WORKFLOW", "").strip()
    approved = os.getenv("PICSART_APPROVE", "") == "YES"
    cap = int(os.getenv("PICSART_MAX_JOBS", "1"))
    live = submit and key and wf and approved and requests is not None
    if submit and not live:
        print("NOTE: --submit ignored (needs requests, PICSART_API_KEY, PICSART_VIDEO_WORKFLOW and PICSART_APPROVE=YES). Dry run only.", file=sys.stderr)
    out, spent_jobs = [], 0
    for c in concepts:
        params = build_params(c)
        item = {"title": c.title, "unverified_source_claims_attached": True, "made_for_kids": c.made_for_kids,
                "contains_synthetic_media": c.contains_synthetic_media, "params": params}
        if not live or spent_jobs >= cap:
            item["mode"] = "dry_run" if not live else "skipped_cap_reached"; out.append(item); continue
        client = PicsartWorkflowClient(key)
        job = client.submit(wf, params); spent_jobs += 1
        item.update(mode="submitted", job_id=job, outcome=client.poll(wf, job))   # no retry, ever
        out.append(item)
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--submit", action="store_true", help="really submit (still needs env keys + PICSART_APPROVE=YES)")
    ap.add_argument("--json", action="store_true", help="print full JSON")
    ap.add_argument("--checklist", action="store_true", help="print the compliance checklist")
    a = ap.parse_args()
    if a.checklist:
        print("COMPLIANCE CHECKLIST"); [print(f"{i}. {t}") for i, t in enumerate(COMPLIANCE_CHECKLIST, 1)]; sys.exit(0)
    res = run(a.submit)
    if a.json: print(json.dumps({"source_brief": SOURCE_BRIEF, "results": res}, indent=2))
    else:
        for r in res: print(f"{r['title']} -> {r['mode']}")
