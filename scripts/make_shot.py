#!/usr/bin/env python3
"""Make ONE shot of an episode with Gemini Omni 1.2 Flash, then ask the Gemini critic to check it.
Spending guard: exactly one video call; refuses if the estimate is above APPROVED_USD. DRY_RUN=1 prints the prompt and spends nothing.
Files live in store/ (branch ep1-clips): shotN.mp4, shotN_last.png, shotN_critic.txt"""
import base64, json, os, subprocess, sys, time, traceback, urllib.request, urllib.error
B="https://generativelanguage.googleapis.com/v1beta"
K=os.environ["GEMINI_API_KEY"]
MODEL="gemini-omni-1.2-flash"; CRITIC=os.environ.get("CRITIC_MODEL","gemini-3.8-flash")
RATE=0.07
def note(t,m): print("::notice title=%s::%s"%(t,str(m).replace("\n"," | ")[:3000]))
def err(t,m): print("::error title=%s::%s"%(t,str(m).replace("\n"," | ")[:1500])); sys.exit(1)
def call(url,body=None,raw=False,timeout=900):
    r=urllib.request.Request(url,data=json.dumps(body).encode() if body is not None else None,
        headers={"x-goog-api-key":K,"Content-Type":"application/json"})
    try:
        x=urllib.request.urlopen(r,timeout=timeout); return x.read() if raw else json.load(x)
    except urllib.error.HTTPError as e: err("API HTTP %s"%e.code,e.read().decode()[:900])
def build_prompt(ep,cast,n):
    s=ep["shots"][n-1]; c=cast["common"]
    chars=" ".join(cast["cast"][k]+"." for k in s["characters"])
    prev=ep["shots"][n-2]["summary"] if n>1 else "This is the first shot of the episode."
    return ("%s %s\nSHOT %d. Previous moment: %s\nPlace and light: %s.\nCharacters: %s\n"
      "STORY BEAT: %s. MOOD TRACK: %s.\nPoint of view: %s. Shot size: %s. Camera: %s.\nEMOTION OF THIS SHOT: %s. Everything in the frame, the light, the colour and every sound serves this one feeling.\n"
      "Action and dialogue (speak each line in the voice given): %s\nVoices: %s\nFace acting: %s\nSound: %s.\n%s The clip is exactly %d seconds.") % (
      c["style"],c["world"],n,prev,s["place"],chars,s["beat"],s["mood_track"],s["pov"],s["shot_size"],s["camera"],s["emotion"],s["action"],
      "; ".join("%s speaks %s"%(k,cast["voices"][k]) for k in s["characters"]),s["faces"],s["sound"],c["always"],s["seconds"])
def last_frame(mp4,png):
    subprocess.run(["ffmpeg","-v","error","-sseof","-0.15","-i",mp4,"-frames:v","1","-y",png],check=True)
def critic(mp4,prev_png,s):
    parts=[]
    if prev_png and os.path.exists(prev_png):
        parts.append({"text":"IMAGE: the last frame of the PREVIOUS shot (for face, clothes, place and light continuity)."})
        parts.append({"inline_data":{"mime_type":"image/png","data":base64.b64encode(open(prev_png,"rb").read()).decode()}})
    parts.append({"text":"VIDEO: the new shot."})
    parts.append({"inline_data":{"mime_type":"video/mp4","data":base64.b64encode(open(mp4,"rb").read()).decode()}})
    parts.append({"text":("You are the strict critic of a children's animated series. Watch AND listen to the video. Intended shot: emotion=%s; action=%s; sound=%s. "
      "Answer with a numbered list, each line PASS or FAIL plus one short reason: 1 faces/hair/clothes match the previous frame; 2 each speaker's voice is clear and different from the others; 3 the lines are spoken in the right order and match the lips; "
      "4 eye-lines and pointing are believable and the geography makes sense; 5 face and body size in proportion to the scene; 6 faces show the right emotion; 7 every element and every sound serves the emotion of the shot; "
      "8 no fire, smoke, floating lights or unexplained objects; 9 required sounds present at a good level; 10 light, colour grade and time of day match the previous shot (cold blue-grey dusk, no daylight); 11 anything else wrong. End with VERDICT: PASS or FAIL.")%(s["emotion"],s["action"],s["sound"])})
    d=call("%s/models/%s:generateContent"%(B,CRITIC),{"contents":[{"parts":parts}]},timeout=300)
    try: return "".join(p.get("text","") for p in d["candidates"][0]["content"]["parts"] if not p.get("thought"))
    except Exception: return "critic gave no text: "+json.dumps(d)[:400]
