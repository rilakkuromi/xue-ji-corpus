#!/usr/bin/env python3
"""Reproduce frozen candidate-source residual check. Input two checked-out trees.
Usage: python audit.py /path/to/mainline-checkout /path/to/source-checkout
The fixed git refs and blobs are in MANIFEST.json. No network, no changes.
"""
from pathlib import Path
import sys,json,re,hashlib,collections
m=json.loads(Path(__file__).with_name("MANIFEST.json").read_text())
main,src=map(Path,sys.argv[1:3])
def blob(p):
    b=p.read_bytes()
    return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
allrows=[]
for f in m["mainline_files"]:
    p=main/f["path"]
    assert blob(p)==f["blob"],p
    rows=[json.loads(l) for l in p.read_text().splitlines() if l.strip()]
    assert len(rows)==f["rows"],p
    allrows+=rows
groups=collections.defaultdict(list)
for row in allrows: groups[row["source"]["path"]].append(row)
assert len(allrows)==len({r["candidate_id"] for r in allrows})==1523
for path,rows in groups.items():
    p=src/path
    assert blob(p)==rows[0]["source"]["blob_sha"],p
    lines=p.read_text().split("\n")
    cov=collections.defaultdict(set)
    for r in rows:
        spans=r["source_spans"]
        assert "".join(lines[s["line"]-1][s["start_char"]:s["end_char_exclusive"]] for s in spans)==r["original_text"],r["candidate_id"]
        for s in spans: cov[s["line"]].update(range(s["start_char"],s["end_char_exclusive"]))
    for i,l in enumerate(lines,1):
        rest=''.join(' ' if j in cov[i] else c for j,c in enumerate(l))
        if re.search(r'(?:一小[兒儿]|一[兒儿童婦人]|又一[小兒婦子]|曾治|嘗治|余治|愚治|先君治|大尹|太守|府尹|知府|先兄治)',rest):
            print(path,i,rest)
