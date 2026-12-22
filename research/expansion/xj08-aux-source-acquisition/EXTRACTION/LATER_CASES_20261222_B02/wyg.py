import re,json,zipfile,hashlib,collections
from pathlib import Path
from difflib import SequenceMatcher
D=Path('later-b02');Z=zipfile.ZipFile(D/'xu-wyg.zip');P=[];N=[];inv=collections.defaultdict(set)
def norm(t):return ''.join(re.findall('[一-鿿]',re.sub(r'<pb:[^>]+>','',re.sub(r'\([^)]*\)|（[^）]*）','',t)))).translate(str.maketrans('裏症凉皂曽猶聆鋭痊脉茋术栢産温虚黄','裡證涼皁曾犹聽銳愈脈芪朮柏產溫虛黃'))
def grams(t):return {t[i:i+4] for i in range(len(t)-3)}
for f in Z.namelist():
 if not re.search(r'_\d{3}\.txt$',f):continue
 ls=Z.read(f).decode().splitlines();start=None;leaf='';lastleaf='';pstart='';vol=f[-7:-4]
 def emit(end):
  global start
  if start is None:return
  raw='\n'.join(ls[start:end]);s=norm(raw)
  if len(s)>=10:
   i=len(P);P.append(dict(volume=vol,lines=[start+1,end],leaf_start=pstart,leaf_end=lastleaf,source_raw=raw,source_sha256=hashlib.sha256(Z.read(f)).hexdigest()));N.append(s)
   for g in grams(s):inv[g].add(i)
  start=None
 for i,line in enumerate(ls):
  if line.startswith('<pb:'):
   leaf=line.split('-')[-1].split('>')[0];continue
  if line.startswith('#') or not line.strip():continue
  if not line.startswith('　') or line.startswith('　　　'):
   emit(i)
   if not line.startswith('　'):
    start=i;pstart=leaf
  if start is not None:lastleaf=leaf
 emit(len(ls))
R=[json.loads(l) for l in (D/'review.jsonl').read_text().splitlines()];out=[]
for a in R:
 if a['key']!='xu':continue
 t=norm(a['text']);h=collections.Counter(j for g in grams(t) for j in inv.get(g,()));m=[]
 for j,c in h.most_common(12):
  if c<3:continue
  sm=SequenceMatcher(None,t,N[j],autojunk=False);n=sum(x.size for x in sm.get_matching_blocks());m.append((sm.ratio(),n/max(1,len(t)),n/max(1,len(N[j])),j))
 m.sort(reverse=True);a['wyg']=[dict(ratio=round(x[0],3),source_coverage=round(x[1],3),wyg_coverage=round(x[2],3),**P[x[3]]) for x in m[:2] if x[0]>=.35]
 out.append(a)
(D/'wyg-review.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
print('wyg paragraphs',len(P),'matches',sum(bool(x['wyg']) for x in out),'strong',sum(bool(x['wyg'] and x['wyg'][0]['ratio']>=.75) for x in out))
for a in out:
 if a['row'] in [37,43,47,278,290,294,299,307,308,310,331,359,421,431,437,544,546]:
  print(a['row'],a['text'][:35],[(x['volume'],x['lines'],x['ratio'],x['source_coverage'],x['wyg_coverage']) for x in a['wyg']])