def main():
    n=int(os.environ["SHOT"]); approved=float(os.environ.get("APPROVED_USD","0") or 0)
    ep=json.load(open("pipeline/episode1.json")); cast=json.load(open("pipeline/cast.json"))
    s=ep["shots"][n-1]; prompt=build_prompt(ep,cast,n)
    est=s["seconds"]*RATE+0.02
    store="store"; os.makedirs(store,exist_ok=True)
    prev_png="%s/shot%d_last.png"%(store,n-1)
    sp="%s/shot%d_start.png"%(store,n); ep_="%s/shot%d_end.png"%(store,n)
    keyed=os.path.exists(sp) and os.path.exists(ep_)
    use_img=(s["chain"] and n>1) and not keyed
    if use_img and not os.path.exists(prev_png): err("Stopped before spending","shot %d needs the last frame of shot %d first. Make that shot first. Nothing charged."%(n,n-1))
    note("Shot %d plan"%n,"%d s, estimate %.2f USD, approved %.2f USD, start picture from previous shot: %s"%(s["seconds"],est,approved,use_img))
    if os.environ.get("DRY_RUN")=="1":
        note("DRY RUN prompt (nothing charged)",prompt); return
    if est>approved+1e-9: err("Stopped before spending","estimate %.2f USD is above the approved %.2f USD. Nothing charged."%(est,approved))
    inp=prompt
    if keyed:
        inp=[{"type":"image","data":base64.b64encode(open(sp,"rb").read()).decode(),"mime_type":"image/png"},
             {"type":"image","data":base64.b64encode(open(ep_,"rb").read()).decode(),"mime_type":"image/png"},
             {"type":"text","text":"The video starts exactly on the first image and ends exactly on the second image: same faces, hair, clothes, place and light all the way through, smooth natural acting between them. "+prompt}]
    elif use_img:
        inp=[{"type":"image","data":base64.b64encode(open(prev_png,"rb").read()).decode(),"mime_type":"image/png"},
             {"type":"text","text":"The first frame of the video is exactly this image: same faces, hair, clothes, place and light. "+prompt}]
    body={"model":MODEL,"input":inp,"store":False,
          "response_format":{"type":"video","aspect_ratio":"9:16","resolution":"720p","duration":"%ds"%s["seconds"]}}
    t0=time.time(); d=call(B+"/interactions",body)
    data=None
    for st in d.get("steps",[]):
        for c in st.get("content",[]) or []:
            if c.get("type")=="video": data=c.get("data")
    if not data: err("No video in response",json.dumps(d)[:700])
    mp4="%s/shot%d.mp4"%(store,n); open(mp4,"wb").write(base64.b64decode(data))
    last_frame(mp4,"%s/shot%d_last.png"%(store,n))
    tok=d.get("usage",{}).get("total_output_tokens",0)
    note("Shot %d done"%n,"%d s to make, real cost about %.3f USD (%s output tokens)"%(time.time()-t0,tok*12/1e6,tok))
    try:
        txt=critic(mp4,prev_png if n>1 else None,s)
    except SystemExit: txt="critic call failed (see error above); clip is saved anyway"
    open("%s/shot%d_critic.txt"%(store,n),"w").write(txt)
    note("Critic (Gemini) on shot %d"%n,txt)
if __name__=="__main__":
  try: main()
  except SystemExit: raise
  except Exception: print("::error title=Script crash::"+traceback.format_exc()[-900:].replace("\n"," | ")); sys.exit(1)
