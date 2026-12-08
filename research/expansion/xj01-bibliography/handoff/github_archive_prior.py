#!/usr/bin/env python3
"""Recover previously pinned original bytes and historical render hashes for GitHub-only handoff."""
import hashlib,json,pathlib,subprocess,sys,urllib.request,urllib.parse,time,zipfile,shutil,re
ROOT=pathlib.Path(__file__).resolve().parent
PLAN=json.loads((ROOT/'github_archive_plan.json').read_text())
OUT=pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True,exist_ok=True)
UA='XJ01HistoricalBibliography/1.0 (https://github.com/rilakkuromi/xue-ji-corpus)'
def hashfile(p,alg='sha256'):
    with p.open('rb') as f:return hashlib.file_digest(f,alg).hexdigest()
def check(p,r):
    if p.stat().st_size!=r['bytes'] or hashfile(p)!=r['sha256'] or hashfile(p,'sha1')!=r['sha1']:raise ValueError('Pinned original mismatch '+r['asset_id'])
def request(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=180)
def rights(r):
    title='File:'+r['filename']
    params={'action':'query','titles':title,'prop':'imageinfo','iiprop':'url|size|sha1|extmetadata','format':'json','formatversion':'2'}
    with request('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params)) as f:data=json.load(f)
    p=data['query']['pages'][0]; i=p['imageinfo'][0]; md=i['extmetadata']
    license=md.get('LicenseShortName',{}).get('value','')
    copyrighted=md.get('Copyrighted',{}).get('value','')
    if i['size']!=r['bytes'] or i['sha1'].lower()!=r['sha1'].lower():raise ValueError('Commons metadata byte identity mismatch '+r['asset_id'])
    if not (('public domain' in license.lower() or license.lower() in ('pd','pdm')) and copyrighted.lower()=='false'):raise ValueError('No file-specific public-domain clearance '+r['asset_id']+' '+license+' '+copyrighted)
    return {'title':p['title'],'license':license,'copyrighted':copyrighted,'source_page':i['descriptionurl'],'actual_download_url':i['url'],'sha1':i['sha1'],'bytes':i['size']}
def recover(r,target,metadata):
    if r['existing_release']:
        x=r['existing_release']; subprocess.run(['gh','release','download',x['tag'],'--repo','rilakkuromi/xue-ji-corpus','--pattern',x['filename'],'--dir',str(target.parent)],check=True)
        p=target.parent/x['filename']
        if p!=target:p.rename(target)
    else:
        for attempt in range(3):
            try:
                with request(metadata['actual_download_url']) as src,target.open('wb') as dst:shutil.copyfileobj(src,dst,1024*1024)
                check(target,r);break
            except Exception:
                target.unlink(missing_ok=True)
                if attempt==2:raise
                time.sleep(3)
    check(target,r)
def writejson(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def originals():
    rows=[]
    for r in PLAN['originals']:
        if r['existing_release']:continue
        md=rights(r);p=OUT/(r['asset_id']+'.pdf');recover(r,p,md)
        rows.append(dict(r,public_copy_rights=md,archived_filename=p.name))
        print('PASS original',p.name,r['sha256'],flush=True)
    assert len(rows)==2
    writejson(OUT/'PROVENANCE.json',rows)
    (OUT/'SHA256SUMS').write_text(''.join(r['sha256']+'  '+r['archived_filename']+'\n' for r in rows))
def render():
    import fitz
    assert fitz.VersionBind=='1.26.7'
    manifest=[]
    for r in PLAN['originals']:
        if r['asset_id'] not in ('NCL-06248-0002','NCL-06248-0003'):continue
        md=rights(r);p=OUT/(r['asset_id']+'.pdf');recover(r,p,md)
        doc=fitz.open(p); assert len(doc)==r['physical_pages']
        for q in PLAN['existing_derivative_rows']:
            if q['asset_id']!=r['asset_id']:continue
            for edge in ('start','end'):
                n=q[edge+'_pdf_page']; page=doc[n-1]; s=2400/max(page.rect.width,page.rect.height)
                b=page.get_pixmap(matrix=fitz.Matrix(s,s),colorspace=fitz.csRGB,alpha=False).tobytes('png')
                digest=hashlib.sha256(b).hexdigest()
                if digest!=q[edge+'_page_image_sha256']:raise ValueError('Historical render mismatch '+str(q['volume'])+' '+edge)
                name=f"historical_boundaries/{r['asset_id']}/v{q['volume']:02d}_{edge}_p{n:04d}.png"
                f=OUT/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
                manifest.append({'path':name,'bytes':len(b),'sha256':digest,'source_sha256':r['sha256'],'attribution':r['attribution'],'source_page':md['source_page']})
        doc.close();p.unlink()
    assert len(manifest)==52
    writejson(OUT/'RENDER_MANIFEST.json',manifest)
    pack=OUT/'xj01-historical-boundaries-52.zip'
    with zipfile.ZipFile(pack,'w',compression=zipfile.ZIP_STORED) as z:
        for x in manifest:z.write(OUT/x['path'],x['path'])
    with zipfile.ZipFile(pack) as z:
        assert z.testzip() is None
        for x in manifest:assert hashlib.sha256(z.read(x['path'])).hexdigest()==x['sha256']
    (OUT/'SHA256SUMS').write_text(hashfile(pack)+'  '+pack.name+'\n'+hashfile(OUT/'RENDER_MANIFEST.json')+'  RENDER_MANIFEST.json\n')
    print('PASS 52 historical image hashes',flush=True)
if __name__=='__main__':
    {'originals':originals,'render':render}[sys.argv[1]]()
