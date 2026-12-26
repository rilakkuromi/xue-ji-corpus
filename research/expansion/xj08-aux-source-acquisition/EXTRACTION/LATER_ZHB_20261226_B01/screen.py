import re,json,hashlib,urllib.parse
from pathlib import Path
from lxml import html
terms=re.compile(r'薛(?:己|已|巳|立|氏|按|先生|公|新甫|院判|太醫|太医|鎧|铠)|(?:薛[^\s，。；：]{0,3})?立[齋斋]|新甫')
pat=re.compile(r'一[人婦女男兒童孩儒士僧老少]|(?:治|患|診|诊|病|余|予|嘗|曾|先君|先母|先父|先兄|先妣)[^。；，]{0,10}(?:人|婦|女|子|兒|男|妻|母|父|弟|兄|孫|病|患)|(?:有|見|治|診|疗)一|(?:而|即|遂|乃|漸|顿|頓|全|皆|悉|寻|尋)愈|不[治救起]而[死歿]')
manifest=[];hits=[]
books=['冷廬醫話','外科啟玄','外科大成','外科大成_1','幼幼集成','幼科發揮','幼科釋謎','瘍醫大全','證治彙補','醫學心悟','醫方考']
for f in sorted(Path(b+'.html') for b in books):
 b=f.read_bytes();doc=html.fromstring(b); root=html.parse(str(f))
 els=root.xpath('//main/*[@data-sec]'); volume='';head='';arr=[]
 for e in els:
  t=e.text_content().strip(); tag=e.get('data-sec')
  if tag in ('h1','h2'):volume=t
  if tag!='p':head=t;continue
  if t: arr.append(dict(n=len(arr)+1,line=e.sourceline,volume=volume,heading=head,text=t))
 m=dict(title=f.stem,source_url='https://jicheng.tw/tcm/book/'+urllib.parse.quote(f.stem)+'/index.html',size=len(b),sha256=hashlib.sha256(b).hexdigest(),paragraphs=len(arr),name_hits=0,narrative_hits=0)
 for i,a in enumerate(arr):
  if terms.search(a['text']):
   m['name_hits']+=1
   candidate=bool(pat.search(a['text']));m['narrative_hits']+=int(candidate)
   hits.append(dict(book=f.stem,possible_patient=candidate,**a,after=arr[i+1] if i+1<len(arr) and arr[i+1]['heading']==a['heading'] else None))
 manifest.append(m);print(m['title'],m['paragraphs'],m['name_hits'],m['narrative_hits'])
Path('manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
Path('hits.jsonl').write_text('\n'.join(json.dumps(a,ensure_ascii=False) for a in hits)+'\n')
for h in hits:
 if h['possible_patient']: print(h['book'],h['n'],h['heading'],h['text'][:380])
