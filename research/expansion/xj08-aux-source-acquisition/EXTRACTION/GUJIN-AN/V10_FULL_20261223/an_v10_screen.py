from collections import Counter, defaultdict
from difflib import SequenceMatcher
from hashlib import sha256
from lxml import html
from pathlib import Path
import re, json
sources={
'an':'古今醫案按','fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例','sy':'外科樞要','by':'保嬰撮要','nk':'內科摘要','nv':'女科撮要','my':'明醫雜著','kc':'口齒類要','ly':'癘瘍機要','zt':'正體類要','fl':'校註婦人良方'}
name_rx=re.compile(r'薛[己已巳鎧铠]|薛[立新][齋斋甫]|薛(?:院判|太醫|氏|一桂|治|曰|云|謂|按|用|以)|立[齋斋]|新甫')
def read(k):
 raw=Path(k+'.html').read_bytes()
 print(k,len(raw),sha256(raw).hexdigest())
 tree=html.fromstring(raw).xpath('//main')[0]; v='卷首'; n=Counter(); hdr=[]; out=[]
 for e in tree:
  d=e.get('data-sec',''); t=' '.join(e.text_content().split())
  if d=='h1' and t.startswith('卷'):v=t
  if d in ('h1','h2','h3','h4'):
   hdr=[(a,b) for a,b in hdr if a<d]+[(d,t)]
  if d=='p':
   n[v]+=1
   out.append((v,n[v],'/'.join(b for a,b in hdr if a!='h1'),t))
 return out
def norm(t):return ''.join(re.findall('[一-鿿]',t)).translate(str.maketrans('裏症凉皂曽猶聆鋭痊','裡證涼皁曾犹聽銳愈'))
def grams(s):return {s[i:i+4] for i in range(len(s)-3)}
a=read('an'); ix={}
for k in sources:
 if k=='an':continue
 x=read(k); ns=[norm(r[3]) for r in x]; inv=defaultdict(set)
 for i,t in enumerate(ns):
  for g in grams(t):inv[g].add(i)
 ix[k]=x,ns,inv
out=[]
for vol,i,h,t in a:
 matches=list(name_rx.finditer(t))
 if vol!='卷十':continue
 s=norm(t);g=grams(s); rank={}
 for k,(x,ns,inv) in ix.items():
  hit=Counter(j for a in g for j in inv.get(a,()))
  pool=sorted(hit,key=lambda j:(-hit[j],j))[:6]
  q=sorted(((SequenceMatcher(None,s,ns[j],autojunk=False).ratio(),j) for j in pool),key=lambda y:(-y[0],y[1]))
  if q and q[0][0]>=.40:
   score,j=q[0]; vv,ii,hh,tt=x[j]
   rank[k]=[round(score,4),vv,ii,hh,tt[:32]]
 out.append([vol,i,h,'/'.join(dict.fromkeys(m[0] for m in matches)),sha256(t.encode()).hexdigest(),rank])
with open('follow-b13/an_v10_full12.jsonl','w') as f:
 for x in out: f.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
print('index',len(out),sum(bool(x[3]) for x in out),sum(x[0]=='卷十' for x in out))
for v,i,h,name,d,R in out:
 if v=='卷十' and (not name) and any(q[0]>=.65 for q in R.values()):
  print('unsigned',i,h,sorted(R.items(),key=lambda s:-s[1][0])[:2])
