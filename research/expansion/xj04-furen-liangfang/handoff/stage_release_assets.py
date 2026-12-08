#!/usr/bin/env python3
"""Restore only byte-identical registered inputs, not new source research."""
import hashlib, json, os, pathlib, shutil, subprocess, sys, time, urllib.request, urllib.error, zipfile
HERE=pathlib.Path(__file__).resolve().parent
OUT=pathlib.Path(os.environ["XJ04_OUT"])
OUT.mkdir(parents=True, exist_ok=True)
reg=json.loads((HERE/"asset_register_20261207.json").read_text())
assets={x["asset_id"]:x for x in reg["assets"]}
repo="rilakkuromi/xue-ji-corpus"
def digest(p):
    with p.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
def verify(p, row):
    if p.stat().st_size!=row["bytes"] or digest(p)!=row["sha256"]:
        raise ValueError("byte mismatch "+p.name)
def download(row):
    p=OUT/row["filename"]
    for attempt in range(2):
        try:
            req=urllib.request.Request(row["original_file_url"],headers={"User-Agent":"XJ04ResearchAssetHandoff/1.0 (https://github.com/rilakkuromi/xue-ji-corpus)"})
            with urllib.request.urlopen(req,timeout=90) as src,p.open("wb") as dst:
                shutil.copyfileobj(src,dst,1024*1024)
            verify(p,row)
            return p
        except urllib.error.HTTPError as e:
            p.unlink(missing_ok=True)
            if e.code==429:
                print("Source rate limited; do not bypass",row["filename"],flush=True)
                raise
            if attempt==1: raise
            time.sleep(3)
        except (OSError,ValueError):
            p.unlink(missing_ok=True)
            if attempt==1: raise
            time.sleep(3)
def artifact(name, aid, row):
    p=OUT/name
    with p.open("wb") as f:
        subprocess.run(["gh","api",f"repos/{repo}/actions/artifacts/{aid}/zip"],stdout=f,check=True)
    verify(p,row)
    return p
ok=[]; errors=[]
originals=assets["XJ04-CADAL-ARCHIVE"]["members"]+[assets["XJ04-NCL-ANNOTATED"]]
for row in originals:
    try:
        f=download(row)
        ok.append({"filename":f.name,"bytes":f.stat().st_size,"sha256":digest(f),"source":row["original_file_url"],"rights":"Restricted transfer staging only; not approved for public release."})
        print("PASS original",f.name,flush=True)
    except Exception as e: errors.append({"filename":row["filename"],"reason":type(e).__name__+": "+str(e)[:180]})
    time.sleep(3)
if all((OUT/r["filename"]).exists() for r in originals[:4]):
    try:
        row=assets["XJ04-CADAL-ARCHIVE"]
        p=OUT/row["filename"]
        with zipfile.ZipFile(p,"w",compression=zipfile.ZIP_STORED) as z:
            for r in originals[:4]:
                info=zipfile.ZipInfo(r["filename"],(2026,12,4,3,11,10))
                info.create_system=3;info.external_attr=2175008768
                z.writestr(info,(OUT/r["filename"]).read_bytes())
        verify(p,row)
        with zipfile.ZipFile(p) as z:
            if z.testzip() is not None: raise ValueError("CADAL zip CRC")
        ok.append({"filename":p.name,"bytes":p.stat().st_size,"sha256":digest(p),"source":"Four verified identical source streams; deterministic original wrapper reproduced","rights":"Restricted transfer staging only"})
    except Exception as e:
        p.unlink(missing_ok=True)
        errors.append({"filename":row["filename"],"reason":str(e)})
for name,aid,row in [
    ("xj04-debian-trixie-decoder.zip",15819483694,assets["XJ04-DECODER"]),
    ("xj04-handoff-remote-inventory.zip",16022716615,{"bytes":6255,"sha256":"366b4018d7c95bb22a99a574561b4c09d5d3cd7a6c1fccb3f2c7aad10d1c646d"})
]:
    try:
        p=artifact(name,aid,row)
        ok.append({"filename":name,"bytes":p.stat().st_size,"sha256":digest(p),"source":f"GitHub Actions artifact {aid}","rights":"Transfer staging; retain upstream notices"})
    except Exception as e:
        (OUT/name).unlink(missing_ok=True)
        errors.append({"filename":name,"reason":str(e)[:180]})
result={"date":"2026-12-08","repository":repo,"research_ref":"2bd4a5398e143e6376a1e55403b2313fc0362e31","verified_inputs":ok,"errors":errors,"untransferred":["xj04-visual-evidence-20261207.zip"],"scope":"Only exact verified bytes accepted. No public redistribution, no new research. Historical PNG package requires actual transfer."}
(OUT/"TRANSFER_PROVENANCE.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
(OUT/"SHA256SUMS").write_text("".join(r["sha256"]+"  "+r["filename"]+"\n" for r in ok))
print(json.dumps(result,ensure_ascii=False),flush=True)
if not ok: sys.exit(1)
