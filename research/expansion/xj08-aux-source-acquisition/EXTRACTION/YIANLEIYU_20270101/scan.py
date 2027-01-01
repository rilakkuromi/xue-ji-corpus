import urllib.request,urllib.parse,re,html,json,hashlib,time
from pathlib import Path
books=['產科發蒙','女科折衷纂要','保產輯要','醫學從眾錄','醫方集解','幼幼集成','簡明醫彀','外科備要']
out=[]
for t in books:
 u='https://jicheng.tw/tcm/book/'+urllib.parse.quote(t)+'/index.html'
 try:
  b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=35).read()
  Path(t+'.html').write_bytes(b)
  s=b.decode(errors='replace')
  paras=[]
  # html source per physical div
  for m in re.finditer(r'<div data-sec="p"[^>]*>(.*?)</div>',s,re.S):
   v=html.unescape(re.sub('<[^>]+>','',m.group(1)))
   paras.append(v)
  hits=[{'i':i+1,'text':v,'prev':paras[i-1] if i>0 else '', 'next':paras[i+1] if i+1<len(paras) else ''} for i,v in enumerate(paras) if re.search(r'薛[己已巳氏鎧铠新]|薛立|立[齋齊斎斋齐]|新甫',v)]
  out.append({'book':t,'url':u,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'paragraphs':len(paras),'chars':sum(map(len,paras)),'hits':hits})
  print(t,len(paras),len(hits),flush=True)
 except Exception as e:
  out.append({'book':t,'url':u,'error':str(e)});print(t,e,flush=True)
 Path('screen.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 time.sleep(1)
