"""XJ05 volume 21 section 2; section-local Unicode spans."""
import json
from pathlib import Path
p=Path(__file__).parent
def load(n): return [json.loads(x) for x in (p/n).read_text(encoding='utf-8').splitlines() if x]
rows=load('source/v02_s02_lines.jsonl')
cases=load('v02_s02_cases.jsonl')
layers=load('v02_s02_layers.jsonl')
text=''.join(r['original_text'] for r in rows)
lookup={r['source_id']:r for r in rows}
old=load('v02_s01_cases.jsonl')
ids={c['candidate_id'] for c in old}
assert len(lookup)==len(rows)
assert len(cases)==9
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
        assert c['source_start_char']==l['start'] and c['source_end_char_exclusive']==l['end']
        assert l['candidate_id'] not in seen
        seen.add(l['candidate_id'])
    end=l['end']
assert end==len(text) and seen==set(byid)
print(json.dumps({'cases':len(cases),'source_lines':len(rows),'codepoints':len(text),'layers':len(layers),'errors':0},ensure_ascii=False))
