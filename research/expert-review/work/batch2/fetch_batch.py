import base64, io, json, re, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
from old.build_lizhai_expert_review_24 import (
    MANIFEST_BLOB, TRANSLATION_BLOB, SCAN, SOURCE, TRANSLATION, gitblob, read, sha,
)

root = Path('work')
cache = root / 'pinned'
out = root / 'batch2'
cache.mkdir(exist_ok=True)
repo = 'rilakkuromi/xue-ji-corpus'
template = (root / 'old/lizhai_expert_review_24_preflight.html').read_text()
prior = json.loads(re.search(r'<script id="case-data" type="application/json">(.*?)</script>', template, re.S)[1])
manifest = (root / 'scan_manifest.jsonl').read_bytes()
translations = (root / 'pilot_24_v1.jsonl').read_bytes()
assert gitblob(manifest) == MANIFEST_BLOB
assert gitblob(translations) == TRANSLATION_BLOB
rows = [json.loads(line) for line in manifest.splitlines() if line.strip()]
tr = [json.loads(line) for line in translations.splitlines() if line.strip()]
assert len({t['case_id'] for t in tr}) == len(prior) == 24
assert [t['case_id'] for t in tr] == [c['id'] for c in prior]
cases = prior[10:20]
first = json.loads((root / "selection.json").read_text())
assert [c["id"] for c in cases] == first["remaining"][:10]
assert not set(c["id"] for c in cases).intersection(first["batch"])
page_index = {}
for c,t in zip(cases,tr[10:20]):
    assert c['translation'] == t['translation'] and c['sha'] == t['source_blob'] and t['source_commit'] == SOURCE
    matched = sorted((r for r in rows if r['case_id'] == c['id'] and r['image_status'] == 'archived'
        and (c['id'] != 'XJ-ZTLY-C-V1-P036-1' or (r['witness_id'],r['source_page']) == ('NCL-06248-0011',17))),
        key=lambda r: r['reading_order'])
    assert matched and len(matched) == len(c['scans'])
    for i,(s,r) in enumerate(zip(c['scans'],matched),1):
        assert r['reading_order'] == i and r['page_count_for_case'] == len(matched)
        assert r['rights_status'].startswith('public_domain'), r['rights_status']
        assert (s['path'],s['sha256'],s['page'],s['order'],s['width'],s['height']) == (
            r['image_path'],r['image_sha256'],r['source_page'],r['reading_order'],r['image_width'],r['image_height'])
        page_index[s['path']] = r
        s.update({k:r[k] for k in ('witness_id','edition','holding_institution','shelfmark','source_url','source_part','case_boundary','rights_status','rights_url')})
checkpoint = dict(batch=[c['id'] for c in cases], remaining=[t['case_id'] for t in tr[20:]],
    versions=dict(scans=SCAN,translation=TRANSLATION,simplified=SOURCE), pages=list(page_index))
(out / 'selection.json').write_text(json.dumps(checkpoint,ensure_ascii=False,indent=2)+'\n')
print('Selection:', len(cases),len({c['book'] for c in cases}),len(page_index),flush=True)

def cached(commit,path,expected,hash_fn,source_repo=repo):
    target=cache / expected
    if target.exists():
        raw=target.read_bytes()
    else:
        for origin in dict.fromkeys([repo,source_repo,'caic99/xue-ji-corpus']):
            try:
                raw=read(origin,commit,path,None)
                break
            except (OSError, urllib.error.URLError) as exc:
                last_error=exc
        else:
            raise last_error
        assert hash_fn(raw)==expected,path
        target.write_bytes(raw)
    assert hash_fn(raw)==expected,path
    return raw

def verify_text(pair):
    c,t=pair
    raw=cached(SOURCE,t['source_path'],t['source_blob'],gitblob,t['source_repo'])
    body=raw.decode().split('## 简体正文',1)[1].split('## 底本',1)[0].split('\n>',1)[0].strip()
    assert body==c['body'],c['id']
    print('Text',c['id'],flush=True)

def verify_image(r):
    raw=cached(SCAN,r['image_path'],r['image_sha256'],sha)
    with Image.open(io.BytesIO(raw)) as im:
        assert im.format=='JPEG' and im.size==(r['image_width'],r['image_height']),r['image_path']
        im.load()
    print('Image',r['image_path'],len(raw),flush=True)
    return {'path':r['image_path'],'sha256':sha(raw),'bytes':len(raw),
            'size':[r['image_width'],r['image_height']]}

with ThreadPoolExecutor(max_workers=8) as pool:
    pending=[pool.submit(verify_text,pair) for pair in zip(cases,tr[10:20])]
    pages=[pool.submit(verify_image,r) for r in page_index.values()]
    for f in pending: f.result()
    checkpoint['verified_images']=[f.result() for f in pages]
(out / 'verified_data.json').write_text(json.dumps(cases,ensure_ascii=False))
(out / 'verified_checkpoint.json').write_text(json.dumps(checkpoint,ensure_ascii=False,indent=2)+'\n')
