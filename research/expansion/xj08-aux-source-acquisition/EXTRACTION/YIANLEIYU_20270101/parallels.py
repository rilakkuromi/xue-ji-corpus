import urllib.request,urllib.parse,re,html,json,hashlib,pathlib
books=[('明醫雜著','因累婚'),('內科摘要','喜其慎疾'),('內科摘要','俾其外寢'),('校註婦人良方','夫婦異處'),('女科撮要','夫婦異處'),('古今醫案按','犯房過乎'),('外科發揮','每自喜壯實')]
results=[]
for b,term in books:
 p=pathlib.Path(b+'.html');u='https://jicheng.tw/tcm/book/'+urllib.parse.quote(b)+'/index.html'
 try:
  if not p.exists():p.write_bytes(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read())
  h=p.read_text();para=re.findall(r'<div data-sec="p"[^>]*>(.*?)</div>',h,re.S)
  hits=[{'paragraph':i+1,'text':html.unescape(re.sub('<[^>]*>','',t)).strip()} for i,t in enumerate(para) if term in html.unescape(re.sub('<[^>]*>','',t))]
  results.append({'book':b,'url':u,'term':term,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'hits':hits});print(b,term,hits[:2],flush=True)
 except Exception as e: print(b,term,e,flush=True)
pathlib.Path('parallel.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
