#!/usr/bin/env python3
"""ONE paid Veo test clip. Hard limits: exactly one generation call, 8 s, 720p, 9:16 (about $0.40).
Step 1 (free): list models, check the Lite model exists. If not, stop BEFORE spending.
Prints ::notice/::error annotations so Claude can read the result."""
import base64, json, os, sys, time, traceback, urllib.request, urllib.error
B="https://generativelanguage.googleapis.com/v1beta"
K=os.environ["GEMINI_API_KEY"]
MODEL=os.environ.get("VEO_MODEL","veo-3.1-lite-generate-preview")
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
    body={"instances":[{"prompt":prompt}],
          "parameters":{"aspectRatio":"9:16","resolution":"720p","durationSeconds":8}}
    op=call("%s/models/%s:predictLongRunning"%(B,MODEL),body)
    name=op["name"]; note("Started (the ONLY paid call)",name)
    t0=time.time()
    while True:
        time.sleep(10)
        o=call("%s/%s"%(B,name))
        if o.get("done"): break
        if time.time()-t0>900:
            print("::error title=Timeout::still running after 15 min, stopping. Check billing page."); sys.exit(1)
    if "error" in o:
        print("::error title=Veo error::"+json.dumps(o["error"])[:600]); sys.exit(1)
    resp=o.get("response",{})
    note("Raw response keys",json.dumps(resp)[:500])
    uri=None
    try: uri=resp["generateVideoResponse"]["generatedSamples"][0]["video"]["uri"]
    except Exception: pass
    if not uri:
        try: uri=resp["generatedVideos"][0]["video"]["uri"]
        except Exception: pass
    if not uri:
        r=resp.get("generateVideoResponse",{})
        print("::error title=No video in response::"+json.dumps(r)[:600]); sys.exit(1)
    data=call(uri,raw=True,timeout=300)
    os.makedirs("out",exist_ok=True)
    open("out/ep1_shot1_test.mp4","wb").write(data)
    note("Done","saved out/ep1_shot1_test.mp4, %d bytes, took %d s"%(len(data),time.time()-t0))
try: main()
except SystemExit: raise
except Exception: print("::error title=Script crash::"+traceback.format_exc()[-800:].replace("\n"," | ")); sys.exit(1)
