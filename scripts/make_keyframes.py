#!/usr/bin/env python3
"""Keyframes for ONE shot: a START picture and an END picture (Nano Banana 3), checked by two critics (Gemini + ChatGPT),
fixed up to 3 tries, saved in store/. The video step then animates start -> end. End of shot N becomes start of shot N+1.
Spending guard: tracks cost, refuses to go above APPROVED_USD. DRY_RUN=1 prints plans only."""
import base64, json, os, sys, traceback, urllib.request, urllib.error
B="https://generativelanguage.googleapis.com/v1beta"
GK=os.environ["GEMINI_API_KEY"]; OK=os.environ.get("OPENAI_API_KEY","")
IMG="gemini-nano-banana-3"; GCRIT=os.environ.get("CRITIC_MODEL","gemini-3.8-flash"); OCRIT=os.environ.get("OPENAI_MODEL","gpt-6.3-astra")
IMG_USD=0.0336; CRIT_USD=0.02
spent=0.0; approved=0.0
def note(t,m): print("::notice title=%s::%s"%(t,str(m).replace("\n"," | ")[:3000]))
def err(t,m): print("::error title=%s::%s"%(t,str(m).replace("\n"," | ")[:1500])); sys.exit(1)
def post(url,body,headers,timeout=300):
    r=urllib.request.Request(url,data=json.dumps(body).encode(),headers=headers)
    try: return json.load(urllib.request.urlopen(r,timeout=timeout))
    except urllib.error.HTTPError as e:
        body_=e.read().decode()[:700]
        if "openai.com" in url and ("spend_limit" in body_ or "insufficient_quota" in body_):
            print("::warning title=OpenAI limit::ChatGPT skipped, Gemini and Manus keep checking"); return {}
        err("API HTTP %s"%e.code,body_)
def b64(p): return base64.b64encode(open(p,"rb").read()).decode()
def charge(x,what):
    global spent
    if spent+x>approved+1e-9: err("Stopped before spending","next step (%s) would take the total to %.3f USD, above the approved %.2f USD. Spent so far %.3f."%(what,spent+x,approved,spent))
    spent+=x
def gen_image(prompt,refs,out):
    charge(IMG_USD,"image "+os.path.basename(out))
    parts=[]
    for lab,p in refs:
        parts.append({"text":lab}); parts.append({"inline_data":{"mime_type":"image/png","data":b64(p)}})
    parts.append({"text":prompt})
    d=post("%s/models/%s:generateContent"%(B,IMG),{"contents":[{"parts":parts}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"9:16"}}},
           {"x-goog-api-key":GK,"Content-Type":"application/json"})
    for c in d.get("candidates",[]):
        for p in c.get("content",{}).get("parts",[]):
            x=p.get("inlineData") or p.get("inline_data")
            if x: open(out,"wb").write(base64.b64decode(x["data"])); return
    err("No image returned",json.dumps(d)[:600])
CHECK=("You are a strict critic of a children's animated series (premium 3D family-film look). Look at the image(s). First image(s) are reference pictures of the characters, the last image is the one to check. "
 "Intended picture: %s. Emotion: %s. Staging: %s. Answer a numbered list of PASS/FAIL with one short reason: 1 each character's face, hair, clothes match the references exactly; 2 faces show the intended emotion; "
 "3 point of view and geography follow THE PLAN: the children's bodies face the sea or the lighthouse (never squarely toward the camera), eye-lines and pointing go to things in front of them; 4 body and face size in proportion to the scene; 5 every light has a visible source, no floating objects, no fire or smoke; 6 mood, colour and every element serve the emotion; 7 no collage, no extra characters, no text; 8 colour grade and time of day are cold blue-grey dusk like the references and the previous shot, never daylight. "
 "End with VERDICT: PASS or FAIL, then FIX: one or two plain sentences telling the image maker exactly what to change.")
