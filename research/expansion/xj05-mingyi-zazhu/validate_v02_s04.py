"""XJ05 V02 S4 and cumulative coverage checks."""
import json
from pathlib import Path
from collections import Counter
p=Path(__file__).parent
def load(n): return [json.loads(x) for x in (p/n).read_text(encoding='utf-8').splitlines() if x]
rows=load('source/v02_s04_lines.jsonl')
cases=load('v02_s04_cases.jsonl')
layers=load('v02_s04_layers.jsonl')
text=''.join(r['original_text'] for r in rows)
lookup={r['source_id']:r for r in rows}
old=sum((load(n) for n in ['v01_case_candidates.jsonl','v02_s01_cases.jsonl','v02_s02_cases.jsonl','v02_s03_cases.jsonl']),[])
ids={c['candidate_id'] for c in old}
assert len(ids)==72 and len(lookup)==len(rows) and len(cases)==14
end=0
for r in rows:
    assert r['source_start_char']==end
    end=r['source_end_char_exclusive']
    assert text[r['source_start_char']:end]==r['original_text']
assert end==len(text)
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
assert len(overlay)==len(ids)==86 and {x['candidate_id'] for x in overlay}==ids
assert Counter(x['status'] for x in overlay)=={'full_case_model_visual_review':18,'partial_case_model_visual_review':3,'pending_model_visual_review':65}
screen=json.loads((p/'v02_cross_book_screen_s03_s04.json').read_text())
assert screen['pairs']==20*1532 and len(screen['results'])==20
assert {x['candidate_id'] for x in screen['results']}=={x['candidate_id'] for x in load('v02_s03_cases.jsonl')+cases}
assert all(len(x['top5'])==5 and x['status']=='candidate_not_confirmed_same_patient' for x in screen['results'])
assert len(load('tianyige_witness_intake.jsonl'))==4
print(json.dumps({'cases':len(cases),'rows':len(rows),'codepoints':len(text),'layers':len(layers),'overlay':len(overlay),'errors':0},ensure_ascii=False))
