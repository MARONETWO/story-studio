#!/usr/bin/env python3
"""ChatGPT as SCRIPT DIRECTOR: rewrites the shot sheets of Episode 1 using its own knowledge of great directors and cinematographers, obeying Mohammed's laws.
Text only. Hard ceiling APPROVED_USD. Output: store_dir/DIRECTOR.json (+ raw text)."""
import json, os, sys, urllib.request, urllib.error
OK=os.environ.get("OPENAI_API_KEY",""); OM=os.environ.get("OPENAI_MODEL","gpt-6.3-astra")
CEIL=float(os.environ.get("APPROVED_USD","0")); 
if CEIL<0.10 or not OK: print("::error::needs approved>=0.10 and OPENAI_API_KEY"); sys.exit(1)
R=lambda p,n: open(p).read()[:n]
ep=json.load(open("pipeline/episode1.json"))
keys=["seconds","pov","keeper","action","faces","reactions","camera_beats","cam_start","cam_end","lighting","ambience","foley","music"]
cur={s["n"]:{k:s.get(k) for k in keys} for s in ep["shots"]}
LAWS=("MOHAMMED'S LAWS: 1 every shot is from a CHARACTER's point of view (what they see, think, imagine); the narrator is only a voice, never a view. 2 Characters keep faces, bodies and eyes toward what they look at (sea, far boat, lighthouse, lantern, lid); they NEVER turn toward the camera or each other to speak and never look into the lens. "
 "3 The CAMERA travels: behind them seeing what they see, out over the sea, curving round and back to show them on the pier or in the water, far or near, from a boat's point of view, then in front of their faces for reactions. 4 The camera moves all the time, stopping only for a held moment of thought. "
 "5 After the narrator's last word, 1 second of silence before any character speaks; nobody speaks over anybody. 6 Natural sounds only; every visible movement has its sound; no music in the clip. 7 Faces always show emotion; speakers and listeners both act. 8 Continuity of time, colour, brightness, outfits, dialogue, story. 9 No fire, no matches. "
 "10 Each clip is 4-10 s, so ONE continuous camera idea per shot (an AI video model cannot do 4 different moves in 6 s). Story: dusk, lighthouse light goes out, children use Sana's shiny lunchbox lid and the brass pier lantern to bounce light and guide lost Captain Barnaby's boat home, then climb the tower and find the lens stolen and a silver button engraved V (cliffhanger). Narrator lines: shot 1 'One light kept Harbor Hollow safe.'; shot 6 'Remember: shiny things bounce light.'; shot 10 'Someone took Harbor Hollow's light. Come back tomorrow, Harbor Hollow is waiting.'")
CTX=("=== MOHAMMED'S OWN WORDS ===\n"+R("docs/MOHAMMED_WORDS.md",9000)+"\n=== FILMCRAFT ===\n"+R("docs/FILMCRAFT.md",9000)+"\n=== SCRIPT STANDARD ===\n"+R("docs/SCRIPT_STANDARD.md",3000)+"\n=== LAWS ===\n"+R("docs/LAWS.md",14000)+"\n=== SERIES BIBLE ===\n"+R("series/HARBOR_HOLLOW.md",9000)+"\n=== CAST AND COMMON RULES ===\n"+R("pipeline/cast.json",7000)+"\n=== MASTER BRIEF (everything else: roles, projects, history) ===\n"+R("docs/MASTER_BRIEF.md",30000)+"\n=== END OF CONTEXT ===\n")
ask=(CTX+"You are the SCRIPT DIRECTOR of a children's animated YouTube Shorts series (premium Pixar-like 3D, 9:16, 61 seconds, 10 shots). Use YOUR OWN deep knowledge of how great directors and cinematographers (Ridley Scott, Spielberg, Villeneuve, Deakins, Pixar story and camera teams, Hitchcock's subjective camera) stage emotion with camera movement, light and sound, and apply it. "
 +"\n\n=== CRITIC FEEDBACK ON YOUR PREVIOUS VERSION (Gemini and ChatGPT reviews; fix every valid point, reject wrong ones silently) ===\n"+R("docs/CRITIC_FEEDBACK_R4.md",15000)+"\nMUST FIX: total seconds must be 60 or less (set shot 9 to 5 s); the hook must start at once in shot 1 (keep narrator line but short); the lunchbox mirror must be NECESSARY (the pier lantern is fixed and cannot be pointed out to sea, or its hood sends light downward, so only the mirror lid can bounce it seaward); remove micro-actions that AI video cannot render (goggles pulled over eyes, hand-to-hand object transfer, rolling a small button between fingers); the Keeper cliffhanger line comes AFTER the V clue; geography consistent in all shots. Keep the three narrator lines. \n"+LAWS+"\n\nCURRENT SHOT SHEETS (JSON):\n"+json.dumps(cur,ensure_ascii=False)+"\n\nTASK: improve and finalise EVERY shot for beauty, emotion, clarity and filmability, without breaking the laws. Keep the three narrator lines (seconds may change only as the MUST FIX list says) and the dialogue words unless a change is clearly better (dialogue max 1 short line per child per beat). "
 "Reply with ONLY one JSON object: keys '1'..'10', each an object with the same field names as given (pov, keeper, action, faces, reactions, camera_beats, cam_start, cam_end, lighting, ambience, foley, music; seconds may change only as MUST FIX says; include the seconds field). Every camera_beats must have second-by-second beats of ONE continuous move. LENGTH LIMITS (important, the answer must fit): pov max 200 characters; action max 700; faces max 350; reactions max 450; camera_beats max 650 (4-6 beats); cam_start and cam_end max 220; lighting max 250; ambience, foley, music max 160 each. No commentary outside the JSON.")
r=urllib.request.Request("https://api.openai.com/v1/responses",data=json.dumps({"model":OM,"max_output_tokens":16000,"input":ask}).encode(),headers={"Authorization":"Bearer "+OK,"Content-Type":"application/json"})
try: d=json.load(urllib.request.urlopen(r,timeout=600))
except urllib.error.HTTPError as e: print("::error::",e.read().decode()[:400]); sys.exit(1)
t=""
for x in d.get("output",[]):
    for c in x.get("content",[]) or []:
        if c.get("type") in ("output_text","text"): t+=c.get("text","")
os.makedirs("store_dir",exist_ok=True); open("store_dir/DIRECTOR_RAW.txt","w").write(t)
a=t.find("{"); b=t.rfind("}")
try: j=json.loads(t[a:b+1]); json.dump(j,open("store_dir/DIRECTOR.json","w"),indent=1,ensure_ascii=False); print("director ok",len(j))
except Exception as e: print("::warning::json parse failed",e)
