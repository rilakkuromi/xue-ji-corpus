from pathlib import Path
from lxml import html
from collections import Counter,defaultdict
import re,json,hashlib
exec(open('follow-b27/screen.py').read().split('src=[]')[0])
p=Path('follow-b35')
early.update({'yx':'原機啓微','ll':'外科理例','qz':'錢氏小兒藥證直訣','wj':'外科精要','byz':'保嬰金鏡錄'})
src=[]; idx=defaultdict(list); gs=[]
for k,t in early.items():
 f={'yx':Path('follow-b34/原機啟微.html'),'wj':Path('myla-extra/jy.html')}.get(k,Path(k+'.html'))
 if not f.exists(): continue
 for x in parse(f,k,t):
  s=norm(x['text'])
  if len(s)<15:continue
  g=grams(s);i=len(src);src.append(x);gs.append(g)
  for z in g:idx[z].append(i)
print('early blocks',len(src),flush=True)
out=[]
for f in sorted(p.glob('g[0-9]*.html')):
 root=html.parse(str(f)).xpath('//div[contains(concat(" ",normalize-space(@class)," ")," mw-parser-output ")]')[0]
 sec=''; v=int(f.stem[1:]); para=0
 for e in root.iter():
  if e.tag in ('h2','h3','h4'):
   sec=e.text_content().strip()
  if e.tag!='p':continue
  para+=1
  if sec!='醫案':continue
  txt=e.text_content()+(e.tail or ''); q=e.getnext();
  while q is not None and (q.tag=='span' or (q.tag=='div' and 'position: absolute' in q.get('style',''))):
   txt+=(q.tail or '');q=q.getnext()
  s=re.sub(r'[\n\t\u200b]','',txt).strip()
  if len(norm(s))<12:continue
  n=norm(s);g=grams(n)
  c=Counter(i for z in g for i in idx.get(z,[]) if len(idx[z])<300)
  candidates=[]
  for i,n in c.most_common(8):
   if n<7:continue
   a=n/min(len(g),len(gs[i]));b=n/max(len(g),len(gs[i]))
   if a>.22 and b>.06:
    candidates.append(dict(coverage=round(a,3),whole=round(b,3),common=n,**src[i]))
  item={'vol':v,'paragraph':para,'text':s,'raw_file_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'explicit_xue':bool(voice.search(s)), 'matches':candidates}
  if candidates or item['explicit_xue']:out.append(item)
(p/'screen.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
print('matched or explicit',len(out),flush=True)
for r in out:
 if r['explicit_xue'] or not r['matches'] or r['matches'][0]['whole']<.15:
  print(r['vol'],r['paragraph'],r['explicit_xue'],[(m['key'],m['line'],m['whole']) for m in r['matches'][:3]],r['text'][:120])
