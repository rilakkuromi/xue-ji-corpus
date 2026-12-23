from lxml import html
from pathlib import Path
import json,re,hashlib,collections,difflib
exec(Path('follow-b29/map.py').read_text().split('rows=[]')[0])
P=Path('follow-b59')
p=html.parse('by.html').xpath('//*[@data-sec="p"]')
pat=re.compile(r'^(?:又)?(?:有)?一(?:小兒|兒|男|女|婦|產婦|人)|^(?:余|予|先君)(?:治|嘗治|診|見)|^[^。；，\n]{2,10}(?:之子|之女|令郎|令愛|幼子|長子|次子|子年|子患|子七歲|母患|子五歲)')
out=[]
for n,e in enumerate(p,1):
 t=e.text_content().strip()
 if not pat.search(t) or not re.search(r'用|服|治|愈|歿|死|瘥|不從|不信|診|投|而安|而痊|而退',t):continue
 q=norm(t)
 if len(q)<16:continue
 g=grams(q);c=collections.Counter(k for z in g for k in index.get(z,[]));best=[]
 for k,v in c.most_common(15):
  if v<2:continue
  nn=sum(z.size for z in difflib.SequenceMatcher(None,q,norms[k],autojunk=False).get_matching_blocks())
  best.append((nn/len(q),nn/len(norms[k]),k))
 best.sort(reverse=True)
 b=best[0] if best else (0,0,-1)
 out.append(dict(p=n,line=e.sourceline,text=t,coverage=round(b[0],3),other=round(b[1],3),best_id=R[b[2]]['id'] if b[2]>=0 else None,best_text=R[b[2]]['text'] if b[2]>=0 else None))
(P/'scan.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('total',len(p),'selected',len(out),'weak',sum(x['coverage']<.65 for x in out))
for x in out:
 if x['coverage']<.65: print(x['p'],x['coverage'],x['text'][:220], 'MATCH',x['best_id'],str(x['best_text'])[:80])
