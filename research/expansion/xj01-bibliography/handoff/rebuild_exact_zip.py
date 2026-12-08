#!/usr/bin/env python3
"""Rebuild original A/B/C handoff ZIP byte streams from verified Release Assets."""
import hashlib,json,pathlib,zipfile,subprocess,shutil,sys
import fitz
HERE=pathlib.Path(__file__).resolve().parent
M=json.loads((HERE/'TRANSFER_MANIFEST.json').read_text())
P=json.loads((HERE/'github_exact_zip_metadata.json').read_text())
ROOT=pathlib.Path(sys.argv[1]);ROOT.mkdir(parents=True,exist_ok=True)
WORK=ROOT/'work';WORK.mkdir(exist_ok=True)
def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def verify(path,size,sha):
    if path.stat().st_size!=size or digest(path)!=sha:raise RuntimeError('Pinned SHA mismatch: '+str(path.name))
def get(tag,name,root=WORK):
    root.mkdir(parents=True,exist_ok=True)
    dest=root/name
    if not dest.exists():subprocess.run(['gh','release','download',tag,'--repo','rilakkuromi/xue-ji-corpus','--pattern',name,'--dir',str(root)],check=True)
    return dest
def zip_member(z,name,source,when,attrs=2175008768,create_version=20,compression=0):
    i=zipfile.ZipInfo(name,tuple(when)); i.create_system=3;i.create_version=create_version;i.external_attr=attrs;i.compress_type=compression
    if compression:i._compresslevel=6
    if isinstance(source,bytes):i.file_size=len(source);z.writestr(i,source);return
    i.file_size=source.stat().st_size
    with source.open('rb') as f,z.open(i,'w') as out:shutil.copyfileobj(f,out,1024*1024)
class NonSeek:
    def __init__(self,f):self.f=f
    def write(self,b):return self.f.write(b)
    def flush(self):return self.f.flush()
def wrapper(pkg,items,dates):
    path=ROOT/pkg['filename']; group=pkg['filename'].removeprefix('XJ01-transfer-').removesuffix('.zip')
    metadata=(json.dumps(dict(group=group,entries=pkg['entries'],rights=M['distribution']),ensure_ascii=False,indent=2)+'\n').encode()
    assert len(items)==len(pkg['entries']) and len(dates)==len(items)+1
    with zipfile.ZipFile(path,'w') as z:
        for r,f,d in zip(pkg['entries'],items,dates):
            verify(f,r['bytes'],r['sha256'])
            zip_member(z,r['path'],f,(2026,12,7,11,*d))
        zip_member(z,'MANIFEST.json',metadata,(2026,12,7,11,*dates[-1]),attrs=25165824)
    verify(path,pkg['bytes'],pkg['sha256'])
    with zipfile.ZipFile(path) as z:assert z.testzip() is None
    print('PASS exact historical wrapper',path.name,digest(path),flush=True)
    return path
def main():
    assert fitz.VersionBind=='1.26.7'
    rel=P['source_releases']; pkgs=M['packages']
    frlf=get(rel['NCL'],'NCL-06248-0001.pdf')
    wrapper(pkgs[0],[frlf],[(28,20),(32,2)])
    inner=WORK/'xj03-research-scans-retry-b02.zip'
    with inner.open('wb') as out,zipfile.ZipFile(NonSeek(out),'w') as z:
        for x,s in zip(P['b_inner_members'],P['archive_outer_metadata']['B']['inner_times']):
            f=get(rel['B'],x.get('release_name',x['name']),WORK/'B')
            verify(f,x['bytes'],x['sha256'])
            minute=23 if x['name'] in ('CN05335-11.pdf','TW06248-0002.pdf','download_receipt.json') else 22
            zip_member(z,x['name'],f,(2026,12,2,16,minute,s),attrs=2175008800,create_version=45)
    wrapper(pkgs[1],[inner],[(28,40),(32,4)])
    myzz=get(rel['MYZZ'],'NCL-06248-0003.pdf');byjl=get(rel['NCL'],'NCL-06248-0015.pdf')
    byjl_zip=WORK/'xj01-byjl-boundary-evidence-20261207.zip'
    with fitz.open(byjl) as doc,zipfile.ZipFile(byjl_zip,'w') as z:
        for x in P['c_byjl_members']:
            n=int(x['name'].split('_')[-1].split('.')[0])
            b=doc[n-1].get_pixmap(matrix=fitz.Matrix(1.3,1.3),colorspace=fitz.csRGB,alpha=False).tobytes('png')
            if len(b)!=x['bytes'] or hashlib.sha256(b).hexdigest()!=x['sha256']:raise RuntimeError('BYJL historical render mismatch')
            zip_member(z,x['name'],b,(2026,12,7,7,20,46),compression=8)
    images=get(rel['boundaries'],'xj01-historical-boundaries-52.zip'); sources=[myzz,byjl,byjl_zip]
    with zipfile.ZipFile(images) as z:
        assert z.testzip() is None
        for x in pkgs[2]['entries'][3:]:
            path=WORK/'C'/x['path'];path.parent.mkdir(parents=True,exist_ok=True)
            with z.open(x['path']) as f,path.open('wb') as dst:shutil.copyfileobj(f,dst,1024*1024)
            sources.append(path)
    wrapper(pkgs[2],sources,P['archive_outer_metadata']['C']['times'])
    (ROOT/'SHA256SUMS').write_text(''.join(x['sha256']+'  '+x['filename']+'\n' for x in pkgs[:3]))
    print('PASS exact original A/B/C package SHA256, 6 additional historical BYJL image hashes',flush=True)
if __name__=='__main__':main()
