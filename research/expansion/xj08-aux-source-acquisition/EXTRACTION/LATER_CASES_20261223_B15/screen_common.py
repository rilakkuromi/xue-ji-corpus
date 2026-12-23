from lxml import html
from collections import defaultdict,Counter
import re,json,hashlib
from pathlib import Path
D=Path('follow-b27')
early={'by':'保嬰撮要','nk':'內科摘要','my':'明醫雜著','fy':'立齋外科發揮','xf':'外科心法','fl':'校註婦人良方','nv':'女科撮要','zt':'正體類要','kc':'口齒類要','ly':'癘瘍機要','sy':'外科樞要'}
late={'wb':'萬病回春','gj':'古今醫鑑','ss':'壽世保元'}
def norm(s):return re.sub(r'[^\u3400-\u9fff]','',s)
def grams(s):return {s[i:i+5] for i in range(len(s)-4)}
def parse(p,k,t):
 d=html.parse(str(p));v='卷首';hs={}; n=Counter(); out=[]
 for e in d.xpath('//main/*'):
  a=e.get('data-sec');s=e.text_content().strip()
  if a=='h1':v=s;hs={}
  elif a in ('h2','h3','h4'):hs={j:x for j,x in hs.items() if j<a};hs[a]=s
  elif a=='p':
   n[v]+=1;out.append(dict(key=k,book=t,volume=v,heading='/'.join(hs.values()),paragraph=n[v],line=e.sourceline,text=s))
 return out
case=re.compile(r'(?:治|見|有|診|曰|余|予|[。；：]|^)(?:一|有一)(?:男|婦|女|兒|童|小兒|人|儒|士|老|叟|僧|室女|孕婦)|(?:一|有一)(?:婦人|男子|小兒|儒者|老人|少年)|其[母子妻父女]|年[三四五六七八九十廿]|不信|復請|果歿|醫者')
voice=re.compile(r'薛(?:[己已巳鎧氏]|立齋|新甫|院判|太醫|治|曰|按)|立齋|新甫')
