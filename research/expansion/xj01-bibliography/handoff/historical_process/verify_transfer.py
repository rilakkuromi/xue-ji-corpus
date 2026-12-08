#!/usr/bin/env python3
"""Verify XJ01 portable archives, no source environment needed. Python 3.11+."""
import argparse,hashlib,json,zipfile,tempfile,shutil
from pathlib import Path,PurePosixPath

def sha(f): return hashlib.file_digest(f,'sha256').hexdigest()
def verify(base,manifest):
    m=json.loads(manifest.read_text(encoding='utf-8')); result=[]; count=0; images=0
    for pkg in m['packages']:
        name=pkg['filename']; assert Path(name).name==name
        p=base/name
        with p.open('rb') as f: assert sha(f)==pkg['sha256'],name
        assert p.stat().st_size==pkg['bytes']
        with zipfile.ZipFile(p) as z:
            assert z.testzip() is None,name
            assert json.loads(z.read('MANIFEST.json'))['entries']==pkg['entries']
            assert set(z.namelist())=={'MANIFEST.json',*(e['path'] for e in pkg['entries'])}
            for e in pkg['entries']:
                n=e['path']; pp=PurePosixPath(n); assert not pp.is_absolute() and '..' not in pp.parts and '\\' not in n
                assert z.getinfo(n).file_size==e['bytes']
                with z.open(n) as f: assert sha(f)==e['sha256'],n
                if n.endswith('.zip'):
                    with tempfile.TemporaryFile() as tmp:
                        with z.open(n) as f: shutil.copyfileobj(f,tmp)
                        tmp.seek(0)
                        with zipfile.ZipFile(tmp) as nested: assert nested.testzip() is None,n
                count+=1; images+=n.startswith('historical_boundaries/')
        result.append(dict(filename=name,bytes=p.stat().st_size,sha256=pkg['sha256'],entries=len(pkg['entries']),status='pass'))
        print(name,'PASS',flush=True)
    assert len(result)==6 and images==52 and count==63
    return dict(status='pass',packages=result,total_bytes=sum(x['bytes'] for x in result),entries=count,historical_boundary_images=images,scope='Actual downloaded package hashes, all member hashes and ZIP CRC including nested archives; no new research or cross-account permission claim.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--directory',required=True,type=Path);p.add_argument('--manifest',type=Path);p.add_argument('--receipt',type=Path);a=p.parse_args()
    r=verify(a.directory,a.manifest or a.directory/'TRANSFER_MANIFEST.json');s=json.dumps(r,ensure_ascii=False,indent=2)+'\n'
    if a.receipt:a.receipt.write_text(s,encoding='utf-8')
    print(s)
