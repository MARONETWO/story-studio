#!/usr/bin/env python3
"""Manus as critic/builder. Key in env MANUS_API_KEY (GitHub Secret). Docs: https://open.manus.ai/docs/v2
check()  : FREE read-only key test (task.list).
ask(prompt, title): creates one Manus task (uses Mohammed's Manus subscription credits), polls task.detail, returns text."""
import json, os, sys, time, urllib.request, urllib.error
B="https://api.manus.ai/v2"; K=os.environ.get("MANUS_API_KEY","")
def call(method,path,body=None):
    r=urllib.request.Request(B+path,data=json.dumps(body).encode() if body is not None else None,method=method,
        headers={"x-manus-api-key":K,"Content-Type":"application/json","accept":"application/json"})
    try:
        x=urllib.request.urlopen(r,timeout=120); return x.status,json.load(x)
    except urllib.error.HTTPError as e: return e.code,{"error":e.read().decode()[:400]}
def check():
    if not K: print("::error::MANUS_API_KEY missing"); return False
    s,d=call("GET","/task.list?limit=1"); print("::notice title=Manus key check::HTTP %s %s"%(s,str(d)[:500]))
    return s==200
RAW="https://raw.githubusercontent.com/MARONETWO/story-studio/main/"
BRIEF=("You are the CRITIC (sometimes the builder) in Story Studio, a solo founder's automated factory for story videos. FIRST read these public files completely, they hold the whole idea, rules, script and data: "
 +" ".join(RAW+f for f in ("docs/MOHAMMED_WORDS.md","docs/MASTER_BRIEF.md","docs/SCRIPT_STANDARD.md","docs/FILMCRAFT.md","docs/LAWS.md","docs/SCRIPT_EP1.md","pipeline/cast.json","pipeline/episode1.json"))
 +" . Judge only against those documents. If a video or picture file is attached, WATCH and LISTEN to it fully (faces, bodies, camera movement, light, colour, sounds) and judge it against the script fields: reactions, makeup, continuity, lighting, foley, camera beats. Be strict, name exact shot numbers and give exact replacement text. Never ask for or show any key or password. End with VERDICT: PASS or FAIL.\n\nYOUR TASK:\n")
def upload(path):
    """Upload a local mp4/png to Manus (kept 48 h). Returns file id or None."""
    s,d=call("POST","/file.upload",{"filename":os.path.basename(path)})
    if s!=200: print("::warning::manus upload init failed",s,d); return None
    fid=d["file"]["id"]
    r=urllib.request.Request(d["upload_url"],data=open(path,"rb").read(),method="PUT")
    try: urllib.request.urlopen(r,timeout=300)
    except Exception as e: print("::warning::manus upload failed",e); return None
    for _ in range(10):
        time.sleep(3); s,x=call("GET","/file.detail?file_id=%s"%fid)
        if '"uploaded"' in json.dumps(x): return fid
    return fid
def ask(prompt,title="critic",profile="standard",wait=900,files=()):
    prompt=BRIEF+prompt
    ids=[f for f in (upload(x) for x in files) if f]
    if ids: prompt=[{"type":"text","text":prompt}]+[{"type":"file","file_id":i} for i in ids]
    s,d=call("POST","/task.create",{"message":{"content":prompt},"title":title,"agent_profile":profile,"share_visibility":"private"})
    if s!=200: return "(manus error %s) %s"%(s,d)
    tid=d["task_id"]; t0=time.time()
    while time.time()-t0<wait:
        time.sleep(20); s,x=call("GET","/task.detail?task_id=%s"%tid)
        st=json.dumps(x).lower()
        if '"status": "completed"' in st or '"status": "stopped"' in st or '"status": "error"' in st or '"status": "waiting"' in st: break
    s,m=call("GET","/task.listMessages?task_id=%s"%tid)
    return json.dumps(m)[:6000]
def _results(x,out):
    """Collects the finished answers in a Manus message list, whatever the nesting."""
    if isinstance(x,dict):
        if x.get("delivery_kind")=="result" and isinstance(x.get("content"),str): out.append(x["content"])
        for v in x.values(): _results(v,out)
    elif isinstance(x,list):
        for v in x: _results(v,out)
    return out
def answer(question,title,files,wait=900):
    """One check of one file. Returns the answer text, or an error text (which counts as absent, never as a pass)."""
    ids=[upload(f) for f in files]
    if None in ids: return "error: upload failed"
    s,d=call("POST","/task.create",{"message":{"content":[{"type":"text","text":question+" Do not open any website; everything you need is here."}]+[{"type":"file","file_id":i} for i in ids]},"title":title,"agent_profile":"standard","share_visibility":"private"})
    if s!=200: return "error %s %s"%(s,d)
    t0=time.time()
    while time.time()-t0<wait:
        time.sleep(20); s,x=call("GET","/task.detail?task_id=%s"%d["task_id"]); st=json.dumps(x).lower()
        if any('"status": "%s"'%k in st for k in ("completed","stopped","error","waiting")): break
    else: return "error: no answer in time"
    s,m=call("GET","/task.listMessages?task_id=%s"%d["task_id"])
    return "\n".join(_results(m,[])) or "error: empty answer"
if __name__=="__main__":
    sys.exit(0 if check() else 1)
