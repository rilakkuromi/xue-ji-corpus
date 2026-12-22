from pathlib import Path
import re,json,zipfile,collections,bisect,hashlib
from difflib import SequenceMatcher
exec(Path('b87-bridge/bridge.py').read_text().split('E=parse(EARLY)')[0])
D=Path('b86-bridge')
E=parse(EARLY);L=parse(zipfile.ZipFile('later-b02/xu-wyg.zip'))
A=sum([json.loads(f.read_text())['records'] for f in D.glob('xmyla_adjacent*.json')],[])
assert len(A)==451 and len({r['candidate_id'] for r in A})==451
P=collections.defaultdict(list)
for f in Path('later-b02/delivery').glob('WYG_*.jsonl'):
 for x in map(json.loads,f.open()):P[int(x['volume'])].append(x)
idx=collections.defaultdict(list)
for v,d in E.items():
 n=d['n']
 for i in range(len(n)-5):idx[n[i:i+6]].append((v,i))
out=[]
for i,x in enumerate(A,1):
 s=x['source'];v=int(s['path'][-7:-4]);a,b=s['first_line'],s['last_line'];raw='\n'.join(L[v]['lines'][a-1:b])
 assert raw==x['raw_source_text'], (x['candidate_id'],raw[:100],x['raw_source_text'][:100])
 t=norm(x['narrative_text']); hits=collections.Counter()
 for j in range(len(t)-5):
  for w,p in idx.get(t[j:j+6],[]):hits[w,(p-j)//12]+=1
 candidates=[]
 for (w,p),cnt in hits.most_common(16):
  if cnt<4:continue
  d=E[w];n=d['n'];lo=max(0,p*12-22);hi=min(len(n),p*12+len(t)+45)
  sm=SequenceMatcher(None,t,n[lo:hi],autojunk=False); blocks=[z for z in sm.get_matching_blocks() if z.size>=3]
  if not blocks:continue
  num=sum(z.size for z in blocks);k=lo+blocks[0].b;m=lo+blocks[-1].b+blocks[-1].size;cov=num/len(t);den=num/(m-k)
  if num<20 or cov<.5 or den<.5:continue
  a1,b1=d['pos'][k],d['pos'][m-1];lines=d['lines']
  # select exact source physical lines only, not claim author without context
  candidates.append(dict(coverage=round(cov,3),density=round(den,3),volume=w,first=a1,last=b1,raw='\n'.join(lines[a1-1:b1]),before='\n'.join(lines[max(0,a1-5):a1-1]),after='\n'.join(lines[b1:b1+4]),sha256=d['sha'],leaf=d['leaves'].get(a1),leaf_end=d['leaves'].get(b1),url=f'https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_{w:03d}.txt#L{a1}-L{b1}'))
 candidates.sort(key=lambda o:(o['coverage']+o['density'])/2,reverse=True)
 uniq=[];seen=set()
 for c in candidates:
  k=(c['volume'],c['first'])
  if k not in seen:uniq.append(c);seen.add(k)
 p=[{'id':r['source_block_id'],'lines':r['lines']} for r in P[v] if r['lines'][0]<=b and r['lines'][1]>=a]
 status='strong' if uniq and uniq[0]['coverage']>=.83 and uniq[0]['density']>=.8 else 'partial' if uniq else 'unmatched'
 out.append(dict(index=i,id=x['candidate_id'],source=x['source'],raw=raw,narrative=x['narrative_text'],status=status,previous_aux_overlap=p,early=uniq[:2],anchor=x['anchor_window'],attribution=x['attribution_status']))
Path('b86-bridge/results.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
print('STATS',collections.Counter(x['status'] for x in out), 'prior overlap',sum(bool(x['previous_aux_overlap']) for x in out))
for x in out:
 c=x['early'][0] if x['early'] else {}
 print(x['index'],x['id'],x['status'],bool(x['previous_aux_overlap']),x['narrative'][:55], (c.get('volume'),c.get('first'),c.get('last'),c.get('coverage'),c.get('density')))
