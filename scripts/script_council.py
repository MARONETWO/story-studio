#!/usr/bin/env python3
"""Script council: Gemini and ChatGPT each review the full screenplay, Gemini merges, ChatGPT votes. Text only. Hard ceiling APPROVED_USD.
Writes store_council/SCRIPT_COUNCIL.md"""
import json, os, sys, urllib.request, urllib.error
GK=os.environ["GEMINI_API_KEY"]; OK=os.environ.get("OPENAI_API_KEY","")
GM=os.environ.get("CRITIC_MODEL","gemini-3.8-flash"); OM=os.environ.get("OPENAI_MODEL","gpt-6.3-astra")
CEIL=float(os.environ.get("APPROVED_USD","0")); spent=0.0
if CEIL<0.10: print("::error::needs approved>=0.10"); sys.exit(1)
def charge(x):
    global spent; 
    if spent+x>CEIL: print("::error::ceiling reached"); sys.exit(1)
    spent+=x
def post(u,b,h):  # one try only; an error becomes a missing review, never an approval
    r=urllib.request.Request(u,data=json.dumps(b).encode(),headers=h)
    try: return json.load(urllib.request.urlopen(r,timeout=300))
    except urllib.error.HTTPError as e: return {"_err":e.read().decode()[:400]}
def g(q):
    charge(0.02); d=post("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent"%GM,{"contents":[{"parts":[{"text":q}]}]},{"x-goog-api-key":GK,"Content-Type":"application/json"})
    try: return "".join(p.get("text","") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
    except Exception: return "(gemini error) "+str(d)[:300]
def o(q):
    if not OK: return "(no openai key)"
    charge(0.03); d=post("https://api.openai.com/v1/responses",{"model":OM,"max_output_tokens":2500,"input":q},{"Authorization":"Bearer "+OK,"Content-Type":"application/json"})
    t=""
    for x in d.get("output",[]):
        for c in x.get("content",[]) or []: 
            if c.get("type") in ("output_text","text"): t+=c.get("text","")
    return t or "(openai error) "+str(d)[:300]
R=lambda p,n: open(p).read()[:n]
ctx="FILMCRAFT:\n%s\n\nLAWS:\n%s\n\nSERIES:\n%s\n\nSCREENPLAY (vertical):\n%s\n"%(R("docs/FILMCRAFT.md",7000),R("docs/LAWS.md",20000),R("series/HARBOR_HOLLOW.md",3000),R("docs/SCRIPT_EP1.md",30000))
ask=ctx+("\nADDITIONAL CHECKS FROM MOHAMMED (Dec 28 15:24, mandatory, report each per shot): (A) cam_start must be exactly the story at second 0 and cam_end exactly the story at the shot's LAST second (what is happening, who is where, light, props), not a generic pose; (B) about 1 s of silence between narrator and first character line; (C) every view is a character POV, nobody turns to camera/each other; (D) natural like real films: name how Ridley Scott style (practical light, haze, backlight, long lens, silhouettes, motivated sources) is used in each shot and say where it is missing. Also check the MOHAMMED_WORDS file. You are on the script council of a children's animated YouTube Shorts series. Review ONLY the SCRIPT (not the technology). Check: 1 hook in the first 3 s, 2 story clarity and emotional curve per beat, 3 dialogue (short, natural, funny, in character), 4 character-POV camera and constant movement, 5 lighting continuity, 6 sound layers and foley, 7 music cues, 8 cliffhanger and promise line, 9 anything impossible or risky for an AI video model in 4-8 s clips. "
 "Reply with: TOP PROBLEMS (max 8, each with shot number) and EXACT REPLACEMENT TEXT for each fix, then SCORE out of 10. Be strict, no praise.")
a=g(ask); b=o(ask)
m=g(ctx+"\nTwo reviewers:\nREVIEW A (Gemini):\n%s\n\nREVIEW B (ChatGPT):\n%s\n\nMerge into ONE final list of script changes. Keep only changes that really improve the script and are safe for video generation. Format: numbered; each item: SHOT n, FIELD (action/camera_beats/lighting/ambience/foley/music/keeper), NEW TEXT. Max 10 items. End with FINAL SCORE."%(a,b))
v=o(ctx+"\nFINAL MERGED CHANGES:\n%s\n\nReply AGREE if these changes make the script ready, or OBJECT: followed by exact corrections."%m)
os.makedirs("store_council",exist_ok=True)
open("store_council/SCRIPT_COUNCIL.md","w").write("# Gemini review\n%s\n\n# ChatGPT review\n%s\n\n# Merged (Gemini)\n%s\n\n# ChatGPT vote\n%s\n\nspent_estimate_usd=%.2f\n"%(a,b,m,v,spent))
print("done spent<=%.2f"%spent)
