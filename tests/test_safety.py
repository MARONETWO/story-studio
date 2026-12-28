#!/usr/bin/env python3
"""FREE safety tests: every fault is caused on purpose with fake services. No network, no money. Run: python3 tests/test_safety.py"""
import base64, copy, io, json, os, subprocess, sys, tempfile, unittest, urllib.error
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,ROOT+"/scripts")
for k in ("GITHUB_ACTIONS","GITHUB_TOKEN","GITHUB_REPOSITORY"): os.environ.pop(k,None)
os.environ.update(GEMINI_API_KEY="x",OPENAI_API_KEY="x",MANUS_API_KEY="x")
import api, checks, critics, finish_episode, guard, make_episode as me, manus_critic, render_script, script_lint
from PIL import Image, ImageDraw
REAL_CALL=api.call
class Ledger:
    def __init__(self): self.d={}; self.broken=False
    def load(self): return copy.deepcopy(self.d)
    def save(self,d,m):
        if self.broken: raise OSError("ledger down")
        self.d=copy.deepcopy(d)
GOOD="\n".join("%d. PASS - fine"%i for i in range(1,10))+"\nFIX: none"
def bad(i): return GOOD.replace("%d. PASS"%i,"%d. FAIL"%i)
def png(shift,color=(80,95,115)):
    im=Image.new("RGB",(720,1280),color); d=ImageDraw.Draw(im)
    x=(shift*37%5)*140; d.rectangle((x,100,x+240,1200),fill=(10,14,24)); d.rectangle((x+240,300,x+400,900),fill=(120,130,140))
    b=io.BytesIO(); im.save(b,"PNG"); return b.getvalue()
class World:
    """Fake Gemini, ChatGPT and Manus."""
    def __init__(self): self.gem=self.gpt=self.man=lambda q:GOOD; self.n=0; self.paid=[]; self.video="ok"; self.still=False; self.up=True
    def call(self,url,body=None,headers=None,timeout=0,method=None):
        if "/models?" in url: return {"models":[{"name":"models/"+m} for m in (me.IMAGE,me.VIDEO,critics.FAST,critics.EYES,finish_episode.TTS)]}
        if url.endswith("/interactions"):
            self.paid.append("video"); return self.clip(body)
        if "openai" in url:
            q=json.dumps(body); return {"output":[{"content":[{"type":"output_text","text":"OK" if "single word" in q else self.gpt(q)}]}]}
        parts=body["contents"][0]["parts"]; q=" ".join(p.get("text","") for p in parts)
        if me.IMAGE in url:
            self.paid.append("image"); self.n+=0 if self.still else 1
            return {"candidates":[{"content":{"parts":[{"inlineData":{"mimeType":"image/png","data":base64.b64encode(png(self.n)).decode()}}]}}]}
        if finish_episode.TTS in url:
            self.paid.append("voice"); return {"candidates":[{"content":{"parts":[{"inlineData":{"mimeType":"audio/L16;rate=24000","data":base64.b64encode((b"\x00\x20\x00\xe0"*6)*4000).decode()}}]}}]}
        t="OK" if "single word" in q else self.gem(q); return {"candidates":[{"content":{"parts":[{"text":t}]}}]}
    def clip(self,body):
        if self.video=="timeout": raise api.Down("no usable answer: timeout")
        if self.video=="empty": return {"steps":[]}
        sec=int(body["response_format"]["duration"][:-1]); d=tempfile.mkdtemp()
        for i in (0,1): open("%s/%d.png"%(d,i),"wb").write(base64.b64decode(body["input"][i]["data"]))
        fc="[0]format=yuv420p[a];[1]format=yuv420p[b];[a][b]xfade=transition=fade:duration=%.1f:offset=0.5"%(sec-1)
        subprocess.run(["ffmpeg","-v","error","-y","-loop","1","-t",str(sec),"-r","24","-i",d+"/0.png","-loop","1","-t",str(sec),"-r","24","-i",d+"/1.png","-f","lavfi","-t",str(sec),"-i","sine=300","-filter_complex",fc+"[v]","-map","[v]","-map","2:a","-t",str(sec),"-c:v","libx264","-preset","ultrafast","-c:a","aac",d+"/o.mp4"],check=True)
        return {"steps":[{"content":[{"type":"video","data":base64.b64encode(open(d+"/o.mp4","rb").read()).decode()}]}]}
