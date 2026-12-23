from pathlib import Path
import json,re,hashlib
from collections import Counter
exec(open('follow-b27/screen.py').read().split('src=[]')[0])
D=Path('follow-b30')
books={'yzbd':'醫宗必讀','zhhb':'證治匯補','ydxy':'醫燈續焰','wkzz':'外科正宗','wkdc':'外科大成','yyjc':'幼幼集成','yksm':'幼科釋謎','ykzz':'幼科折衷','fkyc':'婦科玉尺','nkqy':'女科切要','yxgm':'醫學綱目','yfk':'醫方考','yxxw':'醫學心悟','ykzm':'幼科證治準繩','jtdy':'金臺醫案','fqq':'傅青主女科'}
books.update({'fjsj':'馮氏錦囊秘錄','ys':'醫述','yxczl':'醫學從眾錄','yxzc':'醫學真傳','yxjc':'醫學集成','wsfk':'萬氏婦科','gjyc':'古今醫徹','yfj':'醫方集解','yj':'醫級','lzzy':'臨證指南醫案','cjl':'慈幼新書','fkjl':'婦科經綸','yka':'幼科類萃','yzws':'醫宗金鑑','jbyl':'證治百問','yzz':'醫學正傳','yq':'醫權','ycc':'醫醇賸義'})
books['xqjz']='軒岐救正論'
named=[];stats={}
for k,t in books.items():
 p=D/(k+'.html')
 if not p.exists():continue
 d=html.parse(str(p)); rows=parse(p,k,t); ns=[]
 for i,r in enumerate(rows):
  if voice.search(r['text']) or voice.search(r['heading']):
   ns.append(dict(r,previous=rows[max(0,i-1)],following=rows[min(len(rows)-1,i+1)],is_case_pattern=bool(case.search(r['text']))))
 stats[k]={'book':t,'paragraphs':len(rows),'named':len(ns),'case_pattern':sum(x['is_case_pattern'] for x in ns),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'title':d.xpath('//title/text()')}
 named+=ns
(D/'named.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in named))
(D/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
for k,v in stats.items(): print(k,v['paragraphs'],v['named'],v['case_pattern'])
for j,x in enumerate(named):
 print(j,x['key'],x['volume'],x['line'],'*' if x['is_case_pattern'] else '',x['text'][:150])
