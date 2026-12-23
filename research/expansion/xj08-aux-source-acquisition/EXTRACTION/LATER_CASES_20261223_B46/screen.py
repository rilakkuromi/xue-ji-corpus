from pathlib import Path
import sys
workdir=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
import re,html,json,hashlib,urllib.parse,bisect
rows=[];sources=[]
for f in sorted(workdir.glob('*.html')):
 b=f.read_bytes(); t=b.decode('utf-8'); nl=[m.start() for m in re.finditer("\\n",t)]; p=[]; heading=''
 for m in re.finditer(r'<div data-sec="([^"]+)">(.*?)</div>', t,re.S):
  ty,raw=m.groups(); text=html.unescape(re.sub(r'<[^>]+>','',raw)).strip()
  if ty!='p': heading=text;continue
  if text:p.append((heading,text,bisect.bisect_left(nl,m.start())+1))
 hits=[]
 for i,(h,s,l) in enumerate(p):
  if re.search(r'薛[氏己已巳立新]|立[齋斎斋]|新甫',s): hits.append(i)
 # eligible full paragraphs, including next paragraphs that start as patients after Xue named
 spans=set(hits)
 for i in hits:
  for j in range(i+1,min(i+4,len(p))):
   if p[j][0]!=p[i][0]:break
   if re.search(r'^(又?一[人男婦女兒童小幼]|又?治|一儒|一士|一老|一產婦|一富|一貴)',p[j][1]):spans.add(j)
   else:break
 for i in sorted(spans):
  h,s,l=p[i]
  rows.append({'book':f.stem,'paragraph':i+1,'html_line':l,'heading':h,'text':s,'explicit_name':i in hits})
 sources.append({'title':f.stem,'url':'https://jicheng.tw/tcm/book/'+'/'.join(urllib.parse.quote(s) for s in f.stem.split('-'))+'/index.html','bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'paragraphs':len(p),'direct_hits':len(hits),'spans':len(spans)})
print('books',len(sources),'paragraphs',sum(x['paragraphs'] for x in sources),'spans',len(rows))
(workdir/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2));(workdir/'sources.json').write_text(json.dumps(sources,ensure_ascii=False,indent=2))
for r in rows:
 if re.search(r'(?:(?:一|二|三|數|四|五)\s*(?:婦人|婦|男子|女人|女子|小兒|人|儒者|士人|老人|童子|兒)|治[\w]{2,6}(?:子|孫|妻|母|女|夫人|公)|余治|予治|曾治|嘗治|其妻|其子)',r['text']): print(r['book'],r['paragraph'],r['html_line'],r['heading'],r['text'][:230])
