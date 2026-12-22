import re,json
from pathlib import Path
from difflib import SequenceMatcher
D=Path('osaka-intake')
def read(p):return [json.loads(x) for x in p.read_text().splitlines() if x]
h=[x for x in read(Path('myla-extra/HCH.jsonl')) if x.get('passage')]
def norm(s):return ''.join(re.findall('[一-鿿]',s)).translate(str.maketrans('裏症凉皂曽猶聆鋭痊脉茋术栢','裡證涼皁曾犹聽銳愈脈芪朮柏'))
m=[]
for a in read(D/'OSAKA_TARGETED_B04.jsonl')+read(D/'OSAKA_TARGETED_B02.jsonl')+read(D/'OSAKA_CASE_TEXT_S2_B05.jsonl'):
 t=a.get('text') or a.get('transcription') or '';q=norm(t);name=a.get('person') or a.get('patient') or '';n=norm(name.split('〔')[0].split('（')[0])
 out=[]
 for b in h:
  p=norm(b['passage']);sm=SequenceMatcher(None,q,p,autojunk=False);cnt=sum(i.size for i in sm.get_matching_blocks());score=cnt/max(len(q),1)
  if score>.36:out.append((score,sm.ratio(),n in p if len(n)>3 else False,b))
 out.sort(key=lambda x:(x[0]+(.12 if x[2] else 0)+x[1]*.05),reverse=True)
 print(a['id'],name,t[:35],[(round(s,2),round(z,2),b['source_record_id'],b['location'],b['passage'][:45]) for s,z,_,b in out[:2]])
 m.append(dict(record=a,top=[dict(cov=round(s,3),ratio=round(z,3),name_hit=n,**b) for s,z,n,b in out[:3]]))
(D/'matched.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in m))
