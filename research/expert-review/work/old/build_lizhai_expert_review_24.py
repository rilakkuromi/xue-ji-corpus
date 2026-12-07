#!/usr/bin/env python3
"""Assemble exact 23 archived whole-page JPEGs into a single offline HTML.
Use in a network-enabled machine or a clone of rilakkuromi/xue-ji-corpus.
python3 build_lizhai_expert_review_24.py --repo /path/to/clone
or omit --repo to download pinned files from public raw.githubusercontent.com.
Only publishes the output if every byte hash and case/page mapping matches.
"""
import argparse, base64, hashlib, json, re, subprocess, sys, urllib.request, io
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

REPO='rilakkuromi/xue-ji-corpus'
SCAN='7fa20ae6ba4607045548ca291dbe21d65fe6104f'
TRANSLATION='921cf2922a5ebe668c4bf03b823c18818cb3efc8'
SOURCE='668cdc7ed7b9f4a37ffb16da1386289df9b9311e'
MANIFEST_BLOB='2be2b6ed0436d6ac3642306b9b76fba763007b84'
TRANSLATION_BLOB='fc1a8ea20c93422a9c30883f465f10a1b605068d'
HERE=Path(__file__).resolve().parent

def gitblob(b): return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def sha(b): return hashlib.sha256(b).hexdigest()
def read(repo, commit, path, local):
    if local:
        return subprocess.check_output(['git','-C',str(local),'show',f'{commit}:{path}'])
    url=f'https://raw.githubusercontent.com/{repo}/{commit}/{path}'
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Lizhai-Expert-Review/1.0'}),timeout=120) as r: return r.read()

def verify_manifest(rows, cases):
    selected=[x for x in rows if x['case_id'] in {c['id'] for c in cases} and (x['case_id']!='XJ-ZTLY-C-V1-P036-1' or (x['witness_id']=='NCL-06248-0011' and x['source_page']==17))]
    assert len(selected)==29 and len({x['image_path'] for x in selected})==23
    for c in cases:
        rr=sorted((x for x in selected if x['case_id']==c['id']),key=lambda x:x['reading_order'])
        assert rr and [x['reading_order'] for x in rr]==list(range(1,len(rr)+1))
        assert all(x['page_count_for_case']==len(rr) and x['image_status']=='archived' and x['image_path'] and x['rights_status'].startswith('public_domain') for x in rr)
        expected=[(s['path'],s['sha256'],s['page'],s['order']) for s in c['scans']]
        actual=[(s['image_path'],s['image_sha256'],s['source_page'],s['reading_order']) for s in rr]
        assert actual==expected, c['id']
    return selected

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,help='local git clone containing all three pinned commits');p.add_argument('--template',type=Path,default=HERE/'lizhai_expert_review_24_preflight.html');p.add_argument('--out',type=Path,default=HERE/'lizhai_expert_review_24_offline.html');a=p.parse_args()
    html=a.template.read_text(encoding='utf-8');cases=json.loads(re.search(r'<script id="case-data" type="application/json">(.*?)</script>',html,re.S)[1]);assert len(cases)==24
    manifest=read(REPO,SCAN,'research/scan_images/manifest.jsonl',a.repo);assert gitblob(manifest)==MANIFEST_BLOB,'Manifest blob mismatch'
    tr=read(REPO,TRANSLATION,'research/vernacular_reading/pilot_24_v1.jsonl',a.repo);assert gitblob(tr)==TRANSLATION_BLOB,'Translation blob mismatch'
    translations=[json.loads(l) for l in tr.splitlines() if l.strip()];assert [t['case_id'] for t in translations]==[c['id'] for c in cases]
    for c,t in zip(cases,translations):
        assert c['translation']==t['translation'] and c['sha']==t['source_blob'] and t['source_commit']==SOURCE
        raw=read(t['source_repo'],SOURCE,t['source_path'],a.repo);assert gitblob(raw)==t['source_blob'],c['id']
        body=raw.decode('utf-8').split('## 简体正文',1)[1].split('## 底本',1)[0].split('\n>',1)[0].strip()
        assert body==c['body'],f'Simplified text mismatch: {c["id"]}'
    selected=verify_manifest([json.loads(l) for l in manifest.splitlines() if l.strip()],cases)
    unique={x['image_path']:x for x in selected}
    def load(item):
        path,x=item; b=read(REPO,SCAN,path,a.repo)
        assert sha(b)==x['image_sha256'],f'Image SHA-256 mismatch: {path}'
        assert b[:2]==b'\xff\xd8' and b[-2:]==b'\xff\xd9',f'Invalid JPEG: {path}'
        try:
            from PIL import Image
        except ImportError:
            raise SystemExit('Install Pillow: python3 -m pip install Pillow')
        with Image.open(io.BytesIO(b)) as im:
            assert im.format=='JPEG' and im.size==(x['image_width'],x['image_height']),path
            im.load()
        print('PASS',path,len(b),flush=True)
        return path,'data:image/jpeg;base64,'+base64.b64encode(b).decode('ascii'),{'path':path,'sha256':sha(b),'bytes':len(b),'width':x['image_width'],'height':x['image_height']}
    with ThreadPoolExecutor(max_workers=4) as pool: loaded=list(pool.map(load,unique.items()))
    data={k:v for k,v,_ in loaded};assert len(data)==23
    marker='<script id="image-data" type="application/json">{}</script>';assert html.count(marker)==1
    html=html.replace(marker,'<script id="image-data" type="application/json">'+json.dumps(data,separators=(',',':'))+'</script>')
    html=html.replace('data-release="preflight"','data-release="embedded"',1)
    html=html.replace('预验版 · 尚未内嵌书影','离线专家试审包 · 23张原始整页书影')
    a.out.parent.mkdir(parents=True,exist_ok=True);tmp=a.out.with_suffix('.tmp');tmp.write_text(html,encoding='utf-8');tmp.replace(a.out)
    log={'cases':24,'unique_images':23,'page_references':29,'cross_page_cases':5,'scan_commit':SCAN,'translation_commit':TRANSLATION,'simplified_commit':SOURCE,'all_hashes_verified':True,'images':[v for _,_,v in loaded],'html_sha256':sha(a.out.read_bytes())}
    a.out.with_suffix('.assembly.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf-8');print('ASSEMBLED',a.out,'bytes',a.out.stat().st_size)
if __name__=='__main__':main()
