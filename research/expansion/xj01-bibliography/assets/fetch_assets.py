#!/usr/bin/env python3
"""Fetch pinned public research copies; persist only to an explicitly chosen local research cache.
Never upload or publish source bytes. Cache ownership and persistence depend on caller's mount."""
import argparse, hashlib, json, os, pathlib, re, subprocess, tempfile, urllib.request
HERE=pathlib.Path(__file__).resolve().parent
ASSETS=json.loads((HERE/"assets.json").read_text(encoding="utf-8"))
UA="XueJiBibliographyResearch/1.0 (https://github.com/rilakkuromi/xue-ji-corpus; source verification)"
def digest(p):
    h=hashlib.sha256(); s=hashlib.sha1(); n=0
    with p.open("rb") as f:
        if f.read(5)!=b"%PDF-": raise ValueError("not PDF")
        f.seek(0)
        while chunk:=f.read(1024*1024):
            h.update(chunk); s.update(chunk); n+=len(chunk)
    return n,h.hexdigest(),s.hexdigest()
def check(p,a):
    n,h,s=digest(p)
    if n!=a["bytes"] or s!=a["sha1"] or (a["sha256"] and h!=a["sha256"]): raise ValueError("pinned digest or size mismatch")
    out=subprocess.run(["pdfinfo",str(p)],capture_output=True,text=True,check=True,timeout=90).stdout
    pages=int(re.search(r"^Pages:\s+(\d+)",out,re.M).group(1))
    if pages!=a["physical_pages"]: raise ValueError("page count mismatch")
    return {"asset_id":a["asset_id"],"bytes":n,"sha256":h,"sha1":s,"pages":pages,"path":str(p),"status":"verified"}
def acquire(a,root):
    if not a["research_cache_allowed"]: raise ValueError("not cleared for local research retrieval")
    if not re.fullmatch(r"[A-Za-z0-9-]+",a["asset_id"]): raise ValueError("unsafe asset ID")
    root.mkdir(parents=True,exist_ok=True)
    # content-addressed path; for unverified SHA256 use immutable upstream SHA1+size pin
    target=root/(a["sha256"] or "sha1-"+a["sha1"])/a["filename"]
    target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists(): return dict(check(target,a),cache_hit=True)
    fd,tmp=tempfile.mkstemp(dir=target.parent,suffix=".part")
    p=pathlib.Path(tmp)
    try:
        with os.fdopen(fd,"wb") as out, urllib.request.urlopen(urllib.request.Request(a["source_url"],headers={"User-Agent":UA}),timeout=90) as response:
            if not response.geturl().startswith("https://upload.wikimedia.org/"): raise ValueError("unexpected redirect host")
            n=0
            while chunk:=response.read(1024*1024):
                n+=len(chunk)
                if n>a["bytes"]: raise ValueError("oversized response")
                out.write(chunk)
        result=check(p,a)
        os.replace(p,target)
        return dict(result,path=str(target),cache_hit=False)
    finally:
        p.unlink(missing_ok=True)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("ids",nargs="*")
    p.add_argument("--cache",type=pathlib.Path,default=os.environ.get("XUEJI_ASSET_CACHE"))
    p.add_argument("--list",action="store_true")
    p.add_argument("--verify-only",action="store_true")
    args=p.parse_args()
    if args.list:
        for a in ASSETS: print(a["asset_id"],a["work_id"],a["physical_pages"],a["verification"])
        return
    if not args.cache or not args.ids: p.error("explicit research cache and asset IDs required")
    lookup={a["asset_id"]:a for a in ASSETS}
    for k in args.ids:
        a=lookup[k]
        if args.verify_only:
            target=args.cache/(a["sha256"] or "sha1-"+a["sha1"])/a["filename"]
            result=check(target,a)
        else: result=acquire(a,args.cache)
        print("XJ01_ASSET="+json.dumps(result,ensure_ascii=False),flush=True)
if __name__=="__main__": main()
