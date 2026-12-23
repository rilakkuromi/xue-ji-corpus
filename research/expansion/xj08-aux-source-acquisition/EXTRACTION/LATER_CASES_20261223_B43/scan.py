import re,json,collections,difflib
from pathlib import Path
from lxml import html
exec(Path('follow-b29/map.py').read_text().split('rows=[]')[0])
P=Path('follow-b63')
p=html.parse('by.html').xpath('//*[@data-sec="p"]')
old={x['p'] for x in json.load(open('follow-b59/scan.json'))}
old.update(x['earlier']['paragraph'] for x in map(json.loads,open('follow-b62/delivery/CASES.jsonl')))
pat=re.compile(r'(小兒|一兒|一童|一嬰|嬰兒|乳兒|產婦|孕婦|婦人|男子|女子|一人|一婦|一女|一男|一老|一儒|一僧|之子|之女|其子|其女|其弟|其妻|其母|令郎|令愛|令嗣|小子|幼子|兒子|兒患|兒年|子患|子年|子[一二三四五六七八九十]|母患|[一二三四五六七八九十]歲|月餘|乳母|先君|余(?:嘗|曾|適|曰|謂|治|診|用|問|往|在|見|令)|予(?:嘗|曾|適|曰|謂|治|診|用|問|往|在|見|令))')
out=[]
for i,e in enumerate(p,1):
 t=e.text_content().strip()
 if i in old or not pat.search(t) or len(t)<20 or len(t)>1700 or not re.search('用|服|治|愈|歿|死|瘥|不從|不信|診|投|而安|而退',t):continue
 q=norm(t);c=collections.Counter(k for z in grams(q) for k in index.get(z,[]));hits=[]
 for k,v in c.most_common(10):
  if v<3:continue
  n=sum(x.size for x in difflib.SequenceMatcher(None,q,norms[k],autojunk=False).get_matching_blocks())
  hits.append((round(n/len(q),3),round(n/len(norms[k]),3),k))
 hits.sort(reverse=True);b=hits[0] if hits else (0,0,-1)
 h=R[b[2]] if b[2]>=0 else {}
 out.append(dict(p=i,line=e.sourceline,text=t,coverage=b[0],other=b[1],best_id=h.get('id'),best_text=h.get('text'),best_file=h.get('file'),best_ref=h.get('ref')))
(P/'hits.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
print('selected',len(out),'weak',sum(x['coverage']<.65 for x in out))
for x in out:print(x['p'],x['coverage'],x['text'][:90],x['best_id'])
