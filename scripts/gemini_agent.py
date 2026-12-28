#!/usr/bin/env python3
"""Gemini builder: reads the repo rules, does the request, writes files + a reply. No shell, no secrets, cannot touch .github/."""
import json, os, sys, time, urllib.request, urllib.error, pathlib, traceback
def main():
    KEY=os.environ["GEMINI_API_KEY"]; MODEL=os.environ.get("MODEL","gemini-helium")
    req=sys.argv[1].strip()
    def rd(p):
        try: return open(p,encoding="utf-8").read()
        except Exception: return ""
    ctx="\n\n".join(f"=== {p} ===\n{rd(p)}" for p in ["GEMINI.md","AGENTS.md","ideas/IDEA_BANK.md"])
    listing="\n".join(sorted(str(p) for p in pathlib.Path(".").rglob("*") if p.is_file() and ".git/" not in str(p) and not str(p).startswith(("out/","media_bank/")))[:300])
    sys_prompt=("You are Gemini, main builder of Mohammed's Story Studio. Obey every rule in the repo files below. "
     "You cannot spend money, run paid video models or upload anything; those need Mohammed's explicit yes. "
     "Answer with JSON only: {\"reply\": \"plain-language answer for Mohammed, short, numbered lists, no jargon\", "
     "\"files\": [{\"path\": \"relative/path\", \"content\": \"full new file content\"}]}. Use files only when the request asks you to create or change files. "
     "Never write under .github/ and never include keys.")
    body={"system_instruction":{"parts":[{"text":sys_prompt}]},
     "contents":[{"role":"user","parts":[{"text":f"REPO RULES AND CONTEXT:\n{ctx}\n\nFILES IN REPO:\n{listing}\n\nREQUEST FROM MOHAMMED:\n{req}"}]}],
     "generationConfig":{"responseMimeType":"application/json"}}
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
      data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":KEY})
    try:
        d=json.load(urllib.request.urlopen(r,timeout=300))
    except urllib.error.HTTPError as e:
        print("::error title=Gemini API::HTTP %s %s"%(e.code,e.read().decode()[:400].replace("\n"," "))); sys.exit(1)
    txt="".join(x.get("text","") for x in d["candidates"][0]["content"]["parts"] if not x.get("thought"))
    try: out=json.loads(txt)
    except Exception: out={"reply":txt,"files":[]}
    reply=out.get("reply","")
    written=[]
    for f in out.get("files",[]) or []:
        p=f.get("path","").lstrip("/")
        if ".." in p or not p.startswith(("ideas/","series/")): print("skipped",p); continue   # ideas and stories only: never programs, rules or money files
        os.makedirs(os.path.dirname(p) or ".",exist_ok=True); open(p,"w",encoding="utf-8").write(f.get("content","")); written.append(p)
    stamp=time.strftime("%Y%m%d-%H%M%S",time.gmtime())
    os.makedirs("gemini_replies",exist_ok=True)
    open(f"gemini_replies/{stamp}.md","w",encoding="utf-8").write(f"# Request\n{req}\n\n# Gemini reply\n{reply}\n\n# Files written\n"+"\n".join(written)+"\n")
    print("::notice title=Gemini reply::"+reply[:1500].replace("\n"," | "))
    if written: print("::notice title=Files written::"+", ".join(written))


try:
    main()
except SystemExit:
    raise
except Exception:
    print("::error title=Gemini script crash::"+traceback.format_exc()[-900:].replace("\n"," | "))
    sys.exit(1)
