#!/usr/bin/env python3
"""One place for every outside call. Refused calls (429, 500, 502, 503: not billed) are retried by themselves.
A call that was sent but got no answer may have been billed, so it is NEVER repeated blindly."""
import json, os, time, urllib.error, urllib.request
G="https://generativelanguage.googleapis.com/v1beta"
class Down(Exception):
    """This service cannot be used right now (out of credit, refused, no answer)."""
def note(t,m): print("::notice title=%s::%s"%(t,str(m).replace("\n"," | ")[:3000]),flush=True)
def warn(t,m): print("::warning title=%s::%s"%(t,str(m).replace("\n"," | ")[:1500]),flush=True)
WAITS=(10,30,60)
def call(url,body=None,headers=None,timeout=300,method=None):
    data=json.dumps(body).encode() if body is not None else None
    for i in range(len(WAITS)+1):
        r=urllib.request.Request(url,data=data,headers=headers or {},method=method)
        try: return json.load(urllib.request.urlopen(r,timeout=timeout))
        except urllib.error.HTTPError as e:
            txt=e.read().decode(errors="replace")[:500]
            nomoney=any(x in txt for x in ("insufficient_quota","spend_limit","billing"))
            if e.code in (429,500,502,503) and not nomoney and i<len(WAITS): time.sleep(WAITS[i]); continue
            raise Down("HTTP %s %s"%(e.code,txt))
        except (OSError,ValueError) as e: raise Down("no usable answer: %r"%e)
def gkey(): return {"x-goog-api-key":os.environ.get("GEMINI_API_KEY",""),"Content-Type":"application/json"}
def gemini(model,parts,timeout=300,**cfg):
    b={"contents":[{"parts":parts}]}
    if cfg: b["generationConfig"]=cfg
    return call("%s/models/%s:generateContent"%(G,model),b,gkey(),timeout)
def gparts(d):
    try: return d["candidates"][0]["content"]["parts"]
    except (KeyError,IndexError,TypeError): return []
def gtext(d): return "".join(p.get("text","") for p in gparts(d) if not p.get("thought"))
def gblob(d):
    for p in gparts(d):
        x=p.get("inlineData") or p.get("inline_data")
        if x: return x
def openai(content,max_tokens=2500):
    k=os.environ.get("OPENAI_API_KEY","")
    if not k: raise Down("no key")
    d=call("https://api.openai.com/v1/responses",{"model":os.environ.get("OPENAI_MODEL","gpt-6.3-astra"),"max_output_tokens":max_tokens,"input":[{"role":"user","content":content}]},
        {"Authorization":"Bearer "+k,"Content-Type":"application/json"})
    return "".join(c.get("text","") for o in d.get("output",[]) for c in (o.get("content") or []) if c.get("type") in ("output_text","text"))
