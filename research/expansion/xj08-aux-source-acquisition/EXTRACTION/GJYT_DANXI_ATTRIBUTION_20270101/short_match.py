import re,html,pathlib,collections
import sys
D=pathlib.Path(sys.argv[1])
def pars(h):
 for m in re.finditer(r'<div data-sec="p">(.*?)</div>',h,re.S):
  s=html.unescape(re.sub('<[^>]+>','',m[1])).strip()
  if s: yield s
def clean(s):return ''.join(re.findall('[\u3400-\u9fff]',s))

src=(D/'古今醫統大全.html').read_text()
parts=re.split(r'<h1 data-sec="h1">(.*?)</h1>',src)
idx=collections.defaultdict(list); refs=[]
for vol,txt in zip(parts[1::2],parts[2::2]):
 if vol in ['卷之八十','卷之八十一','卷之九十二']:continue
 for i,s in enumerate(pars(txt),1):
  c=clean(s)
  if len(c)>50 or len(c)<13:continue
  if not re.search('一[人婦小男女童僧叟兒婦]|治.{0,3}[人婦男兒]|患.{0,12}(愈|效|死|安)|(?:而|即|遂)(愈|死|安)',s):continue
  k=len(refs);refs.append((vol,i,s))
  for j in range(len(c)-10):idx[c[j:j+11]].append(k)
print("target_short_spans",len(refs))
for name in ['外科心法','立齋外科發揮','外科樞要','內科摘要','女科撮要','保嬰撮要','明醫雜著','校註婦人良方','正體類要','癘瘍機要']:
 a=list(pars((D/(name+'.html')).read_text()));out=[]
 for k,s in enumerate(a):
  c=clean(s); hits=collections.Counter()
  for j in range(len(c)-10):hits.update(idx.get(c[j:j+11],[]))
  for i,n in hits.items():
   if n>=5:out.append((refs[i],n,k+1,s[:120]))
 print(name,len(out))
 for (v,p,s),n,i,a in sorted(out):print(v,p,n,s,'=>',i,a)
