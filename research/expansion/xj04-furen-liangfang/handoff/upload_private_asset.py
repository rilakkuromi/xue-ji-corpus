#!/usr/bin/env python3
"""Transfer the exact XJ-04 historical image archive to a verified PRIVATE GitHub repo."""
import argparse
import hashlib
import json
import pathlib
import subprocess
import tempfile
from zipfile import ZipFile

EXPECTED_NAME = "xj04-visual-evidence-20261207.zip"
EXPECTED_SIZE = 47860790
EXPECTED_SHA = "46b807742a37095daa62f9813aace925089b9870a679238a54bdc0d3ab2f7b08"
MANIFEST_SHA = "23329670a3353506453546b1bd08b73003d4a7fbcfbe01a4e6f9d08dfc507102"
TAG = "xj04-exact-evidence-20261208-v1"
DEFAULT_REPO = "rilakkuromi/xue-ji-corpus-assets"

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def verify(p):
    if p.name != EXPECTED_NAME or p.stat().st_size != EXPECTED_SIZE or sha(p) != EXPECTED_SHA:
        raise ValueError("Exact archive size/name/hash mismatch")
    with ZipFile(p) as z:
        if z.testzip() is not None:
            raise ValueError("CRC failure")
        raw = z.read("manifest.json")
        if hashlib.sha256(raw).hexdigest() != MANIFEST_SHA:
            raise ValueError("Image manifest mismatch")
        rows = json.loads(raw)["files"]
        if len(rows) != 108 or len(z.namelist()) != 109 or set(z.namelist()) != {r["path"] for r in rows} | {"manifest.json"}:
            raise ValueError("Unexpected member set")
        for r in rows:
            with z.open(r["path"]) as f:
                if z.getinfo(r["path"]).file_size != r["bytes"] or hashlib.file_digest(f, "sha256").hexdigest() != r["sha256"]:
                    raise ValueError("Member mismatch " + r["path"])
    return {"name": p.name, "bytes": EXPECTED_SIZE, "sha256": EXPECTED_SHA, "image_members": 108, "manifest_sha256": MANIFEST_SHA}

def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)

def require_private(repo):
    info = json.loads(gh("repo", "view", repo, "--json", "nameWithOwner,visibility"))
    if info["nameWithOwner"].lower() != repo.lower() or info["visibility"] != "PRIVATE":
        raise ValueError("Refusing upload: destination is not the authorized private asset repository")

def upload(p, repo):
    proof = verify(p)
    require_private(repo)
    exists = subprocess.run(["gh", "release", "view", TAG, "--repo", repo], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if exists.returncode == 0:
        raise ValueError("Release already exists; inspect and verify instead of overwriting")
    subprocess.run(["gh", "release", "create", TAG, "--repo", repo, "--draft", "--title", "XJ04 exact historical research evidence", "--notes", "Restricted research transfer; exact original archive, 108 historical images. Retain source provenance. Do not make this asset repository public."], check=True)
    subprocess.run(["gh", "release", "upload", TAG, str(p), "--repo", repo], check=True)
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["gh", "release", "download", TAG, "--repo", repo, "--pattern", p.name, "--dir", td], check=True)
        verify(pathlib.Path(td)/p.name)
    require_private(repo)
    subprocess.run(["gh", "release", "edit", TAG, "--repo", repo, "--draft=false"], check=True)
    meta = json.loads(gh("release", "view", TAG, "--repo", repo, "--json", "url,isDraft,assets,tagName"))
    if meta["isDraft"] or len(meta["assets"]) != 1 or meta["assets"][0]["name"] != p.name or meta["assets"][0]["size"] != EXPECTED_SIZE:
        raise ValueError("Release metadata mismatch")
    return dict(proof, repository=repo, release=meta, remote_readback="PASS", public_visibility=False)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=pathlib.Path)
    parser.add_argument("--repo", default=DEFAULT_REPO)
    parser.add_argument("--upload", action="store_true", help="Explicitly execute upload to the project private repo.")
    args = parser.parse_args()
    if args.repo != DEFAULT_REPO:
        raise ValueError("Repository must be coordinated project private asset repository")
    result = upload(args.archive, args.repo) if args.upload else dict(verify(args.archive), preflight_only=True)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
