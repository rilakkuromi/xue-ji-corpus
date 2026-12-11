#!/usr/bin/env python3
"""Reconstruct the exact archived D wrapper from three existing GitHub release assets."""
import hashlib, json, pathlib, subprocess, sys, zipfile, shutil
repo='rilakkuromi/xue-ji-corpus'
root=pathlib.Path(sys.argv[1]); root.mkdir(parents=True,exist_ok=True)
m=json.loads(pathlib.Path(__file__).with_name('TRANSFER_MANIFEST.json').read_text())
p=next(x for x in m['packages'] if x['filename'].startswith('XJ01-transfer-D-'))
def verify(path,size,sha):
    with path.open('rb') as f: actual=hashlib.file_digest(f,'sha256').hexdigest()
    if path.stat().st_size!=size or actual!=sha: raise RuntimeError('SHA256/size mismatch: '+path.name)
def info(name,date,attrs):
    i=zipfile.ZipInfo(name,date); i.create_system=3; i.create_version=20; i.external_attr=attrs; i.compress_type=zipfile.ZIP_STORED
    return i
assets=[848403910,848415530,848434173]
dates=[(2026,12,7,11,27,58),(2026,12,7,11,28,2),(2026,12,7,11,28,0)]
with zipfile.ZipFile(root/p['filename'],'w') as z:
    for e,aid,date in zip(p['entries'],assets,dates):
        f=root/pathlib.Path(e['path']).name
        with f.open('wb') as out:
            subprocess.run(['gh','api','-H','Accept: application/octet-stream',f'repos/{repo}/releases/assets/{aid}'],stdout=out,check=True)
        verify(f,e['bytes'],e['sha256'])
        with zipfile.ZipFile(f) as src: assert src.testzip() is None
        i=info(e['path'],date,2175008768); i.file_size=f.stat().st_size
        with f.open('rb') as src,z.open(i,'w') as dst: shutil.copyfileobj(src,dst,1024*1024)
        f.unlink()
    b=(json.dumps(dict(group='D-NAJ-auxiliary',entries=p['entries'],rights=m['distribution']),ensure_ascii=False,indent=2)+'\n').encode()
    z.writestr(info('MANIFEST.json',(2026,12,7,11,32,6),25165824),b)
verify(root/p['filename'],p['bytes'],p['sha256'])
with zipfile.ZipFile(root/p['filename']) as z: assert z.testzip() is None
(root/'SHA256SUMS').write_text(p['sha256']+'  '+p['filename']+'\n')
print('PASS exact D archive',p['sha256'],flush=True)
