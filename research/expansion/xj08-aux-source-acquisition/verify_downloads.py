#!/usr/bin/env python3
"""Verify exact bytes of lawful source copies. Reads fixed evidence manifest; never uploads."""
import argparse
import hashlib
import json
import pathlib
import subprocess
import tempfile
import urllib.request

parser = argparse.ArgumentParser()
parser.add_argument("directory", type=pathlib.Path, help="destination directory")
parser.add_argument("--verify-1993-source", action="store_true", help="explicit retrieval of already public source copies; check terms first")
args = parser.parse_args()
args.directory.mkdir(parents=True, exist_ok=True)
manifest = json.loads(pathlib.Path(__file__).with_name("EVIDENCE_MANIFEST.json").read_text())
for row in manifest["exact_pdf_assets"]:
    if not row["id"].startswith("XJ08-") and not args.verify_1993_source:
        continue
    path = args.directory / (row["id"] + ".pdf")
    if path.exists():
        payload = path.read_bytes()
    else:
        req = urllib.request.Request(row["source_url"], headers={"User-Agent": "XJ08-source-verification/1.0 (bibliographic research)"})
        with urllib.request.urlopen(req, timeout=90) as response:
            payload = response.read(row["bytes"] + 1)
    actual = hashlib.sha256(payload).hexdigest()
    if len(payload) != row["bytes"] or actual != row["sha256"] or not payload.startswith(b"%PDF-"):
        raise ValueError("File failed byte-size, digest or signature check: " + str(path))
    with tempfile.NamedTemporaryFile(suffix=".pdf") as temp:
        temp.write(payload); temp.flush()
        pages = next(line for line in subprocess.check_output(["pdfinfo", temp.name], text=True).splitlines() if line.startswith("Pages:"))
    if int(pages.split(":", 1)[1]) != row["pages"]:
        raise ValueError("Unexpected PDF page count")
    if not path.exists():
        with path.open("xb") as out:
            out.write(payload)
    print(row["id"], row["pages"], len(payload), actual, "PASS")
