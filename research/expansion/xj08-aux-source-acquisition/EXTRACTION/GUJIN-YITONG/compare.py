from lxml import html
from collections import Counter,defaultdict
from difflib import SequenceMatcher
from hashlib import sha256
import re,json
def read(f):
 raw=open(f+'.html','rb').read()
 print(f,len(raw),sha256(raw).hexdigest())
 m=html.fromstring(raw).xpath('//main')[0]; v='卷首'; h={}; count=Counter(); out=[]
 for el in m:
  t=' '.join(el.text_content().split()); d=el.get('data-sec','')
  if d=='h1':
   h={}
   if t.startswith('卷'):v=t
  if d.startswith('h'):h={k:n for k,n in h.items() if k<d};h[d]=t
  if d=='p':
   count[v]+=1
   out.append((v,count[v],list(h.values()),t))
 return out
def norm(t):return ''.join(re.findall(r'[一-鿿]',t)).translate(str.maketrans('裏症痊瘳巳','裡證愈愈已'))
def grams(t):return {t[i:i+4] for i in range(len(t)-3)}
a=read('gj')
rx=re.compile(r'^(?:一|有一|嘗治|余治|予治|余嘗|予嘗|曾治|汪治|薛治|甫治|有人)(?:男子|婦|人|女|兒|老|男|治)|(?:而愈|遂愈|不數日而|而歿|而死|得愈|乃愈)')
aa=[x for x in a if x[0] in ('卷之八十','卷之八十一') and rx.search(x[3])]
indexes={}
for f in ('fy','xf','ll'):
 rows=read(f); ns=[norm(x[3]) for x in rows]; gs=[grams(s) for s in ns]; inv=defaultdict(set)
 for i,g in enumerate(gs):
  for k in g:inv[k].add(i)
 indexes[f]=(rows,ns,gs,inv)
out=[]
for vol,i,h,t in aa:
 s=norm(t); g=grams(s); matches={}
 for f,(rows,ns,gs,inv) in indexes.items():
  counts=Counter(j for k in g for j in inv.get(k,()))
  shortlisted=sorted(counts,key=lambda j:(-counts[j],j))[:6]
  result=sorted(((SequenceMatcher(None,s,ns[j],autojunk=False).ratio(),j) for j in shortlisted),key=lambda e:(-e[0],e[1]))
  if result and result[0][0]>=.35:
   score,j=result[0]
   vv,ii,hh,tt=rows[j]
   matches[f]={'volume':vv,'para_in_volume':ii,'heading':hh,'score':round(score,4),'opening':tt[:20]}
 out.append({'volume':vol,'para_in_volume':i,'heading':h,'opening':t[:22],'paragraph_sha256':sha256(t.encode()).hexdigest(),'ranked_top_per_source':matches,'status':'machine_triage_unattributed'})
with open('xwalk.jsonl','w') as w:
 for x in out:w.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
for x in out:
 if (x['volume'],x['para_in_volume']) in [('卷之八十',i) for i in (347,348,350,354)]+[('卷之八十一',i) for i in (55,62,63,74,81)]:print(x)
print('counts',len(aa),Counter(x[0] for x in aa),{f:sum(x['ranked_top_per_source'].get(f,{}).get('score',0)>=.70 for x in out) for f in indexes})
