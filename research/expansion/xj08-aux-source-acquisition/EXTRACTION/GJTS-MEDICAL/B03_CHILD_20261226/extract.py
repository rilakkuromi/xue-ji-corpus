import json,hashlib,re,collections,difflib
from pathlib import Path
from lxml import html
m=json.loads(Path('GJTS-manifest.json').read_text())
# source ranges determined from complete case-section DOM; ambiguous passages separated rather than assigned
ranges={453:[(185,193,'晚署王綸明醫雜著，編校醫者另判'),(194,199,'保嬰金鏡錄'),(201,256,'保嬰撮要')],457:[(56,119,'保嬰撮要')],458:[(449,450,'保嬰金鏡錄'),(451,479,'保嬰撮要')],459:[(333,341,'保嬰撮要；333前兩源隔離')],460:[(346,358,'保嬰金鏡錄，未重署後段以早文回接')],462:[(432,433,'保嬰金鏡錄'),(434,448,'薛氏醫案')],467:[(422,426,'保嬰金鏡錄／外科心法')],469:[(468,476,'晚署萬氏幼科發揮，待早期來源層回接')],470:[(291,301,'保嬰撮要')],471:[(173,178,'保嬰撮要'),(382,389,'保嬰撮要')],472:[(347,359,'明醫雜著／薛氏醫案')],478:[(30,79,'薛氏醫案'),(80,95,'瘍瘰機要'),(96,107,'外科心法'),(108,142,'證治準繩；他源待分離')]}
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
   e=nodes[i];s=e.text_content().strip();v=s
   status='完整電子來源段（可能多患者）'; note='晚書署名不等於醫者親診。原段若有多患者、轉引、通論需保留其界。'
   if (n,i)==(459,333):v=s[s.index('薛氏《保嬰撮要》'):];note='首錢乙承前患兒死亡、次羅謙甫冷粉患兒及醫論，均與第三署薛氏分隔；只取薛段。'
   if (n,i)==(462,433):v=s[:s.index('《體仁彙編》')].rstrip();note='後體仁彙編另源；只保留前保嬰金鏡錄承前段。'
   if (n,i) in [(471,173),(471,382)]:v=s[s.index('薛氏《保嬰撮要》'):];note='前萬氏幼科發揮具名患者與後薛氏段明確分離。'
   if (n,i)==(471,174):v=s+'\n'+nodes[175].text_content().strip();note='174–175電子斷段合回，仍保留原段。'
   if (n,i)==(471,175):continue
   if (n,i)==(472,347):note='原段楊永興子明醫雜著與其後言遲患泄瀉薛氏醫案是兩位患者、兩個來源；保留全文及來源分界。'
   if (n,i)==(472,354):note='王少參孫女與前批441-526敬臣女候選同一患者，不作新增獨立病例；保留不同署名與敘事。'
   if (n,i)==(478,124):note='前無為宰方梓、後衛提轄宜人轉述鄰女；不是同一人，亦無薛氏親診證據。標記他源隔離。'
   if (n,i)==(478,30):note='史少參孫具名長敘事，與471-382陰囊赤腫匿名段相近；保留兩位置，勿重計。'
   if (n,i)==(467,426):note='保嬰金鏡錄與後外科心法換署；至少兩患者。'
   if (n,i)==(459,336):note='段尾另有患兒，保留完整原文，勿強合。'
   if (n,i)==(471,385):note='四位患兒共享治法及轉歸；不得把組合段折算為單一病例或四條獨立完整案。'
   if (n,i)==(453,185):note='王綸書名署及薛氏編校層有別；以早本實際案文及署名判定。'
   if (n,i)==(472,359):note='早同類聞雷昏倒段與453-166竇漢卿瘡瘍全書署名相近；不得視為薛親診。'
   if (n,i)==(478,96):note='吳刑部靜之子；晚署外科心法，考前代外科傳承及早本，不即薛親診。'
   rr=dict(source_record_id=f'GJTS-{n}-{i}',volume=n,html_dom_index=i,html_line=e.sourceline,source_url=a['permalink'],raw_paragraph=s,source_passage=v,attribution=attr,notes=note,status=status,image_status='電子原文；未逐段回圖',license='公版古籍；維基文庫編輯 CC BY-SA 4.0',early_matches=near(v))
   if (n,i)==(471,174):rr['continued_raw_paragraph']=nodes[175].text_content().strip()
   records.append(rr)
 coverage.append(dict(volume=n,case_section_ranges=cs,target_ranges=ranges[n],source_segments=sum(x['volume']==n for x in records),sha256=a['sha256']))
Path('records.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n' for r in records))
Path('COVERAGE.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=2))
print(len(records),sum(len(x['source_passage']) for x in records))
for x in records:
 a=x['early_matches']
 if not a or a[0]['score']<.58:print(x['source_record_id'],[(m['work'],m['html_line'],m['score']) for m in a], ' '.join(x['source_passage'].split())[:110])
