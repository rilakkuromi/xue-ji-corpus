#!/usr/bin/env python3
"""Repository-only transfer acceptance. Read-only; no clinical/academic validation."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
P = Path(__file__).resolve().parent

def get(name):
    return json.loads((P / name).read_text(encoding="utf-8"))

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def load(row):
    ref, path = row["ref"], row["path"]
    raw = git("show", ref + ":" + path)
    assert raw and not raw.startswith(b"version https://git-lfs.github.com/spec/v1"), path
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\x00" + raw).hexdigest()
    expected = row.get("git_blob_sha") or row.get("expected_blob")
    if expected:
        assert blob == expected, (path, blob, expected)
    sha = hashlib.sha256(raw).hexdigest()
    if row.get("sha256"):
        assert sha == row["sha256"], path
    if "bytes" in row:
        assert len(raw) == row["bytes"], path
    if path.endswith(".json"):
        json.loads(raw)
    elif path.endswith(".jsonl"):
        for line in raw.splitlines():
            json.loads(line)
    return {"ref": ref, "path": path, "bytes": len(raw), "git_blob": blob, "sha256": sha}

a = get("asset_manifest_v2.json")
d = get("dependency_manifest_v2.json")
assert a["repository"] == d["repository"] == "rilakkuromi/xue-ji-corpus"
assert len(a["files"]) == 36
assert d["counts"]["mapping_cases"] == d["counts"]["case_coverage"] == 29
assert len(d["text_dependencies"]) == d["counts"]["pinned_text_dependencies"]
assert len(d["image_dependencies"]) == d["counts"]["image_and_crop_files"]
out = {"checkout": git("rev-parse", "HEAD").decode().strip(), "direct_assets": [], "text_dependencies": [], "image_dependencies": [], "errors": []}
for key, rows in (("direct_assets", a["files"]), ("text_dependencies", d["text_dependencies"]), ("image_dependencies", d["image_dependencies"])):
    for row in rows:
        try:
            x = load(row)
            if key == "direct_assets" and row["path"].startswith("knowledge_engineering/ke01_symptom_semantics/"):
                assert hashlib.sha256((ROOT / row["path"]).read_bytes()).hexdigest() == x["sha256"], row["path"]
            out[key].append(x)
        except Exception as e:
            out["errors"].append({"group": key, "path": row["path"], "ref": row["ref"], "error": str(e)})
assert json.loads((P / "task_state_v2.json").read_text())["metrics"]["active_mapping_records"]["done"] == 109
print("KE01_RESTORE_RESULT " + json.dumps(out, ensure_ascii=False, separators=(",", ":")), flush=True)
assert not out["errors"], out["errors"]
print("Repository-only byte recovery passed:", len(out["direct_assets"]), len(out["text_dependencies"]), len(out["image_dependencies"]))
