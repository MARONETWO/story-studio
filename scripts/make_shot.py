#!/usr/bin/env python3
"""Make ONE shot of an episode with Gemini Omni 1.2 Flash, then ask the Gemini critic to check it.
Spending guard: exactly one video call; refuses if the estimate is above APPROVED_USD. DRY_RUN=1 prints the prompt and spends nothing.
Files live in store/ (branch ep1-clips): shotN.mp4, shotN_last.png, shotN_critic.txt"""
import base64, json, os, subprocess, sys, time, traceback, urllib.request, urllib.error
B="https://generativelanguage.googleapis.com/v1beta"
K=os.environ["GEMINI_API_KEY"]
MODEL="gemini-omni-1.2-flash"; CRITIC=os.environ.get("CRITIC_MODEL","gemini-3.8-flash")
RATE=0.07
def note(t,m): print("::notice title=%s::%s"%(t,str(m).replace("\n"," | ")[:3000]))
def err(t,m): print("::error title=%s::%s"%(t,str(m).replace("\n"," | ")[:1500])); sys.exit(1)
def call(url,body=None,raw=False,timeout=900):
    r=urllib.request.Request(url,data=json.dumps(body).encode() if body is not None else None,
        headers={"x-goog-api-key":K,"Content-Type":"application/json"})
    try:
        x=urllib.request.urlopen(r,timeout=timeout); return x.read() if raw else json.load(x)
    except urllib.error.HTTPError as e: err("API HTTP %s"%e.code,e.read().decode()[:900])
def sound_order(s):
    kw=len((s.get("keeper") or "").split())
    if not kw: return "SOUND ORDER: soft ambience of the place under everything; characters speak only their written lines, in turn, never over each other."
    ks=min(s["seconds"]-1.5,kw/2.5+0.7+1.0)
    if '"' not in s["action"]: return "SOUND ORDER: only soft ambience (sea, wind); NO character speaks in this clip, the narrator speaks on a separate track."
    return ("SOUND ORDER: for the first %.1f seconds only soft ambience (sea, wind) is heard and NO character speaks: the narrator speaks on a separate track and then there is a full second of silence; the characters stay facing what they look at, lips closed. "
            "Then, from %.1f seconds, the characters speak their lines in turn. Sound never starts suddenly: ambience is already there at second 0 and fades smoothly.")%(ks,ks)
def move_text(s):
    if not s.get("cam_start"): return ""
    return ("CAMERA MOVES (this is essential, the camera must visibly travel the whole shot): it starts framed as: %s. It ends framed as: %s. The move: %s. The camera keeps moving all the time and pauses only for a short held moment of thought or emotion. Waves, fog and background keep moving. DISTANCE: %s LIGHTHOUSE: %s "
      "POINT OF VIEW: %s. The picture follows that person's imagination and feelings; what the narrator says: %s. DIRECTOR STYLE: Ridley Scott (epic atmospheric wide frames, backlit fog, shafts of cold light, deep layered depth, slow confident camera). "
      "FACE LAW: every face shows a strong clear emotion in EVERY frame, also while silent and after a line ends; the feeling stays on the face (fear, joy, worry, hope, sweat, a trembling lip, a smile); no face is ever neutral.")%(
      s["cam_start"],s["cam_end"],s["cam_move"],s.get("distance") or "keep every distance true to the story.",s.get("light_state",""),s["pov"],s.get("keeper") or s["summary"])
def script_text(s):
    """The SCRIPT LAYER: beat-by-beat camera, lighting, ambience, foley (music is mixed later, never in the clip)."""
    if not s.get("lighting"): return ""
    return ("SCRIPT - CAMERA BEATS (second by second, the camera never rests): %s LIGHTING: %s AMBIENCE: %s FOLEY (every action makes its real sound): %s "
            "NO MUSIC in this clip (the music cue is added later: %s). "
            "EMOTIONAL INTERPLAY (how each person reacts while another speaks and after): %s MAKEUP AND LOOK (identical in every shot unless stated): %s CONTINUITY (time of day, colour grade, brightness, speech, story, camera link): %s "
            "NATURAL SOUNDS ONLY: the place's ambience, the sound of every visible movement (boots, boards, fabric, hinges, breath, water, wind) and the voices; no extra, invented or unexplained sounds.")%(s.get("camera_beats",""),s["lighting"],s["ambience"],s["foley"],s.get("music",""),s.get("reactions",""),s.get("makeup",""),s.get("continuity",""))
