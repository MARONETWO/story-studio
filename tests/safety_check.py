#!/usr/bin/env python3
"""FREE safety test. No network, no money: every provider is replaced by a fake that fails.
Run from the repo root: python3 tests/safety_check.py    Exit 0 = all safe. It must fail before Slice 1 is built and pass after."""
import json, os, shutil, sys, tempfile
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tmp=tempfile.mkdtemp()
for d in ("scripts","pipeline","docs","series"): shutil.copytree(os.path.join(ROOT,d),os.path.join(tmp,d))
os.chdir(tmp); os.environ.pop("MANUS_API_KEY",None)
os.environ.update(GEMINI_API_KEY="fake",OPENAI_API_KEY="fake",CEILING_USD="1",FIRST="1",LAST="2",DRY_RUN="0",PICTURES_ONLY="no",REDO="",REDO_VIDEO="")
sys.path.insert(0,"scripts")
import subprocess, urllib.request
def offline(*a,**k): raise OSError("429 fake: provider down")
urllib.request.urlopen=offline
import make_shot as ms, make_keyframes as kf, make_episode as me
real_call=ms.call
def down(*a,**k): raise SystemExit(1)
ms.call=down; ms.frames=lambda m:[]
for f in ("a.mp4","a.png"): open(f,"wb").write(b"x")
shot=json.load(open("pipeline/episode1.json"))["shots"][0]
res=[]
res.append(("empty critic answer is not a pass",not ms.hard_ok("")[0]))
try: ok=ms.critic2("a.mp4","a.png","a.png",shot)[0]
except SystemExit: ok=False
res.append(("clip does not pass when both critics are down",not ok))
paid=[]
def fake_img(p,r,o): open(o,"wb").write(b"x")
kf.gen_image=fake_img; kf.critics=lambda *a,**k:[("Gemini","VERDICT: FAIL FIX: x"),("ChatGPT","VERDICT: FAIL FIX: x")]
me.preflight=lambda *a,**k:None; me.council=lambda *a,**k:"brief"
def fake_video(n,*a,**k): paid.append(n); return True,["fake"]
me.video=fake_video; subprocess.run=lambda *a,**k:None
try: me.main()
except SystemExit: pass
res.append(("no paid video after failed pictures",not paid))
print("\n"+"\n".join(("PASS  " if r else "FAIL  ")+n for n,r in res))
os.chdir(ROOT); shutil.rmtree(tmp); sys.exit(0 if all(r for _,r in res) else 1)
