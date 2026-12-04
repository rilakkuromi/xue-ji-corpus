"""XJ05 V02 S5/S6 exact spans, layers, roster and delivery queue."""
import json
from pathlib import Path
from collections import Counter
p=Path(__file__).parent
def load(n): return [json.loads(x) for x in (p/n).read_text(encoding='utf-8').splitlines() if x]
ids={c['candidate_id'] for n in ['v01_case_candidates.jsonl','v02_s01_cases.jsonl','v02_s02_cases.jsonl','v02_s03_cases.jsonl','v02_s04_cases.jsonl'] for c in load(n)}
assert len(ids)==86
for tag,n in [('05',13),('06',0)]:
    rows=load('source/v02_s'+tag+'_lines.jsonl')
    cases=load('v02_s'+tag+'_cases.jsonl')
    layers=load('v02_s'+tag+'_layers.jsonl')
    text=''.join(r['original_text'] for r in rows)
    lookup={r['source_id']:r for r in rows}
    assert len(lookup)==len(rows) and len(cases)==n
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
    byid={c['candidate_id']:c for c in cases}
    seen=set()
    end=0
    for l in layers:
        assert end==l['start']<l['end']
        if l['role']=='clinical_candidate':
            c=byid[l['candidate_id']]
            assert (c['source_start_char'],c['source_end_char_exclusive'])==(l['start'],l['end'])
            assert l['candidate_id'] not in seen
            seen.add(l['candidate_id'])
        end=l['end']
    assert end==len(text) and seen==set(byid)
overlay=load('scan_review_status.jsonl')
assert len(overlay)==len(ids)==99 and {x['candidate_id'] for x in overlay}==ids
assert Counter(x['status'] for x in overlay)=={'full_case_model_visual_review':18,'partial_case_model_visual_review':3,'pending_model_visual_review':78}
q=load('scan_delivery_queue_v01_v02.jsonl')
assert len({(x['collection_volume'],x['leaf']) for x in q})==len(q)
assert {i for x in q for i in x['candidate_ids']}=={x['candidate_id'] for x in overlay if x['status']!='full_case_model_visual_review'}
screen=json.loads((p/'v02_cross_book_screen_s05.json').read_text())
assert screen['pairs']==13*1532 and len(screen['results'])==13
assert {x['candidate_id'] for x in screen['results']}=={x['candidate_id'] for x in load('v02_s05_cases.jsonl')}
print(json.dumps({'cases':99,'queue_pages':len(q),'errors':0},ensure_ascii=False))
