from pathlib import Path
from lxml import html
from collections import defaultdict,Counter
import re,json,hashlib
from difflib import SequenceMatcher
S=['fy','xf','ll','sy','by','nk','nv','my','kc','ly','zt','fl']
def parse(f):
 t=html.fromstring(Path(f).read_bytes()).xpath('//main')[0]
 v='卷首';n=Counter();h={}
 for e in t:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={}
  elif d in ('h2','h3','h4'):
   h={k:v for k,v in h.items() if k<d};h[d]=s
  elif d=='p':
   n[v]+=1;yield (v,n[v],'/'.join(h.values()),s,e.sourceline)
def norm(t):return ''.join(re.findall('[一-鿿]',t)).translate(str.maketrans('裏症凉皂曽猶聆鋭痊脉茋术栢','裡證涼皁曾犹聽銳愈脈芪朮柏'))
def grams(t):return {t[i:i+5] for i in range(len(t)-4)}
rx=re.compile('一男|一婦|一小兒|一童|一人|一儒|一士|一僧|一老|一少|一女|一兒|余治|予治|余嘗|予嘗|余見|予見|嘗治|曾治|  治|其母|其子|其妻|其女|年[一二三四五六七八九十廿]|[府縣]庠|上舍|儒者|侍御|太守|主簿|夫人|先生|太醫|職方|州同|醫官|府尹|進士')
p=[];ns=[];inv=defaultdict(set);sources=[]
for k in S:
 f=k+'.html';b=Path(f).read_bytes();sources.append(dict(name=k,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)))
 for v,i,h,s,l in parse(f):
  t=norm(s)
  if len(t)<25 or not rx.search(s):continue
  j=len(p);p.append((k,v,i,h,s,l));ns.append(t)
  for g in grams(t):inv[g].add(j)
counts=Counter(); screened=Counter();hits=[]
for v,i,h,s,l in parse('gjyt-b02/source.html'):
 counts[v]+=1
 if v in ('卷之八十','卷之八十一'):continue
 t=norm(s)
 if len(t)<25:continue
 g=grams(t);c=Counter(j for a in g for j in inv.get(a,()))
 screened[v]+=1
 m=[]
 for j,n in c.most_common(6):
  if n<12 or n/min(len(t),len(ns[j]))<.30:continue
  sm=SequenceMatcher(None,t,ns[j],autojunk=False);size=sum(x.size for x in sm.get_matching_blocks())
  cov=size/len(t);pcov=size/len(ns[j])
  if size>=25 and max(cov,pcov)>=.75 and min(cov,pcov)>=.40:
   m.append(dict(src=p[j][:4],text=p[j][4],line=p[j][5],ratio=round(sm.ratio(),3),cov=round(cov,3),pcov=round(pcov,3),common_5grams=n))
 if m:
  m.sort(key=lambda x:x['ratio'],reverse=True);hits.append(dict(v=v,i=i,h=h,t=s,line=l,matches=m[:4]))
Path('gjyt-b02/hits.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in hits))
Path('gjyt-b02/meta.json').write_text(json.dumps(dict(counts=counts,screened=screened,candidate_primary_segments=len(p),sources=sources),ensure_ascii=False,indent=2))
print(len(p),sum(counts.values()),sum(screened.values()),len(hits));print(Counter(x['v'] for x in hits))
for j,x in enumerate(hits):
 a=x['matches'][0];print(j,x['v'],x['i'],x['h'][:20],a['src'][:3],a['ratio'],x['t'][:65])
