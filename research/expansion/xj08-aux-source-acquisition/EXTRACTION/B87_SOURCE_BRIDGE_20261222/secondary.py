from pathlib import Path
from lxml import html
import json,re,collections,hashlib
from difflib import SequenceMatcher
D=Path('b87-bridge')
# Same normalization as bridge.py; without rerunning entire search.
exec(open(D/'bridge.py').read().split('E=parse(EARLY)')[0])
N={'fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例','sy':'外科樞要','by':'保嬰撮要','nk':'內科摘要','nv':'女科撮要','my':'明醫雜著','kc':'口齒類要','ly':'癘瘍機要','zt':'正體類要','fl':'校註婦人良方','later-cases/zy':'張氏醫通','later-cases/bj':'不居集','later-cases/nj':'女科經綸','jiyin-b01/v0':'濟陰綱目','follow-b05/jisheng':'嚴氏濟生方'}
index=collections.defaultdict(list);B={}
for k,title in N.items():
 f=Path(k+'.html');b=f.read_bytes();root=html.fromstring(b).xpath('//main')[0];v='卷首';h='';s=[];pos=[];paras=[];c=collections.Counter()
 for e in root:
  d=e.get('data-sec');t=e.text_content()
  if d=='h1':v=t;h=''
  elif d in ('h2','h3','h4'):h=t
  elif d=='p':
   c[v]+=1;n=norm(t)
   j=len(paras);paras.append(dict(volume=v,paragraph=c[v],heading=h,line=e.sourceline,text=t))
   s.append(n);pos.extend([j]*len(n))
 ss=''.join(s);B[k]=dict(book=title,n=ss,paras=paras,pos=pos,sha=hashlib.sha256(b).hexdigest())
 for j in range(len(ss)-5):index[ss[j:j+6]].append((k,j))
R=[]
for r in map(json.loads,open(D/'all_matches.jsonl')):
 if r['status'] not in ['PARTIAL_TEXT_PARALLEL','NO_RELIABLE_EARLY_MATCH']:continue
 t=r['query'];h=collections.Counter()
 for i in range(len(t)-5):
  for k,j in index.get(t[i:i+6],[]):h[k,(j-i)//12]+=1
 m=[]
 for (k,o),ct in h.most_common(16):
  if ct<3:continue
  d=B[k];n=d['n'];a=max(o*12-22,0);b=min(o*12+len(t)+45,len(n));z=SequenceMatcher(None,t,n[a:b],autojunk=False).get_matching_blocks();z=[g for g in z if g.size>=4]
  if not z:continue
  st=a+z[0].b;ed=a+z[-1].b+z[-1].size;c=sum(g.size for g in z)
  if c<15:continue
  cov=c/len(t);dens=c/(ed-st);m.append(dict(key=k,book=d['book'],cov=round(cov,3),density=round(dens,3),score=round(cov*.8+dens*.2,5),first_query=z[0].a,last_query=z[-1].a+z[-1].size,source_sha256=d['sha'],first_para=d['pos'][st],last_para=d['pos'][ed-1],paragraphs=d['paras'][d['pos'][st]:d['pos'][ed-1]+1]))
 m.sort(key=lambda x:x['score'],reverse=True);top=[]
 for x in m:
  if any(x['key']==y['key'] and x['first_para']<=y['last_para'] and y['first_para']<=x['last_para'] for y in top):continue
  top.append(x)
  if len(top)>=2:break
 R.append(dict(anchor_id=r['anchor_id'],provisional=r.get('provisional'),query=t,prior=r['status'],matches=top))
(D/'secondary.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in R))
for r in R:
 if r['provisional'] or r['matches'] and r['matches'][0]['cov']>=.8:
  print(r['anchor_id'],r['query'][:35],[(m['book'],m['cov'],m['paragraphs'][0]['volume'],m['paragraphs'][0]['paragraph'],m['paragraphs'][0]['text'][:60]) for m in r['matches'][:1]])
