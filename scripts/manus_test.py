#!/usr/bin/env python3
"""Manus video test on a known-bad old clip (shot 4: second pair of goggles, daylight). Uses Manus subscription credits for ONE task."""
import os, sys, json
sys.path.insert(0,"scripts"); import manus_critic as mc
clip="cal/shot4.mp4"
if not os.path.exists(clip): print("::error::clip missing"); sys.exit(1)
q=("Watch and listen to the attached clip (shot 4 of Episode 1) and judge it against docs/SCRIPT_EP1.md shot 4 and the script standard. Answer in numbered points: 1 what you SEE (people, outfits, props, light, time of day); 2 what you HEAR (voices, ambience, foley, any extra or odd sound); "
   "3 does it break continuity of time of day, colour or light compared with a cold blue-grey foggy night; 4 are there any extra objects or duplicate props; 5 camera movement; 6 emotion of each face. End with VERDICT: PASS or FAIL and FIX.")
out=mc.ask(q,title="story-studio critic test shot4",files=[clip],wait=1200)
os.makedirs("store_manus",exist_ok=True); open("store_manus/MANUS_TEST.txt","w").write(out)
print("done",len(out))
