"""Check the XJ-07 AUX handoff and optional local copies of registered assets."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile


DIRECTORY = Path(__file__).resolve().parent
REPO = DIRECTORY.parents[2]
HEX256 = re.compile(r"[0-9a-f]{64}")
HEX160 = re.compile(r"[0-9a-f]{40}")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(name):
    return json.loads((DIRECTORY / name).read_text(encoding="utf-8"))


def read_jsonl(name):
    return [
        json.loads(line)
        for line in (DIRECTORY / name).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def sha256(stream):
    return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_ledger(raw_dir):
    registry = read_json("ASSET_REGISTER.json")
    tasks = read_json("TASK_STATUS.json")
    migration = read_json("MIGRATION_LOG.json")
    require(all(doc["schema_version"] == 1 for doc in (registry, tasks, migration)), "schema")
    ids = [row["id"] for row in tasks["tasks"]]
    require(len(set(ids)) == len(ids), "duplicate task")
    require(all(row["status"] in tasks["status_vocabulary"] for row in tasks["tasks"]), "unknown task status")

    new = read_jsonl("jiajing_candidate_alignment.jsonl")
    old = read_jsonl("case_page_mapping.jsonl")
    ids = [row["candidate_id"] for row in new]
    require(ids == [row["candidate_id"] for row in old], "candidate IDs differ from Chengying baseline")
    require(len(set(ids)) == len(ids) == 22, "expected 22 unique candidates")
    raw = {row["id"]: row for row in registry["binary_assets"]}
    counts = {"both_ends_preliminary": 0, "end_only": 0, "pending": 0}
    for row in new:
        require(row["source_sha256"] == raw["loc-002"]["sha256"], "incorrect witness hash")
        points = [row["start"], row["end"]]
        presence = tuple(point is not None for point in points)
        status = {(True, True): "both_ends_preliminary", (False, True): "end_only", (False, False): "pending"}
        require(status.get(presence) == row["status"], row["candidate_id"])
        counts[row["status"]] += 1
        order = []
        for point in filter(None, points):
            require(1 <= point["pdf_page"] <= 37, "invalid source page")
            require(point["half"] in ("R", "L"), "invalid half")
            require(1 <= point["column_from_right"] <= 12, "invalid column")
            order.append((point["pdf_page"], point["half"] == "L", point["column_from_right"]))
        require(order == sorted(order), "end precedes start")
    print(f"Jiajing: {len(ids)} candidates {counts}")

    checked_local = 0
    for entry in registry["git_assets"]:
        require(HEX160.fullmatch(entry["git_blob_sha1"]), entry["path"])
        if entry["branch_role"] != "aux" or entry["path"].endswith("/HANDOFF.md"):
            continue
        path = REPO / entry["path"]
        require(path.is_file(), f"missing Git file {entry['path']}")
        content = path.read_bytes()
        header = f"blob {len(content)}\0".encode()
        require(hashlib.sha1(header + content).hexdigest() == entry["git_blob_sha1"], str(path))
        if "sha256" in entry:
            require(hashlib.sha256(content).hexdigest() == entry["sha256"], str(path))
        checked_local += 1
    print(f"Git: {checked_local} unchanged AUX blobs verified")

    require(len(raw) == len(registry["binary_assets"]), "duplicate asset ID")
    for entry in raw.values():
        require(HEX256.fullmatch(entry["sha256"]), entry["id"])
    if raw_dir is None:
        print("Raw files: skipped (no --raw-dir)")
        return True

    missing = []
    for entry in raw.values():
        path = raw_dir / entry["filename"]
        if not path.is_file():
            missing.append(entry["filename"])
            continue
        require(path.stat().st_size == entry["bytes"], f"size mismatch: {path}")
        with path.open("rb") as stream:
            require(sha256(stream) == entry["sha256"], f"SHA-256 mismatch: {path}")
        if "entries" in entry:
            with ZipFile(path) as archive:
                require(archive.testzip() is None, "ZIP CRC failure")
                require(set(archive.namelist()) == {item["name"] for item in entry["entries"]}, "ZIP file set")
                for item in entry["entries"]:
                    require(archive.getinfo(item["name"]).file_size == item["bytes"], item["name"])
                    with archive.open(item["name"]) as stream:
                        require(sha256(stream) == item["sha256"], item["name"])
    print(f"Raw files: {len(raw) - len(missing)}/{len(raw)} SHA-256 verified")
    if missing:
        print("Missing: " + ", ".join(missing), file=sys.stderr)
    return not missing


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path)
    options = parser.parse_args()
    try:
        return 0 if verify_ledger(options.raw_dir) else 1
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
