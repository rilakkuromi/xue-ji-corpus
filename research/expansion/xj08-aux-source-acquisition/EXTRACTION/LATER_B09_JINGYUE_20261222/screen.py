from lxml import html
from collections import Counter
from pathlib import Path
import re,json,hashlib
D=Path('follow-b09/late')
names={'shou':'壽世保元','gujin':'古今醫鑑','jy':'景岳全書','bencao':'本草彙言','dongyi':'東醫寶鑑','fang':'古今名醫方論','wan':'萬病回春','feng':'馮氏錦囊秘錄'}
names={k:v for k,v in names.items() if (D/(k+'.html')).exists()}
rx=re.compile(r'薛(?:[己已巳鎧氏]|立齋|新甫|一桂|院判|太醫|治|曰|按)|立齋|立齊|立斋|新甫')
case=re.compile(r'(?:治|有|見|嘗|曾|診|予|余|曰|：|^|[。；])(?:一|有一|有)(?:男|婦|女|兒|童|小兒|人|儒|士|老|叟|僧|室女|孕婦)|[年踰年逾]二十|[年歲][四五六七八九十廿]|治(?:韓|王|張|李|陳|劉|趙|朱|顧|沈|譚|錢|吳)|[其家其母其子其女]曰|醫者.{0,25}(?:不應|益甚|愈甚)|不信.{0,20}(?:服|用)|復請治|後果然|果歿')
start=re.compile('^(?:又|其後|後)?(?:治|有|見)?(?:一|有一)(?:男|婦|女|兒|童|小兒|人|儒|士|老|叟|僧)|^又治')
stats={};allrows=[];review=[];namedrows=[]
for k,name in names.items():
 b=(D/(k+'.html')).read_bytes();m=html.fromstring(b).xpath('//main')[0];v='卷首';n=Counter();h={};rows=[];h1=''
 for e in m:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={};h1=s
  elif d in ('h2','h3','h4'):h={a:b for a,b in h.items() if a<d};h[d]=s
  elif d=='p':
   n[v]+=1;rows.append(dict(book=name,v=v,i=n[v],heading='/'.join(h.values()),text=s,line=e.sourceline,marked=bool(rx.search(s)),heading_marked=bool(rx.search('/'.join(h.values()))),case_pattern=bool(case.search(s))))
 idx=set()
 for i,r in enumerate(rows):
  if r['marked'] or r['heading_marked']:
   if r['case_pattern']:idx.add(i)
   # adjacent case starts after directly marked paragraph, bounded same section
   if r['marked'] and i+1<len(rows):
    for j in range(i+1,min(i+10,len(rows))):
     q=rows[j]
     if q['v']!=r['v'] or q['heading']!=r['heading'] or not start.search(q['text']):break
     idx.add(j)
 for j,r in enumerate(rows):
  if j in idx:review.append(dict(key=k,**r))
  if r['marked'] or r['heading_marked']:namedrows.append(dict(key=k,**r))
 stats[k]=dict(book=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),paragraphs=len(rows),named_paragraphs=sum(r['marked'] for r in rows),named_or_heading_paragraphs=sum(r['marked'] or r['heading_marked'] for r in rows),candidate_paragraphs=len(idx))
 allrows+=rows
(D/'screen.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in review));(D/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
(D/'named.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in namedrows))
print(stats)
for j,r in enumerate(review):print(j,r['key'],r['v'],r['i'],r['heading'][:24],r['text'][:100])
