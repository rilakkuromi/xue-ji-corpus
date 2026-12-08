#!/usr/bin/env python3
"""Read-only published release restore test; does not need authenticated download."""
import hashlib, json, pathlib, re, subprocess, sys, zipfile
here = pathlib.Path(__file__).resolve().parent
root = pathlib.Path(sys.argv[1])
def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()
def check_archive(p, n, sha):
    assert p.stat().st_size == n and digest(p) == sha, p
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None, p
    print("ZIP SHA256, size and CRC PASS", p.name, n, sha)
rows = json.loads((here/"public_witness_sources.json").read_text())
images = json.loads((here/"historical_render_manifest.json").read_text())
check_archive(root/"originals.zip",257599844,"d09cb6a4328bc62d64eb9fe819efef105d0567a7e1ab20f241e0f5361e84be83")
check_archive(root/"renders.zip",27039585,"fd267307c36e3887de31a1856cee0e213d3467ff6a29ffdc585372c10859cced")
pages = 0
with zipfile.ZipFile(root/"originals.zip") as z:
    assert len(rows)==6
    assert set(z.namelist())=={r["id"]+".pdf" for r in rows}
    for r in rows:
        name=r["id"]+".pdf"
        raw=z.read(name)
        assert len(raw)==r["bytes"] and hashlib.sha256(raw).hexdigest()==r["sha256"], name
        target=root/name
        target.write_bytes(raw)
        info=subprocess.check_output(["pdfinfo",str(target)],text=True)
        count=int(re.search(r"^Pages:\s+(\d+)",info,re.M).group(1))
        assert count==r["pages"], (name,count,r["pages"])
        pages+=count
        print("PDF exact SHA256 and page count PASS",name,count)
        target.unlink()
assert pages==1499
with zipfile.ZipFile(root/"renders.zip") as z:
    assert len(images)==39
    for r in images:
        raw=z.read(r["archive_member"])
        assert len(raw)==r["bytes"] and hashlib.sha256(raw).hexdigest()==r["sha256"],r["archive_member"]
        print("historical image exact bytes PASS",r["archive_member"])
print("PASS: published anonymous GitHub restore; six PDFs / 1499 pages, 39 images")
