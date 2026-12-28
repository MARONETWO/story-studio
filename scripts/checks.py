#!/usr/bin/env python3
"""FREE checks (no API). They run before any critic is paid. Limits were set on the 5 real clips of Dec 28 2026."""
import os, subprocess, tempfile
from PIL import Image, ImageChops, ImageStat
MIN_MOVE=12.0   # START and END pictures closer than this gave a still camera (shots 2, 4 and 5 on Dec 28 were 3, 8 and 10)
MAX_START=10.0  # first frame against START picture (good clips: about 3)
REFERENCE={'bright':0.48,'sat':0.28,'warm':-0.03}   # shot 1 look of Dec 28
FRANTIC=8.0     # middle frame-to-frame change (good clips 1 to 6; the broken shot 3 was 9)
def _im(p,w=90,h=160): return Image.open(p).convert("RGB").resize((w,h))
def diff(a,b): return sum(ImageStat.Stat(ImageChops.difference(a,b)).mean)/3
def look(im):
    h=ImageStat.Stat(im.convert("HSV")).mean; r=ImageStat.Stat(im).mean
    return {"bright":h[2]/255,"sat":h[1]/255,"warm":(r[0]-r[2])/255}
def look_bad(v,ref):
    bad=[]
    if v["bright"]>ref["bright"]*1.25+0.02: bad.append("too bright, looks like daylight (%.2f, reference %.2f)"%(v["bright"],ref["bright"]))
    if v["warm"]>ref["warm"]+0.22: bad.append("golden or orange cast (%.2f, reference %.2f)"%(v["warm"],ref["warm"]))
    return bad
def picture(p,ref=None):
    im=Image.open(p); bad=[]
    if im.size[0]>=im.size[1] or min(im.size)<600: bad.append("wrong picture shape %sx%s"%im.size)
    if max(ImageStat.Stat(im.convert("L").resize((90,160))).stddev)<4: bad.append("the picture is almost blank")
    return bad+(look_bad(look(_im(p)),ref) if ref else [])
def pair(start,end):
    d=diff(_im(start),_im(end))
    return [] if d>=MIN_MOVE else ["the END picture is almost the same as the START picture (%.1f, needs %.0f): the camera has not moved; frame it clearly closer, wider or from another side as written"%(d,MIN_MOVE)]
def probe(mp4):
    def q(*a): return subprocess.check_output(["ffprobe","-v","error",*a,"-of","csv=p=0",mp4]).decode().split()
    return float(q("-show_entries","format=duration")[0]), q("-show_entries","stream=codec_type")
def frames(mp4,k=8,width=480):
    d,_=probe(mp4); out=[]
    for i in range(k):
        f=tempfile.mktemp(suffix=".jpg"); t=min(d-0.12,max(0,d*i/(k-1)))
        subprocess.run(["ffmpeg","-v","error","-y","-ss","%.2f"%t,"-i",mp4,"-frames:v","1","-vf","scale=%d:-2"%width,f],check=True); out.append(f)
    return out
def last_frame(mp4,png): subprocess.run(["ffmpeg","-v","error","-sseof","-0.15","-i",mp4,"-frames:v","1","-y",png],check=True)
def clip(mp4,start,seconds,ref):
    """Returns a list of problems; empty = good."""
    try: d,kinds=probe(mp4)
    except Exception as e: return ["the clip cannot be opened: %r"%e]
    bad=[]
    if abs(d-seconds)>0.6: bad.append("the clip is %.1f s, the script says %d s"%(d,seconds))
    if "video" not in kinds: return bad+["there is no picture"]
    if "audio" not in kinds: bad.append("there is no sound")
    else:
        o=subprocess.run(["ffmpeg","-i",mp4,"-af","volumedetect","-vn","-f","null","-"],capture_output=True,text=True).stderr
        m=[l for l in o.splitlines() if "max_volume" in l]
        if m and float(m[0].split(":")[-1].replace("dB",""))<-40: bad.append("the sound is almost silent")
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["ffmpeg","-v","error","-i",mp4,"-vf","fps=8,scale=90:160",t+"/%04d.png"],check=True)
        I=[_im(os.path.join(t,f)) for f in sorted(os.listdir(t))]
    st=[diff(a,b) for a,b in zip(I,I[1:])]; mid=sorted(st)[len(st)//2]
    if diff(I[0],_im(start))>MAX_START: bad.append("the first frame does not match the START picture")
    if mid>FRANTIC: bad.append("the picture jumps or melts too much (%.1f): move slowly, one smooth camera move, characters stay where they are"%mid)
    if max(st)>25 and max(st)>4*mid: bad.append("there is a hard cut inside the shot")
    if diff(I[0],I[-1])<6 and max(diff(I[0],x) for x in I)<8: bad.append("the camera stands still")
    v=[look(x) for x in I]; bad+=look_bad({k:sum(x[k] for x in v)/len(v) for k in v[0]},ref)
    return bad
