import json,re,collections,unicodedata,hashlib
from pathlib import Path
from difflib import SequenceMatcher
from lxml import html
D=Path(__file__).resolve().parent
exec((D/'match.py').read_text().split('sources={};inv=')[0])
f=D.parent.parent/'by.html';raw=f.read_bytes();root=html.fromstring(raw); main=root.xpath('//main')[0]
paras=[];vol='序';section='';K=5;inv=collections.defaultdict(set);vcount=collections.Counter()
for e in main:
 st=e.get('data-sec');s=''.join(e.itertext()).strip()
 if st=='h1':vol=s;section=''
 elif st=='h2':section=s
 elif st=='p':
  vcount[vol]+=1; p={'volume':vol,'section':section,'paragraph':vcount[vol],'html_line':e.sourceline,'text':s,'norm':norm(s)};paras.append(p)
  n=p['norm']
  for g in set(n[i:i+K] for i in range(len(n)-K+1)):inv[g].add(len(paras)-1)
def candidate(s):
 counts=collections.Counter()
 for g in set(s[i:i+K] for i in range(len(s)-K+1)):
  for j in inv.get(g,()):counts[j]+=1
 cand=[]
 for j,c in counts.most_common(12):
  p=paras[j];t=p['norm'];m=SequenceMatcher(None,s,t,autojunk=False);q=m.ratio();matched=sum(x.size for x in m.get_matching_blocks());cov=matched/max(1,len(s))
  if c>=2 and (q>=.30 or cov>=.50):cand.append((q,cov,c,j))
 cand.sort(reverse=True)
 return cand[:3]
rows=[]
for r in map(json.loads,(D/'source_links.jsonl').read_text().splitlines()):
 n=norm(r['passage']);ca=candidate(n)
 r['jicheng_matches']=[]
 for q,cov,c,j in ca:
  p=paras[j];r['jicheng_matches'].append({k:p[k] for k in ['volume','section','paragraph','html_line','text']}|{'ratio':round(q,4),'coverage':round(cov,4),'unique_overlap_5grams':c})
 if not ca:r['jicheng_status']='unlocated'
 elif ca[0][0]>=.70 and ca[0][1]>=.75 and (len(ca)==1 or ca[0][0]-ca[1][0]>=.07):r['jicheng_status']='strong_candidate'
 else:r['jicheng_status']='partial_or_ambiguous'
 rows.append(r)
(D/'dual_source_links.jsonl').write_text(''.join(json.dumps(q,ensure_ascii=False)+'\n' for q in rows))
print('HTML bytes+hash:',len(raw),hashlib.sha256(raw).hexdigest(),'paragraphs',len(paras))
print(collections.Counter((r['witness'],r['status'],r['jicheng_status']) for r in rows))
for r in rows:
 if r['status']!='strong_candidate' and r['jicheng_status']!='strong_candidate':
  print(r['source_record_id'],r['location'],r['status'],r['jicheng_status'],[(x['volume'],x['html_line'],x['ratio'],x['coverage']) for x in r['jicheng_matches']],r['passage'][:40])
