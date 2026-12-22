from pathlib import Path
from lxml import html
from collections import Counter,defaultdict
from difflib import SequenceMatcher
import json,re,hashlib
D=Path('follow-b05')
N={'fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例','sy':'外科樞要','by':'保嬰撮要','nk':'內科摘要','nv':'女科撮要','my':'明醫雜著','kc':'口齒類要','ly':'癘瘍機要','zt':'正體類要','fl':'校註婦人良方'}
def parse(f):
 t=html.fromstring(Path(f).read_bytes()).xpath('//main')[0];v='卷首';n=Counter();h={}
 for e in t:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={}
  elif d in ('h2','h3','h4'):h={a:b for a,b in h.items() if a<d};h[d]=s
  elif d=='p':n[v]+=1;yield dict(v=v,i=n[v],h='/'.join(h.values()),t=s,line=e.sourceline)
def norm(t):return ''.join(re.findall('[一-鿿]',t)).translate(str.maketrans('裏症凉皂曽猶聆鋭痊脉茋术栢','裡證涼皁曾犹聽銳愈脈芪朮柏'))
def grams(t):return {t[i:i+5] for i in range(len(t)-4)}
name=re.compile(r'薛(?:[己已巳鎧氏]|立齋|新甫|一桂|院判|太醫|治|曰|按)|立齋|新甫')
case=re.compile(r'(?:治|有|見|嘗|曾|診|予|余|曰|：|^|[。；])(?:一|有一|有)(?:男|婦|女|童|小兒|人|儒|士|老|叟|僧|室女|孕婦|產婦)|[年踰年逾][二三四五六七八九十]|[年歲][四五六七八九十廿]|[一有]產婦|不信.{0,20}(?:服|用)|復請治|後果然|果歿')
start=re.compile(r'^(?:又|其後|後)?(?:治|有|見)?(?:一|有一)(?:男|婦|女|兒|童|小兒|人|儒|士|老|叟|僧|產婦)|^又治')
p=[];ns=[];inv=defaultdict(set);source=[]
for k,title in N.items():
 f=Path(k+'.html');b=f.read_bytes();source.append(dict(book=title,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)))
 for r in parse(f):
  t=norm(r['t'])
  if len(t)<20:continue
  # include named or individual narrative or treatment temporal cues, not formula list
  if not (case.search(r['t']) or re.search('余曰|余謂|余以|余用|遂愈|而愈|而歿|而痊|乃愈|後因|已而|患者',r['t'])):continue
  j=len(p);p.append(dict(book=title,**r));ns.append(t)
  for g in grams(t):inv[g].add(j)
results=[];meta=[]
for key,book in [('chanjian','產鑑'),('zisheng','資生集'),('shen','沈氏女科輯要'),('shenjian','沈氏女科輯要箋疏'),('lenglu','冷廬醫話')]:
 R=list(parse(D/(key+'.html'))); named=set(i for i,r in enumerate(R) if name.search(r['t']));named_case=set(i for i in named if case.search(R[i]['t']));adjacent=set()
 for i in named:
  for j in range(i+1,min(i+18,len(R))):
   q=R[j]
   if q['v']!=R[i]['v'] or q['h']!=R[i]['h'] or not start.search(q['t']):break
   adjacent.add(j)
 out=[];screened=0
 for i,r in enumerate(R):
  t=norm(r['t'])
  if len(t)<20:continue
  screened+=1;g=grams(t);h=Counter(j for a in g for j in inv.get(a,()))
  m=[]
  for j,k in h.most_common(12):
   if k<9 or k/min(len(t),len(ns[j]))<.25:continue
   z=SequenceMatcher(None,t,ns[j],autojunk=False);cnt=sum(a.size for a in z.get_matching_blocks());cov=cnt/len(t);pcov=cnt/len(ns[j]);ratio=z.ratio()
   if cnt>=24 and max(cov,pcov)>=.72 and min(cov,pcov)>=.35:m.append(dict(ratio=round(ratio,3),cov=round(cov,3),pcov=round(pcov,3),**p[j]))
  m.sort(key=lambda x:(x['ratio'],x['cov']),reverse=True)
  if i in named_case or i in adjacent or m and (case.search(r['t']) or start.search(r['t'])):
   out.append(dict(book=book,key=key,**r,idx=i,named=i in named,case_pattern=bool(case.search(r['t'])),adjacent=i in adjacent,matches=m[:3]))
 results.extend(out);meta.append(dict(book=book,key=key,paragraphs=len(R),named=len(named),named_case=len(named_case),adjacent=len(adjacent),candidates=len(out),bytes=(D/(key+'.html')).stat().st_size,sha256=hashlib.sha256((D/(key+'.html')).read_bytes()).hexdigest()))
(D/'review.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in results));(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
for j,x in enumerate(results):
 m=x['matches'][0] if x['matches'] else None
 print(j,x['key'],x['v'],x['i'],('N' if x['named'] else 'A' if x['adjacent'] else 'M'),x['t'][:75],(m['book'],m['v'],m['i'],m['ratio']) if m else '-')
