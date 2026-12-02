"""Fetch selected Commons witnesses for research, verify actual binary identity and archive permitted originals as CI artifact only. No visual-review claim."""
import concurrent.futures,hashlib,json,pathlib,re,urllib.request,urllib.parse
p=pathlib.Path(__file__).resolve().parent
out=pathlib.Path("xj03-scan-download");out.mkdir(exist_ok=True)
reg=json.loads((p/"scan_sources_batch02.json").read_text())
headers={"User-Agent":"XJ03-historical-medical-research/1.0 (public scholarly corpus; github.com/rilakkuromi/xue-ji-corpus)"}
def request(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=90)
def work(x):
    r={"id":x["id"],"title":x["commons_title"],"status":"failed"}
    try:
        title=x["commons_title"].replace(" ","_")
        q=urllib.parse.urlencode({"action":"query","titles":"File:"+title,"prop":"imageinfo","iiprop":"url|size|sha1|extmetadata","format":"json"})
        with request("https://commons.wikimedia.org/w/api.php?"+q) as f: obj=json.load(f)
        item=next(iter(obj["query"]["pages"].values()))["imageinfo"][0]
        meta=item.get("extmetadata",{})
        license=meta.get("LicenseShortName",{}).get("value","")
        r.update(url=item["url"],license=license,commons_sha1=item["sha1"],expected_bytes=item["size"])
        if not re.search(r"public domain|pdm|pd[- ]|cc0",license,re.I): raise ValueError("item-specific public domain metadata not confirmed")
        if item["size"]>300_000_000: raise ValueError("size exceeds batch cap")
        path=out/(x["id"]+pathlib.Path(title).suffix)
        h=hashlib.sha1();h2=hashlib.sha256();n=0
        with request(item["url"]) as f,path.open("wb") as g:
            first=f.read(16)
            if not (first.startswith(b"%PDF-") or first.startswith(b"AT&TFORM")):raise ValueError("not PDF/DjVu")
            for chunk in (first,):g.write(chunk);h.update(chunk);h2.update(chunk);n+=len(chunk)
            while chunk:=f.read(1024*1024):
                g.write(chunk);h.update(chunk);h2.update(chunk);n+=len(chunk)
        if n!=item["size"] or h.hexdigest()!=item["sha1"]:raise ValueError("size or SHA1 mismatch")
        r.update(status="downloaded_hash_verified",bytes=n,sha256=h2.hexdigest(),filename=path.name)
    except Exception as e:
        r["error"]=str(e)
        for f in out.glob(x["id"]+".*"):f.unlink()
    return r
selected=[x for x in reg["items"] if x["priority"]]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex: results=list(ex.map(work,selected))
(out/"download_receipt.json").write_text(json.dumps(results,ensure_ascii=False,indent=2))
for r in results:print("XJ03_SCAN "+json.dumps(r,ensure_ascii=False))
print("DOWNLOADS",sum(r["status"]=="downloaded_hash_verified" for r in results),"/",len(results))
