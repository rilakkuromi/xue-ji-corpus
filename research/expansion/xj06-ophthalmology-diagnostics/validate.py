"""Offline structural guard for XJ06 batch02. Run from repo root or anywhere."""
import json
from pathlib import Path
p=Path(__file__).resolve().parent
load=lambda f:[json.loads(x) for x in (p/f).read_text(encoding='utf-8').splitlines() if x.strip()]
notes,cases,par,idx=map(load,['notes.jsonl','cases.jsonl','note_prior_parallels.jsonl','line_index.jsonl'])
assert len(notes)==len(par)==34 and len(cases)==11
assert len({x['id'] for x in notes})==34 and len({x['id'] for x in cases})==11
assert {x['id'] for x in notes}=={x['note_id'] for x in par}
assert sum(x['volume']==29 for x in par)==33 and sum(x['volume']==9 for x in par)==1
assert all(x['normalized_similarity']>=0.90 and x['source_line_start']<=x['source_line_end'] for x in par)
assert all(x['include_as_xue_ji_original'] is False for x in notes)
assert all(x['include_as_xue_ji_case'] is False for x in cases)
lookup={x['id']:x for x in idx}
for x in notes+cases:
    assert x['source_ref'] in lookup
    assert 0<=x['start']<x['end']<=lookup[x['source_ref']]['end']
    assert len(x['quote'])==x['end']-x['start']
    assert x['scan_status'] in ('not_started','full_short_note_pair_read_normalized','full_pair_read_normalized','pair_located_partial_legibility','whole_quoted_span_visual_read_normalized') and x['expert_status']=='not_reviewed'
print('XJ06 structural checks passed; no image/expert validation implied')

obs=load('scan_observations.jsonl')
pairs=load('note_scan_comparisons.jsonl')
assert len({x['id'] for x in obs})==len(obs)
assert len({x['note_id'] for x in pairs})==len(pairs)==8
assert all(set(x['source_refs']) <= {y['id'] for y in obs} for x in pairs)
assert all(x['note_id'] in {n['id'] for n in notes} for x in pairs)
