"""Rebuild both delivered reviewer HTML files from their fixed corpus sources."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

from work.old.build_lizhai_expert_review_24 import (
    MANIFEST_BLOB, SCAN, TRANSLATION, TRANSLATION_BLOB, gitblob, read, sha,
)

REPO = "rilakkuromi/xue-ji-corpus"
ROOT = Path(__file__).resolve().parent
INPUTS = (
    (SCAN, "research/scan_images/manifest.jsonl", MANIFEST_BLOB, "scan_manifest.jsonl"),
    (TRANSLATION, "research/vernacular_reading/pilot_24_v1.jsonl", TRANSLATION_BLOB, "pilot_24_v1.jsonl"),
)
OUTPUTS = {
    "lizhai_expert_review_10.html": "66a119f9aa8c0760f883fcdee65bce73c0932058f0826cc8650be7158c8e2ef7",
    "lizhai_expert_review_batch2_10.html": "1e7f2f07ec6d309a60f8789ab89f235d39eb514832072950f343b9f9a622f90f",
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", action="store_true", help="Run offline Chromium acceptance after rebuilding")
    args = parser.parse_args()
    env = dict(os.environ, PYTHONPATH=str(ROOT / "work"))
    for commit, path, blob, filename in INPUTS:
        target = ROOT / "work" / filename
        raw = target.read_bytes() if target.exists() else read(REPO, commit, path, None)
        if gitblob(raw) != blob:
            raise ValueError(f"Unexpected Git blob for {path}")
        target.write_bytes(raw)
    for batch in ("work", "work/batch2"):
        for stage in ("fetch_batch.py", "build_batch.py"):
            subprocess.run([sys.executable, f"{batch}/{stage}"], cwd=ROOT, env=env, check=True)
    for filename, expected in OUTPUTS.items():
        actual = sha((ROOT / filename).read_bytes())
        if actual != expected:
            raise ValueError(f"{filename}: SHA-256 {actual}, expected {expected}")
        print(f"Verified {filename} {actual}", flush=True)
    if args.browser:
        for batch in ("work", "work/batch2"):
            subprocess.run([sys.executable, f"{batch}/test_batch.py"], cwd=ROOT, env=env, check=True)

if __name__ == "__main__":
    main()
