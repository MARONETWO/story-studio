#!/usr/bin/env python3
"""Join store/shot1..N.mp4 into store/episode1_raw.mp4 (no narrator or music yet). Free, no API calls."""
import glob, os, re, subprocess, sys
fs=sorted(glob.glob("store/shot*.mp4"),key=lambda p:int(re.findall(r"shot(\d+)",p)[0]))
if not fs: print("::error title=Join::no shots found"); sys.exit(1)
cmd=["ffmpeg","-v","error","-y"]
for f in fs: cmd+=["-i",f]
n=len(fs)
fc="".join("[%d:v]scale=720:1280,setsar=1,fps=24[v%d];[%d:a]aresample=48000[a%d];"%(i,i,i,i) for i in range(n))
fc+="".join("[v%d][a%d]"%(i,i) for i in range(n))+"concat=n=%d:v=1:a=1[v][a]"%n
cmd+=["-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","store/episode1_raw.mp4"]
subprocess.run(cmd,check=True)
print("::notice title=Join::joined %d shots into store/episode1_raw.mp4, %d bytes"%(n,os.path.getsize("store/episode1_raw.mp4")))
