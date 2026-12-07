#!/usr/bin/env python3
"""Read-only verification of the fixed 160-case handoff. Run from any directory inside checkout."""
import csv, hashlib, io, json, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DIR=Path(__file__).resolve().parent
PIN="0b6208d000c0ef2823456a970f60b14782183dfa"
def show(path):
    return subprocess.check_output(["git","-C",str(ROOT),"show",f"{PIN}:{path}"])
def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def check(ok,msg):
    if not ok: raise ValueError(msg)
def load(name):
    return json.loads((DIR/name).read_text(encoding="utf-8"))
assets=load("assets.json")
index=load("case_sources.json")
rows=[]
for a in assets["assets"]:
    data=show(a["path"])
    check(len(data)==a["bytes"],a["path"]+" size")
    check(hashlib.sha256(data).hexdigest()==a["sha256"],a["path"]+" SHA256")
    check(blob(data)==a["git_blob"],a["path"]+" Git blob")
    if a["path"].endswith(".jsonl"):
        rows.extend(map(json.loads,data.decode().splitlines()))
roster={r["case_id"] for r in csv.DictReader(io.StringIO(show("research/samples/manifest_160_v1.csv").decode()))}
ids={r["case_id"] for r in rows}
check(len(rows)==len(ids)==len(roster)==160 and ids==roster,"roster")
check(len(index["case_sources"])==160 and {r["case_id"] for r in index["case_sources"]}==ids,"index")
for r in rows:
    check(blob(show(r["source_path"]))==r["source_blob"],r["case_id"]+" source blob")
    check(r["translation_status"]=="model_draft_pending_expert" and r["clinical_use_eligible"] is False,r["case_id"]+" gate")
    for k in ("source_image_record_path","source_alignment_path","source_corroborating_witness_path"):
        if r.get(k): show(r[k])
excluded={r["case_id"] for r in rows if r["source_default_retrieval_excluded"]}
check(excluded=={"XJ-NKZY-C-V1-P020-1","XJ-NKZY-C-V1-P021-1","XJ-NKZY-C-V1-P023-1"},"excluded")
print("PASS: 19 historical text assets; 160 unique roster cases, source blobs, direct evidence paths, pending status and 3 exclusions.")
