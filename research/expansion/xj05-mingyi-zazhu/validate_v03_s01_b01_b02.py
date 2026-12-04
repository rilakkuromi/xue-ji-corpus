"""Volume 3 batches 01–02: frozen source spans, coverage, overlays and shared outcome."""
import json
from pathlib import Path
p = Path(__file__).parent
def load(name):
    return [json.loads(s) for s in (p/name).read_text(encoding="utf-8").splitlines() if s.strip()]
ids=set()
for b, count, first, last in [("01",17,12,206),("02",23,207,397)]:
    prefix="v03_s01_b"+b
    rows=load("source/"+prefix+"_lines.jsonl")
    cases=load(prefix+"_cases.jsonl")
    layers=load(prefix+"_layers.jsonl")
    overlay=load(prefix+"_scan_review_status.jsonl")
    t="".join(r["original_text"] for r in rows)
    lookup={r["source_id"]:r for r in rows}
    assert len(lookup)==len(rows)
    assert rows[0]["source_line"]==first and rows[-1]["source_line"]==last
    end=0
    for r in rows:
        assert r["source_start_char"]==end
        end=r["source_end_char_exclusive"]
        assert t[r["source_start_char"]:end]==r["original_text"]
    assert end==len(t)
    byid={c["candidate_id"]:c for c in cases}
    assert len(byid)==len(cases)==count
    end=0
    for c in cases:
        a,z=c["source_start_char"],c["source_end_char_exclusive"]
        assert end<=a<z<=len(t)
        end=z
        assert c["candidate_id"] not in ids
        ids.add(c["candidate_id"])
        assert t[a:z]==c["original_text"]
        spans=[]
        for s in c["source_spans"]:
            q=lookup[s["source_ref"]]["original_text"][s["source_start_char"]:s["source_end_char_exclusive"]]
            assert q==s["quote"]
            spans.append(q)
        assert "".join(spans)==c["original_text"]
    end=0
    seen=set()
    for l in layers:
        assert end==l["start"]<l["end"]
        end=l["end"]
        if l["role"]=="clinical_candidate":
            c=byid[l["candidate_id"]]
            assert (c["source_start_char"],c["source_end_char_exclusive"])==(l["start"],l["end"])
            assert l["candidate_id"] not in seen
            seen.add(l["candidate_id"])
    assert end==len(t) and seen==set(byid)
    assert len(overlay)==count and {o["candidate_id"] for o in overlay}==seen
    assert all(o["status"]=="pending_model_visual_review" for o in overlay)
    if b=="02":
        sh=json.loads((p/(prefix+"_shared_outcome.json")).read_text(encoding="utf-8"))
        assert t[sh["source_start_char"]:sh["source_end_char_exclusive"]]==sh["original_text"]
        assert len(sh["candidate_ids"])==9 and all(byid[i]["attribution"]=="other_or_uncertain_treater" for i in sh["candidate_ids"])
assert len(ids)==40
print(json.dumps({"volume03_candidates":len(ids),"errors":0}))