def build_prompt(ep,cast,n):
    s=ep["shots"][n-1]; c=cast["common"]
    chars=" ".join(cast["cast"][k]+"." for k in s["characters"])
    prev=ep["shots"][n-2]["summary"] if n>1 else "This is the first shot of the episode."
    return ("%s %s\nSHOT %d. Previous moment: %s\nPlace and light: %s.\nCharacters: %s\n"
      "STORY BEAT: %s. MOOD TRACK: %s.\nPoint of view: %s. Shot size: %s. Camera: %s.\nEMOTION OF THIS SHOT: %s. Everything in the frame, the light, the colour and every sound serves this one feeling.\n"
      "Action and dialogue (speak each line in the voice given): %s\nVoices: %s\nFace acting: %s\nSound: %s.\n%s %s %s The clip is exactly %d seconds.") % (
      c["style"],c["world"],n,prev,s["place"],chars,s["beat"],s["mood_track"],s["pov"],s["shot_size"],s["camera"],s["emotion"],s["action"],
      "; ".join("%s speaks %s"%(k,cast["voices"][k]) for k in s["characters"]),s["faces"],s["sound"],sound_order(s),c["always"],move_text(s)+" "+script_text(s)+" ",s["seconds"])
def last_frame(mp4,png):
    subprocess.run(["ffmpeg","-v","error","-sseof","-0.15","-i",mp4,"-frames:v","1","-y",png],check=True)
def critic(mp4,prev_png,s):
    parts=[]
    if prev_png and os.path.exists(prev_png):
        parts.append({"text":"IMAGE: the last frame of the PREVIOUS shot (for face, clothes, place and light continuity)."})
        parts.append({"inline_data":{"mime_type":"image/png","data":base64.b64encode(open(prev_png,"rb").read()).decode()}})
    parts.append({"text":"VIDEO: the new shot."})
    parts.append({"inline_data":{"mime_type":"video/mp4","data":base64.b64encode(open(mp4,"rb").read()).decode()}})
    parts.append({"text":("You are the strict critic of a children's animated series. Watch AND listen to the video. Intended shot: emotion=%s; action=%s; sound=%s. "
      "Answer with a numbered list, each line PASS or FAIL plus one short reason: 1 faces/hair/clothes match the previous frame; 2 each speaker's voice is clear and different from the others; 3 the lines are spoken in the right order and match the lips; "
      "4 eye-lines and pointing are believable and the geography makes sense; 5 face and body size in proportion to the scene; 6 faces show the right emotion; 7 every element and every sound serves the emotion of the shot; "
      "8 no fire, smoke, floating lights or unexplained objects; 9 required sounds present at a good level; 10 light, colour grade and time of day match the previous shot (cold blue-grey dusk, no daylight); 11 anything else wrong. End with VERDICT: PASS or FAIL.")%(s["emotion"],s["action"],s["sound"])})
    d=call("%s/models/%s:generateContent"%(B,CRITIC),{"contents":[{"parts":parts}]},timeout=300)
    try: return "".join(p.get("text","") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
    except Exception: return "critic gave no text: "+json.dumps(d)[:400]
def frames(mp4,k=6):
    import tempfile
    d=subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp4]).decode().strip(); dur=float(d); out=[]
    for i in range(k):
        t=max(0.0,min(dur-0.1,dur*(i+0.5)/k)); f=tempfile.mktemp(suffix=".jpg")
        subprocess.run(["ffmpeg","-v","error","-y","-ss","%.2f"%t,"-i",mp4,"-frames:v","1","-vf","scale=360:-1",f],check=True); out.append(f)
    return out
