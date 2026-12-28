#!/usr/bin/env python3
"""Keeper narration (Gemini TTS) + mix over the joined episode. Reads keeper lines from pipeline/episode1.json.
Input: store/shotN.mp4 files. Output: store/episode1_final.mp4. Non-fatal helper: the raw joined episode stays if this fails."""
import base64, glob, json, os, re, subprocess, sys, urllib.request, urllib.error
B="https://generativelanguage.googleapis.com/v1beta"; K=os.environ["GEMINI_API_KEY"]
TTS=os.environ.get("TTS_MODEL","gemini-3.8-flash-tts"); VOICE=os.environ.get("KEEPER_VOICE","Charon")
def note(t,m): print("::notice title=%s::%s"%(t,str(m).replace("\n"," | ")[:1500]))
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).decode().strip())
MODE=os.environ.get("TTS_MODE","plain")
def tts(text,out,mode=None):
    mode=mode or MODE
    pre={"say":"Say warmly in a deep, gentle, old British storyteller's voice: ","plain":"","quote":"Narrate the following line only, do not read this instruction. Line: "}[mode]
    body={"contents":[{"parts":[{"text":pre+text}]}],
          "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":VOICE}}}}}
    r=urllib.request.Request("%s/models/%s:generateContent"%(B,TTS),data=json.dumps(body).encode(),headers={"x-goog-api-key":K,"Content-Type":"application/json"})
    d=json.load(urllib.request.urlopen(r,timeout=180))
    for p in d["candidates"][0]["content"]["parts"]:
        x=p.get("inlineData") or p.get("inline_data")
        if x:
            rate=int(re.findall(r"rate=(\d+)",x.get("mimeType","") or x.get("mime_type",""))[0]) if "rate=" in (x.get("mimeType","") or x.get("mime_type","")) else 24000
            open(out+".pcm","wb").write(base64.b64decode(x["data"]))
            subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(rate),"-ac","1","-i",out+".pcm","-ar","48000",out],check=True); return
    raise RuntimeError("no audio in TTS reply: "+json.dumps(d)[:300])
def main(src="store/episode1_raw.mp4",dst="store/episode1_final.mp4",only=None):
    ep=json.load(open("pipeline/episode1.json")); t=0.0; inputs=[]; delays=[]
    for s in ep["shots"]:
        mp=("store/shot%d.mp4"%s["n"])
        if not os.path.exists(mp): continue
        d=dur(mp)
        for i,k in enumerate(s.get("keeper_lines",[])):
            if only is not None and s["n"] not in only: break
            import hashlib
            w="store/keeper%d_%d_%s.wav"%(s["n"],i,hashlib.sha256((VOICE+k["text"]).encode()).hexdigest()[:8])   # new words always get a new recording
            if not os.path.exists(w): tts(k["text"],w)
            slot=k["end"]-k["start"]; f=dur(w)/slot
            if f>1.02:   # spoken too slowly for its place: speed up gently, never more than 20 percent, so the silence after it survives
                w2=w.replace(".wav","_fit.wav"); subprocess.run(["ffmpeg","-v","error","-y","-i",w,"-af","atempo=%.3f"%min(1.2,f),w2],check=True); w=w2
            if dur(w)>slot+0.15: print("::warning title=Keeper too long::shot %d line %d is %.1f s for a %.1f s place"%(s["n"],i+1,dur(w),slot))
            inputs.append(w); delays.append(int((t+k["start"])*1000)); note("Keeper line shot %d"%s["n"],"%.1f s of speech at %.1f s"%(dur(w),t+k["start"]))
        t+=d
    if not inputs: note("Finish","no keeper lines found"); return
    vd=dur(src); narr_end=max(delays[i]/1000+dur(inputs[i]) for i in range(len(inputs)))
    extra=max(0.0,narr_end+0.6-vd)
    cmd=["ffmpeg","-v","error","-y","-i",src]
    for w in inputs: cmd+=["-i",w]
    T=vd+extra
    fc="".join("[%d:a]adelay=%d|%d[k%d];"%(i+1,delays[i],delays[i],i) for i in range(len(inputs)))
    fc+="".join("[k%d]"%i for i in range(len(inputs)))+"amix=inputs=%d:normalize=0,apad=whole_dur=%.2f,asplit=2[k1][k2];"%(len(inputs),T)
    fc+="[0:a]loudnorm=I=-17:TP=-1.5:LRA=11,apad=whole_dur=%.2f[va];"%T
    fc+="[va][k1]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=400[duck];[duck][k2]amix=inputs=2:duration=first:normalize=0:weights=1 1[mx];"
    fc+="anoisesrc=d=%.2f:c=brown:r=48000:a=0.5,lowpass=f=500,volume=0.5,afade=t=in:d=1.5,afade=t=out:st=%.2f:d=1.5[bed];[mx][bed]amix=inputs=2:duration=first:normalize=0:weights=1 1[a];"%(T,T-1.5)
    fc+="[0:v]tpad=stop_mode=clone:stop_duration=%.2f[v]"%extra
    cmd+=["-filter_complex",fc,"-map","[v]","-map","[a]","-t","%.2f"%(vd+extra),"-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac",dst]
    subprocess.run(cmd,check=True)
    note("Finished episode","%s, %.1f s (video %.1f s + %.1f s hold for the narrator), narrator lines: %d"%(dst,dur(dst),vd,extra,len(inputs)))
if __name__=="__main__":
    try: main()
    except Exception as e: print("::error title=Finish step failed::"+repr(e)[:600]); sys.exit(1)
