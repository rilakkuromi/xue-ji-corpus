from pathlib import Path
import re,json,collections,difflib
from lxml import html
exec(Path('follow-b29/map.py').read_text().split('rows=[]')[0])
P=Path('follow-b59')
p=html.parse('by.html').xpath('//*[@data-sec="p"]')
V={};I=collections.defaultdict(set)
for f in sorted(P.glob('KR*.txt')):
 v=int(f.stem[-3:]);ls=f.read_text().splitlines()
 # remove apparatus and page tags without changing line mapping
 s='';mp=[]
 for i,l in enumerate(ls,1):
  t=norm(re.sub(r'&[^;]+;|\[.*?\]|^#.*|^\*.*|^:.*','',l))
  s+=t;mp.extend([i]*len(t))
 V[v]=(s,mp,ls)
 for i in range(len(s)-4):I[s[i:i+5]].add((v,i))
def align(t):
 q=norm(t);c=collections.Counter((v,(i-k)//40) for k in range(len(q)-4) for v,i in I.get(q[k:k+5],[]))
 results=[]
 for (v,b),n in c.most_common(9):
  s,m,ls=V[v];a=max(0,b*40-60);z=min(len(s),b*40+len(q)+100)
  mm=difflib.SequenceMatcher(None,q,s[a:z],autojunk=False).get_matching_blocks()
  n=sum(i.size for i in mm);a0=a+min(i.b for i in mm if i.size);a1=a+max(i.b+i.size-1 for i in mm if i.size)
  results.append((n/len(q),v,m[a0],m[a1]))
 return max(results,default=(0,0,0,0))
r=json.load(open(P/'scan.json'))
zz=html.parse('follow-b58/zzzs-youke.html').xpath('//*[@data-sec="p"]')
for x in r:
 if x['coverage']>=.65:continue
 n=x['p'];q=x['text'];a=align(q);prior=align(p[n-2].text_content()) if n>1 else None;nxt=align(p[n].text_content()) if n<len(p) else None
 x.update(wyg=a,prior=prior,next=nxt)
 print(n,round(x['coverage'],2),tuple([round(a[0],2),*a[1:]]),tuple([round(prior[0],2),*prior[1:]]) if prior else None,tuple([round(nxt[0],2),*nxt[1:]]) if nxt else None,q[:40])
(P/'align.json').write_text(json.dumps([x for x in r if 'wyg' in x],ensure_ascii=False,indent=2))
