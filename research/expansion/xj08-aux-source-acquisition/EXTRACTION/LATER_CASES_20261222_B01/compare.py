import json,re
from pathlib import Path
from collections import Counter,defaultdict
from difflib import SequenceMatcher
from lxml import html
D=Path('later-cases')
R=[json.loads(x) for x in (D/'screen.jsonl').read_text().splitlines()]
extra={'bj':{('上集卷之十三',44),('上集卷之十三',196),('上集卷之十六',135),('上集卷之十七',68),('上集卷之二十八',24)},'zy':set(),'nj':{('卷六',118),('卷八',75),('卷八',98)}}
names={'bj':'不居集','zy':'張氏醫通','nj':'女科經綸','fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例','sy':'外科樞要','by':'保嬰撮要','nk':'內科摘要','nv':'女科撮要','my':'明醫雜著','kc':'口齒類要','ly':'癘瘍機要','zt':'正體類要','fl':'校註婦人良方'}
def parse(f,k):
 v='卷首';n=Counter();h={}
 for e in html.parse(str(f)).xpath('//main')[0]:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={}
  elif d in ('h2','h3','h4'):h={a:b for a,b in h.items() if a<d};h[d]=s
  elif d=='p':n[v]+=1;yield dict(key=k,book=names[k],v=v,i=n[v],heading='/'.join(h.values()),text=s,line=e.sourceline)
for k,e in extra.items():R.extend(r for r in parse(D/(k+'.html'),k) if (r['v'],r['i']) in e)
def norm(t):return ''.join(re.findall('[一-鿿]',t)).translate(str.maketrans('裏症凉皂曽猶聆鋭痊脉茋术栢','裡證涼皁曾犹聽銳愈脈芪朮柏'))
def g(t):return {t[i:i+4] for i in range(len(t)-3)}
p=[];ns=[];inv=defaultdict(set)
for k in list(names)[3:]:
 for a in parse(Path(k+'.html'),k):
  t=norm(a['text']);j=len(p);p.append(a);ns.append(t)
  for s in g(t):inv[s].add(j)
for i,a in enumerate(R):
 t=norm(a['text']);hits=Counter(j for s in g(t) for j in inv.get(s,()));m=[]
 for j,_ in hits.most_common(18):
  sm=SequenceMatcher(None,t,ns[j],autojunk=False);cnt=sum(z.size for z in sm.get_matching_blocks())
  m.append((sm.ratio(),cnt/max(1,len(t)),p[j]))
 m.sort(key=lambda z:(z[0],z[1]),reverse=True)
 a['matches']=[dict(ratio=round(s,3),coverage=round(c,3),**b) for s,c,b in m[:3] if s>.25]
 a['row']=i
 print(i,a['key'],a['v'],a['i'],a['text'][:25],[(x['book'],x['v'],x['i'],x['ratio'],x['coverage']) for x in a['matches'][:2]])
(D/'review.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in R))
