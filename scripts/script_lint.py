#!/usr/bin/env python3
"""FREE script checker. Blocks a run when a sheet is incomplete, contradicts itself, or asks for more than one clip can do. Exit 1 on any problem."""
import json, os, re, sys
REQ=["beat","pov","action","event","faces","reactions","makeup","camera_beats","cam_start","cam_end","cam_move","lighting","ambience","foley","music","continuity","transition_out","light_state","place","distance","summary","sound","shot_size","emotion","mood_track","ridley_scott","characters","props"]
STALE=["goggles down","moonlight","moon glow","golden light","golden-white","warm glow","sniffed","bites it","turn toward the camera","turns toward the camera","turn to each other","keeper's view","narrator's view","left pier post","hand mirror","camera is still"]
MAX_TOTAL=60; MAX_WPS=3.8; GAP=0.95
def lint(path="pipeline/episode1.json",cast_path="pipeline/cast.json",md="docs/SCRIPT_EP1.md"):
    d=json.load(open(path,encoding="utf-8")); c=json.load(open(cast_path,encoding="utf-8")); bad=[]; S=d["shots"]
    if not d.get("natural_sound_rule"): bad.append("missing natural_sound_rule")
    if [s["n"] for s in S]!=list(range(1,len(S)+1)): bad.append("shot numbers are not 1..%d"%len(S))
    if sum(s["seconds"] for s in S)>MAX_TOTAL: bad.append("episode is longer than %d s"%MAX_TOTAL)
    for i,s in enumerate(S):
        n=s["n"]; say=lambda m: bad.append("shot %s %s"%(n,m))
        for k in REQ:
            if k not in s or not str(s[k]).strip() or s[k]==[]: say("missing "+k)
        if not 4<=s["seconds"]<=10: say("length must be 4-10 s")
        for k,v in s.items():
            if not isinstance(v,str): continue
            for w in STALE:
                if w in v.lower(): say("%s has old wording: %s"%(k,w))
            if k in REQ and k not in("beat","emotion","music","mood_track") and v.strip() and v.strip()[-1] not in ".!?\"" and k!="place": say("%s looks cut off"%k)
        if '"' in s.get("action",""): say("action holds spoken words; put them in lines or keeper_lines")
        if len(re.findall(r"\d-\d|\d–\d",s.get("cam_move","")))>0 or not s.get("cam_move","").startswith("One slow"): say("needs exactly ONE slow camera move")
        if "KEEPER" in s.get("pov","").upper() or "NARRATOR" in s.get("pov","").upper(): say("pov uses the narrator as a view")
        if n>1 and s.get("chain") and s["cam_start"]!=S[i-1]["cam_end"]: say("does not start where shot %d ended"%(n-1))
        if n>1 and not s.get("chain") and not s.get("chain_exception"): say("is not chained and gives no reason")
        for ch in s.get("characters",[]):
            if ch not in c["cast"] or ch not in c["voices"]: say("unknown character "+ch)
        for ch in c["cast"]:
            if ch.title() in " ".join(s[k] for k in("action","faces","cam_start","cam_end") if k in s) and ch not in s["characters"]: say("shows %s but does not list them"%ch)
        for p in s.get("props",[]):
            if p not in c.get("props",{}): say("unknown prop "+p)
        sp=[(k["start"],k["end"],k["text"],"KEEPER") for k in s.get("keeper_lines",[])]+[(l["start"],l["end"],l["text"],l["who"]) for l in s.get("lines",[])]
        sp.sort()
        if len(s.get("lines",[]))>2: say("has more than 2 character lines")
        if " ".join(k["text"] for k in s.get("keeper_lines",[]))!=(s.get("keeper") or ""): say("keeper and keeper_lines differ")
        for j,(a,b,t,w) in enumerate(sp):
            if w!="KEEPER" and w not in s["characters"]: say("%s speaks but is not in the shot"%w)
            if b>s["seconds"]-0.3: say("line runs into the cut: "+t)
            if len(t.split())/(b-a)>MAX_WPS: say("line too fast to say: "+t)
            if j:
                gap=a-sp[j-1][1]
                if gap<(GAP if sp[j-1][3]=="KEEPER" else 0.3): say("not enough silence before: "+t)
        for m in re.findall(r"(\d+(?:\.\d+)?) s\b",s.get("event","")):
            if float(m)>s["seconds"]: say("event happens after the shot ends")
    if os.path.exists(md):
        import render_script
        if open(md,encoding="utf-8").read()!=render_script.render(path): bad.append("docs/SCRIPT_EP1.md differs from episode1.json; run scripts/render_script.py")
    return bad
if __name__=="__main__":
    b=lint(*(sys.argv[1:2])); print("SCRIPT LINT:", "OK" if not b else "\n - "+"\n - ".join(b)); sys.exit(1 if b else 0)
