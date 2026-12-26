import re, json, hashlib, collections,difflib
from pathlib import Path
from lxml import html
m=json.loads(Path('GJTS-manifest.json').read_text())
# inclusive numeric DOM ordinal, h2/h3/h4/p within parser output; manual reading section heading and explicit source changes.
ranges={403:[(455,476)],404:[],407:[(622,658)],409:[(374,382)],414:[(549,623)],416:[(389,396)],418:[(492,496)],419:[(435,456)],420:[(453,466),(558,558)]}
notes={
 (403,455):'少婦耳下腫案後接一般經論；女性死因敘事不得記為薛氏施用水蛭。', (403,464):'七胎婦月經不調與後續唇腫裂屬同一敘事，並非性急婦案；通經丸他人用，死亡。',(403,466):'電子「每怒非太陽」與此前天一閣抄本「必太陽」相異（MH-V8-022），保留電子原文。',
 (407,624):'同段兩妊婦，不能合成一人。',(407,631):'同段另起一妊娠六月；分辨不同女性。',(407,632):'同段不止一妊婦。',(407,638):'兩妊婦各自病程。',(407,646):'王繳徵之內，丈夫強進米飲／別用藥與余診分開。',(409,374):'兩患者：胎水胎死一案及五月服剪紅丸墮胎一案；首案實際醫者须回早書，非直接署名。',(409,375):'荊婦與穩婆口述（其女、侍御內室兩人）至少兩層；不把敘者與患者混同，不當作三次薛親診。',(414,549):'原段先引郭茂恂嫂金華君，後切換《薛己醫按》，僅後段是目標引案。',
 (414,553):'兩產婦。',(414,559):'至少兩產婦。',(414,561):'尾接下一電子段，合源定位。',(414,563):'「忽仆而死」是當時家屬報稱，後續施治，不能直接當最終結局。',(414,564):'兩產婦。',(414,578):'多個不同患者，詳述案首不得合案。',(414,582):'汪中翰側室及後面「有人臍出膿水」不強合為一人。',(414,584):'「一人教以」為匿名第三方處置，非薛氏親診確證。',(414,612):'具名陳氏婦張，陳翁先治與余再診分層；以更早底本確定醫者。',(414,616):'兩患者，大小腸交後置。',(414,618):'多位患者，前證不同人。',(414,619):'多位患者。',(414,623):'末案至仍復生育；下一段另署古今醫統。',(416,389):'王天成之內及錦衣楊永興之內是兩患者；後者未及及時治療，不把前案愈當後案結局。',(416,390):'兩患者及通論，另見403。',(416,396):'前段性急婦屬薛氏醫按，後段切換《證治準繩》汪石山等病例，不歸薛。',(418,494):'同段多位患者。',(418,495):'兩患者。',(419,441):'兩患者，分別病程。',(419,443):'兩患者。',(419,444):'兩患者，第二案無換行明標。',(419,445):'兩人不同死亡歷程。',(419,447):'患此畏針個案與丹溪一般論分開。',(419,448):'末附另一乳疽或乳癰患者，勿強合。',(419,450):'郭氏妾是放出宮人，早期醫案須核。',(419,454):'同段多患者與後附用藥一般論，分層。',(419,455):'並非乳病敘事，原刊位置保留。',(420,463):'電子斷段在「寒涼之／藥」內，與464前段實為一患者。',(420,464):'前半接463，後半新起一婦人，兩患者。',(420,558):'一婦人病愈後小便出屎；與414之產婦大小腸交並不自動合案。'}
# keep all full source paragraphs; split only external attribution boundaries as determined, leave original block reversible
source=[];index=collections.defaultdict(list)
def norm(s):return re.sub(r'[^\u3400-\u9fff]','',s).translate(str.maketrans('朮薑耆證痊愈姙芪尅濇脣','术姜芪症痊愈妊芪克澀唇'))
def grams(s):return {s[i:i+4] for i in range(max(0,len(s)-3))}
for f in sorted(Path('/workspace/shared/xj08-gong-b02').glob('*.html')):
 if f.stem in ['gj','ss','wb','xf']:continue
 t=html.parse(str(f));title=t.xpath('string(//title)')
 for e in t.xpath('//main/*[@data-sec="p"]'):
  s=e.text_content().strip();v=norm(s)
  if len(v)<22:continue
  i=len(source);source.append((title,e.sourceline,s,v))
  for g in grams(v):index[g].append(i)
def near(t):
 n=norm(t);c=collections.Counter(i for g in grams(n) for i in index[g]);out=[]
 for i,_ in c.most_common(8):
  w,l,s,v=source[i];score=difflib.SequenceMatcher(None,n,v,autojunk=False).ratio();out.append((score,w,l,s))
 return [dict(work=w,html_line=l,score=round(r,3),opening=s[:90]) for r,w,l,s in sorted(out,reverse=True)[:2]]
rows=[];stats=[]
for a in m:
 n=a['volume'];p=Path(f'GJTS-{n}.html'); assert hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256']
 t=html.parse(str(p));nodes=t.xpath('//div[contains(@class,"mw-parser-output")]')[0].xpath('.//h2|.//h3|.//h4|.//p')
 c=0
 for lo,hi in ranges[n]:
  for i in range(lo,hi+1):
   e=nodes[i];s=e.text_content().strip();assert e.tag=='p' and len(s)>10
   v=s; attr='《薛己醫按》引案段或承前署名；實際醫者以早本為準'
   if (n,i)==(414,549):v=s[s.index('《薛己醫按》'):];attr='同段前郭茂恂嫂隔離，取薛書引案'
   if (n,i)==(416,396):v=s[:s.index('《證治準繩》')].rstrip();attr='薛書段至兼服而調；後《證治準繩》隔離'
   if (n,i)==(414,561):v=s+'\n'+nodes[i+1].text_content().strip();attr+='；跨電子段'
   if (n,i)==(414,562):continue
   if (n,i)==(420,463):v=s+'\n'+nodes[i+1].text_content().strip();attr+='；跨電子段，含另一患者'
   if (n,i)==(420,464):continue
   rows.append(dict(source_record_id=f'GJTS-{n}-{i}',volume=n,html_dom_index=i,html_line=e.sourceline,source_url=a['permalink'],raw_paragraph=s,source_passage=v,continued_raw_paragraph=nodes[i+1].text_content().strip() if (n,i) in [(414,561),(420,463)] else None,attribution=attr,notes=notes.get((n,i),''),early_matches=near(v),image_status='電子原文已固定；未見對應原圖；待後續補取。',status='完整來源段，不等於獨立病例',license='底層古籍公版；維基文庫編輯及標點 CC BY-SA 4.0；保留固定版本及署名'))
   c+=1
 stats.append(dict(volume=n,source_segments=c,case_section_ranges=ranges[n],source_sha=a['sha256'],explicit_xue_case_sections=len(ranges[n])))
print(len(rows),stats)
for n in sorted(ranges):
 r=[x for x in rows if x['volume']==n];Path(f'CASES-{n}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in r))
Path('COVERAGE.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
low=[x for x in rows if x['early_matches'][0]['score']<.55]
print('below .55',len(low))
for x in low:print(x['source_record_id'],x['early_matches'][0],x['source_passage'][:120].replace('\n',''))
