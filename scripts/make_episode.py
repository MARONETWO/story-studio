#!/usr/bin/env python3
"""FULLY AUTOMATIC episode maker. One run, no human steps.
For each shot: (1) COUNCIL (Gemini + ChatGPT) plans the END state of the shot from the whole story: colour, props, characters, geography, light, music mood, emotion carried to the next shot;
(2) START + END pictures (Nano Banana 3), each checked by both critics and corrected up to 3 tries; (3) video from START to END (Gemini Omni 1.2 Flash), checked by the Gemini critic, up to 3 tries;
(4) the END picture becomes the next START. Then all shots are joined. Hard money ceiling CEILING_USD: the run stops cleanly when the next step would exceed it. Everything is saved in store/ (branch ep1-clips)."""
import base64, json, os, sys, time, traceback, urllib.request
sys.path.insert(0,"scripts")
import make_keyframes as kf
import make_shot as ms
RATE=0.07
def read(p,n): 
    try: return open(p,encoding="utf-8").read()[:n]
    except Exception: return ""
def gtext(q):
    kf.charge(0.01,"council text")
    d=kf.post("%s/models/%s:generateContent"%(kf.B,kf.GCRIT),{"contents":[{"parts":[{"text":q}]}]},{"x-goog-api-key":kf.GK,"Content-Type":"application/json"})
    try: return "".join(p.get("text","") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
    except Exception: return ""
def otext(q):
    if not kf.OK: return ""
    kf.charge(0.02,"council chatgpt")
    d=kf.post("https://api.openai.com/v1/responses",{"model":kf.OCRIT,"max_output_tokens":900,"input":q},{"Authorization":"Bearer "+kf.OK,"Content-Type":"application/json"})
    t=""
    for o in d.get("output",[]):
        for c in o.get("content",[]) or []:
            if c.get("type") in ("output_text","text"): t+=c.get("text","")
    return t
def council(n,ep,cast,ledger):
    s=ep["shots"][n-1]; nxt=ep["shots"][n] if n<len(ep["shots"]) else None
    story="\n".join("Shot %d (%d s): %s"%(x["n"],x["seconds"],x["summary"]) for x in ep["shots"])
    ctx=ms.plan_text(ep,n)+("MOHAMMED\'S OWN WORDS:\n%s\n\nSERIES BIBLE:\n%s\n\nLAWS:\n%s\n\nWHOLE EPISODE:\n%s\n\nCONTINUITY LEDGER SO FAR:\n%s\n\nCURRENT SHOT %d:\n%s\n\nNEXT SHOT:\n%s\n")%(
        read("docs/MOHAMMED_WORDS.md",7000),read("series/HARBOR_HOLLOW.md",7000),read("docs/LAWS.md",16000),story,json.dumps(ledger)[:3000],n,json.dumps(s),json.dumps(nxt) if nxt else "none (last shot)")
    ask=ctx+("\nYou are on the director council of a children's animated serial. Think about the WHOLE shot and the story so far: colour and light, size and framing, point of view, geography, props (what is new, what is gone, where each is), "
      "which characters are present, their faces and emotions, background, sound, music mood and the feeling to carry into the next shot. Plan the LAST INSTANT of the current shot (the END picture). The shot sheet is LOCKED: do not add actions, words, props, light changes or camera moves that it does not contain. "
      "Also use the TIMELINE: this shot runs from %d s to %d s of the %d s episode, so the mood, light and fog must sit correctly on the story curve. Reply in plain text with these headed lines: START_STATE (only needed if this shot does NOT continue from the previous shot's end picture: 2-4 sentences, exact first instant), END_STATE (2-4 sentences: exact pose, gaze, faces, props, light, fog, background at the last instant), "
      "PROPS_AND_PLACE (list what exists in the scene now and where), EMOTION_CARRY (the feeling at the end that flows into the next shot), MUSIC_MOOD (one line, following the beat's mood track), BEAT_CHECK (does this shot do its beat's job and change the mood from the previous beat?), RISKS (continuity dangers to avoid).")%(sum(x["seconds"] for x in ep["shots"][:n-1]),sum(x["seconds"] for x in ep["shots"][:n]),sum(x["seconds"] for x in ep["shots"]))
    a=gtext(ask); b=otext(ask)
    merged=gtext(ctx+"\nTwo council members wrote plans for the END picture.\nPLAN A:\n%s\n\nPLAN B:\n%s\n\nMerge them into ONE final plan with the same headed lines (START_STATE, END_STATE, PROPS_AND_PLACE, EMOTION_CARRY, MUSIC_MOOD, RISKS). Where they disagree choose what protects continuity and the one feeling of the shot."%(a,b))
    vote=otext(ctx+"\nFINAL PLAN:\n%s\n\nReply AGREE if it is right, or OBJECT: followed by the exact corrections."%merged)
    if vote.strip().upper().startswith("OBJECT"): merged+="\nCORRECTIONS FROM CHATGPT: "+vote[:600]
    kf.note("Council shot %d"%n,merged[:1500]+" || ChatGPT vote: "+vote[:200])
    ledger["shot%d"%n]=merged[:1800]
    return merged
def keyframes(n,ep,cast,s,brief):
    kf.PLAN=ms.plan_text(ep,n)
    c=cast["common"]; st="store"; os.makedirs(st+"/refs",exist_ok=True)
    for k in s["characters"]:
        p="%s/refs/%s.png"%(st,k)
        if not os.path.exists(p):
            kf.gen_image("Character reference sheet for an animated family film: %s. Show the same character three times side by side on a plain light grey background: front view, three-quarter view, side view, full body, neutral friendly expression, premium 3D animated feature-film look, soft natural muted colours."%cast["cast"][k],[],p)
    for k in s.get("props",[]):
        p="%s/refs/%s.png"%(st,k)
        if not os.path.exists(p):
            kf.gen_image("Prop reference picture for an animated family film: %s. The object alone on a plain light grey background, premium 3D animated feature-film look, soft natural muted colours, no people, no fire."%cast["props"][k],[],p)
    refs=[("REFERENCE of %s:"%k,"%s/refs/%s.png"%(st,k)) for k in s["characters"]+s.get("props",[])]
    stag="POV: %s. Start framing: %s. End framing: %s. Camera: %s."%(s["pov"],s.get("cam_start",s["shot_size"]),s.get("cam_end",s["shot_size"]),s["camera"])
    s=dict(s); s["shot_size_end"]=s.get("cam_end",s["shot_size"]); s["shot_size"]=s.get("cam_start",s["shot_size"])
    base=("%s %s Vertical 9:16 single frame, one picture only (not a collage, no panels, no text). Place and light: %s. Characters, exactly as in the reference pictures: %s. Point of view: %s. Shot size: %s. Story beat: %s. Mood track: %s. Emotion of the picture: %s; every element, colour and light serves that one feeling. Face acting: %s. No fire, no flames, no smoke.")%(
        c["style"],c["world"],s["place"]," ".join(cast["cast"][k]+"." for k in s["characters"]),s["pov"],s["shot_size"],s["beat"],s["mood_track"],s["emotion"],s["faces"])
    sp="%s/shot%d_start.png"%(st,n); prev="%s/shot%d_end.png"%(st,n-1)
    good=True
    if s["chain"] and n>1 and os.path.exists(prev): open(sp,"wb").write(open(prev,"rb").read())
    else: good=kf.make("Shot %d START"%n,base+" This is the FIRST instant of the action, before anyone speaks. COUNCIL PLAN FOR THE START PICTURE: "+(brief.split("START_STATE")[1].split("END_STATE")[0][:700] if "START_STATE" in brief else ""),refs,sp,"start of shot %d: %s"%(n,s["action"]),s["emotion"],stag)
    base=base.replace("Shot size: "+s["shot_size"],"Shot size: "+s["shot_size_end"])
    e=("%s Edit the first picture into the LAST instant of the same shot: same place, same characters; but the CAMERA HAS MOVED: the end picture is framed as: %s (camera move: %s). Light state: %s Distances: %s Pose, gaze and faces change as the council plan says; every face shows strong emotion. COUNCIL PLAN FOR THE END PICTURE: %s")%(base,s["shot_size_end"],s["camera"],s.get("light_state",""),s.get("distance",""),brief)
    good=good and kf.make("Shot %d END"%n,e,[("START PICTURE (keep everything the same except what the plan changes):",sp)]+refs,"%s/shot%d_end.png"%(st,n),"end of shot %d: %s"%(n,s["action"]),s["emotion"],stag)
    open("%s/shot%d_pictures.txt"%(st,n),"w").write("PASS" if good else "FAIL")
    return good
def pictures_ok(n): return "PASS"==read("store/shot%d_pictures.txt"%n,10).strip()
def video(n,ep,cast,s,brief,carry):
    st="store"; sp="%s/shot%d_start.png"%(st,n); epg="%s/shot%d_end.png"%(st,n); prevlast="%s/shot%d_last.png"%(st,n-1)
    prompt=ms.build_prompt(ep,cast,n)+" COUNCIL NOTES (continuity, music mood and feeling to carry): "+brief[:1500]+(" FEELING CARRIED IN FROM THE PREVIOUS SHOT: "+carry if carry else "")
    fix=""; est=s["seconds"]*RATE+0.02; res=[]
    for attempt in (1,2):
        kf.charge(est,"video shot %d try %d"%(n,attempt))
        inp=[{"type":"image","data":kf.b64(sp),"mime_type":"image/png"},{"type":"image","data":kf.b64(epg),"mime_type":"image/png"},
             {"type":"text","text":"The video starts exactly on the first image and ends exactly on the second image: same faces, hair, clothes, place and light all the way through, smooth natural acting between them. "+prompt+fix}]
        body={"model":ms.MODEL,"input":inp,"store":False,"response_format":{"type":"video","aspect_ratio":"9:16","resolution":"720p","duration":"%ds"%s["seconds"]}}
        try: d=ms.call(ms.B+"/interactions",body)
        except SystemExit: res.append("attempt %d: API error"%attempt); continue
        data=None
        for stp in d.get("steps",[]):
            for c in stp.get("content",[]) or []:
                if c.get("type")=="video": data=c.get("data")
        if not data: res.append("attempt %d: no video returned"%attempt); continue
        mp4="%s/shot%d.mp4"%(st,n); open(mp4,"wb").write(base64.b64decode(data)); ms.last_frame(mp4,"%s/shot%d_last.png"%(st,n))
        import grade_check as gc
        gok,gst,gmsg=True,{},""
        if n!=1 and os.path.exists("store/shot1.mp4"):
            gok,gst,gmsg=gc.check(mp4,gc.stats("store/shot1.mp4")); kf.note("Shot %d look check (free)"%n,("PASS " if gok else "FAIL ")+str(gst)+" "+gmsg)
        if not gok:
            txt="VERDICT: FAIL (free look check) "+gmsg+" FIX: late blue-hour dusk, cold muted blue-grey, same brightness and colour as shot 1, no daylight, no golden cast."
            open("%s/shot%d_critic.txt"%(st,n),"w").write(txt); res.append("attempt %d: %s"%(attempt,txt)); fix=" PROBLEMS FOUND IN THE LAST TRY, FIX THEM: "+txt; continue
        try:
            kf.charge(0.08,"video critics"); okc,txt=ms.critic2(mp4,sp,epg,s)
        except SystemExit: okc,txt=False,"critic failed VERDICT: FAIL"
        # Manus watches and listens too (subscription credits, no API money); a Manus error never blocks the run
        if os.environ.get("MANUS_API_KEY") and "NOT CHECKED" not in txt:
            try:
                import manus_critic as mc
                mtxt=mc.ask(ms.plan_text(ep,n)+"\nWatch and listen to the attached clip of THIS shot and judge it against the plan above and the script standard (reactions, makeup, continuity of time, colour, brightness, camera, speech, natural sounds only). Numbered problems, then VERDICT: PASS or FAIL and FIX. FAIL only for a serious error: wrong person or face, wrong action or words, impossible body, a cut or jump inside the clip, a prop that changes, daylight, fire, or a missing voice. List small things (a faint creak, a few tenths of a second, small framing differences) as notes only.",title="Ep1 shot %d critic"%n,files=[mp4],wait=900)
                import re as _re
                reply=" ".join(_re.findall(r'"content": "(.*?)", "delivery_kind": "result"',mtxt)) or mtxt
                mfail="VERDICT: FAIL" in reply.upper().replace("**","")
                kf.note("Manus shot %d"%n,reply[:1400]); txt+="\nMANUS: "+reply[:1200]
                if mfail: okc=False
            except BaseException as _e: kf.note("Manus shot %d"%n,"skipped: %r"%_e)
        open("%s/shot%d_critic.txt"%(st,n),"w").write(txt); res.append("attempt %d: %s"%(attempt,txt[-600:]))
        kf.note("Shot %d video try %d"%(n,attempt),txt[-900:])
        if okc: return True,res
        if "NOT CHECKED" in txt: res.append("stopped: a new clip is not bought when no critic could check this one"); break
        fix=" PROBLEMS FOUND IN THE LAST TRY, FIX THEM: "+txt[:900]
    return False,res

def sheet_hashes(ep,cast):
    """One fingerprint per shot. A changed page (or a changed page before it in the chain) changes the fingerprint."""
    import hashlib; out={}; prev=""
    for s in ep["shots"]:
        h=hashlib.sha256((json.dumps(s,sort_keys=True)+json.dumps(cast,sort_keys=True)+(prev if s.get("chain") else "")).encode()).hexdigest()[:16]
        out[s["n"]]=prev=h
    return out
def retire_old(ep,cast,ledger):
    """Pictures, plans and clips made from an OLDER script are moved to store/old/ so they are never reused with the new one. Free."""
    import glob, shutil
    H=sheet_hashes(ep,cast); fp="store/script_hashes.json"; have=json.load(open(fp)) if os.path.exists(fp) else {}
    nums=sorted({int(x) for f in glob.glob("store/shot*") for x in __import__("re").findall(r"shot(\d+)[._]",os.path.basename(f))}|{int(k[4:]) for k in ledger if k.startswith("shot")})
    gone=[]
    for n in nums:
        if have.get(str(n))==H.get(n) and n in H: continue
        od="store/old/%s"%(have.get(str(n)) or "before_v3"); os.makedirs(od,exist_ok=True)
        for f in glob.glob("store/shot%d.*"%n)+glob.glob("store/shot%d_*"%n)+glob.glob("store/keeper%d*"%n): shutil.move(f,os.path.join(od,os.path.basename(f)))
        ledger.pop("shot%d"%n,None); gone.append(n)
    if gone:
        for f in ("episode1_raw.mp4","episode1_final.mp4","FINAL_CHECK.txt"):
            if os.path.exists("store/"+f): os.makedirs("store/old",exist_ok=True); shutil.move("store/"+f,"store/old/"+f)
        kf.note("Old files retired","script changed, so shots %s will be made fresh"%gone)
    json.dump({str(k):v for k,v in H.items()},open(fp,"w"),indent=1)

def preflight():
    import shutil
    bad=[]
    try:
        import PIL
    except ImportError: bad.append("missing python package pillow")
    for t in ("ffmpeg","ffprobe"):
        if not shutil.which(t): bad.append("missing tool "+t)
    import script_lint
    bad+=script_lint.lint()
    ep=json.load(open("pipeline/episode1.json")); cast=json.load(open("pipeline/cast.json"))
    for sh in ep["shots"]:
        try:
            ms.build_prompt(ep,cast,sh["n"])
            for k in sh["characters"]: cast["cast"][k]; cast["voices"][k]
            for f in ("beat","mood_track","pov","shot_size","emotion","faces","sound","action","place","summary"): sh[f]
        except Exception as e: bad.append("shot %d sheet: %r"%(sh["n"],e))
    try:
        r=urllib.request.Request(kf.B+"/models?pageSize=300",headers={"x-goog-api-key":kf.GK})
        names=[m["name"].split("/")[-1] for m in json.load(urllib.request.urlopen(r,timeout=60)).get("models",[])]
        for m in (kf.IMG,kf.GCRIT,ms.MODEL,os.environ.get("TTS_MODEL","gemini-3.8-flash-tts")):
            if m not in names: bad.append("model not visible: "+m)
    except Exception as e: bad.append("model list failed: %r"%e)
    if not kf.OK: bad.append("OPENAI_API_KEY missing")
    if not os.path.exists("docs/LAWS.md"): bad.append("docs/LAWS.md missing")
    if bad: kf.err("PREFLIGHT FAILED, nothing was charged"," ; ".join(bad))
    kf.note("Preflight","all free checks passed: tools, models, keys, every shot sheet")

def main():
    ceiling=float(os.environ.get("CEILING_USD","0") or 0); a=int(os.environ.get("FIRST","1")); b=int(os.environ.get("LAST","10"))
    ep=json.load(open("pipeline/episode1.json")); cast=json.load(open("pipeline/cast.json"))
    b=min(b,len(ep["shots"]))
    if b<len(ep["shots"]): kf.note("WARNING","this run stops at shot %d; the script has %d shots, so the cliffhanger will be missing"%(b,len(ep["shots"])))
    shots=ep["shots"][a-1:b]; secs=sum(x["seconds"] for x in shots)
    exp=secs*RATE+len(shots)*0.35
    kf.note("Episode plan","shots %d-%d, %d s of video. Expected about %.2f USD (video %.2f + pictures, critics, council). Ceiling %.2f USD"%(a,b,secs,exp,secs*RATE,ceiling))
    preflight()
    if os.environ.get("DRY_RUN")=="1": return
    kf.approved=ceiling; os.makedirs("store",exist_ok=True)
    lp="store/ledger.json"; ledger=json.load(open(lp)) if os.path.exists(lp) else {}
    import glob
    retire_old(ep,cast,ledger)
    for x in [int(v) for v in os.environ.get("REDO","").split(",") if v.strip()]:
        for f in glob.glob("store/shot%d.*"%x)+glob.glob("store/shot%d_*"%x): os.remove(f)
        ledger.pop("shot%d"%x,None); kf.note("Redo","shot %d cleared, will be remade"%x)
    for x in [int(v) for v in os.environ.get("REDO_VIDEO","").split(",") if v.strip()]:
        for f in ("store/shot%d.mp4"%x,"store/shot%d_critic.txt"%x,"store/shot%d_last.png"%x):
            if os.path.exists(f): os.remove(f)
        kf.note("Redo video","shot %d clip cleared, pictures kept, video will be remade"%x)
    report=[]; carry=""; ok_all=True; fails_in_row=0; SHOT_CAP=float(os.environ.get('SHOT_CAP','1.40'))
    try:
        for n in range(a,b+1):
            s=ep["shots"][n-1]
            brief=ledger.get("shot%d"%n)
            if not brief:
                brief=council(n,ep,cast,ledger)
                if not brief.strip(): ledger.pop("shot%d"%n,None); report.append("NO PLAN: the council gave no answer for shot %d. Stopped before pictures."%n); ok_all=False; break
                json.dump(ledger,open(lp,"w"),indent=1)
            sp_="store/shot%d_start.png"%n; ep_="store/shot%d_end.png"%n; mp4="store/shot%d.mp4"%n; cf="store/shot%d_critic.txt"%n
            if not (os.path.exists(sp_) and os.path.exists(ep_) and pictures_ok(n)): keyframes(n,ep,cast,s,brief)
            if not pictures_ok(n):
                report.append("PICTURES FAILED: shot %d. No video bought. Run stopped, because the next shot starts from this picture. Spent %.2f USD."%(n,kf.spent)); kf.note("Pictures failed","shot %d, stopped before paying for video"%n); ok_all=False; break
            if os.environ.get("PICTURES_ONLY","no").lower()=="yes":
                report.append("SHOT %d: PICTURES ONLY (no video made)\nspent so far %.2f USD\n"%(n,kf.spent)); continue
            ok=False; res=[]
            if os.path.exists(mp4):
                if not os.path.exists("store/shot%d_last.png"%n): ms.last_frame(mp4,"store/shot%d_last.png"%n)
                if os.path.exists(cf) and "NOT CHECKED" in open(cf).read(): os.remove(cf)   # critics were down last time: check the clip we already paid for
                if not os.path.exists(cf):
                    kf.charge(0.08,"critic of existing clip"); open(cf,"w").write(ms.critic2(mp4,sp_,ep_,s)[1])
                t=open(cf).read(); ok="VERDICT: PASS" in t.upper().replace("**","")
                res=["existing clip kept, critic: "+t[-500:]]
                kf.note("Shot %d existing clip"%n,t[-700:])
            sp0=kf.spent
            if not ok: ok,res=video(n,ep,cast,s,brief,carry)
            if "EMOTION_CARRY" in brief: carry=brief.split("EMOTION_CARRY")[-1].split("MUSIC_MOOD")[0].strip(": \n")[:300]
            report.append("SHOT %d: %s\n%s\nspent so far %.2f USD\n"%(n,"PASSED" if ok else "NOT PASSED (best try kept)","\n".join(res),kf.spent)); ok_all&=ok
            fails_in_row=0 if ok else fails_in_row+1
            if fails_in_row>=2 and os.environ.get("PICTURES_ONLY","no").lower()!="yes":
                report.append("CIRCUIT BREAKER: 2 shots in a row did not pass. Run stopped on purpose so no more money is spent on the same flaw. Spent %.2f USD."%kf.spent); kf.note("Circuit breaker","2 shots in a row failed, stopped at shot %d, spent %.2f"%(n,kf.spent)); ok_all=False; break
            if kf.spent-sp0>SHOT_CAP:
                report.append("SHOT CAP: shot %d cost %.2f USD, above the per-shot cap %.2f. Run stopped on purpose."%(n,kf.spent-sp0,SHOT_CAP)); kf.note("Shot cap","shot %d cost too much, stopped"%n); ok_all=False; break
    except SystemExit:
        report.append("RUN STOPPED EARLY (ceiling or an API error). Spent %.2f USD."%kf.spent); ok_all=False
    open("store/REPORT.md","w").write("# Episode 1 run report\n\n"+"\n".join(report)+"\nTOTAL SPENT (upper estimate): %.2f USD\n"%kf.spent)
    if os.environ.get("PICTURES_ONLY","no").lower()=="yes":
        kf.note("PICTURES ONLY FINISHED","start and end pictures made for shots %d-%d; spent about %.2f USD"%(a,b,kf.spent)); return
    done=[x for x in range(a,b+1) if os.path.exists("store/shot%d.mp4"%x)]
    if len(done)>=2 or (len(done)==1 and a==b):
        import subprocess; subprocess.run([sys.executable,"scripts/join_episode.py"])
        if os.path.exists("store/episode1_raw.mp4"): subprocess.run([sys.executable,"scripts/finish_episode.py"])
    fin="store/episode1_final.mp4"
    if os.path.exists(fin) and kf.spent+0.12<=ceiling:
        try:
            kf.charge(0.10,"whole-episode check")
            q=("You are the strict critic of a children's animated series. Watch AND listen to this whole episode. Answer PASS or FAIL with one short reason for each: 1 same dusk look and colours in every shot; 2 characters keep identical faces and outfit colours; "
               "3 sound order: narrator first, then sea ambience, then actors; no sudden sound starts or silent gaps; 4 bodies move as a whole, nothing upside down or turned backwards; 5 the camera never crosses to the sea side and props keep the same shape and place; 6 the last shot shows the story's cliffhanger. Then list the shot numbers to redo.")
            parts=[{"text":q},{"inline_data":{"mime_type":"video/mp4","data":base64.b64encode(open(fin,"rb").read()).decode()}}]
            d=ms.call("%s/models/%s:generateContent"%(ms.B,os.environ.get("VIDEO_CRITIC_MODEL","gemini-pro-latest")),{"contents":[{"parts":parts}]},timeout=300)
            t="".join(p.get("text","") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought")); open("store/FINAL_CHECK.txt","w").write(t); kf.note("Whole-episode check",t[:1200])
        except BaseException as e: print("whole-episode check skipped:",repr(e)[:200])
    kf.note("EPISODE RUN FINISHED","shots made: %s; all passed: %s; spent about %.2f USD of %.2f. Report in store/REPORT.md"%(done,ok_all,kf.spent,ceiling))
if __name__=="__main__":
    try: main()
    except SystemExit: raise
    except Exception: print("::error title=Script crash::"+traceback.format_exc()[-900:].replace("\n"," | ")); sys.exit(1)
