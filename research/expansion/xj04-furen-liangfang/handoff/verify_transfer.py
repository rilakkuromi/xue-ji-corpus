#!/usr/bin/env python3
"""Verify XJ-04 transfer bytes without original execution context (Python stdlib only)."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
from zipfile import ZipFile

EXPECTED = {
    "xj04-cadal-originals.zip": (16162447, "b8f410a026d330fab94d8b51638a002b7cc31fa42bc1bfdbc94f2776f311bf60"),
    "NCL-06248-0001.pdf": (172033050, "33d9b02a16cea623c377eb7a584d4d1deaa3b19eb0bfb5ee6c56b73176e5e83c"),
    "xj04-debian-trixie-decoder.zip": (966447, "1e2194983cf5658b4b3bd0ddd2a634a88067b1806172930951b25e9e56510409"),
    "xj04-visual-evidence-20261207.zip": (47860790, "46b807742a37095daa62f9813aace925089b9870a679238a54bdc0d3ab2f7b08"),
    "xj04-handoff-remote-inventory.zip": (6255, "366b4018d7c95bb22a99a574561b4c09d5d3cd7a6c1fccb3f2c7aad10d1c646d"),
}
CADAL = {
    "CADAL06040570.djvu": (2821023, "1cc90d11649109df2396eba59d42242750bec79c09783e0f7cd5d2d488ac6588"),
    "CADAL06040571.djvu": (3940469, "15f7558f1e54adcf2f8df4484c6d93458d393036b26c4ea3e4672049d0fdf38f"),
    "CADAL06040572.djvu": (3992031, "f60a6423424d66466c9feeb0523c6cef089790779db5d5fc2945547343142185"),
    "CADAL06040573.djvu": (5408454, "d681775c0314b523a46cd0737262d2d3d78da18abd820b2d7601afd14fc1972d"),
}
IMAGE_INDEX = "3605cfc4f1eb88a2d866b5230c6f52f70147797c5df8c089e951ae6e4b51f8b4"
IMAGE_MANIFEST = "23329670a3353506453546b1bd08b73003d4a7fbcfbe01a4e6f9d08dfc507102"
AUDIT_JSON = "5b01d586cb53a8b982bce3018c08c18020d66ff0eb332071e4970a8bc6095230"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(stream):
    h = hashlib.sha256()
    size = 0
    for b in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(b)
        size += len(b)
    return size, h.hexdigest()


def check_stream(stream, expected, label):
    actual = digest(stream)
    require(actual == expected, f"Mismatch: {label}: {actual}")
    return {"bytes": actual[0], "sha256": actual[1]}


def verify(root):
    checked = {}
    for name, pair in EXPECTED.items():
        with (root / name).open("rb") as f:
            checked[name] = check_stream(f, pair, name)
    with ZipFile(root / "xj04-cadal-originals.zip") as z:
        require(z.testzip() is None, "CADAL ZIP CRC failure")
        require(len(z.namelist()) == len(CADAL) and set(z.namelist()) == set(CADAL), "CADAL member set")
        for name, pair in CADAL.items():
            with z.open(name) as f:
                check_stream(f, pair, name)
    with (root / "NCL-06248-0001.pdf").open("rb") as f:
        require(f.read(5) == b"%PDF-", "NCL PDF signature")
    with ZipFile(root / "xj04-debian-trixie-decoder.zip") as z:
        require(z.testzip() is None, "Decoder ZIP CRC failure")
        lines = z.read("SHA256SUMS").decode().splitlines()
        require(len(lines) == 3, "Decoder package count")
        for line in lines:
            h, name = line.split(None, 1)
            with z.open(name) as f:
                require(digest(f)[1] == h, f"Decoder package mismatch: {name}")
    with ZipFile(root / "xj04-visual-evidence-20261207.zip") as z:
        require(z.testzip() is None, "Evidence ZIP CRC failure")
        raw = z.read("manifest.json")
        require(hashlib.sha256(raw).hexdigest() == IMAGE_MANIFEST, "Image manifest mismatch")
        manifest = json.loads(raw)
        rows = manifest["files"]
        require(len(rows) == 108 and len({r['path'] for r in rows}) == 108, "Evidence manifest count")
        require(len(z.namelist()) == 109 and set(z.namelist()) == {r['path'] for r in rows} | {"manifest.json"}, "Evidence ZIP member set")
        cadal = {}
        for row in rows:
            with z.open(row["path"]) as f:
                check_stream(f, (row["bytes"], row["sha256"]), row["path"])
            if row["path"].startswith(("06040570/", "06040571/", "06040572/", "06040573/")):
                cadal[row["path"]] = row["sha256"]
        canonical = ''.join(f'{name}\t{cadal[name]}\n' for name in sorted(cadal)).encode()
        require(len(cadal) == 100 and hashlib.sha256(canonical).hexdigest() == IMAGE_INDEX, "CADAL evidence index mismatch")
    with ZipFile(root / "xj04-handoff-remote-inventory.zip") as z:
        require(z.testzip() is None and z.namelist() == ["xj04-remote-inventory.json"], "Audit ZIP structure")
        raw = z.read("xj04-remote-inventory.json")
        require(hashlib.sha256(raw).hexdigest() == AUDIT_JSON, "Original audit JSON hash mismatch")
        inv = json.loads(raw)
        require(len(inv["files"]) == 73 and inv["checks"]["file_count"] == 73, "Audit inventory count")
    return {"result": "PASS", "packages": checked, "cadal_originals": 4, "decoder_packages": 3, "evidence_images": 108, "cadal_evidence_images": 100, "audit_inventory_files": 73, "scope": "Byte integrity only; destination access and scholarly acceptance are separate gates"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("asset_directory", type=Path)
    args = p.parse_args()
    try:
        print(json.dumps(verify(args.asset_directory), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, RuntimeError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
