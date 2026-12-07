#!/usr/bin/env python3
"""Verify XJ-02-SCAN repository files, evidence references, and optional exact ZIP copies."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(text):
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_file(path, entry):
    require(path.stat().st_size == entry["bytes"], f"Length mismatch: {path}")
    with path.open("rb") as stream:
        require(hashlib.file_digest(stream, "sha256").hexdigest() == entry["sha256"],
                f"SHA-256 mismatch: {path}")


def mapped_paths(data):
    if isinstance(data, list):
        for value in data:
            yield from mapped_paths(value)
    if isinstance(data, dict):
        if "relative_path" in data:
            yield data
        for value in data.values():
            yield from mapped_paths(value)


def check_bundle(path, bundle, entries):
    check_file(path, bundle)
    with ZipFile(path) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)), f"Duplicate archive members: {path}")
        require(archive.testzip() is None, f"ZIP CRC failure: {path}")
        listed = set(json.loads(archive.read("archive_inventory.json"))["included_manifest_paths"])
        require(listed == set(names) & entries.keys(), f"Manifest path set mismatch: {path}")
        require(len(listed) == bundle["manifest_members"], f"Report count mismatch: {path}")
        for name in sorted(listed):
            entry = entries[name]
            require(archive.getinfo(name).file_size == entry["bytes"], f"Length mismatch: {name}")
            with archive.open(name) as stream:
                require(hashlib.file_digest(stream, "sha256").hexdigest() == entry["sha256"],
                        f"SHA-256 mismatch: {name}")
    return len(listed)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--full-zip", type=Path)
    cli.add_argument("--priority-zip", type=Path)
    args = cli.parse_args()

    assets = load_json(ROOT / "ASSETS.json")
    rows = read_jsonl((ROOT / "manifests/image_manifest.jsonl").read_text(encoding="utf-8"))
    entries = {row["relative_path"]: row for row in rows}
    require(len(entries) == len(rows) == 269, "Expected 269 unique archive paths")
    require(Counter(row["source_id"] for row in rows) == {
        "CADAL06040559": 156, "KYOTO-RB00005117": 58, "NCL-06248-0015": 55,
    }, "Unexpected witness coverage")
    public_paths = {name for name in entries if name.startswith(tuple(assets["repository_prefixes"]))}
    actual_paths = {p.relative_to(ROOT).as_posix() for dirname in ("pages", "sources")
                    for p in (ROOT / dirname).rglob("*") if p.is_file()}
    require(actual_paths == public_paths, "Repository file set differs from registered bytes")
    for name in sorted(public_paths):
        check_file(ROOT / name, entries[name])

    case_map = load_json(ROOT / "manifests/priority_page_mapping.json")
    figure_map = load_json(ROOT / "manifests/figure_page_mapping.json")
    require(len(case_map["cases"]) == 11 and len(figure_map["figures"]) == 13, "Mapping counts differ")
    require(len(figure_map["figure_and_layout_search"]) == 7, "Layout checks differ")
    def verify_reference(row):
        entry = entries[row["relative_path"]]
        require(entry["sha256"] == row["sha256"] and entry["source_id"] == row["source_id"],
                f"Broken reference: {row['relative_path']}")

    mapped = list(mapped_paths([case_map, figure_map]))
    for row in mapped:
        verify_reference(row)
    corrections = load_json(ROOT / "migration/evidence_digest_corrections.json")
    corrections_by_key = {(row["batch"], row["key"]): row for row in corrections}
    require(len(corrections_by_key) == len(corrections), "Duplicate evidence digest correction")
    applied = set()
    evidence_count = 0
    for batch, expected_count in (("batch03", 22), ("batch04", 12)):
        evidence = read_jsonl((ROOT / "migration" / f"{batch}_image_evidence.jsonl").read_text())
        require(len(evidence) == expected_count, f"Evidence count differs: {batch}")
        for row in evidence:
            key = batch, row["key"]
            if key in corrections_by_key:
                correction = corrections_by_key[key]
                require(correction["relative_path"] == row["relative_path"]
                        and correction["old_sha256_field"] == row["sha256"],
                        f"Historical citation changed: {key}")
                row = row | {"sha256": correction["verified_sha256"]}
                applied.add(key)
            verify_reference(row)
            evidence_count += 1
    require(applied == corrections_by_key.keys(), "Unused evidence digest correction")

    reports = {}
    for key, path in (("full", args.full_zip), ("priority", args.priority_zip)):
        if path:
            reports[key] = check_bundle(path, assets["packages"][key], entries)
            if key == "priority":
                with ZipFile(path) as archive:
                    require({r["relative_path"] for r in mapped} <= set(archive.namelist()),
                            "Priority bundle lacks mapped evidence")

    print(json.dumps({"repository_sha256_pass": len(public_paths),
                      "indexed_assets": len(entries), "mapped_references": len(mapped),
                      "main_research_reference_sha256_pass": evidence_count,
                      "historical_digest_corrections_applied": len(applied),
                      "zip_member_sha256_pass": reports}, ensure_ascii=False))


if __name__ == "__main__":
    main()
