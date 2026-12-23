import fitz, numpy as np, os, subprocess, json
from PIL import Image
from scipy import ndimage
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
dir=Path('/tmp/b59/ocr');dir.mkdir(exist_ok=True)
def run(v,p):
 f=Path('/tmp/b56/yizong')/f'{13376266+v}.pdf'
 out=dir/f'v{v}-{p:03}.txt'
 if out.exists():return v,p
 with fitz.open(f) as d:
  pix=d[p-1].get_pixmap(matrix=fitz.Matrix(2.9,2.9),colorspace=fitz.csGRAY)
  a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width).astype('float32')
 h,w=a.shape
 bw=a<(ndimage.gaussian_filter(a,10)-13)
 vertical=ndimage.binary_opening(bw,structure=np.ones((105,1),bool))
 horizontal=ndimage.binary_opening(bw,structure=np.ones((1,105),bool))
 cleared=~(bw&~ndimage.binary_dilation(vertical|horizontal,structure=np.ones((3,3),bool)))
 # actual character frame is within the broad area; no text clipped narrowly
 a=cleared[int(h*.16):int(h*.94),int(w*.02):int(w*.995)]
 tmp=dir/f'v{v}-{p:03}.png'
 Image.fromarray(a.astype('uint8')*255).save(tmp)
 cmd=['tesseract',str(tmp),'stdout','--tessdata-dir','/tmp/b59/tessdata','-l','chi_tra_vert_best','--psm','5']
 proc=subprocess.run(cmd,capture_output=True,text=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'},timeout=35)
 out.write_text(proc.stdout,encoding='utf8')
 tmp.unlink()
 return v,p
if __name__=='__main__':
 tasks=[(v,p) for v,n in [(3,108),(4,128),(1,140),(2,118)] for p in range(3,n+1)]
 with ProcessPoolExecutor(max_workers=7) as e:
  fs=[e.submit(run,v,p) for v,p in tasks]
  for i,f in enumerate(as_completed(fs),1):
   try: f.result()
   except Exception as ex: print('ERROR',ex,flush=True)
   if i%25==0: print(i,len(tasks),flush=True)
