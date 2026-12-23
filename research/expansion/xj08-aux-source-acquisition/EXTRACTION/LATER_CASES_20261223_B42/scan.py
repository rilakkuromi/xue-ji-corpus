from pathlib import Path
from lxml import html
import json,re,collections,difflib
exec(Path('follow-b29/map.py').read_text().split('rows=[]')[0])
P=Path('follow-b62')
B=html.parse('by.html').xpath('//*[@data-sec="p"]');Z=html.parse('follow-b58/zzzs-youke.html').xpath('//*[@data-sec="p"]')
bindex=collections.defaultdict(list);bn=[]
for i,e in enumerate(B):
 s=norm(e.text_content());bn.append(s)
 for g in grams(s):bindex[g].append(i)
old={x['paragraph'] for f in Path('follow-b58/delivery').glob('CASES_*.jsonl') for x in map(json.loads,open(f))}
pat=re.compile(r'(?:^|[。；：\n　〕])\s*(?:又)?(?:有)?(?:一(?:小兒|兒|婦人|產婦|婦|女子|女|男子|男|儒者|人|老翁|老婦)|(?:余|予|先君)(?:治|嘗治|診|見)|[^。；：，\n]{2,10}(?:之子|之女|令郎|令愛|幼子|長子|次子|子年|子患|子七歲|母患|子五歲))')
out=[]
for i,e in enumerate(Z,1):
 if i in old: continue
 t=e.text_content();aa=list(pat.finditer(t))
 if not aa:continue
 for j,m in enumerate(aa):
  a=m.start()+(1 if t[m.start():m.start()+1] in '。；：\n　〕' else 0);b=aa[j+1].start() if j+1<len(aa) else len(t)
  if b<len(t) and t[b] in '。；':b+=1
  s=t[a:b].strip();q=norm(s)
  if len(q)<18 or not re.search('治|服|用|愈|歿|死|瘥|安|診|投',s):continue
  g=grams(q);c=collections.Counter(k for z in g for k in bindex.get(z,[]));hits=[]
  for k,v in c.most_common(10):
   if v<3:continue
   nn=sum(z.size for z in difflib.SequenceMatcher(None,q,bn[k],autojunk=False).get_matching_blocks())
   if nn>=20 and nn/len(q)>=.45 and nn/len(bn[k])>=.35:hits.append((round(nn/len(q),3),round(nn/len(bn[k]),3),k+1))
  if hits:
   hits.sort(reverse=True)
   out.append({'p':i,'line':e.sourceline,'start':a,'end':b,'text':s,'prior_tag':re.findall('〔([^〕]+)〕',t[:a])[-1:] or [],'matches':hits[:3],'block_prefix':t[:a][-120:]})
(P/'hits.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('matched',len(out),'paragraphs',len({x['p'] for x in out}))
for x in out:
 print(x['p'],x['prior_tag'],x['matches'][:1],x['text'][:100])
