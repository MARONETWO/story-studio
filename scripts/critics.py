#!/usr/bin/env python3
"""Critics: Gemini, ChatGPT, Manus. Rules:
- No answer, half an answer or an error is NOT a pass. That critic is simply absent.
- A clip needs at least 2 critics who really answered. More passes than fails = PASS. A tie = FAIL.
- Only the HARD questions decide. The rest is advice, written in the report."""
import base64, json, os, re
import api
FAST=os.environ.get("CRITIC_MODEL","gemini-3.8-flash"); EYES=os.environ.get("VIDEO_CRITIC_MODEL","gemini-pro-latest")
PIC_HARD=(1,2,3,4,5); CLIP_HARD=(1,2,3,4,5,6)
PIC_Q="""You check ONE picture for a children's animated film. Judge only against THE PLAN. Answer every number on its own line as "1. PASS - reason" or "1. FAIL - reason".
1. The right characters and no others; faces, hair, clothes and colours match the reference pictures.
2. The framing is clearly the one written under FRAMING.
3. The props look like their reference pictures and the lamps are as written; nothing extra, doubled or floating.
4. Bodies are natural and nobody looks into the lens.
5. Cold blue-grey dusk, one single picture, no text, no fire.
6. (advice) Faces show the written feeling.
Last line: FIX: the one or two most important corrections in plain words."""
CLIP_Q="""You check ONE short clip for a children's animated film. Judge only against THE PLAN. Answer every number on its own line as "1. PASS - reason" or "1. FAIL - reason".
1. The right characters; faces, hair, clothes and colours stay the same from beginning to end.
2. Everything under MUST SHOW really happens, done by the right character.
3. Bodies are natural: nothing melts, twists, doubles; nobody walks off or turns into the lens.
4. Props keep their shape and place and the lamps do what is written; nothing appears from nowhere.
5. The written lines are heard complete, in order, by the right character; no other words, no music. If the plan has no lines, nobody speaks. (If you cannot hear sound write: 5. NOT CHECKABLE)
6. One continuous picture without a cut, cold blue-grey dusk, no fire, no text.
7. (advice) The camera travels as written.
8. (advice) Faces show the written feeling, also while silent.
9. (advice) The natural sounds fit. Times in the plan are a guide; a second early or late is not a fault.
Last line: FIX: the one or two most important corrections in plain words."""
def b64(p): return base64.b64encode(open(p,"rb").read()).decode()
def read(txt,hard,deaf=False):
    """None = no valid answer. Otherwise the list of hard items that failed."""
    t=(txt or "").replace("*",""); a={}
    for m in re.finditer(r"(?mi)^\W*(\d+)\W+(?:\([^)]*\)\W*)?(PASS|FAIL|NOT CHECKABLE)\b",t):
        a[int(m.group(1))]=m.group(2).upper() if a.get(int(m.group(1)))!="FAIL" else "FAIL"
    for h in hard:
        if a.get(h) not in ("PASS","FAIL") and not (deaf and h==5 and a.get(h)=="NOT CHECKABLE"): return None
    return [h for h in hard if a[h]=="FAIL"]
def fix(txt): return re.split(r"FIX\W*:",(txt or "").replace("*",""))[-1].strip()[:400] if "FIX" in (txt or "") else ""
def vote(answers,hard,need):
    """answers: list of (name, text, deaf). Returns (True/False/None, report, fixes). None = not enough working critics."""
    rep=[]; fx=[]; good=bad=0
    for n,t,deaf in answers:
        r=read(t,hard,deaf)
        if r is None: rep.append("[%s] ABSENT (no complete answer): %s"%(n,(t or "")[:200])); continue
        good+=not r; bad+=bool(r); rep.append("[%s] %s\n%s"%(n,"PASS" if not r else "FAIL on %s"%r,t))
        if r: fx.append(fix(t) or "correct items %s"%r)
    ok=None if good+bad<need else good>bad
    return ok,"\n\n".join(rep)+"\n\nRESULT: %s"%{True:"PASS",False:"FAIL",None:"NO VALID CHECK"}[ok]," ".join(fx)
