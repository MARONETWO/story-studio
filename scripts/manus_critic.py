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
def ask(prompt,title="critic",profile="standard",wait=900):
    s,d=call("POST","/task.create",{"message":{"content":prompt},"title":title,"agent_profile":profile,"share_visibility":"private"})
    if s!=200: return "(manus error %s) %s"%(s,d)
    tid=d["task_id"]; t0=time.time()
    while time.time()-t0<wait:
        time.sleep(20); s,x=call("GET","/task.detail?task_id=%s"%tid)
        st=json.dumps(x).lower()
        if '"status": "completed"' in st or '"status": "stopped"' in st or '"status": "error"' in st or '"status": "waiting"' in st: break
    s,m=call("GET","/task.listMessages?task_id=%s"%tid)
    return json.dumps(m)[:6000]
if __name__=="__main__":
    sys.exit(0 if check() else 1)
