#!/usr/bin/env python3
"""Upload one video to YouTube as PRIVATE with the AI/synthetic declaration. UNTESTED. Usage: youtube_upload.py FILE TITLE DESCRIPTION [privacy]"""
import json, os, sys, urllib.request, urllib.parse, urllib.error
f, title, desc = sys.argv[1], sys.argv[2], sys.argv[3]
privacy = sys.argv[4] if len(sys.argv) > 4 else "private"
import hashlib
try: ok=json.load(open(f[:-4]+".ok.json"))["sha256"]==hashlib.sha256(open(f,"rb").read()).hexdigest()
except Exception: ok=False
if not ok: print("::error title=Upload locked::this exact video has not passed the whole-episode check"); sys.exit(1)
kids=os.environ.get("MADE_FOR_KIDS","")
if kids not in ("yes","no"): print("::error title=Upload locked::made for kids must be yes or no"); sys.exit(1)
for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
    if not os.environ.get(k): print(f"::error title=missing secret::{k} is not set"); sys.exit(1)
def post(url, data, headers):
    r = urllib.request.Request(url, data=data, headers=headers, method="POST")
    return urllib.request.urlopen(r, timeout=600)
try:
    tok = json.load(post("https://oauth2.googleapis.com/token", urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode(),
        {"Content-Type": "application/x-www-form-urlencoded"}))["access_token"]
    meta = {"snippet": {"title": title[:100], "description": desc, "categoryId": "23", "defaultLanguage": "en"},
            "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": kids=="yes", "containsSyntheticMedia": True}}
    data = open(f, "rb").read()
    h = {"Authorization": "Bearer " + tok, "Content-Type": "application/json; charset=UTF-8",
         "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(len(data))}
    loc = post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
               json.dumps(meta).encode(), h).headers["Location"]
    r = urllib.request.Request(loc, data=data, headers={"Content-Type": "video/mp4"}, method="PUT")
    out = json.load(urllib.request.urlopen(r, timeout=1800))
    print("::notice title=Uploaded::video id %s, privacy %s (publish it yourself in YouTube Studio)" % (out.get("id"), privacy))
except urllib.error.HTTPError as e:
    print("::error title=YouTube API::HTTP %s %s" % (e.code, e.read().decode()[:400].replace("\n", " "))); sys.exit(1)
