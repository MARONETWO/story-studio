#!/usr/bin/env python3
"""Calibrate the video critics on KNOWN clips (about $0.30-0.40). Needs APPROVED_USD >= 0.40.
Tests the HARD-item logic: a planned camera tilt must NOT be failed as a body/face error; real errors must be caught."""
import os, sys, json, subprocess, tempfile
sys.path.insert(0,"scripts")
import make_shot as ms
need=0.35; ap=float(os.environ.get("APPROVED_USD","0") or 0)
if ap<need: print("::error title=No approval::needs APPROVED_USD >= %.2f, got %.2f. Nothing was called."%(need,ap)); sys.exit(0)
ep=json.load(open("pipeline/episode1.json")); cal="cal"
# (file, shot number, must_fail items (any), must_not_fail items, note)
CASES=[("run3_shot1.mp4",1,[], [4,6],"planned tilt from boots to faces must NOT be failed as a body or face error"),
       ("shot3.mp4",3,[3],[],"wrong pointing / lamp early / missing Ahoy must FAIL item 3"),
       ("shot4.mp4",4,[3,7],[],"goggles not pulled down and daylight look must FAIL item 3 or 7"),
       ("shot5.mp4",5,[7],[],"daylight look must FAIL item 7"),
       ("shot2.mp4",2,[],[],"report only")]
ok_all=True; spent=0.0
for f,n,mustfail,mustnot,note in CASES:
    p=os.path.join(cal,f)
    if not os.path.exists(p): print("::warning title=missing::"+f); continue
    fr=ms.frames(p,k=6); s=ep["shots"][n-1]
    okc,txt=ms.critic2(p,fr[0],fr[-1],s); spent+=0.07
    import re
    bad=sorted({int(m.group(1)) for m in re.finditer(r"(?m)^\W*(\d+)[.)]?\W+(?:\*\*)?\W*FAIL",txt.replace("**",""))})
    hard=[b for b in bad if b in ms.HARD]
    good=(not mustfail or any(b in hard for b in mustfail)) and not any(b in hard for b in mustnot)
    ok_all&=good
    print("::notice title=%s shot %d %s::hard fails %s | all fails %s | %s"%(f,n,"OK" if good else "WRONG",hard,bad,note))
    per=" ; ".join(re.findall(r"\(hard items failed: [^)]*\)",txt)); print("::notice title=%s per critic::%s"%(f,per))
    cap=[l for l in txt.splitlines() if l.strip().startswith(("4.","6.","9."))][:6]; print("::notice title=%s reasons::%s"%(f," | ".join(c[:150] for c in cap)))
print("::notice title=CALIBRATION RESULT::%s, estimated cost %.2f USD"%("ALL CASES CORRECT" if ok_all else "SOME CASES WRONG (see above)",spent))
