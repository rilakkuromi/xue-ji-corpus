#!/usr/bin/env python3
"""Recover verified GitHub Release PDF originals using the pinned manifest.
No previous workspace, ChatGPT Library, or account-specific path is required.
Only runs on explicit invocation; downloaded PDFs remain outside Git by default.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def verify(path, row):
    return path.is_file() and path.stat().st_size == row["bytes"] and digest(path) == row["sha256"]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--id", action="append", help="Select source ID; omit to retrieve all three")
    args = parser.parse_args()
    rows = json.loads(Path(__file__).with_name("external_originals.json").read_text(encoding="utf-8"))["originals"]
    if args.id:
        missing = set(args.id) - {r["id"] for r in rows}
        if missing:
            parser.error("Unknown source ID: " + ", ".join(sorted(missing)))
        rows = [r for r in rows if r["id"] in args.id]
    args.output.mkdir(parents=True, exist_ok=True)
    for row in rows:
        dest = args.output / row["name"]
        if verify(dest, row):
            print(row["id"], "verified existing")
            continue
        if dest.exists():
            raise SystemExit("Existing file differs; move it before recovery: " + str(dest))
        temp = dest.with_suffix(dest.suffix + ".part")
        # Use the receiving account's own GitHub authorization, not owner credentials.
        # gh is already used by the independent recovery workflow.
        with TemporaryDirectory() as work:
            subprocess.run(["gh", "release", "download", "xj05-originals-20261207-v1", "--repo", "rilakkuromi/xue-ji-corpus", "--pattern", row["name"], "--dir", work], check=True)
            import shutil
            shutil.copyfile(Path(work) / row["name"], temp)
        if not verify(temp, row):
            raise SystemExit("Source size/hash mismatch; preserve .part for investigation: " + str(temp))
        temp.replace(dest)
        print(row["id"], "verified", dest)

if __name__ == "__main__":
    main()
