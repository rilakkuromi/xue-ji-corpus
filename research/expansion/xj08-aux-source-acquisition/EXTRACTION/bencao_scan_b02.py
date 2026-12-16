import argparse,hashlib,json,re
from html import unescape
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument('html',type=Path)
a=parser.parse_args()
raw=a.html.read_bytes()
s=raw.decode('utf8').split('<main',1)[1].split('</main>',1)[0]
pat=re.compile(r'<(h[123]|div) data-sec="(h[123]|p)"[^>]*>(.*?)</\1>',re.S)
cues=r'一(?:男子|婦人|女人|女|儒者|小兒|人|士人|僧)|[余予餘](?:嘗|治|用|見)|吾嘗|時有|昔有|曾治|親見|親驗|立齋(?:治|曰)|薛氏(?:治|曰)|病者|果愈|遂愈|即愈|乃愈|有一'
rx=re.compile(cues)
vol=head=''
hits=[]; ns={}; p=0
for tag,sec,rawtxt in pat.findall(s):
 t=unescape(re.sub(r'<[^>]+>','',rawtxt)).strip()
 if sec=='h1':vol=t
 if sec=='h3':head=t
 if sec!='p':
  if sec in ('h1','h2'):head=''
  continue
 p+=1; ns[vol]=ns.get(vol,0)+1
 for x in rx.finditer(t):hits.append([vol,head,p,x.group(),t[max(0,x.start()-14):x.end()+37]])
print(json.dumps(dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),paragraphs=ns,hits=hits),ensure_ascii=False))
