import re,json,glob,zipfile,collections
from difflib import SequenceMatcher
from pathlib import Path
Z=zipfile.ZipFile('follow-b04/xue-wyg.zip'); files={}; idx=collections.defaultdict(list)
def norm(t):return ''.join(re.findall('[一-鿿]', re.sub(r'<pb:[^>]+>|\([^)]*\)|（[^）]*）','',t))).translate(str.maketrans('裏症凉皂曽猶聆鋭痊脉茋术栢産温虚黄歿痩','裡證涼皁曾犹聽銳愈脈芪朮柏產溫虛黃殁瘦'))
for f in Z.namelist():
 if not re.search(r'_\d{3}\.txt$',f):continue
 v=f[-7:-4];ls=Z.read(f).decode().splitlines(); n=''; pos=[]
 for i,l in enumerate(ls):
  if l.startswith(('#','<pb:')):continue
  t=norm(l);n+=t;pos.extend([i+1]*len(t))
 files[v]=(ls,n,pos)
 for i in range(len(n)-5):idx[n[i:i+6]].append((v,i))
loc=[json.loads(l) for f in sorted(glob.glob('later-b02/delivery/LOCATORS*.jsonl')) for l in open(f)]
spans={x['source_block_id']:x for f in sorted(glob.glob('later-b02/delivery/WYG*.jsonl')) for x in map(json.loads,open(f))}
out=[]
for x in loc:
 if not x['name_signal'] or not x['source_blocks']:continue
 if x['primary_candidates'] and max(y['ratio'] for y in x['primary_candidates'])>=.70:continue
 for bid in x['source_blocks']:
  o=spans[bid];t=norm(o['source_text']);h=collections.Counter()
  for i in range(len(t)-5):
   for v,j in idx.get(t[i:i+6],[]):
    h[v,(j-i)//15]+=1
  m=[]
  for (v,k),ct in h.most_common(10):
   if ct<4:continue
   ls,n,pos=files[v];a=max(0,k*15-30);b=min(len(n),k*15+len(t)+45)
   sm=SequenceMatcher(None,t,n[a:b],autojunk=False); blocks=[z for z in sm.get_matching_blocks() if z.size>=5]; c=sum(z.size for z in blocks)
   if not blocks:continue
   i1=pos[a+blocks[0].b];i2=pos[a+blocks[-1].b+blocks[-1].size-1]
   m.append((c/len(t),v,i1,i2,ct))
  m.sort(reverse=True);best=m[0] if m else None
  if best:
   score,v,i1,i2,ct=best
   if score>=.24:
    out.append(dict(id=x['modern_locator_id'],bid=bid,score=round(score,3),volume=v,start=i1,end=i2,source_text=o['source_text'],candidate_text='\n'.join(files[v][0][i1-1:i2]),alternatives=m[:4]))
Path('follow-b04/matches.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
print('volumes',len(files),'locators',len(loc),'matches',len(out))
for x in sorted(out,key=lambda x:x['score'],reverse=True)[:70]:print(x['id'],x['score'],x['volume'],x['start'],x['end'],x['candidate_text'][:60].replace('\n',''))
