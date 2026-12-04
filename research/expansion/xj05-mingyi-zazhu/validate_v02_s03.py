"""XJ05 V02 S3 and global overlay validation."""
import json
from pathlib import Path
from collections import Counter
p=Path(__file__).parent
def load(n): return [json.loads(x) for x in (p/n).read_text(encoding='utf-8').splitlines() if x]
rows=load('source/v02_s03_lines.jsonl')
cases=load('v02_s03_cases.jsonl')
layers=load('v02_s03_layers.jsonl')
text=''.join(r['original_text'] for r in rows)
lookup={r['source_id']:r for r in rows}
old=load('v01_case_candidates.jsonl')+load('v02_s01_cases.jsonl')+load('v02_s02_cases.jsonl')
ids={c['candidate_id'] for c in old}
assert len(ids)==66 and len(lookup)==len(rows)==117 and len(cases)==6
end=0
for r in rows:
    assert r['source_start_char']==end
    end=r['source_end_char_exclusive']
    assert text[r['source_start_char']:end]==r['original_text']
assert end==len(text)==2341
end=0
for c in cases:
    a,b=c['source_start_char'],c['source_end_char_exclusive']
    assert end<=a<b<=len(text)
    end=b
    assert c['candidate_id'] not in ids
    ids.add(c['candidate_id'])
    assert text[a:b]==c['original_text']
    assert ''.join(lookup[s['source_ref']]['original_text'][s['source_start_char']:s['source_end_char_exclusive']] for s in c['source_spans'])==c['original_text']
    assert all(lookup[s['source_ref']]['original_text'][s['source_start_char']:s['source_end_char_exclusive']]==s['quote'] for s in c['source_spans'])
    assert c['retrieval_status']=='needs_review' and c['scan_verification_status']=='not_started'
end=0
byid={c['candidate_id']:c for c in cases}
seen=set()
for l in layers:
    assert end==l['start']<l['end']
    if l['role']=='clinical_candidate':
        c=byid[l['candidate_id']]
        assert (c['source_start_char'],c['source_end_char_exclusive'])==(l['start'],l['end'])
        assert l['candidate_id'] not in seen
        seen.add(l['candidate_id'])
    end=l['end']
assert end==len(text) and seen==set(byid)
overlay=[x for x in load('scan_review_status.jsonl') if x['candidate_id'] in ids]
assert len(overlay)==len(ids)==72 and {x['candidate_id'] for x in overlay}==ids
assert Counter(x['status'] for x in overlay)=={'full_case_model_visual_review':18,'partial_case_model_visual_review':3,'pending_model_visual_review':51}
issues=load('parallel_witness_issue_overlay.jsonl')
assert {x['issue_id'] for x in issues}=={f'MYZ-00{i}' for i in range(1,5)}
assert all(not x['frozen_text_modified'] and not x['independent_image_review'] and not x['expert_review'] for x in issues)
print(json.dumps({'cases':len(cases),'source_lines':len(rows),'codepoints':len(text),'layers':len(layers),'overlay':len(overlay),'errors':0},ensure_ascii=False))
