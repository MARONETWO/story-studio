#!/usr/bin/env python3
"""Runs a small paid text job behind the money guard: paid.py REQUEST_FILE JOB SCRIPT. The whole approved amount is booked first; an approval works once."""
import os, subprocess, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import guard
try:
    r=guard.read_request(sys.argv[1]); g=guard.Guard(r.get("approval_id"),r.get("approved"),sys.argv[2]); g.charge(g.a["ceiling"],sys.argv[2])
except guard.Stop as e: print("::error title=Stopped::%s"%e); sys.exit(1)
sys.exit(subprocess.run([sys.executable,sys.argv[3]],env={**os.environ,"APPROVED_USD":r["approved"]}).returncode)
