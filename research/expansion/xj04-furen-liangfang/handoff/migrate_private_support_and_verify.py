#!/usr/bin/env python3
"""Sender-side exact draft migration, then independent GitHub-only restoration.
Requires an already authorized gh CLI identity with source draft access and
write access to the private assets repo. No secrets in arguments or files.
Never publishes to the public source repo, deletes, or overwrites assets.
"""
import argparse
import hashlib
import json
import pathlib
import subprocess
import tempfile
from zipfile import ZipFile
from verify_transfer import EXPECTED, verify

SOURCE = "rilakkuromi/xue-ji-corpus"
DEST = "rilakkuromi/xue-ji-corpus-assets"
SOURCE_TAG = "xj04-transfer-20261208-v1"
DEST_TAG = "xj04-exact-support-20261211-v1"
DEST_TARGET = "625c442feb96e157fe68d9a2f7484e450520c318"
EVIDENCE_TAG = "xj04-exact-evidence-20261211-v1"
SHARED_TAG = "xj01-exact-originals-20261208-v1"
DRAFT_NAMES = ("xj04-cadal-originals.zip", "xj04-debian-trixie-decoder.zip",
               "xj04-handoff-remote-inventory.zip")
EVIDENCE = "xj04-visual-evidence-20261207.zip"
NCL = "NCL-06248-0001.pdf"

def gh(*args):
    return subprocess.check_output(["gh", *args], text=True).strip()

def run(*args):
    subprocess.run(["gh", *args], check=True)

def checked(p):
    with p.open("rb") as stream:
        pair = (p.stat().st_size, hashlib.file_digest(stream, "sha256").hexdigest())
    if pair != EXPECTED[p.name]:
        raise ValueError("Exact-byte mismatch: " + p.name)
    if p.suffix == ".zip":
        with ZipFile(p) as z:
            if z.testzip() is not None:
                raise ValueError("CRC mismatch: " + p.name)
    return p

def download(repo, tag, name, out):
    out.mkdir(parents=True, exist_ok=True)
    p = out / name
    if p.exists():
        raise FileExistsError(p)
    run("release", "download", tag, "--repo", repo, "--pattern", name, "--dir", str(out))
    return checked(p)

def release(repo, tag):
    return json.loads(gh("release", "view", tag, "--repo", repo,
                         "--json", "isDraft,tagName,assets,url"))

def private():
    meta = json.loads(gh("repo", "view", DEST, "--json", "visibility,nameWithOwner"))
    if meta != {"visibility":"PRIVATE","nameWithOwner":DEST}:
        raise RuntimeError("Refusing destination: not exact private repository")

def migrate(staging):
    private()
    source = release(SOURCE, SOURCE_TAG)
    if not source["isDraft"]:
        raise RuntimeError("Source unexpectedly not draft; stop")
    for name in DRAFT_NAMES:
        download(SOURCE, SOURCE_TAG, name, staging)
    # Check list first; an authorization error must not be treated as absence.
    tags = gh("api", "--paginate", f"repos/{DEST}/releases", "--jq", ".[].tag_name").splitlines()
    if DEST_TAG not in tags:
        run("release", "create", DEST_TAG, "--repo", DEST, "--target", DEST_TARGET,
            "--title", "XJ-04 exact supporting assets", "--notes",
            "Restricted research assets. Private repository only. Original exact bytes.")
    meta = release(DEST, DEST_TAG)
    if meta["isDraft"]:
        raise RuntimeError("Destination release is draft; stop")
    present = {x["name"] for x in meta["assets"]}
    with tempfile.TemporaryDirectory(prefix="xj04-existing-") as t:
        for name in DRAFT_NAMES:
            if name in present:
                download(DEST, DEST_TAG, name, pathlib.Path(t))
            else:
                private()
                # No --clobber: same name conflicts stop.
                run("release", "upload", DEST_TAG, str(staging / name), "--repo", DEST)

def restore(out):
    private()
    for name in DRAFT_NAMES:
        download(DEST, DEST_TAG, name, out)
    download(DEST, EVIDENCE_TAG, EVIDENCE, out)
    download(SOURCE, SHARED_TAG, NCL, out)
    result = verify(out)
    result["source_draft_dependency"] = False
    result["private_support_release"] = release(DEST, DEST_TAG)["url"]
    result["private_evidence_release"] = release(DEST, EVIDENCE_TAG)["url"]
    result["scope"] = "GitHub-only full exact recovery in current authorized identity; recipient identity and original device clearance remain separate."
    return result

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mode", choices=("migrate-and-verify", "verify-only"), required=True)
    p.add_argument("--receipt", type=pathlib.Path, required=True)
    args = p.parse_args()
    if args.receipt.exists():
        raise FileExistsError(args.receipt)
    with tempfile.TemporaryDirectory(prefix="xj04-exact-") as t:
        root = pathlib.Path(t)
        if args.mode == "migrate-and-verify":
            migrate(root / "source")
        result = restore(root / "fresh")
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    args.receipt.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
