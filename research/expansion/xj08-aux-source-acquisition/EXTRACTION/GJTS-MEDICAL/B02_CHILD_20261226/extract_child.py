import json,hashlib,re,collections,difflib
from pathlib import Path
from lxml import html
m=json.loads(Path('GJTS-manifest.json').read_text())
# source ranges determined from complete case-section DOM; ambiguous passages separated rather than assigned
ranges={421:[],422:[],430:[(157,161,'署名缺損／明醫雜著'),(169,187,'保嬰撮要')],434:[(219,221,'219前半萬氏、後半保嬰平行；220–221未重署'),(222,239,'保嬰撮要／外科心法混合'),(244,274,'保嬰撮要'),(276,292,'保嬰撮要／外科心法')],436:[(177,186,'薛氏醫按／證治準繩'),(383,397,'外科心法／保嬰撮要／正體驗要')],438:[(731,733,'晚書署薛鎧保嬰撮要；部分早明醫雜著')],441:[(502,526,'明醫雜著／保嬰金鏡錄／保嬰撮要')],443:[(777,779,'晚署幼科發揮；待早期來源分層'),(782,782,'保嬰金鏡錄')],444:[]}
def norm(s):return re.sub(r'[^\u3400-\u9fff]','',s).translate(str.maketrans('朮薑耆證姙尅濇脣顋','术姜芪症妊克澀唇腮'))
def gram(s):return {s[i:i+4] for i in range(max(0,len(s)-3))}
source=[];idx=collections.defaultdict(list)
for f in sorted(Path('/workspace/shared/xj08-gong-b02').glob('*.html')):
 if f.stem in ['gj','ss','wb']:continue
 t=html.parse(str(f));title=t.xpath('string(//title)')
 for e in t.xpath('//main/*[@data-sec="p"]'):
  s=e.text_content().strip();v=norm(s)
  if len(v)<20:continue
  j=len(source);source.append((title,e.sourceline,s,v))
  for g in gram(v):idx[g].append(j)
def near(t):
 n=norm(t); g=gram(n)
 c=collections.Counter(j for x in g for j in idx[x])
 out=[]
 for j,_ in c.most_common(20):
  w,l,s,v=source[j]; seq=difflib.SequenceMatcher(None,n,v,autojunk=False);r=sum(b.size for b in seq.get_matching_blocks())/min(len(n),len(v))
  out.append((r,w,l,s))
 return [dict(work=w,html_line=l,score=round(r,3),source_text=s) for r,w,l,s in sorted(out,reverse=True)[:2]]
records=[];coverage=[]
for a in m:
 n=a['volume']; p=Path(f'GJTS-{n}.html');assert hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256']
 doc=html.parse(str(p));nodes=doc.xpath('//div[contains(@class,"mw-parser-output")]')[0].xpath('.//h2|.//h3|.//h4|.//p')
 cs=[]
 for i,e in enumerate(nodes):
  if e.tag=='h3' and e.text_content().strip()=='醫案':
   j=i+1
   while j<len(nodes) and nodes[j].tag=='p' and nodes[j].text_content().strip(): j+=1
   cs.append([i+1,j-1])
 for lo,hi,attr in ranges[n]:
  for i in range(lo,hi+1):
   e=nodes[i];s=e.text_content().strip();v=s;status='完整電子來源段（可能多患者）'; note='按實際醫者與案界再分，不作親診或獨立案計數'
   if (n,i)==(434,219):v=s[s.index('一小兒頭患癤'):];note='前半萬氏幼科發揮患兒死亡，後半與早保嬰撮要相合，不能合案'
   if (n,i)==(430,157):status='電子案首缺失；早本恢復另列';note='前一段獨醒雜志中斷；本段前半失去署名及案首，絕非其延續。早保嬰撮要L540恢復。'
   if (n,i)==(430,186):v=s+'\n'+nodes[187].text_content().strip();note='187續第二患兒；兩患者分開'; 
   if (n,i)==(430,187):continue
   if (n,i)==(438,733):status='原電子末字果然；保留未明示死亡，不擅補';note='兩位患兒；史木川子後轉慢脾風辭不治；早明醫雜著L952同止果然。晚署薛鎧保嬰撮要不是親診證據'
   if (n,i)==(434,235):note='同段外科心法後切換保嬰撮要，兩患者'
   if (n,i)==(434,291):note='前鼻衄小兒與後外科心法另起鼻外瘡患兒分離'
   if (n,i)==(441,526):note='首小兒煩躁與嘉靖甲寅敬臣女分開；精確人名與歸屬須回早本文獻，勿將一般晚署套為親診'
   if (n,i) in [(436,179),(436,180)]:note='來源已切為證治準繩，非薛直接署名'
   if (n,i) in [(443,777),(443,778),(443,779)]:note='晚署萬氏幼科發揮，但有保嬰平行，僅引案線索，待明確源署'
   if (n,i)==(434,255):note='兩患者合述，不當一人'
   if (n,i)==(441,503):note='《保嬰金鏡錄》署名只代表該書來源，需區分薛鎧編校層'
   rr=dict(source_record_id=f'GJTS-{n}-{i}',volume=n,html_dom_index=i,html_line=e.sourceline,source_url=a['permalink'],raw_paragraph=s,source_passage=v,attribution=attr,notes=note,status=status,image_status='電子原文；未逐段回圖',license='公版古籍；維基文庫編輯 CC BY-SA 4.0',early_matches=near(v))
   records.append(rr)
 coverage.append(dict(volume=n,case_section_ranges=cs,target_ranges=ranges[n],source_segments=sum(x['volume']==n for x in records),sha256=a['sha256']))
# exact earlier complete source anchor
r=next(x for x in records if x['source_record_id']=='GJTS-430-157')
r['earlier_complete_passage']=next(dict(work=w,html_line=l,text=s) for w,l,s,v in source if w=='保嬰撮要' and l==540)
# use same earlier witness for source mismatch
for id,work,line in [('GJTS-434-219','保嬰撮要',3334),('GJTS-438-733','明醫雜著',952)]:
 r=next(x for x in records if x['source_record_id']==id);r['earlier_complete_passage']=next(dict(work=w,html_line=l,text=s) for w,l,s,v in source if w==work and l==line)
out=Path('handoff');out.mkdir(exist_ok=True)
for n in ranges:
 rr=[r for r in records if r['volume']==n]
 for k in range(0,len(rr),12):
  # full passages and top early matches, each section as text, exact raw HTML archived separately
  fn=out/f'CASES-{n}-{k//12+1:02d}.jsonl';fn.write_text(''.join(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n' for r in rr[k:k+12]))
(out/'COVERAGE.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=2))
(out/'GJTS-manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2))
print(len(records),sum(len(x['source_passage']) for x in records),coverage)
