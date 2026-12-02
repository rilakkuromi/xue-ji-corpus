"""Read-only XJ04 batch 01 checks (Python 3 standard library)."""
import json, hashlib
from pathlib import Path
p=Path(__file__).resolve().parent
raw=(p/'sources/KR3e0070_026.txt').read_bytes()
meta=json.loads((p/'checkpoint.json').read_text())
assert hashlib.sha256(raw).hexdigest()==meta['source_sha256']
lines=raw.decode('utf-8').split('\n')
def records(name): return [json.loads(x) for x in (p/name).read_text().splitlines() if x]
layer=records('volume26_lines.jsonl')
assert len(layer)==len(lines)
for row,line in zip(layer,lines):
    pos=0
    for seg in row['parts']:
        assert seg['start_char']==pos and seg['end_char_exclusive']>=pos
        pos=seg['end_char_exclusive']
    assert pos==len(line)
cases=records('candidate_cases.jsonl')
assert len(cases)==46 and len({x['candidate_id'] for x in cases})==46
for c in cases:
    assert c['retrieval_status']=='needs_review' and c['scan_verification_status']=='not_started' and c['expert_review_status']=='not_reviewed'
    for s in c['evidence_spans']:
        assert lines[s['line']-1][s['start_char']:s['end_char_exclusive']]==s['quote']
    assert ''.join(s['quote'] for s in c['evidence_spans'])==c['working_text']
matches=records('parallel_candidates.jsonl')
assert {x['candidate_id'] for x in matches}=={x['candidate_id'] for x in cases}
assert all(x['compared_cases']==1532 and x['compared_nkcz']==185 for x in matches)
assert len(json.loads((p/'volume_inventory.json').read_text()))==23
print('PASS: source digest, line coverage, case spans, IDs, isolation, comparison roster and volume inventory')
