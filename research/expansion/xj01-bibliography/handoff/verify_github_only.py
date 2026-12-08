#!/usr/bin/env python3
"""Independent GitHub-only restoration test, no original account or device files."""
import pathlib,json,hashlib,zipfile,tempfile,shutil,subprocess,sys
HERE=pathlib.Path(__file__).resolve().parent
OUT=pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True)
PROC=pathlib.Path(sys.argv[2])
M=json.loads((HERE/'TRANSFER_MANIFEST.json').read_text())
F=json.loads((HERE/'legacy_input_payloads.json').read_text())
REPO='rilakkuromi/xue-ji-corpus'
def sha(f):return hashlib.file_digest(f,'sha256').hexdigest()
def check(p,size,digest):
    if p.stat().st_size!=size:raise ValueError('size '+p.name)
    with p.open('rb') as f:assert sha(f)==digest,p.name
def get(tag,name):
    p=OUT/name
    subprocess.run(['gh','release','download',tag,'--repo',REPO,'--pattern',name,'--dir',str(OUT)],check=True)
    return p
def verify_abc():
    for a in M['packages'][:3]:
        p=get('xj01-exact-transfer-abc-20261208-v1',a['filename']);check(p,a['bytes'],a['sha256'])
        with zipfile.ZipFile(p) as z:
            assert z.testzip() is None
            assert json.loads(z.read('MANIFEST.json'))['entries']==a['entries']
            assert set(z.namelist())=={'MANIFEST.json',*(x['path'] for x in a['entries'])}
            for e in a['entries']:
                assert z.getinfo(e['path']).file_size==e['bytes']
                with z.open(e['path']) as f:assert sha(f)==e['sha256'],e['path']
                if e['path'].endswith('.zip'):
                    with tempfile.TemporaryFile() as tmp:
                        with z.open(e['path']) as f:shutil.copyfileobj(f,tmp)
                        tmp.seek(0)
                        with zipfile.ZipFile(tmp) as n:assert n.testzip() is None
        print('GITHUB-ONLY PASS',p.name,len(a['entries']),flush=True)
        p.unlink()
def verify_f():
    r=F['release'];p=get(r['tag'],r['asset']);check(p,r['bytes'],r['sha256'])
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        assert set(z.namelist())=={x['filename'] for x in F['payloads']}
        for x in F['payloads']:
            assert z.getinfo(x['filename']).file_size==x['bytes']
            with z.open(x['filename']) as f:assert sha(f)==x['sha256'],x['filename']
    print('GITHUB-ONLY PASS six legacy-input research PDF streams; original Mac wrapper not included',flush=True)
    p.unlink()
def build_process():
    records=[('build_transfer.py',6863,'432399a908cd1aaba58b7f492bc5d2ce2c813458a11a00131aef09288ab6856b',32,0),
             ('verify_transfer.py',2417,'c109b8245db88dd0b7114ba237ddbb76459c2cd5ec95c3b734777c92191975f4',36,46),
             ('RESTORE_RECEIPT.json',1606,'275931bfcfa223e21a8ada25454490c7462ed387fb9ddfed31fed7c5d79d63e1',36,54),
             ('TRANSFER_MANIFEST.json',14998,'57dd1e0ed6dd517681cd3c74277b7a80204d5dfdc892c7fba91971e5ea3ff26d',32,10)]
    target=OUT/'XJ01-transfer-process-records.zip'
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for name,size,h,m,s in records:
            p=PROC/name;check(p,size,h)
            i=zipfile.ZipInfo(name,(2026,12,7,11,m,s));i.create_system=3;i.external_attr=2175008768;i.compress_type=8
            z.writestr(i,p.read_bytes(),compress_type=8,compresslevel=6)
    check(target,10426,'1891854116bd60978a8ac2aaffa7b1c625b591c963d3b8054481bd41e4c5c23d')
    with zipfile.ZipFile(target) as z:assert z.testzip() is None
    print('GITHUB-ONLY PASS exact historical process ZIP',flush=True)
if __name__=='__main__':
    verify_abc();verify_f();build_process()
    report={'scope':'GitHub-only new runner, no old-device or account assets','passed':['A','B','C','six F research PDFs','exact process ZIP'],'remaining':['D exact NAJ segments','E exact mixed XJ02 packages','F original wrapper with non-research OS metadata','unverified inaccessible historical devices'],'all_transfer_accepted':False}
    (OUT/'GITHUB_ONLY_RESTORE_REPORT.json').write_text(json.dumps(report,indent=2)+'\n')
