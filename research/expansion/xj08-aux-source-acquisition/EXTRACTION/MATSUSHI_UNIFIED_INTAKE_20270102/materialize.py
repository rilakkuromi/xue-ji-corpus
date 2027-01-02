#!/usr/bin/env python3
"""Materialize the AUX source-level intake from immutable local git objects.
No network, no changes to worktree, no clinical or independent-case approval.
Fetch the recorded refs beforehand if the local clone is shallow.
"""
import argparse, json, pathlib, subprocess, sys
from functools import lru_cache
root = pathlib.Path(__file__).resolve().parent

def jsonl(path):
    return [json.loads(s) for s in path.read_text(encoding="utf-8").splitlines() if s.strip()]

def dump(rows, dest):
    with dest.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", required=True, help="local corpus Git checkout with required immutable refs")
    ap.add_argument("--output", type=pathlib.Path, help="new directory for materialized source records")
    ap.add_argument("--validate-only", action="store_true")
    args = ap.parse_args()
    if not args.validate_only and not args.output:
        ap.error("provide --output or --validate-only")
    m = json.loads((root / "MANIFEST.json").read_text(encoding="utf-8"))
    @lru_cache(maxsize=None)
    def file_at(ref, path, blob):
        spec = ref + ":" + path
        cmd = ["git", "-C", args.repo]
        actual = subprocess.check_output(cmd + ["rev-parse", spec], text=True).strip()
        if actual != blob:
            raise ValueError(f"Blob mismatch {spec}: {actual} != {blob}")
        text = subprocess.check_output(cmd + ["show", spec]).decode("utf-8")
        return text.splitlines()
    def source_row(ref):
        lines = file_at(ref["ref"], ref["path"], ref["blob"])
        return json.loads(lines[ref["line"] - 1])
    for group in ("freeze_files", "evidence_files", "frozen_1523_files"):
        for f in m[group]:
            lines = file_at(f["ref"], f["path"], f["blob"])
            if sum(bool(s.strip()) for s in lines) != f["rows"]:
                raise ValueError("Line count mismatch: " + f["path"])
    frozen = [r for f in sorted(root.glob("FROZEN_*.jsonl")) for r in jsonl(f)]
    evidence = [r for f in sorted(root.glob("EVIDENCE_*.jsonl")) for r in jsonl(f)]
    e_map = {r["evidence_id"]: r for r in evidence}
    if len(e_map) != 398 or len(evidence) != 398 or len(frozen) != 331 or len({r["frozen_id"] for r in frozen}) != 331:
        raise ValueError("Intake row count or unique ID mismatch")
    assert len({(r["source"]["ref"],r["source"]["path"],r["source"]["line"]) for r in evidence}) == 398
    evidence_full = {r["evidence_id"]: {**r, "source_record": source_row(r["source"])} for r in evidence}
    result = []
    for row in frozen:
        original = source_row(row["frozen_source"])
        if original["id"] != row["frozen_id"]:
            raise ValueError("Frozen ID mismatch: " + row["frozen_id"])
        source_evidence = []
        for key in row["evidence_ids"]:
            ev = evidence_full[key]
            if row["frozen_id"] not in ev["subject_frozen_ids"]:
                raise ValueError("Subject mismatch: " + key)
            source_evidence.append(ev)
        assert source_evidence
        result.append({**row, "frozen_record": original, "source_evidence": source_evidence})
    separate = [evidence_full[r["evidence_id"]] for r in jsonl(root / "SEPARATE_SOURCE_POINTERS.jsonl")]
    assert len(separate) == 25
    queue = jsonl(root / "REVIEW_QUEUE.jsonl")
    assert len(queue) == 55 and all(k in e_map for r in queue for k in r["evidence_ids"])
    if not args.validate_only:
        args.output.mkdir(parents=True, exist_ok=False)
        dump(result, args.output / "FROZEN_WITH_EVIDENCE.jsonl")
        dump(separate, args.output / "SEPARATE_SOURCE_RECORDS.jsonl")
        dump(queue, args.output / "REVIEW_QUEUE.jsonl")
    print(json.dumps({"frozen_records": len(result), "evidence_rows": len(evidence), "separate_source_records": len(separate), "review_queue": len(queue), "acceptance": "pending", "confirmed_new_independent_cases": 0}, ensure_ascii=False))

if __name__ == "__main__":
    main()
