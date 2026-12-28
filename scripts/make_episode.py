#!/usr/bin/env python3
"""AUTOMATIC EPISODE MAKER. Order for each shot, each step only if the one before PASSED:
 start picture -> end picture -> free checks -> critics -> video -> free checks -> critics (2 of 3 must answer) -> next shot.
It repairs by itself (3 picture tries, 2 video tries, using the critics' corrections). If a shot still fails, the run stops there:
passed shots are kept, and the next run continues from the failed shot. All money goes through guard.py.
Request file .github/make-episode-request.txt: approval_id, ceiling, dry_run, first, last, pictures_only."""
import base64, hashlib, json, os, subprocess, sys, traceback, urllib.request
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import api, checks, critics, finish_episode, guard, script_lint
from guard import Stop
VIDEO="gemini-omni-1.2-flash"; IMAGE="gemini-nano-banana-3"
USD=dict(image=0.04,picture_check=0.03,video_second=0.072,clip_check=0.12,voice=0.01,ping=0.005,final_check=0.12)
PIC_TRIES=3; VIDEO_TRIES=2; ST="store"
def sha(x): return hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()[:16]
def fsha(p): return sha(open(p,"rb").read()) if os.path.exists(p) else ""
class Studio:
    def __init__(self,ep,cast,g):
        self.ep,self.cast,self.g=ep,cast,g; self.S=ep["shots"]; self.ref=checks.REFERENCE; self.log=[]
        os.makedirs(ST+"/refs",exist_ok=True); p=ST+"/status.json"
        try: self.st=json.load(open(p))
        except (OSError,ValueError): self.st={}
    def save(self):
        t=ST+"/status.json.tmp"; json.dump(self.st,open(t,"w"),indent=1); os.replace(t,ST+"/status.json")
        open(ST+"/REPORT.md","w").write("# Run report\n\n"+"\n".join("- "+x for x in self.log)+"\n\nSpent on this approval (upper estimate): %.2f USD\n"%self.g.spent)
        if os.environ.get("GITHUB_ACTIONS"):
            if subprocess.run(["bash","scripts/save_store.sh"]).returncode: raise Stop("finished work could not be saved, so nothing more is bought")
    def say(self,m): self.log.append(m); api.note("Studio",m)
    def path(self,n,what): return "%s/shot%d%s"%(ST,n,what)
    def finger(self,s):
        """Changes when the script, cast or world changes, so old results are never reused for a new script."""
        return sha(json.dumps([s,[self.cast["cast"][k] for k in s["characters"]],[self.cast["voices"][k] for k in s["characters"]],[self.cast["props"][k] for k in s["props"]],self.cast["common"]],sort_keys=True))
    def before(self,s):
        """Fingerprint of what a chained shot starts from: the clip before it, or its END picture while there is no clip yet."""
        if not s["chain"]: return "-"
        p=self.S[s["n"]-2]; return fsha(self.path(p["n"],".mp4" if self.valid(p,"clip") else "_end.png"))
    def valid(self,s,what,chain=True):
        r=self.st.get("shot%d"%s["n"],{}); f={"start":"_start.png","end":"_end.png","clip":".mp4"}[what]
        ok=r.get("finger")==self.finger(s) and bool(r.get(what)) and r[what]==fsha(self.path(s["n"],f))
        return ok and (not chain or r.get("before")==self.before(s)) and (what=="start" or r.get(what+"_from")==self.inputs(s,what))
    def inputs(self,s,what):
        a=[fsha(self.path(s["n"],"_start.png"))]
        return sha("".join(a+([fsha(self.path(s["n"],"_end.png"))] if what=="clip" else [])))
    def waiting(self,s):
        """A paid clip that the critics have not answered on yet."""
        return self.valid(s,"end") and self.st["shot%d"%s["n"]].get("waiting")==[fsha(self.path(s["n"],"_waiting.mp4")),self.inputs(s,"clip")]
    def mark(self,s,what,f):
        r=self.st.setdefault("shot%d"%s["n"],{})
        if r.get("finger")!=self.finger(s): r.clear(); r["finger"]=self.finger(s)
        r[what]=fsha(f)
        if what=="start": r["before"]=self.before(s)
        else: r[what+"_from"]=self.inputs(s,what)
        self.save()
    # ---- words given to the picture maker, the video maker and the critics (one source: the shot sheet)
    def people(self,s): return " ".join(self.cast["cast"][k]+"." for k in s["characters"])
    def things(self,s): return " ".join(self.cast["props"][k]+"." for k in s["props"])
    def pic_plan(self,s,end):
        when="the LAST instant, after this has happened" if end else "the FIRST instant, just before this happens"
        return "THE PLAN\nPLACE: %s\nWORLD: %s\nCHARACTERS: %s\nPROPS: %s\nMOMENT: %s: %s\nFRAMING: %s\nLAMPS (as they are at this instant): %s\nDISTANCE: %s\nFEELING: %s. %s\nLOOK: %s\nLIGHT: %s"%(
            s["place"],self.cast["common"]["world"],self.people(s),self.things(s),when,s["action"],s["cam_end" if end else "cam_start"],s["light_state"],s["distance"],s["emotion"],s["faces"],s["makeup"],s["lighting"])
    def clip_plan(self,s):
        lines=" ".join('%s says "%s"'%(l["who"],l["text"]) for l in s["lines"]) or "none, nobody speaks"
        return "THE PLAN\nSTORY: %s\nPLACE: %s\nWORLD: %s\nCHARACTERS: %s\nPROPS: %s\nMUST SHOW: %s\nLINES: %s\nLAMPS: %s\nDISTANCE: %s\nCAMERA: %s From [%s] to [%s]\nFEELING: %s. %s"%(
            s["summary"],s["place"],self.cast["common"]["world"],self.people(s),self.things(s),s["action"],lines,s["light_state"],s["distance"],s["cam_move"],s["cam_start"],s["cam_end"],s["emotion"],s["faces"])
    def video_prompt(self,s):
        c=self.cast["common"]; quiet=" and ".join("from %.1f to %.1f s"%(k["start"],k["end"]) for k in s["keeper_lines"])
        say=" ".join('At about %.1f s %s says, %s: "%s"'%(l["start"],l["who"].title(),l["how"],l["text"]) for l in s["lines"])
        say=say+" Nobody says anything else." if say else "Nobody speaks in this clip; all lips stay closed."
        if quiet: say+=" Lips stay closed and only soft sounds of the place are heard "+quiet+"."
        voices="; ".join("%s speaks %s"%(k.title(),self.cast["voices"][k]) for k in dict.fromkeys(l["who"] for l in s["lines"]))
        return "\n".join(x for x in ["The video starts exactly on the first picture and ends on the second picture.",c["style"],c["world"],"PLACE: "+s["place"]+".","WHO: "+self.people(s),"PROPS: "+self.things(s),
            "ONE ACTION: "+s["action"]+" "+s["event"],"CAMERA, one slow smooth move for the whole clip: "+s["cam_move"],"SPEECH: "+say,"VOICES: "+voices+"." if voices else "",
            "FACES: %s %s"%(s["faces"],s["reactions"]),"LIGHT: %s %s"%(s["light_state"],s["lighting"]),"DISTANCE: "+s["distance"],"SOUND, natural only: "+s["sound"],c["always"],"The clip is exactly %d seconds."%s["seconds"]] if x)
    # ---- making
    def image(self,prompt,refs,out):
        self.g.charge(USD["image"],"picture "+os.path.basename(out))
        parts=[x for l,p in refs for x in ({"text":l},{"inline_data":{"mime_type":"image/png","data":critics.b64(p)}})]+[{"text":prompt}]
        x=api.gblob(api.gemini(IMAGE,parts,responseModalities=["IMAGE"],imageConfig={"aspectRatio":"9:16"}))
        if not x: return False
        open(out,"wb").write(base64.b64decode(x["data"])); return True
    def references(self,s):
        out=[]
        for k in s["characters"]+s["props"]:
            person=k in self.cast["cast"]; text=self.cast["cast" if person else "props"][k]; p="%s/refs/%s.png"%(ST,k); want=sha(text)
            if not (os.path.exists(p) and self.st.get("ref_"+k)==want):
                view="Character reference sheet: %s. The same character three times side by side on a plain light grey background: front, three-quarter and side view, full body." if person else "Prop reference picture: %s. Only this object, once, on a plain light grey background, no people, no writing except what is described."
                if not self.image(view%text+" Premium 3D animated family-film look, soft natural colours.",[],p): raise Stop("no reference picture came back for "+k)
            self.st["ref_"+k]=want; out.append(("REFERENCE of %s:"%k,p))
        return out
    def make_picture(self,s,end,refs):
        n=s["n"]; what="end" if end else "start"; out=self.path(n,"_%s.png"%what); tmp=self.path(n,"_try.png"); plan=self.pic_plan(s,end); fx=""
        first=[("START PICTURE of this shot (same place, same people, same props):",self.path(n,"_start.png"))] if end else []
        base="%s\n%s\nMake ONE vertical 9:16 picture, no collage, no text.%s"%(self.cast["common"]["style"],plan," It shows the last instant of the shot. The camera has moved: the framing must be clearly different from the start picture." if end else "")
        for t in range(1,PIC_TRIES+1):
            if not self.image(base+(" CORRECT THIS: "+fx if fx else ""),first+refs,tmp): fx="give exactly one picture"; continue
            bad=checks.picture(tmp,self.ref if s["place"].startswith("end of the wooden pier") else None)
            if end: bad+=checks.pair(self.path(n,"_start.png"),tmp)
            if bad: fx="; ".join(bad); self.say("Shot %d %s picture, try %d: free check said no: %s"%(n,what,t,fx)); continue
            self.g.charge(USD["picture_check"],"picture critics"); ok,rep,fx=critics.picture(tmp,first+refs,plan)
            open(self.path(n,"_%s_critics.txt"%what),"w").write(rep)
            if ok is None: raise Stop("no picture critic gave a complete answer")
            if ok: os.replace(tmp,out); self.mark(s,what,out); self.say("Shot %d %s picture PASSED on try %d"%(n,what,t)); return
            self.say("Shot %d %s picture, try %d: critics said no: %s"%(n,what,t,fx))
        raise Stop("shot %d: the %s picture did not pass in %d tries, so no video was bought"%(n,what,PIC_TRIES))
    def pictures(self,s):
        n=s["n"]; refs=self.references(s); sp=self.path(n,"_start.png")
        if s["chain"]:
            last=self.path(n-1,"_last.png"); src=self.path(n-1,"_end.png"); prev=self.S[n-2]
            if not self.valid(prev,"end"): raise Stop("shot %d needs a passed shot %d first"%(n,n-1))
            if self.valid(prev,"clip") and os.path.exists(last):
                near=self.valid(s,"start",False) and self.valid(s,"end",False) and checks.diff(checks._im(last),checks._im(sp))<=5
                src=sp if near else last   # start on the real last frame, unless the approved picture already matches it
            if fsha(src)!=fsha(sp) or not self.valid(s,"start"):
                data=open(src,"rb").read(); open(sp,"wb").write(data); self.mark(s,"start",sp)
        elif not self.valid(s,"start"): self.make_picture(s,False,refs)
        if not self.valid(s,"end"): self.make_picture(s,True,refs)
        return refs
    def video(self,s,refs):
        n=s["n"]; sp,ep=self.path(n,"_start.png"),self.path(n,"_end.png"); tmp=self.path(n,"_try.mp4"); fx=""
        wait=self.path(n,"_waiting.mp4"); r=self.st["shot%d"%n]; done=0
        while True:
            if self.waiting(s): self.say("Shot %d: a paid clip was still waiting for its critics, nothing is bought again"%n)
            else:
                if done>=VIDEO_TRIES: raise Stop("shot %d did not pass in %d tries. Shots before it are kept; the next run continues here"%(n,VIDEO_TRIES))
                done+=1; self.g.charge(s["seconds"]*USD["video_second"],"video shot %d try %d"%(n,done))
                body={"model":VIDEO,"store":False,"input":[{"type":"image","data":critics.b64(p),"mime_type":"image/png"} for p in (sp,ep)]+[{"type":"text","text":self.video_prompt(s)+(" CORRECT THIS FROM THE LAST TRY: "+fx if fx else "")}],
                      "response_format":{"type":"video","aspect_ratio":"9:16","resolution":"720p","duration":"%ds"%s["seconds"]}}
                d=api.call(api.G+"/interactions",body,api.gkey(),900)
                v=next((c["data"] for x in d.get("steps",[]) for c in (x.get("content") or []) if c.get("type")=="video" and c.get("data")),None)
                if not v: fx=""; self.say("Shot %d try %d: no video came back"%(n,done)); continue
                open(tmp,"wb").write(base64.b64decode(v)); bad=checks.clip(tmp,sp,s["seconds"],self.ref if s["place"].startswith("end of the wooden pier") else {"bright":0.6,"warm":0.0})
                if bad: fx="; ".join(bad); self.say("Shot %d video, try %d: free check said no: %s"%(n,done,fx)); os.replace(tmp,self.path(n,"_rejected.mp4")); continue
                os.replace(tmp,wait); r["waiting"]=[fsha(wait),self.inputs(s,"clip")]; self.save()
            self.g.charge(USD["clip_check"],"clip critics"); ok,rep,fx=critics.clip(wait,checks.frames(wait),refs,self.clip_plan(s),"Shot %d check"%n)
            open(self.path(n,"_critic.txt"),"w").write(rep)
            if ok is None: raise Stop("shot %d: fewer than 2 critics gave a complete answer. The clip is kept and waits for them"%n)
            r.pop("waiting",None)
            if ok:
                os.replace(wait,self.path(n,".mp4")); checks.last_frame(self.path(n,".mp4"),self.path(n,"_last.png")); self.mark(s,"clip",self.path(n,".mp4")); self.say("Shot %d video PASSED"%n); return
            os.replace(wait,self.path(n,"_rejected.mp4")); self.say("Shot %d video, try %d: critics said no: %s"%(n,done,fx))
    def narrator(self):
        """The Keeper's voice is made and measured BEFORE any picture or video, because a line that is too long would spoil a finished clip."""
        for s in self.S:
            for i,l in enumerate(s["keeper_lines"]):
                w=finish_episode.voice_file(s["n"],i,l)
                if not os.path.exists(w): self.g.charge(USD["voice"],"narrator line"); finish_episode.tts(l["text"],w)
                d,room=finish_episode.dur(w),l["end"]-l["start"]+0.3
                if d>room*finish_episode.MAX_SPEED: raise Stop("shot %d: the narrator needs %.1f s for a %.1f s place; the script needs a shorter line: %s"%(s["n"],d,room,l["text"]))
    def episode(self):
        if not all(self.valid(s,"clip") for s in self.S): return
        out=ST+"/episode1_final.mp4"; made=sha("".join(self.finger(s)+fsha(self.path(s["n"],".mp4")) for s in self.S))
        if self.st.get("film")==made and os.path.exists(out): self.say("The film is already made and checked, kept"); return
        finish_episode.build(self.S,[self.path(s["n"],".mp4") for s in self.S],out); self.g.bucket="setup"
        self.g.charge(USD["final_check"],"whole episode check")
        ok,rep,_=critics.episode(out,self.S)
        open(ST+"/FINAL_CHECK.txt","w").write(rep); f=ST+"/episode1_final.ok.json"
        if os.path.exists(f): os.remove(f)
        if ok: json.dump({"sha256":hashlib.sha256(open(out,"rb").read()).hexdigest()},open(f,"w"))
        if ok: self.st["film"]=made   # only a real pass is remembered; otherwise the next run checks the film again
        self.say("Episode finished. Whole-episode check: "+("PASSED" if ok else "NOT PASSED, upload stays locked")); self.save()
