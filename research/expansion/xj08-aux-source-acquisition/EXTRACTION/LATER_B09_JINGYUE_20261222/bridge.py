import json,re,collections,bisect
from difflib import SequenceMatcher
from pathlib import Path
exec(open('b87-bridge/bridge.py').read().split('E=parse(EARLY)')[0])
E=parse(EARLY)
D=Path('follow-b09/late')
idx=collections.defaultdict(list)
for v,d in E.items():
 for i in range(len(d['n'])-5):idx[d['n'][i:i+6]].append((v,i))
def search(t):
 t=norm(t)
 if len(t)<16:return []
 hits=collections.Counter((v,(p-i)//12) for i in range(len(t)-5) for v,p in idx.get(t[i:i+6],[]))
 match=[]
 for (v,k),count in hits.most_common(22):
  if count<3:continue
  en=E[v]['n'];lo=max(0,k*12-20);hi=min(len(en),k*12+len(t)+50);sm=SequenceMatcher(None,t,en[lo:hi],autojunk=False);s=[m for m in sm.get_matching_blocks() if m.size>=4]
  if not s:continue
  n=sum(m.size for m in s);a,b=lo+s[0].b,lo+s[-1].b+s[-1].size;coverage=n/len(t);density=n/(b-a)
  match.append((coverage*.8+density*.2,v,a,b,coverage,density))
 match.sort(reverse=True);out=[]
 for _,v,a,b,c,de in match:
  if c<.45 or de<.55: continue
  d=E[v];l,r=d['pos'][a],d['pos'][b-1]
  if any(x['volume']==v and x['first_line']<=r and x['last_line']>=l for x in out):continue
  out.append(dict(volume=v,first_line=l,last_line=r,leaf_start=d['leaves'].get(l),leaf_end=d['leaves'].get(r),raw='\n'.join(d['lines'][l-1:r]),sha256=d['sha'],source_url=f'https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_{v:03d}.txt#L{l}-L{r}',coverage=round(c,4),density=round(de,4),status='SEARCH_RECALL_ONLY'))
  if len(out)==3:break
 return out

R=[]
for r in map(json.loads,open(D/'selected.jsonl')):
 t=r['source_paragraph'];m=search(t)
 R.append(dict(id=r['id'],recall=m))
 print(r['id'],r['volume'][:14],r['para'],t[:20],[(x['volume'],x['first_line'],x['last_line'],x['coverage'],x['density']) for x in m],flush=True)
D.joinpath('EARLY_RECALL.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in R))
