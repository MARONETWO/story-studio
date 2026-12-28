#!/usr/bin/env python3
"""FREE script checker: every shot must carry the full script standard. Exit 1 if anything is missing."""
import json, sys
REQ=["beat","pov","action","faces","reactions","makeup","camera_beats","cam_start","cam_end","cam_move","lighting","ambience","foley","music","continuity","transition_out","light_state"]
def lint(path="pipeline/episode1.json"):
    d=json.load(open(path)); bad=[]
    for s in d["shots"]:
        for k in REQ:
            if not str(s.get(k,"")).strip(): bad.append("shot %s missing %s"%(s["n"],k))
        if s["n"]>1 and not s.get("chain") and not s.get("chain_exception"): bad.append("shot %s not chained"%s["n"])
    for s in d["shots"]:
        pv=s.get("pov","").upper()
        if "KEEPER" in pv or "NARRATOR" in pv: bad.append("shot %s pov uses the narrator as a view"%s["n"])
        a=s.get("action","").lower()
        if "turn toward the camera" in a or "turns toward the camera" in a or "turn their heads sharply" in a: bad.append("shot %s makes people turn to camera"%s["n"])
    if not d.get("natural_sound_rule"): bad.append("missing natural_sound_rule")
    return bad
if __name__=="__main__":
    b=lint(*(sys.argv[1:2])); print("SCRIPT LINT:", "OK" if not b else "; ".join(b)); sys.exit(1 if b else 0)
