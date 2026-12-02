"""Read-only checks for XJ03 batch 01. Does not validate historical attribution or completeness."""
import json,csv
from pathlib import Path
p=Path(__file__).resolve().parent
volumes=[]
for f in sorted(p.glob('inventory_*.json')):
    volumes+=json.loads(f.read_text())['volumes']
assert sorted(v['skqs_volume'] for v in volumes)==list(range(54,74))
assert all(len(v['git_blob_sha'])==40 for v in volumes)
assert sum(len(v['case_start_candidates']) for v in volumes)==1480
d=json.loads((p/'volume054_cases.json').read_text())
rows=d['rows']
assert len(rows)==len({r['candidate_id'] for r in rows})==14
for r in rows:
    assert r['start_line']<=r['end_line']
    assert r['scan_status']==r['expert_status']=='not_started'
    assert r['retrieval_status']=='needs_review'
    raw=''.join(l.strip().removesuffix('¶') for l in r['source_line_excerpt'] if not l.startswith('<pb:'))
    assert raw==r['original_text']
with (p/'bycy_bycyao_parallel_passages.csv').open() as f:
    a=list(csv.DictReader(f))
assert len(a)==14 and {r['candidate_id'] for r in a}=={r['candidate_id'] for r in rows}
assert all(not r['bycy_case_id'] for r in a)
print('PASS: 20 volume indexes, 1480 lexical anchors, 14 candidate records; no claims of historical validation.')