def critics(img,refs,what,emotion,staging):
    q=PLAN+CHECK%(what,emotion,staging); out=[]
    charge(CRIT_USD,"critics")
    parts=[]
    for lab,p in refs: parts.append({"text":lab}); parts.append({"inline_data":{"mime_type":"image/png","data":b64(p)}})
    parts.append({"text":"IMAGE TO CHECK:"}); parts.append({"inline_data":{"mime_type":"image/png","data":b64(img)}}); parts.append({"text":q})
    d=post("%s/models/%s:generateContent"%(B,GCRIT),{"contents":[{"parts":parts}]},{"x-goog-api-key":GK,"Content-Type":"application/json"})
    try: g="".join(p.get("text","") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
    except Exception: g="gemini critic no text"
    out.append(("Gemini",g))
    if OK:
        cont=[{"type":"input_text","text":q}]
        for lab,p in refs: cont+= [{"type":"input_text","text":lab},{"type":"input_image","image_url":"data:image/png;base64,"+b64(p)}]
        cont+=[{"type":"input_text","text":"IMAGE TO CHECK:"},{"type":"input_image","image_url":"data:image/png;base64,"+b64(img)}]
        d=post("https://api.openai.com/v1/responses",{"model":OCRIT,"max_output_tokens":700,"input":[{"role":"user","content":cont}]},
               {"Authorization":"Bearer "+OK,"Content-Type":"application/json"})
        t=""
        for o in d.get("output",[]):
            for c in o.get("content",[]) or []:
                if c.get("type") in ("output_text","text"): t+=c.get("text","")
        if d: out.append(("ChatGPT",t or "chatgpt no text "+json.dumps(d)[:200]))
    return out
PLAN=""
def passed(rs): return bool(rs) and all("VERDICT: PASS" in t.upper().replace("**","") for _,t in rs)
def fixes(rs):
    f=[]
    for n,t in rs:
        if "FIX:" in t: f.append(t.split("FIX:")[-1].strip()[:400])
    return " ".join(f)
def make(label,prompt,refs,out,what,emotion,staging):
    p=prompt; log=[]; good=False
    for attempt in (1,2):
        gen_image(p,refs,out)
        rs=critics(out,refs,what,emotion,staging)
        for n,t in rs: log.append("[%s try %d] %s"%(n,attempt,t))
        note("%s try %d"%(label,attempt)," || ".join("%s: %s"%(n,t[-350:]) for n,t in rs))
        if passed(rs): note(label,"PASSED both critics on try %d"%attempt); good=True; break
        p=prompt+" CORRECTIONS REQUIRED FROM THE CRITICS: "+fixes(rs)
    else: note(label,"still not passed after 2 tries; picture kept for review, no video will be bought for it")
    open(out.replace(".png","_critics.txt"),"w").write("\n\n".join(log))
    return good
def main():
    global approved
    n=int(os.environ["SHOT"]); approved=float(os.environ.get("APPROVED_USD","0") or 0)
    ep=json.load(open("pipeline/episode1.json")); cast=json.load(open("pipeline/cast.json"))
    s=ep["shots"][n-1]; c=cast["common"]; st="store"; os.makedirs(st+"/refs",exist_ok=True)
    need=[k for k in s["characters"] if not os.path.exists("%s/refs/%s.png"%(st,k))]
    prev_end="%s/shot%d_end.png"%(st,n-1)
    chained=s["chain"] and n>1 and os.path.exists(prev_end)
    est=len(need)*IMG_USD+(0 if chained else IMG_USD)+IMG_USD
    note("Shot %d keyframe plan"%n,"new character reference sheets: %s; start picture: %s; end picture: yes. Image cost about %.3f USD plus critics about %.2f USD per check (up to 3 tries each). Approved %.2f USD"%(", ".join(need) or "none","from previous shot's end picture" if chained else "new",est,CRIT_USD,approved))
    if os.environ.get("DRY_RUN")=="1": return
    if est+2*CRIT_USD>approved+1e-9: err("Stopped before spending","minimum cost %.2f is above approved %.2f"%(est+2*CRIT_USD,approved))
    for k in need:
        gen_image("Character reference sheet for an animated family film: %s. Show the same character three times side by side on a plain light grey background: front view, three-quarter view, side view, full body, neutral friendly expression, premium 3D animated feature-film look, soft natural muted colours."%cast["cast"][k],[], "%s/refs/%s.png"%(st,k))
        note("Reference sheet",k+" made")
    refs=[("REFERENCE of %s:"%k,"%s/refs/%s.png"%(st,k)) for k in s["characters"]]
    stag="POV: %s. Size: %s. Camera: %s."%(s["pov"],s["shot_size"],s["camera"])
    base=("%s %s Vertical 9:16 single frame, one picture only (not a collage, no panels, no text). Place and light: %s. Characters, exactly as in the reference pictures: %s. Point of view: %s. Shot size: %s. Story beat: %s. Mood track: %s. Emotion of the picture: %s; every element, colour and light serves that one feeling. Face acting: %s. No fire, no flames, no smoke.")%(
        c["style"],c["world"],s["place"]," ".join(cast["cast"][k]+"." for k in s["characters"]),s["pov"],s["shot_size"],s["beat"],s["mood_track"],s["emotion"],s["faces"])
    sp="%s/shot%d_start.png"%(st,n)
    if chained:
        open(sp,"wb").write(open(prev_end,"rb").read()); note("Start picture","copied from the end of shot %d"%(n-1))
    else:
        make("Shot %d START"%n,base+" This is the FIRST instant of the action, before anyone speaks.",refs,sp,"start of shot %d: %s"%(n,s["action"]),s["emotion"],stag)
    ep_=("%s Edit the first picture into the LAST instant of the same shot: same place, same light, same characters, same camera and same size, only the pose, gaze and face change to show the moment after the action is finished: %s. Face acting at the end: %s.")%(base,s["action"],s["faces"])
    make("Shot %d END"%n,ep_,[("START PICTURE (keep everything the same except the final pose and expression):",sp)]+refs,"%s/shot%d_end.png"%(st,n),"end of shot %d: %s"%(n,s["action"]),s["emotion"],stag)
    note("Spent on keyframes","about %.3f USD of %.2f approved"%(spent,approved))
if __name__=="__main__":
  try: main()
  except SystemExit: raise
  except Exception: print("::error title=Script crash::"+traceback.format_exc()[-900:].replace("\n"," | ")); sys.exit(1)
