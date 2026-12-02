#!/usr/bin/env python3
"""Fetch Kyoto RB00005117 IIIF images into a local research ZIP; no review claims."""
import argparse, hashlib, json, pathlib, time, urllib.request, zipfile
URL = "https://rmda.kulib.kyoto-u.ac.jp/iiif/metadata_manifest/RB00005117/manifest.json"
ITEM = "https://rmda.kulib.kyoto-u.ac.jp/item/rb00005117"
TERMS = "https://rmda.kulib.kyoto-u.ac.jp/reuse"
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"XJ02-Historical-Text-Research/1.0"})
    with urllib.request.urlopen(req,timeout=45) as r: return r.read()
def ident(o): return o.get("id") or o.get("@id")
def canvases(m): return m["sequences"][0]["canvases"] if m.get("sequences") else m["items"]
def image_url(c):
    b=c["images"][0]["resource"] if c.get("images") else c["items"][0]["items"][0]["body"]
    services=b.get("service") or []
    if isinstance(services,dict): services=[services]
    for s in services:
        sid=ident(s)
        if sid and ("image" in str(s).lower() or "iiif" in sid.lower()):
            return sid.rstrip("/")+"/full/!2000,2000/0/default.jpg"
    raise ValueError("No verified IIIF image service; inspect manifest manually")
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",default="xj02_kyoto_RB00005117");p.add_argument("--manifest",type=pathlib.Path);p.add_argument("--first",type=int,default=1);p.add_argument("--last",type=int)
    a=p.parse_args();out=pathlib.Path(a.out);out.mkdir(parents=True,exist_ok=True)
    raw=a.manifest.read_bytes() if a.manifest else get(URL);cs=canvases(json.loads(raw));(out/"manifest.json").write_bytes(raw)
    last=a.last or len(cs)
    if not 1<=a.first<=last<=len(cs): raise ValueError("Invalid physical canvas range")
    records=[]
    for i in range(a.first,last+1):
        c=cs[i-1];path=out/f"canvas-{i:04d}.jpg";row={"ordinal":i,"canvas_id":ident(c),"label":c.get("label"),"leaf":None,"review_status":"not_reviewed"}
        try:
            u=image_url(c);row["image_url"]=u;meta=path.with_suffix(".json");old=json.loads(meta.read_text()) if meta.exists() else {}
            if path.exists() and old.get("image_url")==u and old.get("sha256")==sha(path.read_bytes()): b=path.read_bytes()
            else: b=get(u);time.sleep(.6)
            if not b.startswith(bytes.fromhex("ffd8ff")) or not b.endswith(bytes.fromhex("ffd9")): raise ValueError("Invalid JPEG signature")
            path.write_bytes(b);row.update(status="acquired",sha256=sha(b),byte_count=len(b),file=path.name);meta.write_text(json.dumps(row,ensure_ascii=False,indent=2))
        except Exception as e: row.update(status="failed",error=str(e))
        records.append(row);print(i,row["status"],flush=True)
    report={"item":ITEM,"terms":TERMS,"manifest_url":URL,"manifest_sha256":sha(raw),"total_canvases":len(cs),"records":records,"attribution":"保嬰金鏡録（京都大学附属図書館所蔵）","rights_note":"Check item-specific restrictions; preserve attribution and link. No repository upload."}
    (out/"acquisition.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
    z=out.with_suffix(".zip")
    with zipfile.ZipFile(z,"w",zipfile.ZIP_DEFLATED) as f:
        for path in [out/"manifest.json",out/"acquisition.json"]+[out/r["file"] for r in records if r["status"]=="acquired"]: f.write(path,path.name)
    print(z,sum(r["status"]=="acquired" for r in records),"/",len(records))
    if any(r["status"]=="failed" for r in records): raise SystemExit(1)
if __name__=="__main__": main()
