import json,hashlib
from pathlib import Path
p=Path(__file__).resolve().parent; r=p.parent
load=lambda x:json.loads((p/x).read_text(encoding='utf-8'))
def jl(x):return [json.loads(z) for z in (p/x).read_text(encoding='utf-8').splitlines() if z]
s=load('summary.json'); c=jl('candidate_cases.jsonl'); m=jl('parallel_candidates_all_batches.jsonl')
assert len(c)==s['records']==len(set(x['candidate_id'] for x in c))
assert len(m)==s['all_records']==len(set(x['candidate_id'] for x in m))
assert all(x['compared_cases']==1532 and x['compared_nkcz']==185 and x['compared_extension_records']==len(m)-1 for x in m)
for v in s['volumes']:
 n=v['volume']; raw=(r/f'sources/KR3e0070_0{n}.txt').read_bytes(); assert hashlib.sha256(raw).hexdigest()==v['source_sha256']; lines=raw.decode().split('\n'); a=jl(f'volume{n}_lines.jsonl'); assert len(lines)==len(a)==v['lines']
 for row,line in zip(a,lines):
  pos=0
  for z in row['parts']:
   assert z['start_char']==pos<=z['end_char_exclusive']; pos=z['end_char_exclusive']
  assert pos==len(line)
for x in c:
 lines=(r/f"sources/KR3e0070_0{x['volume']}.txt").read_bytes().decode().split('\n')
 assert x['retrieval_status']=='needs_review' and x['scan_verification_status']=='not_started' and x['expert_review_status']=='not_reviewed'
 for z in x['evidence_spans']: assert lines[z['line']-1][z['start_char']:z['end_char_exclusive']]==z['quote']
 assert ''.join(z['quote'] for z in x['evidence_spans'])==x['working_text']
print('PASS batch03')
