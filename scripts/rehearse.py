#!/usr/bin/env python3
"""FREE full rehearsal: runs the real episode maker with fake pictures, clips, voices and critics. No key, no internet, no money.
Proves: whole episode joins, a second run buys nothing, a changed script retires old files, both money stops work, dead critics buy nothing twice."""
import base64, contextlib, io, json, os, shutil, subprocess, sys, tempfile
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W=tempfile.mkdtemp(); T=os.path.join(W,"r")
shutil.copytree(ROOT,T,ignore=shutil.ignore_patterns(".git","store","__pycache__")); os.chdir(T); sys.path.insert(0,"scripts"); os.makedirs("store")
for k in ("MANUS_API_KEY","REDO","REDO_VIDEO","PICTURES_ONLY"): os.environ.pop(k,None)
os.environ.update(GEMINI_API_KEY="fake",OPENAI_API_KEY="",CEILING_USD="50",FIRST="1",LAST="99",DRY_RUN="0",SHOT_CAP="9")
import make_episode as me, make_shot as ms, make_keyframes as kf, finish_episode as fe, grade_check
real=subprocess.run
real(["ffmpeg","-v","error","-y","-f","lavfi","-i","color=c=slategray:s=720x1280","-frames:v","1","p.png"],check=True)
PNG=base64.b64encode(open("p.png","rb").read()).decode(); N={"img":0,"vid":0}; M={"critic":"PASS"}
def fake(sec):
    f="f%d.mp4"%sec
    if not os.path.exists(f): real(["ffmpeg","-v","error","-y","-f","lavfi","-i","testsrc=s=720x1280:r=24","-f","lavfi","-i","sine=300","-t",str(sec),"-pix_fmt","yuv420p",f],check=True)
    return base64.b64encode(open(f,"rb").read()).decode()
txt=lambda t:{"candidates":[{"content":{"parts":[{"text":t}]}}]}
def post(url,body,h,timeout=300):
    if "nano" in url: N["img"]+=1; return {"candidates":[{"content":{"parts":[{"inlineData":{"data":PNG}}]}}]}
    return txt("START_STATE a END_STATE b EMOTION_CARRY c MUSIC_MOOD d VERDICT: PASS")
def call(url,body=None,raw=False,timeout=900):
    if "interactions" in url: N["vid"]+=1; return {"steps":[{"content":[{"type":"video","data":fake(int(body["response_format"]["duration"][:-1]))}]}]}
    if M["critic"]=="DOWN": raise SystemExit(1)
    return txt("\n".join("%d %s x"%(i,M["critic"]) for i in range(1,13))+"\nVERDICT: "+M["critic"])
def tts(text,out,mode=None): real(["ffmpeg","-v","error","-y","-f","lavfi","-i","sine=500","-t",str(len(text.split())/2.6),"-ar","48000",out],check=True)
kf.post=post; ms.call=call; fe.tts=tts; me.preflight=lambda:None; grade_check.check=lambda *a:(True,{},"")
def run(cmd,**k): return fe.main() if "scripts/finish_episode.py" in cmd else real(cmd,**k)
subprocess.run=run
def go(**env):
    os.environ.update(env); N.update(img=0,vid=0); kf.spent=0.0; b=io.StringIO()
    with contextlib.redirect_stdout(b): me.main()
    return b.getvalue(),open("store/REPORT.md").read()
bad=[]
def check(name,ok): print(("OK    " if ok else "FAIL  ")+name); bad.extend([] if ok else [name])
import script_lint
S=json.load(open("pipeline/episode1.json"))["shots"]; n=len(S); total=sum(s["seconds"] for s in S)
check("script checker passes",not script_lint.lint())
go(); check("all %d shots made and joined"%n,N["vid"]==n and abs(fe.dur("store/episode1_final.mp4")-total)<1); print("      planned cost if every first try passes: about %.2f USD (estimate)"%kf.spent)
go(); check("second run buys no pictures or clips",N=={"img":0,"vid":0})
M["critic"]="FAIL"; o,r=go(REDO_VIDEO="1,2,3"); check("stops after 2 failed shots in a row","CIRCUIT BREAKER" in r and N["vid"]==4)
o,r=go(REDO_VIDEO="1,2,3",SHOT_CAP="0.10"); check("stops when one shot costs too much","SHOT CAP" in r and N["vid"]==2)
M["critic"]="DOWN"; o,r=go(REDO_VIDEO="1,2,3",SHOT_CAP="9"); check("dead critics never count as a pass, never buy a second try",N["vid"]==2 and "CIRCUIT BREAKER" in r)
M["critic"]="PASS"; go(REDO_VIDEO=""); check("clip made while critics were down is checked, not bought again",N["vid"]==1)
keep=kf.critics; kf.critics=lambda *a,**k:[("Gemini","VERDICT: FAIL FIX: x")]; o,r=go(REDO="5"); kf.critics=keep
check("failed pictures: no video bought, run stops","PICTURES FAILED: shot 5" in r and N["vid"]==0)
go(REDO=""); check("after a picture failure the next run repairs and finishes",N["vid"]==1)
d=json.load(open("pipeline/episode1.json")); d["shots"][-1]["faces"]+=" Changed."; json.dump(d,open("pipeline/episode1.json","w"))
go(); check("changed page: only that shot is remade",N["vid"]==1 and os.path.isdir("store/old"))
os.chdir("/"); shutil.rmtree(W); print("REHEARSAL:", "OK" if not bad else "FAILED"); sys.exit(1 if bad else 0)
