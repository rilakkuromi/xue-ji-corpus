from pathlib import Path
import re,zipfile,json,hashlib,collections,bisect
from difflib import SequenceMatcher
D=Path('b87-bridge')
EARLY=zipfile.ZipFile('follow-b04/xue-wyg.zip'); LATE=zipfile.ZipFile('jiyin-b01/zzzs.zip')
# Only for search; preserve exact source in outputs.
trans=str.maketrans('裏症凉皂曽猶聆鋭痊脉茋术栢産温虚黄歿痩靣姙瘉欝瘳㝷觧𠻳䧟㵼','裡證涼皁曾犹聽銳愈脈芪朮柏產溫虛黃殁瘦面妊愈鬱愈尋解嗽陷瀉')
def norm(s):
 s=re.sub(r'<pb:[^>]*>|\([^)]*\)|（[^）]*）','',s)
 s=s.replace('&KR0410;','芍')
 return ''.join(re.findall('[一-鿿]',s)).translate(trans)
def parse(z):
 res={}
 for f in z.namelist():
  if not re.search(r'_\d{3}\.txt$',f):continue
  v=int(f[-7:-4]); raw=z.read(f); lines=raw.decode().splitlines(); n=[];pos=[];leaves={};page=None
  for i,l in enumerate(lines,1):
   if l.startswith('<pb:'):page=l;continue
   if l.startswith('#'):continue
   t=norm(l);n.append(t);pos.extend([i]*len(t));leaves[i]=page
  res[v]=dict(raw=raw,lines=lines,n=''.join(n),pos=pos,leaves=leaves,sha=hashlib.sha256(raw).hexdigest())
 return res
E=parse(EARLY);L=parse(LATE)
idx=collections.defaultdict(list)
for v,d in E.items():
 t=d['n']
 for i in range(len(t)-5):idx[t[i:i+6]].append((v,i))
def block(D,v,i,j,repo,ref):
 d=D[v]; a,b=d['pos'][i],d['pos'][j-1]
 return dict(volume=v,first_line=a,last_line=b,first_normalized_character=i-bisect.bisect_left(d['pos'],a),last_normalized_character_exclusive=j-bisect.bisect_left(d['pos'],b),raw_lines='\n'.join(d['lines'][a-1:b]),leaf_start=d['leaves'].get(a),leaf_end=d['leaves'].get(b),file_sha256=d['sha'],source_url=f'https://github.com/kanripo/{repo}/blob/{ref}/{repo}_{v:03d}.txt#L{a}-L{b}')
A=[json.loads(l) for l in open(D/'anchors.jsonl')]; P={x['anchor_id']:x for x in map(json.loads,open(D/'provisional.jsonl'))}
R=[]
for r in A:
 v=r['volume']; d=L[v]; n=d['n'];pos=d['pos']; line=r['source_line']; q=norm(r['following_context']); pre=norm(r['preceding_context']);bounds=(bisect.bisect_left(pos,line-2),bisect.bisect_right(pos,line+2));candidates=[]
 # Reanchor exact first 12 characters, choose exact context plus actual source line.
 for a in range(bounds[0],bounds[1]):
  if n[a:a+8]!=q[:8]:continue
  k=SequenceMatcher(None,q[:60],n[a:a+60],autojunk=False).ratio()
  k+=.3*SequenceMatcher(None,pre[-20:],n[max(0,a-20):a],autojunk=False).ratio()
  candidates.append((k,a))
 if not candidates:
  R.append(dict(anchor_id=r['anchor_id'],status='LATE_ANCHOR_UNRESOLVED'));continue
 _,a=max(candidates); p=P.get(r['anchor_id']); t=norm(p['source_text']) if p else q
 # nonprovisional compare only first 60-105 chars or stop at next marker if observed
 if not p:
  m=re.search(r'一(?:婦人|老婦|產婦|妊婦|男子|小兒|儒者|老人|婦|女|男|童|人|女子|室女|僧|孀婦)',t[3:])
  t=t[:min(115,m.start()+3 if m and m.start()>12 else len(t))]
 if len(t)<16:
  R.append(dict(anchor_id=r['anchor_id'],status='TOO_SHORT',late_line=line,query=t));continue
 if len(t)>500:t=t[:500]
 # late exact anchor and source window only, not invented boundaries
 lb=block(L,v,a,min(len(n),a+len(t)),'KR3e0078','1c2e07fc6926d414b27425a2edc3865776cfc3a4')
 h=collections.Counter()
 for i in range(len(t)-5):
  for ev,j in idx.get(t[i:i+6],[]):h[ev,(j-i)//12]+=1
 matches=[]
 for (ev,k),ct in h.most_common(24):
  if ct<3:continue
  en=E[ev]['n'];lo=max(0,k*12-22);hi=min(len(en),k*12+len(t)+45)
  sm=SequenceMatcher(None,t,en[lo:hi],autojunk=False)
  z=[x for x in sm.get_matching_blocks() if x.size>=4]
  if not z:continue
  cnt=sum(x.size for x in z); st=lo+z[0].b;ed=lo+z[-1].b+z[-1].size
  # compare query coverage and local density; retain alternate source versions
  score=cnt/len(t); density=cnt/(ed-st)
  matches.append(dict(v=ev,st=st,ed=ed,coverage=round(score,4),density=round(density,4),combined=round(score*.8+density*.2,5),first_query=z[0].a,last_query=z[-1].a+z[-1].size,common=cnt))
 # collapse overlapping windows in same volume
 matches.sort(key=lambda x:x['combined'],reverse=True);top=[]
 for x in matches:
  if any(x['v']==y['v'] and x['st']<y['ed'] and y['st']<x['ed'] for y in top):continue
  if x['common']>=15:top.append(x)
  if len(top)==3:break
 best=top[0] if top else None
 status='NO_RELIABLE_EARLY_MATCH'
 if best and best['coverage']>=.8 and best['density']>=.8 and best['first_query']<=5 and best['last_query']>=len(t)-8:status='STRONG_TEXT_PARALLEL'
 elif best and best['coverage']>=.5 and best['density']>=.6:status='PARTIAL_TEXT_PARALLEL'
 # all comparison windows only, no automatic cases
 R.append(dict(anchor_id=r['anchor_id'],provisional=bool(p),status=status,query=t,late=lb,late_context_normalized=n[max(0,a-30):a+len(t)+35],provisional_status=p.get('attribution_status') if p else None,early=[dict(**x,**block(E,x['v'],x['st'],x['ed'],'KR3e0070','051f31b57f1d75235813ede19ab715293d124598')) for x in top]))
(D/'all_matches.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in R))
print('ALL',collections.Counter(r['status'] for r in R))
print('PROVISIONAL',collections.Counter(r['status'] for r in R if r.get('provisional')))
for r in R:
 if r['status']!='STRONG_TEXT_PARALLEL' and r.get('provisional'):
  print(r['anchor_id'],r['status'],r.get('query','')[:55], [(x['v'],x['first_line'],x['last_line'],x['coverage']) for x in r.get('early',[])[:1]])
