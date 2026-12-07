#!/usr/bin/env python3
"""Recover six exact PDF streams and create deterministic clean archive. No network writes."""
import argparse, hashlib, json, pathlib, shutil, time, urllib.request, zipfile
from urllib.parse import quote
HERE = pathlib.Path(__file__).resolve().parent
EXPECTED = 'd09cb6a4328bc62d64eb9fe819efef105d0567a7e1ab20f241e0f5361e84be83'
SIZE = 257599844
UA = 'XJ06HistoricalMedicineResearch/1.0 (https://github.com/rilakkuromi/xue-ji-corpus)'
def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def check(p,row):
    if p.stat().st_size != row['bytes'] or digest(p) != row['sha256']:
        raise ValueError('Original byte mismatch: '+row['id'])
def download(row,p):
    name=row['filename']
    m=hashlib.md5(name.encode('utf-8')).hexdigest()
    direct='https://upload.wikimedia.org/wikipedia/commons/'+m[0]+'/'+m[:2]+'/'+quote(name)
    for url in [direct,row['source_download']]:
        for attempt in range(2):
            try:
                with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=120) as response, p.open('wb') as out:
                    shutil.copyfileobj(response,out,1024*1024)
                check(p,row)
                return url
            except Exception as e:
                p.unlink(missing_ok=True)
                print('Retry',row['id'],type(e).__name__,str(e)[:160],flush=True)
                time.sleep(2)
    raise RuntimeError('No exact source acquired: '+row['id'])
def main():
    a=argparse.ArgumentParser()
    a.add_argument('--out',type=pathlib.Path,required=True)
    a.add_argument('--input-zip',type=pathlib.Path)
    a.add_argument('--historical-renders',type=pathlib.Path)
    args=a.parse_args()
    out=args.out; out.mkdir(parents=True,exist_ok=True)
    rows=json.loads((HERE/'public_witness_sources.json').read_text(encoding='utf-8'))
    source_zip=zipfile.ZipFile(args.input_zip) if args.input_zip else None
    if source_zip and source_zip.testzip() is not None: raise ValueError('ZIP CRC')
    obtained=[]
    try:
        for row in sorted(rows,key=lambda x:x['id']):
            p=out/(row['id']+'.pdf')
            if p.exists(): check(p,row); method='existing verified bytes'
            elif source_zip:
                matches=[n for n in source_zip.namelist() if not n.startswith('__MACOSX/') and (n.split('_')[0]==row['id'] or n==row['id']+'.pdf')]
                if len(matches)!=1: raise ValueError('ambiguous source: '+row['id'])
                with source_zip.open(matches[0]) as src,p.open('wb') as dst: shutil.copyfileobj(src,dst)
                check(p,row); method='verified archive member'
            else: method=download(row,p)
            obtained.append(dict(row,acquisition=method))
    finally:
        if source_zip: source_zip.close()
    pack=out/'xj06-original-pdfs-v1.zip'
    with zipfile.ZipFile(pack,'w',compression=zipfile.ZIP_STORED,allowZip64=True) as z:
        for row in obtained:
            name=row['id']+'.pdf'
            info=zipfile.ZipInfo(name,(1980,1,1,0,0,0)); info.create_system=0; info.external_attr=0x20
            z.writestr(info,(out/name).read_bytes())
    if pack.stat().st_size!=SIZE or digest(pack)!=EXPECTED: raise ValueError('Clean ZIP mismatch')
    with zipfile.ZipFile(pack) as z:
        if z.testzip() is not None: raise ValueError('Clean ZIP CRC')
    (out/'PROVENANCE.json').write_text(json.dumps(obtained,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (out/'SHA256SUMS').write_text(''.join(row['sha256']+'  '+row['id']+'.pdf\n' for row in obtained)+EXPECTED+'  '+pack.name+'\n',encoding='utf-8')
    if args.historical_renders:
        if digest(args.historical_renders)!='fd267307c36e3887de31a1856cee0e213d3467ff6a29ffdc585372c10859cced': raise ValueError('Historical render ZIP mismatch')
        records=json.loads((HERE/'historical_render_manifest.json').read_text(encoding='utf-8'))
        with zipfile.ZipFile(args.historical_renders) as z:
            if z.testzip() is not None: raise ValueError('Historical render ZIP CRC')
            for r in records:
                b=z.read(r['archive_member'])
                if len(b)!=r['bytes'] or hashlib.sha256(b).hexdigest()!=r['sha256']: raise ValueError(r['name'])
        print('Historical image members verified:',len(records))
    print('Verified PDFs:',len(obtained),'clean ZIP SHA-256:',EXPECTED)
if __name__=='__main__': main()
