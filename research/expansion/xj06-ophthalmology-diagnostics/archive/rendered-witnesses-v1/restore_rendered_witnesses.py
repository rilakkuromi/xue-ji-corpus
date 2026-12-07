#!/usr/bin/env python3
"""Reassemble exact historical rendered witness ZIP from immutable Git blobs."""
import argparse, hashlib, json, pathlib, zipfile

HERE = pathlib.Path(__file__).resolve().parent
M = json.loads((HERE / "chunks.json").read_text(encoding="utf-8"))
EXPECTED = json.loads((HERE / M["source_manifest"]).read_text(encoding="utf-8"))
def verify_zip(p):
    with p.open("rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest() == M["sha256"], "ZIP SHA256"
    assert p.stat().st_size == M["bytes"], "ZIP size"
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None, "ZIP CRC"
        assert len(EXPECTED) == M["member_count"] == 39
        assert set(z.namelist()) == {"manifest.json"} | {x["archive_member"] for x in EXPECTED}
        assert json.loads(z.read("manifest.json")) == EXPECTED, "member manifest differs"
        for row in EXPECTED:
            b=z.read(row["archive_member"])
            assert len(b)==row["bytes"] and hashlib.sha256(b).hexdigest()==row["sha256"],row["name"]
    print("PASS: exact ZIP SHA256, CRC, and all 39 historical image member hashes", flush=True)
def main():
    a=argparse.ArgumentParser()
    a.add_argument("--out",type=pathlib.Path,required=True)
    a.add_argument("--verify-existing",action="store_true")
    args=a.parse_args()
    p=args.out
    p.parent.mkdir(parents=True,exist_ok=True)
    if not args.verify_existing:
        with p.open("wb") as out:
            for row in M["chunks"]:
                b=(HERE/row["name"]).read_bytes()
                assert len(b)==row["bytes"] and hashlib.sha256(b).hexdigest()==row["sha256"],row["name"]
                assert hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()==row["git_blob_sha"],row["name"]
                out.write(b)
        print("PASS: all 26 exact Git blob chunks", flush=True)
    verify_zip(p)
if __name__ == "__main__":
    main()
