#!/usr/bin/env python3
"""FREE script checker. The run cannot start while the script contradicts itself.
pipeline/episode1.json is the ONLY source; docs/SCRIPT_EP1.md is written from it (python3 scripts/script_lint.py --write)."""
import json, re, sys
REQ=["beat","summary","pov","characters","place","cam_start","cam_end","cam_move","emotion","faces","reactions","makeup","lighting","ambience","foley","music","director_note","transition","must_show","state_start","state_end"]
STATE={"lighthouse","pier_lamp","lunchbox","boat"}
BAN=["turns to the camera","turn to the camera","looks at the camera","golden","daylight","hand mirror","match","flame","candle"]
EP="pipeline/episode1.json"; CAST="pipeline/cast.json"; MD="docs/SCRIPT_EP1.md"
def lint(ep=None,cast=None,md=None):
    ep=ep or json.load(open(EP)); cast=cast or json.load(open(CAST)); bad=[]; S=ep["shots"]
    names=list(cast["cast"])
    for i,s in enumerate(S):
        t="shot %s: "%s.get("n")
        if s.get("n")!=i+1: bad.append(t+"wrong number")
        miss=[k for k in REQ if not s.get(k)]
        if miss: bad.append(t+"missing "+", ".join(miss)); continue
        if not (isinstance(s["seconds"],int) and 3<=s["seconds"]<=8): bad.append(t+"length must be 3 to 8 whole seconds")
        if not 1<=len(s["must_show"])<=2: bad.append(t+"must_show needs 1 or 2 things, no more")
        for k in ("cam_start","cam_end","cam_move"):
            if len(s[k])>240: bad.append(t+k+" too long")
        if s["cam_start"]==s["cam_end"]: bad.append(t+"the camera does not move")
        text=json.dumps({k:v for k,v in s.items() if k!="transition"}).lower()
        for w in BAN:
            if re.search(r"\b%s\b"%re.escape(w),text): bad.append(t+"forbidden words: "+w)
        for k in s["characters"]:
            if k not in names or k not in cast["voices"]: bad.append(t+"unknown character "+k)
        allt=" ".join(str(s[k]) for k in ("summary","faces","reactions","cam_start","cam_end"))+" ".join(s["must_show"])
        for k in names:
            if re.search(r"\b%s\b"%k,allt,re.I) and k not in s["characters"]: bad.append(t+k+" is described but not in the character list")
        for a in ("state_start","state_end"):
            if set(s[a])!=STATE: bad.append(t+a+" must name "+", ".join(sorted(STATE)))
        last=0.0; lastwho=None
        for l in s.get("lines",[]):
            w=l["who"]; sec=l["end"]-l["start"]
            if w!="KEEPER" and w not in s["characters"]: bad.append(t+w+" speaks but is not in the shot")
            if sec<=0 or len(l["text"].split())/sec>3.4: bad.append(t+"not enough time to say: "+l["text"])
            gap=0.8 if "KEEPER" in (w,lastwho) and lastwho and w!=lastwho else 0.25
            if lastwho and l["start"]<last+gap: bad.append(t+"voices too close before: "+l["text"])
            if l["end"]>s["seconds"]-0.15: bad.append(t+"line runs past the end: "+l["text"])
            last,lastwho=l["end"],w
        if i:
            p=S[i-1]
            if s.get("chain"):
                if s["cam_start"]!=p["cam_end"]: bad.append(t+"does not start on the framing where shot %d ends"%p["n"])
                if s["state_start"]!=p["state_end"]: bad.append(t+"props or lights differ from the end of shot %d"%p["n"])
                if s["place"].split(";")[0]!=p["place"].split(";")[0]: bad.append(t+"place differs from shot %d"%p["n"])
            elif not s.get("chain_exception"): bad.append(t+"not chained and no reason given")
    tot=sum(s.get("seconds",0) for s in S)
    if not 45<=tot<=60: bad.append("total is %s s, must be 45 to 60"%tot)
    if not S[-1].get("lines") or "Harbor Hollow is waiting" not in S[-1]["lines"][-1]["text"]: bad.append("the promise line is missing at the end")
    if md is not None and md!=markdown(ep): bad.append("docs/SCRIPT_EP1.md is not the same as the shot sheets; run: python3 scripts/script_lint.py --write")
    return bad
def markdown(ep):
    o=["# %s (Episode %s). %d shots, %d s"%(ep["title"],ep["episode"],len(ep["shots"]),sum(s["seconds"] for s in ep["shots"])),"","Written automatically from pipeline/episode1.json. Do not edit here.",""]
    for s in ep["shots"]:
        o+=["## SHOT %d (%d s): %s"%(s["n"],s["seconds"],s["beat"]),s["summary"],""]
        o+=["- **%s** (%.1f to %.1f s): \"%s\""%(l["who"],l["start"],l["end"],l["text"]) for l in s["lines"]] or ["- No words in this shot."]
        o+=["- Must be seen: "+"; ".join(s["must_show"]),"- Point of view: "+s["pov"],"- Camera starts: "+s["cam_start"],"- Camera ends: "+s["cam_end"],"- Camera move: "+s["cam_move"],
            "- Feeling: "+s["emotion"],"- Faces: "+s["faces"],"- Reactions: "+s["reactions"],"- Light: "+s["lighting"],"- Sound of the place: "+s["ambience"],"- Movement sounds: "+s["foley"]]
        if s["post_sounds"]: o.append("- Added in the mix: "+"; ".join(s["post_sounds"]))
        o+=["- Music (mix only): "+s["music"],"- Look (Ridley Scott method): "+s["director_note"],"- Next: "+s["transition"],""]
    return "\n".join(o)
if __name__=="__main__":
    if "--write" in sys.argv: open(MD,"w",encoding="utf-8").write(markdown(json.load(open(EP))))
    b=lint(md=open(MD,encoding="utf-8").read()); print("SCRIPT LINT:","OK" if not b else "\n".join(b)); sys.exit(1 if b else 0)
