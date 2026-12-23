from lxml import html
from urllib.parse import unquote
from urllib.request import urlopen,Request
import re,json,pathlib,hashlib,concurrent.futures
p=pathlib.Path('follow-b35')
d=html.parse(str(p/'gjts-med.html'))
items=[]
for h in d.xpath('//div[contains(@class,"mw-heading2")]/h2'):
 a=h.find('a'); nxt=h.getparent().getnext()
 if a is None or nxt is None:continue
 href=a.get('href','')
 m=re.search('第(\d+)卷',unquote(href))
 if not m:continue
 n=int(m.group(1));t=nxt.text_content()
 if re.search(r'(?<!薛己)(?<!薛氏)(?<!立齋)醫案\s*(?:$|[\n\r])',t):
  items.append({'vol':n,'url':'https://zh.wikisource.org'+href,'section':re.sub(r'\s+',' ',t)[:100]})
(p/'case_volumes.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
# first 25 case volumes by contents, then next batches
def get(x):
 f=p/f'g{x["vol"]:03}.html'
 try:
  if not f.exists():
   b=urlopen(Request(x['url'],headers={'User-Agent':'XueJi historical research contact via project'}),timeout=30).read();f.write_bytes(b)
  b=f.read_bytes();d=html.fromstring(b)
  main=d.xpath('//div[contains(concat(" ",normalize-space(@class)," ")," mw-parser-output ")]')
  if not main: return dict(x,error='no main')
  t=main[0].text_content()
  return dict(x,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),chars=len(t),hits=len(re.findall(r'薛(?:己|巳|已|氏|新甫|立齋)|立齋',t)))
 except Exception as e:return dict(x,error=str(e))
print('volumes',len(items),[x['vol'] for x in items],flush=True)
with concurrent.futures.ThreadPoolExecutor(4) as ex:
 records=[]
 for r in ex.map(get,items[25:65]):
  records.append(r);print(r['vol'],r.get('hits'),r.get('error'),flush=True)
(p/'download_manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
