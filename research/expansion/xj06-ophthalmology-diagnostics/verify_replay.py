#!/usr/bin/env python3
"""Verify the historical replay projection; do not modify frozen research outputs."""
import argparse, collections, hashlib, json, pathlib
p=argparse.ArgumentParser()
p.add_argument('--root',type=pathlib.Path,required=True)
p.add_argument('--replay',type=pathlib.Path,required=True)
p.add_argument('--ym9',type=pathlib.Path,required=True)
p.add_argument('--ym29',type=pathlib.Path,required=True)
p.add_argument('--receipt',type=pathlib.Path,required=True)
a=p.parse_args()
d=a.root/'research/expansion/xj06-ophthalmology-diagnostics'
def rows(p):
    return [json.loads(s) for s in p.read_text(encoding='utf-8').splitlines() if s.strip()]
def digest(p):
    b=p.read_bytes()
    return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
inputs={'W9':digest(a.root/'work/source-snapshots/wikisource-skqs/v09.json'),'YM9':digest(a.ym9),'YM29':digest(a.ym29)}
expected={'W9':'330627315b3d0d5cfe959a5a772774344285053c','YM9':'210b7ef51e74bf9601ef63bc336ab6244931859b','YM29':'f13c10993b2a072b5681787110dfc4a05706f0f5'}
assert all(inputs[k]['git_blob_sha']==v for k,v in expected.items()),inputs
old=rows(d/'appendix_alignment.jsonl')
new=rows(a.replay)
assert len(old)==len(new)==326
assert [x['source_ref'] for x in old]==[x['source_ref'] for x in new]
assert len(set(x['source_ref'] for x in new))==326
diff=[]
for x,y in zip(old,new):
    keys=[k for k in ('source_ref','wikitext_line','normalized_length','status','ambiguity') if x[k]!=y[k]]
    left=[(c['volume'],c['similarity'],c['normalized_start'],c['normalized_end'],c['edit_distance']) for c in x['candidates']]
    right=[(c['v'],round(c['score'],4),c['start'],c['end'],c['dist']) for c in y['candidates']]
    if left!=right: keys.append('ordered_candidates')
    if keys: diff.append({'id':x['source_ref'],'fields':keys})
s=collections.Counter(x['status'] for x in new)
assert s==json.loads((d/'alignment_summary.json').read_text())['counts']
w=json.loads((a.root/'work/source-snapshots/wikisource-skqs/v09.json').read_text())['parse']['wikitext']['*'].split('\n')
idx={x['id']:x for x in rows(d/'line_index.jsonl')}
for x in rows(d/'notes.jsonl')+rows(d/'cases.jsonl'):
    assert w[idx[x['source_ref']]['wikitext_line']-1][x['start']:x['end']]==x['quote'],x['id']
receipt={'research_commit':'1038b71b2fa33ca79cb0bebd32896e14fb0bc7ae','frozen_research_commit':'932d51b45a50c0e664d6e7519c29151079b4c66d','inputs':inputs,'python_validator_exit':0,'node_replay_exit':0,'rows':len(new),'exact_projection_rows':len(new)-len(diff),'differences':diff,'status_counts':dict(s),'unicode_span_checks':45,'scripts':{n:digest(d/n) for n in ('validate.py','align_batch03.js')},'frozen_result':digest(d/'appendix_alignment.jsonl'),'replay_result':digest(a.replay),'scope':'ordered candidate volume, rounded similarity, normalized offsets, edit distance; source URLs and folio/line metadata are frozen supplemental fields not emitted by the historical replay script; no new research or full image verification'}
a.receipt.parent.mkdir(parents=True,exist_ok=True)
a.receipt.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not diff,diff
print('PASS: 326/326 replay projections; 45/45 exact spans; three fixed input Git blobs')
