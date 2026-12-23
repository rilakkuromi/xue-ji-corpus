import re,html,json,pathlib,difflib,collections,sys
# usage: python compare.py <case-jsonl> <html-directory> <output-json>
core_path,html_dir,output=sys.argv[1:4]
pmap={'NKZY':'內科摘要','NKCZ':'女科撮要','WKSY':'外科樞要','WKFH':'外科發揮','ZTLY':'正體類要','KCLY':'口齒類要','LYJY':'癘瘍機要'}
def norm(s):return re.sub(r'[^\u3400-\u9fff]','',s)
p={}
for k,v in pmap.items():
 f=pathlib.Path(html_dir)/(v+'.html');
 if not f.exists():continue
 p[k]=[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in re.findall(r'<div data-sec="p">(.*?)</div>',f.read_text(),re.S)]
out=[]
for c in map(json.loads,open(core_path)):
 k=c['id'].split('-')[1]
 if k not in p:continue
 v=norm(c['body'])
 if len(v)<24:continue
 can=[]
 for j,q in enumerate(p[k]):
  n=norm(q)
  if v in n:can=[];break
  if len(n)>len(v)*1.6 or len(n)<len(v)*.8:continue
  if v[:8] not in n and v[-8:] not in n:continue
  score=difflib.SequenceMatcher(None,v,n,autojunk=False).ratio()
  if score>.90:can.append((score,j,n,q))
 if not can:continue
 score,j,n,q=max(can)
 diff=[(v[a:b],n[d:e],a,b) for op,a,b,d,e in difflib.SequenceMatcher(None,v,n,autojunk=False).get_opcodes() if op!='equal']
 if any(re.search('[不無未勿死歿愈痊渴寒熱左協右男女]',a+b) for a,b,_,_ in diff):
  out.append(dict(id=c['id'],body=c['body'],book=pmap[k],paragraph=j,source=q,score=score,diff=diff))
print('candidate',len(out))
for a in out:print(a['id'],a['book'],a['paragraph'],a['diff'],a['body'][:40])
json.dump(out,open(output,'w'),ensure_ascii=False,indent=2)