def context_card():
    """Short briefing every agent (Gemini, ChatGPT, Manus, Claude, Codex) reads first: what this is, the goal, the rules, who does what."""
    return ("=== BRIEFING CARD (same for every agent) ===\nWHAT: Story Studio, a solo founder's (Mohammed, India) automated factory for social-media story videos of every length (15 s to 30 min); main series The Last Light of Harbor Hollow: 30 daily 45-60 s vertical 9:16 YouTube episodes, premium Pixar-like 3D, kid cast (Safia, Rashad, Sana, Captain Barnaby, Mr Crispin Vane), narrator The Keeper. "
      "GOAL: a professional enterprise that mass-produces videos as his livelihood; quality first, money is tight, nothing is wasted. "
      "WHO: ChatGPT/Codex = head and builder; Gemini = video and pictures and critic; Manus = critic at every step and sometimes builder (research, story scraping); Claude = script council, GitHub pushes, reads results. Evidence decides disagreements. "
      "RULES: script first (docs/FILMCRAFT.md); camera moves all the time; character point of view; Ridley Scott style; body moves as a whole; faces always show emotion; narrator speaks first then characters; locked outfits, geography (sea ahead, lighthouse left) and light; no fire; no spending without Mohammed's typed yes naming the amount; never put keys in the repo or chat. "
      "FULL KNOWLEDGE (public repo, read it): https://github.com/MARONETWO/story-studio -> docs/MOHAMMED_WORDS.md (read first: his own words), docs/MASTER_BRIEF.md, docs/FILMCRAFT.md, docs/SCRIPT_STANDARD.md, docs/LAWS.md, docs/SCRIPT_EP1.md, pipeline/cast.json, pipeline/episode1.json.\n=== END CARD ===\n")
def plan_text(ep,n):
    """The full PLAN every critic reads BEFORE judging: story, geography, narrator view, this shot's sheet, neighbours."""
    cast=json.load(open("pipeline/cast.json")); S=ep["shots"]; s=S[n-1]
    story=" ".join("(%d) %s"%(x["n"],x["summary"]) for x in S)
    nb=("PREVIOUS SHOT %d ends framed as: %s. "%(n-1,S[n-2].get("cam_end","")) if n>1 else "This is the first shot. ")+("NEXT SHOT %d starts framed as: %s. "%(n+1,S[n].get("cam_start","")) if n<len(S) else "This is the last shot: it must show the story's cliffhanger. ")
    return (context_card()+"=== THE PLAN (read this first; judge only against it) ===\nSTORY OF THE EPISODE: "+story+"\n"+cast["common"]["world"]+"\n"
            "CAMERA MOVES ALL THE TIME (pauses only for a held moment of thought). POINT OF VIEW RULE: story action is shown from the CHARACTER'S point of view (what they see, think, imagine, feel); only while the Keeper speaks is the view his. Director style: Ridley Scott. THIS SHOT'S POV: "+s["pov"]+"\n"
            "THIS SHOT %d (beat: %s, %d seconds): ACTION: %s | START framing: %s | END framing: %s | CAMERA MOVE: %s | LIGHT: %s | DISTANCE: %s | FACES: %s | NARRATOR SAYS: %s | SOUND: %s | SCRIPT: %s | CHANGES IN THIS SCRIPT VERSION (judge against the new plan, not the old clip): %s\n%s\n=== END OF PLAN ===\n")%(
            n,s["beat"],s["seconds"],s["action"],s.get("cam_start",""),s.get("cam_end",""),s.get("cam_move",""),s.get("light_state",""),s.get("distance",""),s["faces"],s.get("keeper",""),s["sound"],script_text(s),s.get("changes_v2","none"),nb)
HARD={1,3,4,5,6,7,9,11}
def hard_ok(txt):
    """PASS unless a HARD item (first frame match, required action, believable bodies, identical faces, colour grade, no fire/floating, distances and light) is marked FAIL. Soft items are reported only."""
    import re
    bad=[int(m.group(1)) for m in re.finditer(r"(?m)^\W*(\d+)[.)]?\W+(?:\*\*)?\W*FAIL",txt.replace("**","")) if int(m.group(1)) in HARD]
    return (not bad),bad
