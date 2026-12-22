from pathlib import Path
from lxml import html
import json,re,collections,hashlib
from difflib import SequenceMatcher
exec(Path('b87-bridge/bridge.py').read_text().split('E=parse(EARLY)')[0])
D=Path('b86-bridge');A=[x for x in map(json.loads,open(D/'secondary.jsonl')) if x['secondary_status']!='strong']
names={'fy.html':'立齋外科發揮','xf.html':'外科心法','ll.html':'外科理例','sy.html':'外科樞要','by.html':'保嬰撮要','nk.html':'內科摘要','nv.html':'女科撮要','my.html':'明醫雜著','kc.html':'口齒類要','ly.html':'癘瘍機要','zt.html':'正體類要','fl.html':'校註婦人良方','ji.html':'濟陰綱目','b87-resolve/gangmu.html':'醫學綱目','b87-resolve/furen.html':'婦人大全良方','b87-resolve/zzzs_n.html':'證治準繩女科','b87-resolve/zzzs_w.html':'證治準繩瘍醫','b87-resolve/danxi.html':'丹溪心法','b87-resolve/danxiyao.html':'丹溪治法心要','later-b02/chi.html':'赤水玄珠'}
P=[];ns=[];idx=collections.defaultdict(list)
for f,title in names.items():
 b=Path(f).read_bytes();hsh=hashlib.sha256(b).hexdigest();root=html.fromstring(b).xpath('//main')[0];v='';h={};c=collections.Counter()
 for e in root:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={}
  elif d in ('h2','h3','h4'):h={a:b for a,b in h.items() if a<d};h[d]=s
  elif d=='p':
   c[v]+=1;t=norm(s)
   if len(t)<10:continue
   j=len(P);P.append(dict(book=title,file=f,volume=v,heading='/'.join(h.values()),paragraph=c[v],line=e.sourceline,text=s,sha256=hsh,source_bytes=len(b)));ns.append(t)
   for g in set(t[i:i+3] for i in range(len(t)-2)):idx[g].append(j)
out=[]
for x in A:
 q=norm(x['narrative'])[:50];gs=set(q[i:i+3] for i in range(len(q)-2));hits=collections.Counter(j for g in gs for j in idx.get(g,[]));c=[]
 for j,k in hits.most_common(35):
  if k<4:continue
  t=ns[j];sm=SequenceMatcher(None,q,t,autojunk=False);blocks=[z for z in sm.get_matching_blocks() if z.size>=2]
  if not blocks:continue
  cnt=sum(z.size for z in blocks);cov=cnt/len(q);den=cnt/(blocks[-1].b+blocks[-1].size-blocks[0].b)
  if cnt<14 or cov<.5 or den<.55 or blocks[0].a>6:continue
  before=P[j-1] if j>0 and P[j-1]['book']==P[j]['book'] and P[j-1]['volume']==P[j]['volume'] else None
  after=P[j+1] if j+1<len(P) and P[j+1]['book']==P[j]['book'] and P[j+1]['volume']==P[j]['volume'] else None
  c.append(dict(coverage=round(cov,3),density=round(den,3),**P[j],before=before,after=after))
 c.sort(key=lambda x:x['coverage']+x['density'],reverse=True)
 out.append(dict(index=x['index'],id=x['id'],query=q,raw=x['raw'],candidates=c[:3]))
(D/'target.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
for x in out:
 print(x['index'],x['query'],[(c['book'],c['coverage'],c['density'],c['text'][:100]) for c in x['candidates'][:2]])
