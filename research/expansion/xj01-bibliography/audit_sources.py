"""XJ-01 read-only provenance audit; never publishes PDF bytes."""
import concurrent.futures, hashlib, json, pathlib, subprocess, tempfile, urllib.parse, urllib.request
from collections import Counter
ROOT=pathlib.Path(__file__).resolve().parents[3]
HERE=pathlib.Path(__file__).resolve().parent
NAMES=["NCL-06248-0001_婦人良方.pdf","NCL-06248-0002_保嬰撮要.pdf","NCL-06248-0003_明醫雜著.pdf","NCL-06248-0015_保嬰金鏡錄.pdf"]
UA="XueJiBibliographyResearch/1.0 (https://github.com/rilakkuromi/xue-ji-corpus; historical bibliography audit)"
def sha(data): return hashlib.sha256(data).hexdigest()
def get(url,timeout=75):
    return urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=timeout)
def fetch_pdf(name):
    result={"filename":name,"errors":[],"status":"not_acquired","complete_volumes_verified":False,"image_reviewed":False,"redistribution_verified":False}
    query=urllib.parse.urlencode({"action":"query","titles":"File:"+name,"prop":"imageinfo","iiprop":"url|size|sha1|extmetadata","format":"json","formatversion":2})
    urls=[]
    try:
        with get("https://commons.wikimedia.org/w/api.php?"+query,25) as response:
            page=json.load(response)["query"]["pages"][0]
        ii=page["imageinfo"][0]
        result.update({"commons_pageid":page.get("pageid"),"commons_metadata":{k:ii.get(k) for k in ("size","sha1","mime","url","descriptionurl")},"commons_rights":{k:ii.get("extmetadata",{}).get(k,{}).get("value") for k in ("LicenseShortName","LicenseUrl","UsageTerms","AttributionRequired","Credit")}})
        if ii.get("url","").startswith("https://upload.wikimedia.org/"): urls.append(ii["url"])
    except Exception as exc: result["errors"].append("API: "+repr(exc))
    h=hashlib.md5(name.encode()).hexdigest()
    urls.extend(["https://upload.wikimedia.org/wikipedia/commons/"+h[0]+"/"+h[:2]+"/"+urllib.parse.quote(name),"https://commons.wikimedia.org/wiki/Special:FilePath/"+urllib.parse.quote(name)])
    with tempfile.TemporaryDirectory() as td:
        path=pathlib.Path(td)/"source.pdf"
        for url in dict.fromkeys(urls):
            try:
                sha256=hashlib.sha256(); sha1=hashlib.sha1(); size=0
                with get(url) as response, path.open("wb") as out:
                    final=response.geturl()
                    if not final.startswith("https://upload.wikimedia.org/"): raise ValueError("unexpected final URL "+final)
                    while chunk:=response.read(1024*1024):
                        size+=len(chunk)
                        if size>500*1024*1024: raise ValueError("download exceeds 500 MiB limit")
                        sha256.update(chunk); sha1.update(chunk); out.write(chunk)
                with path.open("rb") as f:
                    if f.read(5)!=b"%PDF-": raise ValueError("not a PDF")
                meta=result.get("commons_metadata",{})
                if meta.get("size") is not None and size!=meta["size"]: raise ValueError("Commons size mismatch")
                if meta.get("sha1") and len(meta["sha1"])==40 and sha1.hexdigest()!=meta["sha1"]: raise ValueError("Commons SHA-1 mismatch")
                info=subprocess.run(["pdfinfo",str(path)],capture_output=True,text=True,check=True,timeout=60).stdout
                pages=int(next(line.split(":",1)[1] for line in info.splitlines() if line.startswith("Pages:")))
                result.update(status="pdf_bytes_acquired",source_url=final,bytes=size,sha256=sha256.hexdigest(),sha1=sha1.hexdigest(),physical_pdf_pages=pages,commons_size_match=(size==meta["size"]) if meta.get("size") is not None else None,commons_sha1_match=(sha1.hexdigest()==meta["sha1"]) if meta.get("sha1") and len(meta["sha1"])==40 else None)
                break
            except Exception as exc: result["errors"].append(url+": "+repr(exc))
    return result
def main():
    subprocess.run(["python3",str(HERE/"validate.py")],check=True)
    root=ROOT/"work/source-snapshots"
    registered=json.loads((root/"wikisource-skqs/MANIFEST.json").read_text())["sha256"]
    snapshots=[]
    for p in sorted(root.rglob("*")):
        if not p.is_file(): continue
        data=p.read_bytes(); digest=sha(data)
        row={"path":str(p.relative_to(ROOT)),"bytes":len(data),"sha256":digest,"expected_sha256":registered.get(p.name) if p.parent.name=="wikisource-skqs" else None}
        if row["expected_sha256"]: assert digest==row["expected_sha256"], row
        snapshots.append(row)
    manifest=ROOT/"research/scan_images/manifest.jsonl"
    rows=[json.loads(s) for s in manifest.read_text().splitlines() if s.strip()]
    assert len(rows)==193 and len({r["case_id"] for r in rows})==160
    result={"snapshots":snapshots,"manifest":{"sha256":sha(manifest.read_bytes()),"rows":len(rows),"cases":len({r["case_id"] for r in rows}),"witnesses":len({r["witness_id"] for r in rows}),"statuses":dict(Counter(r["image_status"] for r in rows))},"pdfs":[]}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex: result["pdfs"]=list(ex.map(fetch_pdf,NAMES))
    print("XJ01_AUDIT_JSON="+json.dumps(result,ensure_ascii=False,separators=(",",":")),flush=True)
    print("PDF downloads are temporary; no image or full-volume reading asserted.")
if __name__=="__main__": main()
