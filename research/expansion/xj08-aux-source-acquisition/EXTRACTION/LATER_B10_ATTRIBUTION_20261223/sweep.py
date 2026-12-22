from lxml import html
from pathlib import Path
import re,json,hashlib,collections
D=Path('follow-b10')
raw=Path('follow-b09/late/jy.html').read_bytes();doc=html.fromstring(raw).xpath('//main')[0];sha=hashlib.sha256(raw).hexdigest()
old={(x['volume'],x['para']):x['id'] for x in map(json.loads,open('follow-b09/late/selected.jsonl')) if x['book']=='景岳全書'}
v='';n=0;sec=[];rows=[];active=None
for e in doc:
 typ=e.get('data-sec');t=e.text_content()
 if typ=='h1':v=t;n=0;sec=[v];active=None
 elif typ in ('h2','h3','h4','h5'):
  level=int(typ[1]);sec=sec[:level-1]+[t];active=None
 elif typ=='p':
  n+=1
  row={'volume':v,'para':n,'heading':'/'.join(sec[1:]),'html_line':e.sourceline,'text':t,'sha256':sha}
  # explicit attribution initiates an attached account group; reset on clear different author marker
  if re.match('(?:[一又、 ，　]*)(?:薛氏|薛立齋|立齋|薛按)',t):
   active=n
  elif re.match('(?:[一又、 ，　]*)(?:景岳|東垣|丹溪|張子和|羅謙甫|錢仲陽|仲景|楊氏|馬氏|王氏|陳氏|朱氏|李氏)',t):
   active=None
  if active:
   row['group_source_para']=active
   # Need individual narrative, not generic conditional clinical guidance.
   if re.search(r'(?:[又治見有嘗予余曾]|^|[。；：，])(?:[一又]*[個箇]?(?:小兒|童子|婦人|產婦|男子|儒者|女人|女子|兒|人|士|僕|生|叟))[^。]{0,70}',t) or re.search(r'(?:治|見|診)[^，。]{1,15}(?:患|病|證|年)',t):
    row['old_id']=old.get((v,n));rows.append(row)
  if '（新按）' in t:active=None
(D/'sweep.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
new=[r for r in rows if not r['old_id'] and not r['volume'].startswith(('卷之四十六','卷之四十七'))]
print('all',len(rows),'existing',sum(bool(r['old_id']) for r in rows),'new outside external volumes',len(new))
for r in new:print(r['volume'],r['para'],r['group_source_para'],r['heading'],r['text'][:120])
