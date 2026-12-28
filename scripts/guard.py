#!/usr/bin/env python3
"""THE ONLY DOOR TO MONEY. Every paid call must go through Guard.charge() first.
- One approval id = one amount Mohammed typed. Its spending is written to branch spend-ledger BEFORE each paid call.
  So a crash, a re-run or a second copy of the job can never spend the same approval twice: it only gets what is left.
- If the ledger cannot be read or written, nothing is spent (fail closed).
- Limits: the approval, one shot (SHOT_CAP), one day (DAY_CAP), and a typing-mistake limit (MAX_APPROVAL)."""
import base64, json, os, re, time, urllib.error, urllib.request
SHOT_CAP=1.60; SETUP_CAP=0.60; DAY_CAP=12.0; MAX_APPROVAL=12.0
BRANCH="spend-ledger"; FILE="ledger.json"
class Stop(Exception):
    """A deliberate, clean stop. Nothing more is spent."""
class GitHubLedger:
    def __init__(self):
        self.repo=os.environ.get("GITHUB_REPOSITORY",""); self.tok=os.environ.get("GITHUB_TOKEN",""); self.sha=None
        if not (self.repo and self.tok): raise Stop("no access to the spending ledger, so nothing is spent")
    def _api(self,method,path,body=None):
        r=urllib.request.Request("https://api.github.com/repos/%s/%s"%(self.repo,path),method=method,data=json.dumps(body).encode() if body is not None else None,
            headers={"Authorization":"Bearer "+self.tok,"Accept":"application/vnd.github+json","Content-Type":"application/json"})
        return json.load(urllib.request.urlopen(r,timeout=60))
    def load(self):
        try: self._api("GET","git/ref/heads/"+BRANCH)
        except urllib.error.HTTPError as e:
            if e.code!=404: raise Stop("spending ledger not readable (HTTP %s)"%e.code)
            head=self._api("GET","git/ref/heads/main")["object"]["sha"]
            self._api("POST","git/refs",{"ref":"refs/heads/"+BRANCH,"sha":head})
        try: d=self._api("GET","contents/%s?ref=%s"%(FILE,BRANCH))
        except urllib.error.HTTPError as e:
            if e.code==404: return {}
            raise Stop("spending ledger not readable (HTTP %s)"%e.code)
        self.sha=d["sha"]; return json.loads(base64.b64decode(d["content"]))
    def save(self,data,msg):
        body={"message":msg,"branch":BRANCH,"content":base64.b64encode(json.dumps(data,indent=1).encode()).decode()}
        if self.sha: body["sha"]=self.sha
        self.sha=self._api("PUT","contents/"+FILE,body)["content"]["sha"]   # GitHub refuses if anyone else wrote in between
class Guard:
    def __init__(self,approval_id,ceiling,job,ledger=None):
        if not re.fullmatch(r"[A-Za-z0-9._-]{6,60}",approval_id or ""): raise Stop("no valid approval_id, nothing is spent")
        try: ceiling=float(ceiling)
        except (TypeError,ValueError): raise Stop("the approved amount is not a number")
        if not 0<ceiling<=MAX_APPROVAL: raise Stop("the approved amount must be above 0 and at most %.2f USD"%MAX_APPROVAL)
        self.id=approval_id; self.bucket="setup"
        try:
            self.l=ledger if ledger is not None else GitHubLedger(); self.d=self.l.load()
        except Stop: raise
        except Exception as e: raise Stop("spending ledger not reachable: %r"%e)
        a=self.d.get(approval_id)
        if a is None: self.d[approval_id]=a={"ceiling":ceiling,"job":job,"spent":0.0,"parts":{},"days":{}}
        elif a["ceiling"]!=ceiling or a["job"]!=job: raise Stop("approval %s was already used for %s at %.2f USD; a new amount or job needs a new approval"%(approval_id,a["job"],a["ceiling"]))
        self.a=a; self.start=a["spent"]
    @property
    def spent(self): return self.a["spent"]
    @property
    def left(self): return self.a["ceiling"]-self.a["spent"]
    def shot(self,n): self.bucket="shot%s"%n
    def room(self):
        cap=SHOT_CAP if self.bucket.startswith("shot") else SETUP_CAP
        return min(self.left,cap-self.a["parts"].get(self.bucket,0.0),DAY_CAP-self._today())
    def _today(self):
        day=time.strftime("%Y-%m-%d",time.gmtime()); return sum(x.get("days",{}).get(day,0.0) for x in self.d.values())
    def charge(self,usd,what):
        if not usd>0: raise Stop("bad price for "+what)
        if usd>self.room()+1e-9: raise Stop("money limit: %s costs %.2f USD but only %.2f is left for %s (approval left %.2f)"%(what,usd,max(0,self.room()),self.bucket,self.left))
        day=time.strftime("%Y-%m-%d",time.gmtime()); a=self.a
        a["spent"]=round(a["spent"]+usd,4); a["parts"][self.bucket]=round(a["parts"].get(self.bucket,0.0)+usd,4); a["days"][day]=round(a["days"].get(day,0.0)+usd,4)
        try: self.l.save(self.d,"%s %.3f %s"%(self.id,usd,what))
        except Exception as e: raise Stop("could not write the spending ledger, so %s was not bought: %r"%(what,e))
def read_request(path):
    d={}
    for line in open(path,encoding="utf-8"):
        if "=" in line and not line.lstrip().startswith("#"): k,v=line.split("=",1); d[k.strip()]=v.strip()
    return d
