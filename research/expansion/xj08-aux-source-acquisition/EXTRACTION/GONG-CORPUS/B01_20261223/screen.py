from lxml import html
from collections import defaultdict,Counter
import re,json,hashlib
from pathlib import Path
D=Path('follow-b27')
early={'by':'保嬰撮要','nk':'內科摘要','my':'明醫雜著','fy':'立齋外科發揮','xf':'外科心法','fl':'校註婦人良方','nv':'女科撮要','zt':'正體類要','kc':'口齒類要','ly':'癘瘍機要','sy':'外科樞要'}
late={'wb':'萬病回春','gj':'古今醫鑑','ss':'壽世保元'}
def norm(s):return re.sub(r'[^\u3400-\u9fff]','',s)
def grams(s):return {s[i:i+5] for i in range(len(s)-4)}
def parse(p,k,t):
 d=html.parse(str(p));v='卷首';hs={}; n=Counter(); out=[]
 for e in d.xpath('//main/*'):
  a=e.get('data-sec');s=e.text_content().strip()
  if a=='h1':v=s;hs={}
  elif a in ('h2','h3','h4'):hs={j:x for j,x in hs.items() if j<a};hs[a]=s
  elif a=='p':
   n[v]+=1;out.append(dict(key=k,book=t,volume=v,heading='/'.join(hs.values()),paragraph=n[v],line=e.sourceline,text=s))
 return out
case=re.compile(r'(?:治|見|有|診|曰|余|予|[。；：]|^)(?:一|有一)(?:男|婦|女|兒|童|小兒|人|儒|士|老|叟|僧|室女|孕婦)|(?:一|有一)(?:婦人|男子|小兒|儒者|老人|少年)|其[母子妻父女]|年[三四五六七八九十廿]|不信|復請|果歿|醫者')
voice=re.compile(r'薛(?:[己已巳鎧氏]|立齋|新甫|院判|太醫|治|曰|按)|立齋|新甫')
src=[];idx=defaultdict(list);gs=[]
for k,t in early.items():
 for x in parse(Path(k+'.html'),k,t):
  s=norm(x['text'])
  if len(s)<22 or not case.search(x['text']):continue
  g=grams(s);i=len(src)
  src.append(x);gs.append(g)
  for z in g:idx[z].append(i)
stats={};hits=[];named=[]
for k,t in late.items():
 p=D/(k+'.html'); rows=parse(p,k,t)
 ncase=0;cnt=0
 for x in rows:
  if voice.search(x['text']) or voice.search(x['heading']):named.append(x)
  if not case.search(x['text']):continue
  s=norm(x['text'])
  if len(s)<22:continue
  ncase+=1;g=grams(s);c=Counter(i for z in g for i in idx.get(z,[]) if len(idx[z])<100)
  best=[]
  for i,n in c.most_common(10):
   if n<12:continue
   a=n/min(len(g),len(gs[i]));b=n/max(len(g),len(gs[i]))
   if a>=.4 and b>=.13:best.append((a,b,n,i))
  if best:
   best.sort(key=lambda v:(v[1],v[0]),reverse=True)
   hits.append(dict(late=x,matches=[dict(coverage=round(a,3),whole=round(b,3),common=n,**src[i]) for a,b,n,i in best[:3]]));cnt+=1
 stats[k]=dict(book=t,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),paragraphs=len(rows),case_pattern=ncase,machine_hits=cnt)
(D/'hits.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in hits))
(D/'named.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in named))
(D/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
print(stats,'early_case_blocks',len(src),'named',len(named))
for i,x in enumerate(hits):
 a=x['late'];b=x['matches'][0];print(i,a['key'],a['volume'],a['line'],b['key'],b['line'],b['whole'],a['text'][:130])
