from pathlib import Path
from lxml import html
import json,re,collections,hashlib
from difflib import SequenceMatcher
exec(Path('b87-bridge/bridge.py').read_text().split('E=parse(EARLY)')[0])
D=Path('b86-bridge')
A=list(map(json.loads,open(D/'results.jsonl')))
names={'fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例','sy':'外科樞要','by':'保嬰撮要','nk':'內科摘要','nv':'女科撮要','my':'明醫雜著','kc':'口齒類要','ly':'癘瘍機要','zt':'正體類要','fl':'校註婦人良方','ji':'濟陰綱目'}
P=[];ns=[];idx=collections.defaultdict(list)
for k,title in names.items():
 f=Path(k+'.html');b=f.read_bytes();root=html.fromstring(b).xpath('//main')[0];v='';h={};c=collections.Counter()
 for e in root:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={}
  elif d in ('h2','h3','h4'):h={a:b for a,b in h.items() if a<d};h[d]=s
  elif d=='p':
   c[v]+=1;t=norm(s)
   if len(t)<15:continue
   j=len(P);P.append(dict(book=title,volume=v,heading='/'.join(h.values()),paragraph=c[v],line=e.sourceline,text=s,sha256=hashlib.sha256(b).hexdigest(),source_bytes=len(b)));ns.append(t)
   for g in set(t[i:i+5] for i in range(len(t)-4)):idx[g].append(j)
out=[]
for x in A:
 if x['status']=='strong':continue
 q=norm(x['narrative']);gs=set(q[i:i+5] for i in range(len(q)-4));hits=collections.Counter(j for g in gs for j in idx.get(g,[]))
 c=[]
 for j,k in hits.most_common(18):
  if k<4:continue
  t=ns[j];sm=SequenceMatcher(None,q,t,autojunk=False);blocks=[z for z in sm.get_matching_blocks() if z.size>=3]
  if not blocks:continue
  cnt=sum(z.size for z in blocks);cov=cnt/len(q);den=cnt/(blocks[-1].b+blocks[-1].size-blocks[0].b)
  if cnt<20 or cov<.48 or den<.6:continue
  c.append(dict(coverage=round(cov,3),density=round(den,3),**P[j]))
 c.sort(key=lambda x:x['coverage']+x['density'],reverse=True)
 x['secondary']=c[:2];x['secondary_status']='strong' if c and c[0]['coverage']>=.83 and c[0]['density']>=.80 else 'partial' if c else 'unmatched'
 out.append(x)
(D/'secondary.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
print(collections.Counter(x['secondary_status'] for x in out))
for x in out:
 c=x['secondary'][0] if x['secondary'] else {}
 print(x['index'],x['secondary_status'],x['narrative'][:34],c.get('book'),c.get('coverage'),c.get('density'),c.get('text','')[:60])