class Safety(unittest.TestCase):
    def setUp(self):
        self.old=os.getcwd(); self.dir=tempfile.mkdtemp(); os.chdir(self.dir)
        for d in ("pipeline","docs"): subprocess.run(["cp","-r",ROOT+"/"+d,d],check=True)
        self.w=World(); self.l=Ledger(); api.call=self.w.call; api.WAITS=(0,0,0)
        manus_critic.check=lambda: self.w.up; manus_critic.answer=lambda q,t,f,wait=0: self.w.man(q)
        self.printed=sys.stdout; sys.stdout=io.StringIO()
    def tearDown(self):
        if os.path.exists("store/REPORT.md") and os.environ.get("SHOW"): print(self.report()[-900:],file=sys.stderr)
        sys.stdout=self.printed; os.chdir(self.old); api.call=REAL_CALL
    def go(self,id="approve-1",ceiling="10",**k): return me.run(dict(approval_id=id,ceiling=ceiling,dry_run="no",**k),self.l)
    def report(self): return open("store/REPORT.md").read()
    def videos(self): return self.w.paid.count("video")
    def test_everything_good_makes_the_film_and_unlocks_upload(self):
        self.assertTrue(self.go()); self.assertEqual(self.videos(),13); self.assertAlmostEqual(finish_episode.dur("store/episode1_final.mp4"),60,delta=1)
        self.assertTrue(os.path.exists("store/episode1_final.ok.json")); self.assertLess(self.l.d["approve-1"]["spent"],10)
        n=len(self.w.paid); m=self.l.d["approve-1"]["spent"]; self.go(); self.assertLess(self.l.d["approve-1"]["spent"]-m,0.01); self.assertEqual(len(self.w.paid),n,"a second start must not buy anything again")
    def test_dry_run_buys_nothing(self):
        self.assertTrue(me.run({"dry_run":"yes"})); self.assertEqual(self.w.paid,[])
    def test_failed_picture_never_reaches_video(self):
        self.w.gem=lambda q: bad(3); self.assertFalse(self.go()); self.assertEqual(self.videos(),0); self.assertLess(self.l.d["approve-1"]["spent"],0.8)
    def test_still_camera_pictures_are_caught_free(self):
        self.w.still=True; self.assertFalse(self.go()); self.assertEqual(self.videos(),0); self.assertIn("camera has not moved",self.report())
    def test_bad_clip_stops_after_two_tries_in_one_shot(self):
        self.w.gem=self.w.man=lambda q: bad(2) if "ONE short clip" in q else GOOD
        self.assertFalse(self.go()); self.assertEqual(self.videos(),2); self.assertLessEqual(self.l.d["approve-1"]["spent"],guard.SHOT_CAP+guard.SETUP_CAP)
    def test_it_repairs_itself_then_continues(self):
        seen=[]
        def g(q):
            if "ONE short clip" in q: seen.append(1); return bad(2) if len(seen)==1 else GOOD
            return GOOD
        self.w.gem=self.w.gpt=self.w.man=g; self.w.gpt=lambda q: GOOD; self.w.man=lambda q: bad(2) if len(seen)<=1 and "ONE short clip" in q else GOOD
        self.assertTrue(self.go(first=1,last=1)); self.assertEqual(self.videos(),2)
    def test_next_run_continues_from_failed_shot(self):
        self.w.gem=self.w.man=lambda q: bad(2) if "flickers twice" in q and "ONE short clip" in q else GOOD
        self.assertFalse(self.go()); v=self.videos(); self.assertEqual(v,4)   # shots 1, 2 good, shot 3 twice
        self.w.gem=self.w.man=lambda q: GOOD; self.assertTrue(self.go("approve-2",first=1,last=3)); self.assertEqual(self.videos(),v+1)
    def test_dead_critics_are_never_a_pass(self):
        for dead in ("","HTTP 429 VERDICT: PASS","1. PASS - ok\n2. PASS - ok"):
            self.assertIsNone(critics.read(dead,critics.CLIP_HARD)); self.assertIsNone(critics.vote([("a",dead,False),("b",GOOD,False)],critics.CLIP_HARD,2)[0])
        self.assertFalse(critics.vote([("a",GOOD,False),("b",bad(1),False)],critics.CLIP_HARD,2)[0])
        self.assertEqual(critics.read(GOOD.replace("5. PASS","5. NOT CHECKABLE"),critics.CLIP_HARD,True),[]); self.assertIsNone(critics.read(GOOD.replace("5. PASS","5. NOT CHECKABLE"),critics.CLIP_HARD))
        self.assertEqual(critics.read("1. **PASS**: a\n2 FAIL: b\n3. PASS - c\n**4.** PASS\n5. PASS",critics.PIC_HARD),[2])
    def test_critics_down_stops_before_pictures(self):
        self.w.up=False; old=os.environ.pop("OPENAI_API_KEY")
        try: self.assertFalse(self.go())
        finally: os.environ["OPENAI_API_KEY"]=old
        self.assertEqual(self.w.paid,[])
    def test_money_limits(self):
        self.assertFalse(self.go(ceiling="1.00")); self.assertLessEqual(self.l.d["approve-1"]["spent"],1.0)
        with self.assertRaises(guard.Stop): self.go(ceiling="5")           # same approval, other amount
        for c in ("0","-1","nan","inf","99","abc"):
            with self.assertRaises(guard.Stop): guard.Guard("approve-9",c,"x",Ledger())
        with self.assertRaises(guard.Stop): guard.Guard("none","5","x",Ledger())
    def test_a_shot_it_cannot_afford_is_not_started(self):
        self.assertFalse(self.go(ceiling="1.30")); self.assertIn("was not started",self.report()); self.assertEqual(self.w.paid.count("image"),8+2)   # 8 references, 2 pictures of shot 1
    def test_ledger_down_means_no_spending(self):
        self.l.broken=True; self.assertFalse(self.go()); self.assertEqual(self.w.paid,[])
        with self.assertRaises(guard.Stop): me.run(dict(approval_id="approve-1",ceiling="5",dry_run="no"))   # no ledger access at all
    def test_restarting_never_goes_over_the_approval_or_shot_limit(self):
        self.w.gem=self.w.man=lambda q: bad(2) if "ONE short clip" in q else GOOD
        for _ in range(6): self.go()
        self.assertLessEqual(self.l.d["approve-1"]["parts"]["shot1"],guard.SHOT_CAP)
    def test_day_limit(self):
        l=Ledger()
        for i in range(3):
            g=guard.Guard("approve-%d"%i,"6","x",l); g.bucket="shot1"
            try:
                for n in range(99): g.shot(n); g.charge(1.0,"t")
            except guard.Stop: pass
        self.assertLessEqual(sum(a["spent"] for a in l.d.values()),guard.DAY_CAP)
    def test_unanswered_paid_call_is_not_repeated(self):
        self.w.video="timeout"; self.assertFalse(self.go()); self.assertEqual(self.videos(),1)
    def test_only_refused_calls_are_retried(self):
        import urllib.request as u; real=u.urlopen; n=[]
        def f(r,timeout=0): n.append(1); raise (urllib.error.HTTPError("u",503,"x",{},io.BytesIO(b"busy")) if mode=="busy" else TimeoutError())
        u.urlopen=f
        try:
            for mode,want in (("busy",4),("timeout",1)):
                n.clear()
                with self.assertRaises(api.Down): REAL_CALL("https://x",{})
                self.assertEqual(len(n),want)
        finally: u.urlopen=real
    def test_changed_script_makes_old_results_invalid(self):
        self.go(last=1); v=self.videos(); ep=json.load(open("pipeline/episode1.json")); ep["shots"][0]["emotion"]="deep curiosity"
        json.dump(ep,open("pipeline/episode1.json","w")); render_script.main() if hasattr(render_script,"main") else open("docs/SCRIPT_EP1.md","w").write(render_script.render("pipeline/episode1.json")); self.go("approve-2",last=1); self.assertEqual(self.videos(),v+1)
    def test_changing_a_shot_also_renews_the_chained_shot_after_it(self):
        self.go(last=2); v=self.videos(); ep=json.load(open("pipeline/episode1.json")); ep["shots"][0]["emotion"]="deep curiosity"
        json.dump(ep,open("pipeline/episode1.json","w")); open("docs/SCRIPT_EP1.md","w").write(render_script.render("pipeline/episode1.json")); self.go("approve-2",last=2); self.assertEqual(self.videos(),v+2)
    def test_pictures_first_then_video_keeps_the_pictures(self):
        self.go(last=3,pictures_only="yes"); n=self.w.paid.count("image"); self.assertEqual(self.videos(),0)
        self.assertTrue(self.go("approve-2",last=3)); self.assertEqual(self.videos(),3); self.assertEqual(self.w.paid.count("image"),n)
    def test_paid_clip_waits_for_critics_and_is_not_bought_again(self):
        out=lambda q: "" if "ONE short clip" in q else GOOD
        self.w.gem=self.w.man=out; self.assertFalse(self.go(last=1)); self.assertEqual(self.videos(),1); self.assertIn("waits for them",self.report())
        self.w.gem=self.w.man=lambda q: GOOD; self.assertTrue(self.go("approve-2",ceiling="0.20",last=1)); self.assertEqual(self.videos(),1)
    def test_final_check_can_be_repeated_after_an_outage(self):
        dead=lambda q: "" if "whole children's episode" in q else GOOD
        self.w.gem=self.w.man=dead; self.go(); self.assertFalse(os.path.exists("store/episode1_final.ok.json")); v=self.videos()
        self.w.gem=self.w.man=lambda q: GOOD; self.go("approve-2"); self.assertTrue(os.path.exists("store/episode1_final.ok.json")); self.assertEqual(self.videos(),v)
    def test_contradicting_script_blocks_the_run(self):
        def broken(f):
            e=json.load(open("pipeline/episode1.json")); f(e["shots"]); json.dump(e,open("t.json","w")); return script_lint.lint("t.json",md="none")
        self.assertEqual(broken(lambda s:None),[])
        for f in (lambda s:s[3].update(light_state="Lighthouse lit."),lambda s:s[1].update(cam_start="x"),lambda s:s[3]["characters"].remove("SAFIA"),lambda s:s[3]["lines"][1].update(start=1.0),lambda s:s[0].update(seconds=12),
                  lambda s:s[5].pop("event"),lambda s:s[6]["props"].remove("LUNCHBOX"),lambda s:s[6].update(cam_end=s[6]["cam_start"]),lambda s:s[4].update(makeup="Goggles down."),lambda s:s[0]["lines"][0].update(end=3.55)): self.assertTrue(broken(f))
        e=json.load(open("pipeline/episode1.json")); e["shots"][1]["cam_start"]="x"; json.dump(e,open("pipeline/episode1.json","w"))
        with self.assertRaises(guard.Stop): self.go()
        self.assertEqual(self.w.paid,[])
    def test_upload_locked_without_final_pass(self):
        open("v.mp4","wb").write(b"x"); r=subprocess.run([sys.executable,ROOT+"/scripts/youtube_upload.py","v.mp4","t","d"],capture_output=True,text=True); self.assertEqual(r.returncode,1); self.assertIn("Upload locked",r.stdout)
    def test_saving_keeps_a_backup_and_never_overwrites_unseen_work(self):
        sh=lambda c,**k: subprocess.run(c,shell=True,capture_output=True,text=True,**k)
        sh("git init -q --bare r.git; git clone -q r.git c; cd c; git config user.email a@b; git config user.name a; git commit -q --allow-empty -m x; git push -q origin HEAD:main; git checkout -q -b ep1-clips; echo old>a; echo {}>status.json; git add .; git commit -qm y; git push -q origin ep1-clips; git checkout -q -")
        run=lambda s: sh("bash %s/scripts/%s"%(ROOT,s),cwd="c").returncode
        self.assertEqual(run("load_store.sh"),0); self.assertEqual(open("c/store/a").read(),"old\n"); open("c/store/a","w").write("new")
        self.assertEqual(run("save_store.sh"),0); self.assertEqual(run("save_store.sh"),0)
        self.assertEqual(sh("git --git-dir r.git show ep1-clips:a").stdout,"new"); self.assertEqual(sh("git --git-dir r.git show ep1-clips-backup:a").stdout,"old\n")
        sh("git --git-dir r.git update-ref refs/heads/ep1-clips main"); self.assertNotEqual(run("save_store.sh"),0)
        sh("mv r.git gone.git"); self.assertNotEqual(run("load_store.sh"),0)
if __name__=="__main__": unittest.main(verbosity=1,warnings="ignore")
