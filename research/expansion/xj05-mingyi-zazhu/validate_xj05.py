"""Validate only this extension. Standard library; run from any directory."""
import json, pathlib, hashlib, re
p=pathlib.Path(__file__).parent
raw=(p/'source/KR3e0070_020.txt').read_bytes()
def readj(name):
    return [json.loads(x) for x in (p/name).read_text(encoding='utf-8').splitlines()]
lines=readj('source/v01_lines.jsonl')
text=''.join(x['original_text'] for x in lines)
source=raw.decode('utf-8').split('\n')
for l in lines:
    assert l['original_text']==source[l['source_line']-1][:-1]
    assert text[l['source_start_char']:l['source_end_char_exclusive']]==l['original_text']
assert len(lines)==len([x for x in source[6:] if x.endswith('¶') and not x.startswith('<pb:')])
lookup={l['source_id']:l['original_text'] for l in lines}
cases=readj('v01_case_candidates.jsonl')
seen=set(); end=0
for c in cases:
    a,b=c['source_start_char'],c['source_end_char_exclusive']
    assert end<=a<b<=len(text)
    assert c['candidate_id'] not in seen
    seen.add(c['candidate_id']); end=b
    assert text[a:b]==c['original_text']
    assert ''.join(lookup[s['source_ref']][s['source_start_char']:s['source_end_char_exclusive']] for s in c['source_spans'])==c['original_text']
    assert all(lookup[s['source_ref']][s['source_start_char']:s['source_end_char_exclusive']]==s['quote'] for s in c['source_spans'])
    assert c['retrieval_status']=='needs_review' and c['scan_verification_status']=='not_started'
end=0
for l in readj('v01_layers.jsonl'):
    assert l['start']==end and l['end']>end
    if l['role']=='clinical_candidate': assert l['candidate_id'] in seen
    end=l['end']
assert end==len(text)
print(json.dumps({'cases':len(cases),'source_lines':len(lines),'codepoints':len(text),'source_sha256':hashlib.sha256(raw).hexdigest(),'errors':0},ensure_ascii=False))
