from pathlib import Path
from collections import defaultdict,Counter
import re,json,difflib
def norm(s):return ''.join(re.findall('[\u3400-\u9fff]',s)).translate(str.maketrans('予余悞誤朮术藥薬臺台於于脇脅','余余誤誤术术藥藥台台于于脅脅'))
h=[json.loads(l) for l in open('/tmp/b59/hch.jsonl')]
ss=[norm(x['passage']) for x in h]
idx=defaultdict(set)
for i,s in enumerate(ss):
 for g in set(s[j:j+3] for j in range(len(s)-2)):idx[g].add(i)
out=[]
for f in sorted(Path('/tmp/b59/ocr').glob('*.txt')):
 v,p=map(int,re.findall(r'\d+',f.stem))
 lines=[norm(l) for l in f.read_text().splitlines() if len(norm(l))>=7]
 for i,s in enumerate(lines):
  if not re.search(r'(余|嘗|親|先母|家母|吾|兒|表兄|內人|患者|曾|孝廉|其母|妻|一儒|一男|一婦|一人|一老|一小)',s[:14]):continue
  q=''.join(lines[max(0,i-1):i+3]); grams=[q[j:j+3] for j in range(len(q)-2)]
  c=Counter()
  for g in set(grams):
   for a in idx.get(g,[]):c[a]+=1
  best=[]
  for j,n in c.most_common(6):
   m=difflib.SequenceMatcher(None,q,ss[j],autojunk=False).get_matching_blocks()
   count=sum(x.size for x in m if x.size>=2)
   best.append((round(count/max(1,min(len(q),len(ss[j]))),2),n,h[j]['id'],h[j]['passage'][:105]))
  best.sort(reverse=True)
  out.append({'vol':v,'page':p,'line':i,'s':s,'context':q,'best':best[:2]})
out.sort(key=lambda a:(a['vol'],a['page'],a['line']))
Path('/tmp/b59/matches.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
for a in out:
 if (not a['best'] or a['best'][0][0]<.4) and a['vol'] in [3,4]:
  print(a['vol'],a['page'],a['s'],' | ',a['best'][:1])
