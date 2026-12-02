"""Batch 02 standalone read-only checks; Python stdlib."""
import hashlib,json
from pathlib import Path
p=Path(__file__).resolve().parent
root=p.parent
load=lambda n:json.loads((p/n).read_text(encoding='utf-8'))
def jl(n): return [json.loads(x) for x in (p/n).read_text(encoding='utf-8').splitlines() if x]
s=load('summary.json'); records=jl('candidate_cases.jsonl'); matches=jl('parallel_candidates.jsonl')
assert len(records)==s['records']==len(set(c['candidate_id'] for c in records))
assert {c['candidate_id'] for c in records}=={m['candidate_id'] for m in matches}
assert all(m['compared_cases']==1532 and m['compared_nkcz']==185 for m in matches)
for v in s['volumes']:
    n=v['volume']; raw=(root/f'sources/KR3e0070_0{n}.txt').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==v['source_sha256']
    lines=raw.decode('utf-8').split('\n'); layer=jl(f'volume{n}_lines.jsonl')
    assert len(lines)==len(layer)==v['lines']
    assert len(load(f'volume{n}_toc.json'))==v['chapters']
    for row,line in zip(layer,lines):
        pos=0
        for seg in row['parts']:
            assert seg['start_char']==pos<=seg['end_char_exclusive']
            pos=seg['end_char_exclusive']
        assert pos==len(line)
    for c in records:
        if c['volume']!=n: continue
        assert c['retrieval_status']=='needs_review' and c['scan_verification_status']=='not_started' and c['expert_review_status']=='not_reviewed'
        for sp in c['evidence_spans']:
            assert lines[sp['line']-1][sp['start_char']:sp['end_char_exclusive']]==sp['quote']
        assert ''.join(sp['quote'] for sp in c['evidence_spans'])==c['working_text']
print('PASS: batch02 source hashes, full coverage, candidate spans, unique IDs, statuses and roster')