def preflight(ep,cast):
    """Free. Returns a list of problems."""
    import shutil
    bad=script_lint.lint()+["missing tool "+t for t in ("ffmpeg","ffprobe") if not shutil.which(t)]
    if not os.environ.get("GEMINI_API_KEY"): return bad+["GEMINI_API_KEY missing"]
    try:
        names=[m["name"].split("/")[-1] for m in api.call(api.G+"/models?pageSize=1000",None,api.gkey(),60).get("models",[])]
        bad+=["model not available: "+m for m in (IMAGE,VIDEO,critics.FAST,critics.EYES,finish_episode.TTS) if m not in names]
    except api.Down as e: bad.append("Gemini not reachable: %s"%e)
    if sum(bool(os.environ.get(k)) for k in ("OPENAI_API_KEY","MANUS_API_KEY"))<1: bad.append("a second critic key is missing")
    return bad
def estimate(S):
    lo=sum(s["seconds"]*USD["video_second"]+USD["clip_check"]+(1 if s["chain"] else 2)*(USD["image"]+USD["picture_check"]) for s in S)+8*USD["image"]+0.2
    return lo
def run(req,ledger=None):
    ep=json.load(open("pipeline/episode1.json")); cast=json.load(open("pipeline/cast.json")); a,b=int(req.get("first",1)),int(req.get("last",len(ep["shots"])))
    if not 1<=a<=b<=len(ep["shots"]): raise Stop("shots %d to %d do not exist"%(a,b))
    bad=preflight(ep,cast); S=ep["shots"][a-1:b]
    if bad: raise Stop("free check found problems, nothing was spent: "+" ; ".join(bad))
    api.note("Plan","shots %d to %d, %d s. If every first try passes: about %.2f USD. One bad shot costs at most %.2f USD, then the run stops."%(a,b,sum(s["seconds"] for s in S),estimate(S),guard.SHOT_CAP))
    if req.get("dry_run","yes").lower()!="no":
        if os.environ.get("CHECK_LEDGER")=="1": l=guard.GitHubLedger(); l.save(l.load(),"free check: the record can be read and written"); api.note("Spending record","can be read and written")
        api.note("Free run","all free checks passed, nothing was spent"); return True
    x=Studio(ep,cast,guard.Guard(req.get("approval_id"),req.get("ceiling"),"episode1",ledger)); only=req.get("pictures_only","no").lower()=="yes"
    try:
        x.g.charge(USD["ping"],"critics roll call"); up=critics.roll_call()
        if len(up)<2: raise Stop("only %s of 3 critics works now, 2 are needed"%(up or "none"))
        x.say("Critics working: "+", ".join(up)); x.narrator()
        for s in S: x.references(s)
        for s in S:
            x.g.shot(s["n"])
            if x.valid(s,"start") and x.valid(s,"end") and x.valid(s,"clip"): x.say("Shot %d already passed, kept"%s["n"]); continue
            need=0 if only else USD["clip_check"]+(0 if x.waiting(s) else s["seconds"]*USD["video_second"])
            if not x.valid(s,"end"): need+=(1 if s["chain"] else 2)*(USD["image"]+USD["picture_check"])
            if need>x.g.room(): raise Stop("shot %d needs about %.2f USD to finish and only %.2f is left, so it was not started"%(s["n"],need,max(0,x.g.room())))
            refs=x.pictures(s)
            if not only: x.video(s,refs)
        if not only: x.episode()
        x.say("RUN FINISHED"); return True
    except (Stop,api.Down) as e: x.say("STOPPED ON PURPOSE: %s"%e); return False
    except Exception: x.say("STOPPED BY A FAULT IN THE PROGRAM: "+traceback.format_exc()[-600:]); return False
    finally:
        x.save(); api.note("Money","this run %.2f USD, whole approval %.2f of %.2f USD"%(x.g.spent-x.g.start,x.g.spent,x.g.a["ceiling"]))
if __name__=="__main__":
    try: sys.exit(0 if run(guard.read_request(sys.argv[1])) else 1)
    except Stop as e: print("::error title=Stopped::%s"%e); sys.exit(1)
