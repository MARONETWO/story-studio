#!/usr/bin/env python3
"""ChatGPT critic (text test first). Reads repo rules, answers the request. No spending beyond a tiny call; max_output_tokens capped."""
import json, os, sys, urllib.request, urllib.error, traceback
def main():
    key=os.environ["OPENAI_API_KEY"]; model=os.environ.get("OPENAI_MODEL","gpt-6.3-astra")
    req=sys.argv[1].strip()
    def rd(p):
        try: return open(p,encoding="utf-8").read()[:6000]
        except Exception: return ""
    ctx=rd("AGENTS.md")+"\n\n"+rd("docs/CONTINUITY.md")
    body={"model":model,"max_output_tokens":int(os.environ.get("MAXTOK","500")),
      "instructions":"You are ChatGPT, second critic of Mohammed's Story Studio. Obey the repo rules. Answer briefly in plain numbered lists.",
      "input":f"REPO RULES:\n{ctx}\n\nREQUEST:\n{req}"}
    r=urllib.request.Request("https://api.openai.com/v1/responses",data=json.dumps(body).encode(),
      headers={"Content-Type":"application/json","Authorization":"Bearer "+key})
    try:
        d=json.load(urllib.request.urlopen(r,timeout=180))
    except urllib.error.HTTPError as e:
        print("::error title=OpenAI API::HTTP %s %s"%(e.code,e.read().decode()[:500].replace("\n"," "))); sys.exit(1)
    txt=""
    for o in d.get("output",[]):
        for c in o.get("content",[]) or []:
            if c.get("type") in ("output_text","text"): txt+=c.get("text","")
    u=d.get("usage",{})
    print("::notice title=ChatGPT reply::"+txt[:1500].replace("\n"," | "))
    print("::notice title=ChatGPT usage::model=%s tokens in=%s out=%s"%(d.get("model"),u.get("input_tokens"),u.get("output_tokens")))
try: main()
except SystemExit: raise
except Exception:
    print("::error title=ChatGPT script crash::"+traceback.format_exc()[-800:].replace("\n"," | ")); sys.exit(1)
