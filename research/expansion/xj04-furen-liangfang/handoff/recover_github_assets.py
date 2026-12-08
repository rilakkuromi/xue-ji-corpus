#!/usr/bin/env python3
"""Restore XJ-04 from registered GitHub releases only, then verify exact bytes."""
import argparse
import hashlib
import json
import pathlib
import subprocess
import sys
from zipfile import ZipFile

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def require(p, row):
    if p.stat().st_size != row["bytes"] or digest(p) != row["sha256"]:
        raise ValueError("byte mismatch: " + p.name)

def download(row, out):
    target = out / row["name"]
    if not target.exists():
        # gh uses the caller's own authorized GitHub identity; no token embedded.
        subprocess.run(["gh", "release", "download", row["release_tag"], "--repo", row["repo"], "--pattern", row["name"], "--dir", str(out)], check=True)
    require(target, row)
    if target.suffix == ".zip":
        with ZipFile(target) as z:
            if z.testzip() is not None:
                raise ValueError("invalid ZIP: " + target.name)
    print("PASS GitHub-only recovery", target.name, row["bytes"], row["sha256"], flush=True)
    return target

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipt", type=pathlib.Path, required=True)
    parser.add_argument("--output-dir", type=pathlib.Path, required=True)
    parser.add_argument("--allow-partial", action="store_true", help="Audit the verified subset only; never claim final acceptance.")
    args = parser.parse_args()
    data = json.loads(args.receipt.read_text())
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for row in data["assets"]:
        download(row, args.output_dir)
    if data["missing"]:
        print("NOT_FINAL: missing GitHub asset(s):", [r["name"] for r in data["missing"]], flush=True)
        return 0 if args.allow_partial else 2
    if len(data["assets"]) != data["required_asset_count"]:
        return 2
    print("PASS: all registered GitHub assets recovered; run verify_transfer.py for member checks.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
