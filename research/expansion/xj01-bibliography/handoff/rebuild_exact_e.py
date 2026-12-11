#!/usr/bin/env python3
"""Restore exact E from committed Git chunks and verify every nested member."""
import hashlib,json,pathlib,sys,zipfile,tempfile,shutil
here=pathlib.Path(__file__).resolve().parent
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
m=json.loads((here/'TRANSFER_MANIFEST.json').read_text())
c=json.loads((src/'CHUNKS.json').read_text())
p=next(x for x in m['packages'] if x['filename'].startswith('XJ01-transfer-E-'))
q=next(x for x in c['packages'] if x['code']=='E')
def sha(f): return hashlib.file_digest(f,'sha256').hexdigest()
assert (q['filename'],q['bytes'],q['sha256'])==(p['filename'],p['bytes'],p['sha256'])
assert len(q['chunks'])==81
target=out/p['filename']
with target.open('wb') as f:
    for i,x in enumerate(q['chunks']):
        assert i==x['index']
        b=(src/x['path']).read_bytes()
        assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']
        assert hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()==x['git_blob_sha1']
        f.write(b)
with target.open('rb') as f: assert sha(f)==p['sha256']
assert target.stat().st_size==p['bytes']
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    assert json.loads(z.read('MANIFEST.json'))['entries']==p['entries']
    assert set(z.namelist())=={'MANIFEST.json',*(e['path'] for e in p['entries'])}
    for e in p['entries']:
        assert z.getinfo(e['path']).file_size==e['bytes']
        with z.open(e['path']) as f: assert sha(f)==e['sha256']
        with tempfile.TemporaryFile() as tmp:
            with z.open(e['path']) as f: shutil.copyfileobj(f,tmp)
            tmp.seek(0)
            with zipfile.ZipFile(tmp) as nested: assert nested.testzip() is None
(out/'SHA256SUMS').write_text(p['sha256']+'  '+p['filename']+'\n')
print('PASS 81 chunks, exact E SHA256, all nested ZIP CRC and member hashes',flush=True)
