#!/usr/bin/env python3
"""Validate fourth context review overlay against immutable sources and previous reviews."""
import runpy
from pathlib import Path
from collections import Counter

g = runpy.run_path(str(Path(__file__).resolve().parent / "validate_context_batch03.py"))
load, file_blob, verify, data, original, src = (g[k] for k in ("load","file_blob","verify","data","original","src"))
prior = g["prior"] + g["doc"]["rows"]
ids = {r["case_id"] for r in prior}
assert len(ids) == len(prior) == 92
todo = [r for r in original if r["case_id"] not in ids]
assert len(todo) == 152 and sum(len(r["mentions"]) for r in todo) == 426
doc = load("context_review_batch04_v0_3.json")
assert doc["baseline"] == data["baseline"]
assert doc["source_blob"] == data["source_blob"]
assert doc["candidate_blob"] == file_blob("missing_field_literal_candidates_v0_3.jsonl")
assert [r["case_id"] for r in doc["rows"]] == [r["case_id"] for r in todo[:12]]
known = {t["traditional_attested"] for t in data["ancient_terms"]}
maps = {m["id"] for m in data["mappings"]}
seen = {n["quote"] for r in prior for n in r.get("new_candidates",r.get("candidates",[])) if n["status"] == "model_draft_unmapped" and n.get("candidate_kind") != "temporal_attribute_only"}
assert len(seen) == 177
dispositions, assertions, phases = Counter(), Counter(), Counter()
new_count = old_count = count = 0
for row, old in zip(doc["rows"], todo):
    assert row["case_source_spans"] == old["source_spans"]
    assert row["clinical_use_eligible"] is False
    assert row["review_status"] == "model_full_case_context_review_pending_expert"
    body = "".join(src[s["source_id"]][s["start"]:s["end_exclusive"]] for s in old["source_spans"])
    assert len(row["mentions"]) == len(old["mentions"])
    for j, (m, orig) in enumerate(zip(row["mentions"],old["mentions"])):
        assert m["mention_index"] == j
        assert all(m[k] == orig[k] for k in ("term","source_spans","mapping_candidates"))
        assert verify(m["source_spans"],old["source_spans"]) == m["term"]
        assert m["basis"] in body and m["term"] in m["basis"]
        assert set(m["mapping_candidates"]) <= maps
        assert m["subject"] == "case_patient" and m["default_retrieval"] is False
        assert m["phase"] in ("pre_intervention","during_intervention","post_intervention")
        if m["disposition"] == "nested_duplicate":
            p = m["related_mention_index"]
            assert 0 <= p < j
            assert verify(m["source_spans"],row["mentions"][p]["source_spans"]) == m["term"]
            assert m["assertion"] == "present"
        elif m["disposition"] == "outcome_followup":
            assert m["assertion"] == "improved"
            assert m["basis"] == "熱止癢退" and m["term"] == "癢"
            assert m["phase"] == "post_intervention" and m["assertion_scope"]
        else:
            assert m["disposition"] == "independent" and m["assertion"] == "present"
        dispositions[m["disposition"]] += 1
        assertions[m["assertion"]] += 1
        phases[m["phase"]] += 1
    for n in row["new_candidates"]:
        assert verify(n["source_spans"],old["source_spans"]) == n["quote"]
        assert n["quote"] not in known
        assert n["seen_in_prior_overlay"] == (n["quote"] in seen)
        old_count += n["quote"] in seen
        new_count += n["quote"] not in seen
        seen.add(n["quote"])
        assert n["status"] == "model_draft_unmapped"
        assert n["candidate_kind"] == "symptom_or_sign_expression"
        assert n["subject"] == "case_patient"
        assert n["assertion"] in ("present","uncertain_semantic_scope")
        assert n["phase"] in ("pre_intervention","during_intervention","post_intervention")
        assert all(n[k] is False for k in ("default_retrieval","research_candidate","clinical_use_eligible"))
        count += 1
s = doc["summary"]
assert len(doc["rows"]) == s["cases"] == 12
assert sum(dispositions.values()) == s["original_mentions"] == 41
assert dict(dispositions) == s["dispositions"] == {"independent":37,"nested_duplicate":3,"outcome_followup":1}
assert dict(assertions) == s["assertions"] == {"present":40,"improved":1}
assert dict(phases) == s["phases"]
assert count == s["selected_unmapped_occurrences"] == 54
assert new_count == s["new_distinct_descriptive_quotes"] == 48
assert old_count == s["previously_seen_occurrences"] == 6
assert len(seen) == s["cumulative_distinct_descriptive_quotes"] == 225
assert s["cumulative_reviewed_cases"] == 104 and s["cumulative_reviewed_original_mentions"] == 180
assert s["remaining_cases"] == 140 and s["remaining_original_mentions"] == 385
assert todo[12]["case_id"] == s["next_case_id"] == "XJ-LYJY-C-V1-P113"
assert len(maps) == 109 and len(data["concepts"]) == 104
print("KE01 context batch04 OK: 12 cases, 41 mentions, 3 nested duplicates, 1 improved outcome, 48 new distinct strings; zero admissions",flush=True)
