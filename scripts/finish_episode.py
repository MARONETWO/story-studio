#!/usr/bin/env python3
"""Joins the passed clips and lays the Keeper's voice at the seconds written in the script. Free, except the voice itself (paid by make_episode through guard)."""
import base64, hashlib, os, re, subprocess
import api
TTS=os.environ.get("TTS_MODEL","gemini-3.8-flash-tts"); VOICE=os.environ.get("KEEPER_VOICE","Charon"); MAX_SPEED=1.12
def ff(*a): subprocess.run(["ffmpeg","-v","error","-y",*a],check=True)
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).decode().strip())
def voice_file(n,i,l): return "store/keeper_%d_%d_%s.wav"%(n,i,hashlib.sha256((TTS+VOICE+l["text"]).encode()).hexdigest()[:10])   # new words = new file
def tts(text,out):
    x=api.gblob(api.gemini(TTS,[{"text":text}],180,responseModalities=["AUDIO"],speechConfig={"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":VOICE}}}))
    if not x: raise api.Down("no narrator voice came back")
    r=re.search(r"rate=(\d+)",x.get("mimeType") or x.get("mime_type") or ""); pcm=out+".pcm"; open(pcm,"wb").write(base64.b64decode(x["data"]))
    trim="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
    ff("-f","s16le","-ar",r.group(1) if r else "24000","-ac","1","-i",pcm,"-af",trim,"-ar","48000",out+".part.wav"); os.remove(pcm); os.replace(out+".part.wav",out)
def build(S,clips,out):
    D=[dur(c) for c in clips]; cmd=[]; fc=""; t=0.0; V=[]
    for i,(s,c) in enumerate(zip(S,clips)):
        cmd+=["-i",c]
        fc+="[%d:v]scale=720:1280,setsar=1,fps=24,format=yuv420p[v%d];[%d:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,afftdn=nr=12:nf=-45,apad,atrim=0:%.3f,afade=t=in:d=0.08,afade=t=out:st=%.3f:d=0.08[a%d];"%(i,i,i,D[i],D[i]-0.08,i)
        for k,l in enumerate(x for x in s["lines"] if x["who"]=="KEEPER"): V.append((voice_file(s["n"],k,l),t+l["start"],l["end"]-l["start"]+0.3))
        t+=D[i]
    n=len(clips); fc+="".join("[v%d][a%d]"%(i,i) for i in range(n))+"concat=n=%d:v=1:a=1[v][c];[c]loudnorm=I=-18:TP=-2:LRA=11,aresample=48000[c0];"%n
    fc+="anoisesrc=d=%.2f:c=brown:r=48000:a=0.4,lowpass=f=500,volume=0.25,aformat=channel_layouts=stereo,afade=t=in:d=1,afade=t=out:st=%.2f:d=1.5[sea];"%(t,t-1.5); mix="[c0][sea]"
    for j,(w,at,room) in enumerate(V):
        cmd+=["-i",w]; sp=min(MAX_SPEED,max(1.0,dur(w)/room))
        fc+="[%d:a]atempo=%.3f,loudnorm=I=-15:TP=-2,aresample=48000,aformat=channel_layouts=stereo,adelay=%d:all=1[k%d];"%(n+j,sp,at*1000,j); mix+="[k%d]"%j
    fc+=mix+"amix=inputs=%d:duration=first:normalize=0,alimiter=limit=0.9:level=0[a]"%(2+len(V))
    ff(*cmd,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","19","-c:a","aac","-b:a","160k","-movflags","+faststart",out+".part.mp4")
    if abs(dur(out+".part.mp4")-t)>0.7: raise RuntimeError("the joined film has the wrong length")
    os.replace(out+".part.mp4",out)