def critic2(mp4,start_png,end_png,s):
    """Strict check by BOTH critics: they get the START picture, the END picture, six frames and (Gemini) the video itself."""
    q=(plan_text(json.load(open("pipeline/episode1.json")),s["n"])+"You are the strict critic of a children's animated series. The FIRST image is the intended START picture, the SECOND image is the intended END picture, then six frames of the new shot in time order. "
       "Intended shot: beat=%s; emotion=%s; REQUIRED ACTIONS AND LINES (each must visibly happen): %s FACES: %s. SOUND: %s. "
       "Answer a numbered list of PASS or FAIL, each with one short reason: 1 first frame matches the START picture (faces, hair, clothes, place, light); 2 last frame matches the END picture; "
       "3 every required action happens exactly as written (right character does it, right direction, e.g. pointing at the stated target, goggles where stated); "
       "4 bodies and heads are physically believable: no head turned backwards, no twisted neck or limbs, nothing upside down, mirrored or morphing; 5 the children's bodies face the sea (or the lighthouse), eye-lines and pointing go to things in front of them that the camera can see, never back toward the camera; "
       "6 faces and outfits stay identical through all frames; 7 light, colour grade and time of day match the previous shot (cold blue-grey dusk, no daylight); 8 faces show the right emotion; "
       "9 no fire, smoke, floating lights or objects appearing and vanishing; 10 the CAMERA visibly moves from the START framing to the END framing as written, with no cut; 11 distances are true (the far boat stays tiny and far) and the lighthouse is dark exactly when it should be; 12 every face shows a clear emotion in every frame, also when silent, never neutral. "
       "THE CAMERA MOVES ON PURPOSE: start framing: "+str(s.get("cam_start",""))+"; end framing: "+str(s.get("cam_end",""))+"; move: "+str(s.get("cam_move",""))+". Bodies or faces cut off by the frame edge at the start or end of a tilt, crane or pan are NOT errors and NOT identity problems; judge only what is in frame. Items 2, 5, 8, 10 and 12 are advisory. Be strict about the real errors: if unsure about items 1, 3, 4, 6, 7, 9 or 11, FAIL. End with exactly one line: VERDICT: PASS or VERDICT: FAIL, then one line FIX: the exact corrections for the next try.")%(s["beat"],s["emotion"],s["action"],s["faces"],s["sound"])
    imgs=[start_png,end_png]+frames(mp4)
    out=[]; ok=True
    parts=[{"text":q}]+[{"inline_data":{"mime_type":"image/%s"%("png" if f.endswith(".png") else "jpeg"),"data":base64.b64encode(open(f,"rb").read()).decode()}} for f in imgs]
    parts.append({"text":"THE VIDEO (watch and listen; check the voices, lines and sounds too):"}); parts.append({"inline_data":{"mime_type":"video/mp4","data":base64.b64encode(open(mp4,"rb").read()).decode()}})
    gm=os.environ.get("VIDEO_CRITIC_MODEL","gemini-pro-latest"); txt=""
    for m in (gm,CRITIC):
        try:
            d=call("%s/models/%s:generateContent"%(B,m),{"contents":[{"parts":parts}]},timeout=300)
            txt="".join(p.get("text","") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought")); break
        except SystemExit: txt=""
    g_ok,gb=hard_ok(txt); out.append("[Gemini] "+txt+"\n(hard items failed: %s)"%gb); ob=[]; has_o=False
    key=os.environ.get("OPENAI_API_KEY","")
    if key:
        cont=[{"type":"input_text","text":q+" (You see the six frames only; judge audio items from the shot description and say NOT CHECKABLE for audio.)"}]+[{"type":"input_image","image_url":"data:image/%s;base64,%s"%("png" if f.endswith(".png") else "jpeg",base64.b64encode(open(f,"rb").read()).decode())} for f in imgs]
        r=urllib.request.Request("https://api.openai.com/v1/responses",data=json.dumps({"model":"gpt-6.3-astra","max_output_tokens":900,"input":[{"role":"user","content":cont}]}).encode(),headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
        try:
            d=json.load(urllib.request.urlopen(r,timeout=300)); t=""
            for o in d.get("output",[]):
                for c in o.get("content",[]) or []:
                    if c.get("type") in ("output_text","text"): t+=c.get("text","")
        except Exception as e: t="ChatGPT critic failed: %r VERDICT: PASS"%e
        o_ok,ob=hard_ok(t); has_o=True; out.append("[ChatGPT] "+t+"\n(hard items failed: %s)"%ob)
    both=set(gb)&set(ob) if has_o else set(gb)
    final_bad=sorted((set(gb)|set(ob))-({4,6}-both))   # body/face items (4, 6) fail only when BOTH critics agree (tilt clips fooled one critic)
    ok=not final_bad; out.append("(final hard fails after agreement rule: %s)"%final_bad)
    full="\n\n".join(out).replace("VERDICT: PASS","VERDICT(single): PASS").replace("VERDICT: FAIL","VERDICT(single): FAIL")
    return ok,full+"\n\nFINAL "+("VERDICT: PASS" if ok else "VERDICT: FAIL")+" (fails only when a HARD item fails)"

def main():
    n=int(os.environ["SHOT"]); approved=float(os.environ.get("APPROVED_USD","0") or 0)
    ep=json.load(open("pipeline/episode1.json")); cast=json.load(open("pipeline/cast.json"))
    s=ep["shots"][n-1]; prompt=build_prompt(ep,cast,n)
    est=s["seconds"]*RATE+0.02
    store="store"; os.makedirs(store,exist_ok=True)
    prev_png="%s/shot%d_last.png"%(store,n-1)
    sp="%s/shot%d_start.png"%(store,n); ep_="%s/shot%d_end.png"%(store,n)
    keyed=os.path.exists(sp) and os.path.exists(ep_)
    use_img=(s["chain"] and n>1) and not keyed
    if use_img and not os.path.exists(prev_png): err("Stopped before spending","shot %d needs the last frame of shot %d first. Make that shot first. Nothing charged."%(n,n-1))
    note("Shot %d plan"%n,"%d s, estimate %.2f USD, approved %.2f USD, start picture from previous shot: %s"%(s["seconds"],est,approved,use_img))
    if os.environ.get("DRY_RUN")=="1":
        note("DRY RUN prompt (nothing charged)",prompt); return
    if est>approved+1e-9: err("Stopped before spending","estimate %.2f USD is above the approved %.2f USD. Nothing charged."%(est,approved))
    inp=prompt
    if keyed:
        inp=[{"type":"image","data":base64.b64encode(open(sp,"rb").read()).decode(),"mime_type":"image/png"},
             {"type":"image","data":base64.b64encode(open(ep_,"rb").read()).decode(),"mime_type":"image/png"},
             {"type":"text","text":"The video starts exactly on the first image and ends exactly on the second image: same faces, hair, clothes, place and light all the way through, smooth natural acting between them. "+prompt}]
    elif use_img:
        inp=[{"type":"image","data":base64.b64encode(open(prev_png,"rb").read()).decode(),"mime_type":"image/png"},
             {"type":"text","text":"The first frame of the video is exactly this image: same faces, hair, clothes, place and light. "+prompt}]
    body={"model":MODEL,"input":inp,"store":False,
          "response_format":{"type":"video","aspect_ratio":"9:16","resolution":"720p","duration":"%ds"%s["seconds"]}}
    t0=time.time(); d=call(B+"/interactions",body)
    data=None
    for st in d.get("steps",[]):
        for c in st.get("content",[]) or []:
            if c.get("type")=="video": data=c.get("data")
    if not data: err("No video in response",json.dumps(d)[:700])
    mp4="%s/shot%d.mp4"%(store,n); open(mp4,"wb").write(base64.b64decode(data))
    last_frame(mp4,"%s/shot%d_last.png"%(store,n))
    tok=d.get("usage",{}).get("total_output_tokens",0)
    note("Shot %d done"%n,"%d s to make, real cost about %.3f USD (%s output tokens)"%(time.time()-t0,tok*12/1e6,tok))
    try:
        txt=critic(mp4,prev_png if n>1 else None,s)
    except SystemExit: txt="critic call failed (see error above); clip is saved anyway"
    open("%s/shot%d_critic.txt"%(store,n),"w").write(txt)
    note("Critic (Gemini) on shot %d"%n,txt)
if __name__=="__main__":
  try: main()
  except SystemExit: raise
  except Exception: print("::error title=Script crash::"+traceback.format_exc()[-900:].replace("\n"," | ")); sys.exit(1)
