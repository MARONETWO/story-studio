#!/usr/bin/env python3
"""ONE paid Gemini Omni 1.2 Flash test clip (Veo is gone from the API). Exactly one call, 8 s, 720p, 9:16 (about $0.56).
Step 1 (free): list models, check the Lite model exists. If not, stop BEFORE spending.
Prints ::notice/::error annotations so Claude can read the result."""
import base64, json, os, sys, time, traceback, urllib.request, urllib.error
B="https://generativelanguage.googleapis.com/v1beta"
K=os.environ["GEMINI_API_KEY"]
MODEL=os.environ.get("VEO_MODEL","gemini-omni-1.2-flash")
def call(url,body=None,raw=False,timeout=120):
    h={"x-goog-api-key":K,"Content-Type":"application/json"}
    r=urllib.request.Request(url,data=json.dumps(body).encode() if body is not None else None,headers=h)
    try:
        resp=urllib.request.urlopen(r,timeout=timeout)
        return resp.read() if raw else json.load(resp)
    except urllib.error.HTTPError as e:
        print("::error title=API HTTP %s::%s"%(e.code,e.read().decode()[:600].replace("\n"," "))); sys.exit(1)
def note(t,m): print("::notice title=%s::%s"%(t,m.replace("\n"," | ")))
def main():
    # 1. free check
    names=[]; tok=""
    while True:
        d=call(B+"/models?pageSize=200"+("&pageToken="+tok if tok else ""))
        names+=[m["name"].split("/")[-1] for m in d.get("models",[])]
        tok=d.get("nextPageToken","")
        if not tok: break
    vid=[n for n in names if any(x in n for x in ("veo","omni","video"))]
    note("Video models visible to this key",", ".join(vid) or "NONE")
    if MODEL not in names:
        print("::error title=Stopped before spending::model %s not in list. Nothing was charged."%MODEL); sys.exit(1)
    if os.environ.get("CHECK_ONLY")=="1":
        note("Check only","model found, no clip made, nothing charged"); return
    prompt=open("prompts/ep1_shot1_test.txt",encoding="utf-8").read().strip()
    body={"model":MODEL,"input":prompt,"store":False,
          "response_format":{"type":"video","aspect_ratio":"9:16","resolution":"720p","duration":"8s"}}
    t0=time.time()
    note("Sending the ONLY paid call",MODEL+" 8s 720p 9:16")
    d=call("%s/interactions"%B,body,timeout=900)
    note("Status",str(d.get("status"))+" in %d s"%(time.time()-t0))
    data=None; uri=None
    for st in d.get("steps",[]):
        for c in st.get("content",[]) or []:
            if c.get("type")=="video":
                data=c.get("data"); uri=c.get("uri")
    os.makedirs("out",exist_ok=True)
    if data: raw=base64.b64decode(data)
    elif uri: raw=call(uri,raw=True,timeout=300)
    else:
        print("::error title=No video in response::"+json.dumps(d)[:700]); sys.exit(1)
    open("out/ep1_shot1_test.mp4","wb").write(raw)
    note("Done","saved out/ep1_shot1_test.mp4, %d bytes, usage=%s"%(len(raw),json.dumps(d.get("usage",{}))[:300]))
try: main()
except SystemExit: raise
except Exception: print("::error title=Script crash::"+traceback.format_exc()[-800:].replace("\n"," | ")); sys.exit(1)
