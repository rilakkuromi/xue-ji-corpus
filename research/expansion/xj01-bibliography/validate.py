import csv,json,pathlib,collections
p=pathlib.Path(__file__).parent
def j(n): return [json.loads(x) for x in (p/n).read_text(encoding='utf-8').splitlines() if x]
w=j('works.jsonl'); e=j('editions.jsonl'); v=j('witnesses.jsonl'); a=j('title_aliases.jsonl')
with (p/'edition_contents.csv').open(encoding='utf-8',newline='') as f: c=list(csv.DictReader(f))
ids={x['work_id'] for x in w}; ed={x['edition_id']:x for x in e}
assert len(ids)==len(w)==25 and len(ed)==3 and len(c)==56
assert len({(x['edition_id'],x['work_id']) for x in c})==len(c)
assert all(x['work_id'] in ids and x['edition_id'] in ed and x['source_url'] for x in c)
for k,z in ed.items():
    q=[x for x in c if x['edition_id']==k]
    assert len(q)==z['work_count'] and sum(int(x['volumes']) for x in q)==z['volumes']
assert len({x['witness_id'] for x in v})==len(v)
assert all((x['work_id'] is None or x['work_id'] in ids) and (x['edition_id'] is None or x['edition_id'] in ed) and not x['complete'] for x in v)
assert all(x['target_id'] in ids|set(ed) for x in a)
print('PASS: 25 works, 3 editions, 56 contents; catalogue-level only')
