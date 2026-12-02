"""Render only verified DjVu originals; never infer original leaf numbering or visual review."""
import json,hashlib,pathlib,subprocess,sys
from PIL import Image
p=pathlib.Path(__file__).resolve().parent
src=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
registry=json.loads((p/'scan_sources_batch02.json').read_text())['items']
selected={'CADAL06040582':list(range(1,46)), 'CADAL06040584':list(range(1,21)), 'CADAL06040586':list(range(1,21)), 'CADAL06040587':list(range(1,6))}
receipts=[]
for r in registry:
    if r['id'] not in selected: continue
    a=r['actual_receipt']; f=src/a['filename']
    with f.open('rb') as s: assert hashlib.file_digest(s,'sha256').hexdigest()==a['sha256']
    n=int(subprocess.check_output(['djvused',str(f),'-e','n'],text=True).strip())
    assert n==r['bundled_page_form_count']
    for page in selected[r['id']]:
        assert page<=n
        ppm=out/(r['id']+f'-p{page:03d}.ppm')
        target=ppm.with_suffix('.jpg')
        subprocess.run(['ddjvu','-format=ppm',f'-page={page}','-size=1800x1800',str(f),str(ppm)],check=True)
        with Image.open(ppm) as im:
            im.convert('RGB').save(target,quality=92)
        ppm.unlink()
        receipts.append(dict(witness=r['id'],physical_page=page,filename=target.name,source_sha256=a['sha256'],render_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),status='decoded_not_visually_reviewed'))
(out/'render_manifest.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2))
print('XJ03_RENDER',len(receipts))
