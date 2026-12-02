"""Verify WYG archive against frozen Git blob IDs; emit SHA-256 for raw bytes.
No clinical or historical validation is implied.
"""
import hashlib,json
from pathlib import Path
p=Path(__file__).resolve().parent
vols=[v for f in sorted(p.glob('inventory_*.json')) for v in json.loads(f.read_text(encoding='utf-8'))['volumes']]
assert sorted(v['skqs_volume'] for v in vols)==list(range(54,74))
expected={v['file'] for v in vols}
actual={f.name for f in (p/'source-snapshots'/'wyg').glob('*.txt')}
assert actual==expected
for v in sorted(vols,key=lambda x:x['skqs_volume']):
    raw=(p/v['snapshot_path']).read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    assert blob==v['git_blob_sha'],v['file']
    print('XJ03-SHA256',hashlib.sha256(raw).hexdigest(),len(raw),v['file'])
print('PASS: 20 byte-identical WYG source blobs; SHA-256 emitted.')
