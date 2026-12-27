#!/usr/bin/env python3
"""Free, objective look check (no API, no cost): mean brightness, saturation and warmth of a clip's frames.
A shot FAILS if it is much brighter, more saturated or warmer than shot 1 (the look reference)."""
import subprocess, sys, tempfile, os, json
from PIL import Image, ImageStat
def stats(mp4,k=5):
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp4]).decode().strip())
    L=S=W=0.0
    for i in range(k):
        f=tempfile.mktemp(suffix=".png"); t=max(0.0,min(d-0.1,d*(i+0.5)/k))
        subprocess.run(["ffmpeg","-v","error","-y","-ss","%.2f"%t,"-i",mp4,"-frames:v","1","-vf","scale=96:-1",f],check=True)
        im=Image.open(f).convert("RGB"); hs=ImageStat.Stat(im.convert("HSV")).mean; rgb=ImageStat.Stat(im).mean
        L+=hs[2]/255; S+=hs[1]/255; W+=(rgb[0]-rgb[2])/255; os.remove(f)
    return {"bright":round(L/k,3),"sat":round(S/k,3),"warm":round(W/k,3)}
def check(mp4,ref):
    s=stats(mp4); bad=[]
    if s["bright"]>ref["bright"]*1.12+0.02: bad.append("much brighter than shot 1 (%.2f vs %.2f): looks like daylight"%(s["bright"],ref["bright"]))
    if s["sat"]<ref["sat"]*0.75: bad.append("much paler than shot 1 (%.2f vs %.2f): washed-out look"%(s["sat"],ref["sat"]))
    if s["sat"]>ref["sat"]*1.40+0.04: bad.append("much more saturated than shot 1 (%.2f vs %.2f)"%(s["sat"],ref["sat"]))
    if s["warm"]>ref["warm"]+0.08: bad.append("much warmer than shot 1 (%.2f vs %.2f): golden/orange cast"%(s["warm"],ref["warm"]))
    return (not bad),s,"; ".join(bad)
if __name__=="__main__":
    ref=stats(sys.argv[1]); print("ref",ref)
    for p in sys.argv[2:]: print(p,check(p,ref))
