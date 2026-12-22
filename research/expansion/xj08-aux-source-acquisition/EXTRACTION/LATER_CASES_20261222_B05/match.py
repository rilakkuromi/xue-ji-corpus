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
loc=list(map(json.loads,open('follow-b05/fullreview.jsonl')))
out=[]
for x in loc:
 # select each full paragraph and patient/author subspan windows
 t=norm(x['t'])
 if len(t)<20:continue
 for n,a in enumerate(range(0,len(t),90)):
  sub=t[max(0,a-25):min(len(t),a+115)]
  h=collections.Counter()
  for i in range(len(sub)-5):
   for v,j in idx.get(sub[i:i+6],[]): h[v,(j-i)//15]+=1
  m=[]
  for (v,k),ct in h.most_common(5):
   if ct<5:continue
   ls,tx,pos=files[v];a1=max(0,k*15-30);b=min(len(tx),k*15+len(sub)+45)
   sm=SequenceMatcher(None,sub,tx[a1:b],autojunk=False); bl=[z for z in sm.get_matching_blocks() if z.size>=5]; c=sum(z.size for z in bl)
   if not bl:continue
   i1=pos[a1+bl[0].b];i2=pos[a1+bl[-1].b+bl[-1].size-1]
   m.append((c/len(sub),v,i1,i2,ct))
  if m:
   score,v,i1,i2,ct=max(m)
   if score>=.28:out.append(dict(key=x['key'],vol=x['v'],i=x['i'],score=round(score,3),volume=v,start=i1,end=i2,source_text=sub,candidate_text='\n'.join(files[v][0][i1-1:i2])))
Path('follow-b05/wygmatches.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
for x in out:print(x['key'],x['vol'],x['i'],x['score'],x['volume'],x['start'],x['end'],x['candidate_text'][:60].replace('\n',''))
