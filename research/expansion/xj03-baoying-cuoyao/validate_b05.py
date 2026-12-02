"""Validate B05 candidate/page crosswalk without conflating first-pass with expert review."""
import json
from pathlib import Path
p=Path(__file__).resolve().parent
b=json.loads((p/'volume054_cases.json').read_text())['rows']
x=json.loads((p/'volume054_two_print_witness_comparison_b05.json').read_text())
m=json.loads((p/'evidence_page_manifest_b05.json').read_text())
assert len(b)==len(x['rows'])==14
assert {v['candidate_id'] for v in b}=={v['candidate_id'] for v in x['rows']}
ids={v['candidate_id']:v['original_text'] for v in b}
pages={(v['witness'],v['physical_page']) for v in m['rows']}
assert len(pages)==14
for r in x['rows']:
    assert r['base_original']==ids[r['candidate_id']]
    assert r['expert_status']=='not_started' and r['retrieval_status']=='needs_review'
    for witness,k in [('TW06016-1','tw06016'),('CN05335-1','cn05335')]:
        a,z=r[k]['physical_pages']
        assert all((witness,n) in pages for n in range(a,z+1))
assert x['rows'][12]['tw06016']['comparison_text'] is None
assert '加桔梗' in x['rows'][11]['tw06016']['comparison_text']
assert '加炒桔梗' in x['rows'][11]['cn05335']['comparison_text']
print('PASS: 14 case crosswalks, 14 page entries, no promoted expert or retrieval status.')