def _g(model,parts):
    try: return api.gtext(api.gemini(model,parts))
    except api.Down as e: return "error %s"%e
def _o(content):
    try: return api.openai(content)
    except api.Down as e: return "error %s"%e
def _gimg(label,p): return [{"text":label},{"inline_data":{"mime_type":"image/png" if p.endswith("png") else "image/jpeg","data":b64(p)}}]
def _oimg(label,p): return [{"type":"input_text","text":label},{"type":"input_image","image_url":"data:image/%s;base64,%s"%("png" if p.endswith("png") else "jpeg",b64(p))}]
def picture(img,refs,plan):
    I=list(refs)+[("PICTURE TO CHECK:",img)]
    g=_g(FAST,[x for l,p in I for x in _gimg(l,p)]+[{"text":plan+"\n"+PIC_Q}])
    o=_o([x for l,p in I for x in _oimg(l,p)]+[{"type":"input_text","text":plan+"\n"+PIC_Q}])
    return vote([("Gemini",g,False),("ChatGPT",o,False)],PIC_HARD,1)
def clip(mp4,frames,refs,plan,title):
    q=plan+"\n"+CLIP_Q
    g=_g(EYES,[x for l,p in refs for x in _gimg(l,p)]+[{"text":"THE CLIP (watch and listen):"},{"inline_data":{"mime_type":"video/mp4","data":b64(mp4)}},{"text":q}])
    o=_o([x for l,p in refs for x in _oimg(l,p)]+[x for i,f in enumerate(frames) for x in _oimg("CLIP FRAME %d of %d:"%(i+1,len(frames)),f)]+[{"type":"input_text","text":q}])
    m=""
    if os.environ.get("MANUS_API_KEY"):
        try:
            import manus_critic; m=manus_critic.answer(q,title,[mp4])
        except Exception as e: m="error %r"%e
    return vote([("Gemini",g,False),("ChatGPT",o,True),("Manus",m,False)],CLIP_HARD,2)
def roll_call():
    """Names of critics that really work now. Costs a fraction of a cent."""
    up=[]
    g=_g(EYES,[{"text":"Reply with the single word OK"}]); o=_o([{"type":"input_text","text":"Reply with the single word OK"}])
    if "OK" in g.upper()[:20]: up.append("Gemini")
    if "OK" in o.upper()[:20]: up.append("ChatGPT")
    try: api.note("Roll call","Gemini said: %r | ChatGPT said: %r"%(g[:160],o[:160]))
    except Exception: pass
    if os.environ.get("MANUS_API_KEY"):
        try:
            import manus_critic
            if manus_critic.check(): up.append("Manus")
        except Exception: pass
    return up
EP_HARD=(1,2,3,4,5)
EP_Q="""Watch and listen to this whole children's episode. Answer every number on its own line as "1. PASS - reason" or "1. FAIL - reason".
1. The characters keep the same faces, hair and clothes in every shot.
2. The same cold dusk look in every shot; no jump that breaks the story.
3. Every voice is clear; the narrator and the characters never speak at the same time.
4. No sudden bang, hole or strange noise in the sound.
5. The story is easy to follow and ends on the button with the V, the headlights and the promise line.
Last line: FIX: which shot to correct first and why."""
def episode(mp4,S):
    q="THE STORY\n"+"\n".join("%d. %s"%(s["n"],s["summary"]) for s in S)+"\n"+EP_Q; m=""
    g=_g(EYES,[{"inline_data":{"mime_type":"video/mp4","data":b64(mp4)}},{"text":q}])
    if os.environ.get("MANUS_API_KEY"):
        try:
            import manus_critic; m=manus_critic.answer(q,"Whole episode check",[mp4])
        except Exception as e: m="error %r"%e
    return vote([("Gemini",g,False),("Manus",m,False)],EP_HARD,1)
