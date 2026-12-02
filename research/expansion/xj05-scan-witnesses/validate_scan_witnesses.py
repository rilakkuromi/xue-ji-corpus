#!/usr/bin/env python3
"""Validate original-byte, physical-page, mapping and priority evidence manifests."""
import argparse
import hashlib
import json
import struct
from pathlib import Path
from subprocess import check_output
from zipfile import ZipFile


def load_jsonl(path):
    return [json.loads(row) for row in path.read_text().splitlines() if row]


def sha(data, method="sha256"):
    return hashlib.new(method, data).hexdigest()


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("Invalid PNG header")
    return list(struct.unpack(">II", data[16:24]))


def validate_parallel(root, parallel_original):
    witness = root / "parallel" / "ncl-06248-0003"
    if not (witness / "source.json").is_file():
        return 0
    source = json.loads((witness / "source.json").read_text())
    assets = load_jsonl(witness / "evidence_pages.jsonl")
    pages = {item["pdf_page_1"] for item in assets}
    assert len(pages) == len(assets)
    assert {source["edition_pages"]["opening_at_pdf_page_1"],
            source["edition_pages"]["colophon_at_pdf_page_1"]} <= pages
    for asset in assets:
        page = asset["pdf_page_1"]
        path = witness / f"{page}.png"
        assert 1 <= page <= source["pdf_pages"]
        assert (root / asset["path"]) == path
        data = path.read_bytes()
        assert len(data) == asset["bytes"] and sha(data) == asset["sha256"], path
        assert png_size(data) == asset["size_px"] and asset["source_sha256"] == source["sha256"], path
    readings = load_jsonl(witness / "parallel_readings.jsonl")
    assert {r["issue_id"] for r in readings} == {"MYZ-001", "MYZ-002", "MYZ-003", "MYZ-004"}
    for row in readings:
        assert row["ncl"]["source_id"] == source["source_id"]
        assert set(row["ncl"]["pdf_page_1"]) <= pages
    if parallel_original:
        original = parallel_original.read_bytes()
        assert original.startswith(b"%PDF-") and len(original) == source["bytes"]
        assert sha(original, "sha1") == source["sha1"] and sha(original) == source["sha256"]
    return len(assets)


def validate(root, local_renders, parallel_original=None):
    registry = json.loads((root / "source_register.json").read_text())
    sources = {r["id"]: r for r in registry["records"]}
    downloads = load_jsonl(root / "download_manifest.jsonl")
    originals = {}
    for row in downloads:
        source = sources[row["source_id"]]
        original = root / row["path"]
        data = original.read_bytes()
        assert data.startswith(b"AT&TFORM"), original
        assert len(data) == row["bytes"] == source["declared_bytes"], original
        assert sha(data, "sha1") == row["sha1"] == source["declared_sha1"], original
        assert sha(data) == row["sha256"], original
        assert int(check_output(["djvused", str(original), "-e", "n"])) == row["pages"] == source["declared_pages"], original
        originals[row["source_id"]] = row
    assert set(originals) == set(sources) and len(downloads) == len(sources)

    pages = load_jsonl(root / "page_manifest.jsonl")
    physical = {(r["source_id"], r["djvu_page_1"]): r for r in pages}
    assert len(physical) == len(pages)
    assert set(physical) == {(key, p) for key, doc in originals.items()
                             for p in range(1, doc["pages"] + 1)}
    for (key, page), row in physical.items():
        assert row["djvu_page_0"] == page - 1 and row["source_sha256"] == originals[key]["sha256"]
        if local_renders:
            img = (local_renders / row["local_render_path"]).read_bytes()
            assert sha(img) == row["render_sha256"] and png_size(img) == row["size_px"], row

    mapping = load_jsonl(root / "kanripo_page_mapping.jsonl")
    markers = {(r["collection_volume"], r["leaf"]): r for r in mapping}
    assert len(markers) == len(mapping)
    assert len({(r["source_id"], r["djvu_page_1"]) for r in mapping}) == len(mapping)
    for row in mapping:
        origin = physical[row["source_id"], row["djvu_page_1"]]
        assert row["collection_volume"] in sources[row["source_id"]]["collection_volumes"]
        assert row["work_volume"] == row["collection_volume"] - 19
        assert row["status"] in {"visually_verified", "provisional"}
        assert row["kanripo_ref"] == registry["kanripo_ref"]
        assert row["marker_line"] + 1 == row["line_start"] <= row["line_end"]
        assert row["render_sha256"] == origin["render_sha256"]

    priority = load_jsonl(root / "priority_scan_evidence.jsonl")
    with ZipFile(root / "priority_png.zip") as bundle:
        assert bundle.testzip() is None
        members = set()
        for row in priority:
            mapped = markers[row["collection_volume"], row["leaf"]]
            assert (row["source_id"], row["djvu_page_1"]) == (mapped["source_id"], mapped["djvu_page_1"])
            assert row["status"] == mapped["status"]
            for asset in row["images"]:
                img = bundle.read(asset["member"])
                members.add(asset["member"])
                assert sha(img) == asset["sha256"] and png_size(img) == asset["size_px"]
                if asset["role"] == "full_page":
                    assert asset["sha256"] == mapped["render_sha256"]
                else:
                    x, y, width, height = asset["crop_xywh_top_left"]
                    assert min(x, y) >= 0 and min(width, height) > 0
                    assert x + width <= mapped["size_px"][0] and y + height <= mapped["size_px"][1]
                    assert [width, height] == asset["size_px"]
        assert members == set(bundle.namelist())
    print(json.dumps({"originals": len(originals), "physical_pages": len(pages),
                      "mapping_rows": len(mapping),
                      "visually_verified": sum(r["status"] == "visually_verified" for r in mapping),
                      "priority_leaves": len(priority), "priority_pngs": len(members),
                      "parallel_priority_pngs": validate_parallel(root, parallel_original)}))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization to enable validation.")
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    args.add_argument("--local-renders", type=Path)
    args.add_argument("--parallel-original", type=Path)
    options = args.parse_args()
    validate(options.root, options.local_renders, options.parallel_original)
