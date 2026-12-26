from lxml import html
from pathlib import Path
import json,re,collections,difflib,hashlib
ROOT=Path(__file__).parent
a=html.parse(str(ROOT/'mingyi.html')).xpath('//main/*[@data-sec]')
ranges="""235R 235R 235R-L 235L 235L-236R 236R 236R 236R-L 236L 236L-237R 237R 237R-L 237L 237L-238R 238R 238R 238R-L 238L 238L-239R 239R 239R 239R-L 239L 239L 239L 240R 240R 240R 240L 240L-241R 241R 241R 241R-L 241L 242R 242R 242R-L 242L 242L 243R 243R 243R-L 243L 243L 244R 244R 244R-L 244L 244L 244L-245R 245R 245R-L 245L 245L-246R 246R 246R 246L 246L 246L 246L-247R 247R 247R-L 248R 248R""".split()
assert len(ranges)==64
def norm(s):return re.sub(r'[^\u3400-\u9fff]','',s).translate(str.maketrans('朮薑耆證痊愈','术姜芪症痊愈'))
def grams(s):return set(s[i:i+4] for i in range(len(s)-3))
source=[]; inverted=collections.defaultdict(list)
for p in sorted(Path('/workspace/shared/xj08-gong-b02').glob('*.html')):
 if p.stem in ('gj','ss','wb','xf'):continue
 r=html.parse(str(p)); title=r.xpath('string(//title)')
 for e in r.xpath('//main/*[@data-sec="p"]'):
  t=e.text_content().strip(); n=norm(t)
  if len(n)<22:continue
  i=len(source); source.append((title,e.sourceline,t,n))
  for g in grams(n):inverted[g].append(i)
def nearest(t):
 n=norm(t); q=grams(n); hits=collections.Counter(i for g in q for i in inverted[g]); out=[]
 for i,_ in hits.most_common(12):
  title,line,txt,s=source[i]; ratio=difflib.SequenceMatcher(None,n,s,autojunk=False).ratio()
  out.append((ratio,title,line,txt[:120]))
 return [dict(score=round(r,3),work=w,html_line=l,opening_excerpt=s) for r,w,l,s in sorted(out,reverse=True)[:2]]
notes={8:'先母年八十及石閣老太夫人為兩人，末段同病異治異結局，不合併；其他泛論不單計。',17:'238R/L：原圖「以實腠理」，電子作「以實胰理」；末「數劑而安」，電子「數劑全愈」。保留兩層。',20:'239R：原圖連讀「脾虛不能消化飲食 胸滿氣喘」，電子分句在「消化」後；修改標點需保留原電子。',27:'240R：圖見「舉按皆有力」，不可依臨床常理改成無力。',43:'《內科摘要》HTML 169為長洲朱紹本人署名述病求附案末；羅美輯選不應抹去患者自述層。',46:'244R原圖「坐立則左足麻木」，電子「坐立久則手足麻木」，左側與範圍差異須保留。',48:'244L：圖讀「外敷南星商陸」，電子作「南顯」；圖中「而消愈不復發」，電子截為「而消」。',49:'244L：圖讀「補中益氣而愈」，電子作「補中蓋氣」；圖見「或硬而如菌如榴」，電子「或破」。',51:'245R：與下一段明稱二顧氏父子；兩名不同年齡患者。',52:'245R/L：獨立患者；末「二顧氏父子也」，電子「此等元氣，百無一二。二顧氏，父子是也」。',58:'246L：圖見「高如齋自大同歸」，此為另一人，不併前一男子。',59:'246L：圖見「麻屬氣虛」，与其他早晚本可對照。',62:'247R/L：病例後附議論，不另計。247L原圖明見「夫陰虛乃脾虛也」，電子誤作「肺虛」；早期《內科摘要》HTML 97同「脾虛」。',64:'《內科摘要》HTML 103載許梅村述親屬馬生病況並代詢，不能據後本省略開頭而推定直接面診。248R：原圖末「法當純補元氣為善」，電子「法當純補上元氣為善」。左半無正文。'}
out=[]; topic=''; n=0
for i,e in enumerate(a[1201:1283],1202):
 k=e.get('data-sec'); t=e.text_content().strip()
 if k!='p':topic=t;continue
 n+=1
 out.append(dict(record_id=f'MH-B01-{n:02}',work='古今名醫彙粹',section=topic,html_line=e.sourceline,dom_ordinal=i,source_text=t,pdf_locator=ranges[n-1],image_check='案首案尾與半葉定位已核；非逐字校定',attribution='羅美輯選薛立齋醫案；親診歸屬須各案依早期原文判定',note=notes.get(n,''),early_text_candidates=nearest(t)))
assert n==64
def dump(p,rows):
 with open(ROOT/p,'w') as f:
  for x in rows:f.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
for i in range(0,64,16):dump(f'B01_case_{i+1:02}_{i+16:02}.jsonl',out[i:i+16])
female=[]; topic=[]; count=0
for i,e in enumerate(a[1283:],1284):
 k=e.get('data-sec'); t=e.text_content().strip()
 if k!='p':
  level=int(k[1]); topic=[x for x in topic if x[0]<level]+[(level,t)]
 else:count+=1
 female.append(dict(dom_ordinal=i,html_line=e.sourceline,type=k,section=' / '.join(x[1] for x in topic),source_text=t,record_id=f'MH-V8-{count:03}' if k=='p' else None,image_check='未逐段定位，僅電子原文固定'))
for i in range(0,len(female),50): dump(f'V8_electronic_{i+1:03}_{min(i+50,len(female)):03}.jsonl',female[i:i+50])
assert count==234
print('64 records, V8 234 paragraphs + headings; match counts',collections.Counter('>=.85' if x['early_text_candidates'] and x['early_text_candidates'][0]['score']>=.85 else '<.85' for x in out))
for n in [8,17,20,27,43,45,46,48,49,51,52,58,62,64]:
 x=out[n-1]; print(n,x['early_text_candidates'][:1])
