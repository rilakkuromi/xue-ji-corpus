"""Local Paddle PP-OCR pass with real per-column bbox and source side; never reads network."""
import concurrent.futures as cf,json,re,os,threading,hashlib,sys
from pathlib import Path
import fitz
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageChops
from rapidocr_onnxruntime import RapidOCR
PDF=os.environ.get('HCH_INPUT','/tmp/xj08a02/HCH-06024.pdf')
OUT=Path(os.environ.get('HCH_OUTPUT','rapid_bulk'))
OUT.mkdir(exist_ok=True,parents=True)
SOURCE='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-a02-20261215-v1/HCH-06024.pdf'
THREAD=threading.local()
def session():
    if not hasattr(THREAD,'o'): THREAD.o=RapidOCR(intra_op_num_threads=1,inter_op_num_threads=1,use_cuda=False)
    return THREAD.o
def flatten(k):
    return ImageOps.autocontrast(ImageOps.invert(ImageChops.subtract(k.filter(ImageFilter.GaussianBlur(12)),k)),cutoff=(2,5))
def ord_boxes(x):
    # A ruled leaf is arranged in vertical columns. Sort by x-band, then top to bottom.
    buckets=[]
    for r in sorted(x,key=lambda q:-q['x']):
        if buckets and abs(buckets[-1][0]['x']-r['x'])<=14: buckets[-1].append(r)
        else:buckets.append([r])
    for j,k in enumerate(buckets,1):
        for i,r in enumerate(sorted(k,key=lambda q:q['y']),1):
            r['col_group']=j;r['within_col']=i
            yield r
def work(i):
    file=OUT/f'{i:03}.json'
    if file.exists():return i,'already'
    # For this source the red channel suppresses much of the modern red mark.
    with fitz.open(PDF) as d:
        pg=d[i-1]
        p=pg.get_pixmap(matrix=fitz.Matrix(3.10,3.10),colorspace=fitz.csRGB)
        im=Image.frombytes('RGB',(p.width,p.height),p.samples).getchannel('R')
    w,h=im.size; sides=[]
    for side,(x0,x1) in [('R',(.382,.749)),('L',(.010,.382))]:
        rect=tuple(round(z) for z in (w*x0,h*.071,w*x1,h*.970))
        im2=flatten(im.crop(rect))
        items,tm=session()(np.repeat(np.asarray(im2)[:,:,None],3,axis=2),use_cls=False)
        rows=[]; rejected=0
        for quad,txt,conf in (items or []):
            if not txt or not re.search(r'[\u3400-\u9fff]',txt):rejected+=1;continue
            X=[z[0] for z in quad];Y=[z[1] for z in quad]
            width=max(X)-min(X);height=max(Y)-min(Y)
            if height<20 or (width>2.7*height and len(txt)>5):rejected+=1;continue
            rows.append({'quad_on_crop_px':[[round(a,1),round(b,1)] for a,b in quad],'x':round(sum(X)/len(X),1),'y':round(min(Y),1),'text_ocr':txt,'model_conf':round(conf,4),'short_fragment':len(txt)<=2})
        cols=list(ord_boxes(rows))
        # Bounding boxes are preserved: grouping is only the initial reading order.
        sides.append({'side':side,'crop_px':list(rect),'columns_and_fragments':cols,'rejected_non_text_boxes':rejected,'machine_cjk_glyphs':sum(len(re.findall(r'[\u3400-\u9fff]',c['text_ocr'])) for c in cols),'visual_status':'unreviewed_ocr','is_blank':None})
    row={'source_file':'HCH-06024.pdf','asset_url':SOURCE,'pdf_page':i,'scan_shape_px':[w,h],'tall_frame_possible_cover':bool(p.height>p.width*.83),'reading_order':['R','L'],'halves':sides,'model_layer':'rapidocr_onnxruntime_PP-OCRv4'}
    tmp=file.with_suffix('.tmp');tmp.write_text(json.dumps(row,ensure_ascii=False,separators=(',',':'))+'\n');tmp.replace(file)
    return i,sum(s['machine_cjk_glyphs'] for s in sides)
if __name__=='__main__':
    order=list(range(1,301))
    with cf.ThreadPoolExecutor(max_workers=int(os.environ.get('HCH_WORKERS','6'))) as e:
        for x in e.map(work,order):print(*x,flush=True)
