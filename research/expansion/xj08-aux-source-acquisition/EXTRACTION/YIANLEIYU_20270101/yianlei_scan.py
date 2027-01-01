import urllib.request,re,html,json,hashlib,time,pathlib
s=pathlib.Path('yianlei.html').read_text()
a=re.findall(r'href="(/zh/book/CADAL02020107/chapter/[^"]+)"[^>]*rel="nofollow"[^>]*>(.*?)<',s)
out=[]
for i,(url,title) in enumerate(a,1):
 url='https://www.shidianguji.com'+html.unescape(url)
 try:
  b=pathlib.Path('yianlei.html').read_bytes() if title=='巽部' else urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()
  pathlib.Path(f'yianlei{i:02}.html').write_bytes(b)
  h=b.decode();p=[html.unescape(re.sub('<[^>]+>','',q)) for q in re.findall(r'<p class="i4upjN9E">(.*?)</p>',h,re.S)]
  hits=[{'p':n+1,'text':t,'prev':p[n-1] if n else '', 'next':p[n+1] if n+1<len(p) else ''} for n,t in enumerate(p) if re.search(r'薛|立[齋齊斎斋齐]|新甫',t)]
  out.append({'i':i,'title':title,'url':url,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'paragraphs':len(p),'chars':sum(map(len,p)),'hits':hits})
  print(title,len(p),len(hits),flush=True)
 except Exception as e:
  out.append({'i':i,'title':title,'url':url,'error':str(e)});print(title,e,flush=True)
 pathlib.Path('yianlei_screen.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 time.sleep(1)
