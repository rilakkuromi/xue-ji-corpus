"""Archive exact public source bytes; refuse size/hash mismatch before release."""
import hashlib, json, pathlib, urllib.request, time
base=pathlib.Path(__file__).parent
manifest=json.loads((base/"originals_manifest.json").read_text())
out=pathlib.Path("archive-originals"); out.mkdir(exist_ok=True)
report=[]
for a in manifest["assets"]:
    target=out/a["name"]
    for attempt in range(4):
        try:
            req=urllib.request.Request(a["source_url"],headers={"User-Agent":"XJ05-Research-Archive/1.0 (GitHub rilakkuromi/xue-ji-corpus)"})
            with urllib.request.urlopen(req,timeout=180) as src,target.open("wb") as dst:
                while block:=src.read(1024*1024): dst.write(block)
            h=hashlib.sha256(target.read_bytes()).hexdigest()
            if target.stat().st_size!=a["bytes"] or h!=a["sha256"]: raise ValueError("original mismatch: "+a["name"])
            report.append({"name":a["name"],"bytes":target.stat().st_size,"sha256":h,"source_url":a["source_url"],"status":"exact_match_to_preexisting_local_original"})
            print(a["name"],h,flush=True); break
        except Exception:
            if attempt==3: raise
            time.sleep(10*(attempt+1))
(out/"originals_manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
(out/"archive_report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
(out/"SHA256SUMS").write_text("".join(a["sha256"]+"  "+a["name"]+"\n" for a in report))
