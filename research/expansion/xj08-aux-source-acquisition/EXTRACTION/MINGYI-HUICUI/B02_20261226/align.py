from lxml import html
from pathlib import Path
import json,re,collections,difflib,hashlib
root=Path(__file__).resolve().parent
src=root.parent
rows=[json.loads(l) for f in sorted(src.glob('V8_electronic*.jsonl')) for l in f.read_text().splitlines()]
ps=[r for r in rows if r['record_id']]
mapping={}
for l in (root/'ranges.tsv').read_text().splitlines():
 s,p=l.split('\t'); a,b=(map(int,s.split('-')) if '-' in s else (int(s),int(s)))
 for n in range(a,b+1): assert n not in mapping;mapping[n]=p
assert set(mapping)==set(range(1,235))
# Only concrete patient narrative source paragraphs; do not treat heading and conditional rules as cases.
patients=set()
for a,b in [(10,25),(43,46),(48,50),(56,57),(60,61),(65,66),(70,71),(75,76),(79,84),(87,90),(93,95),(98,102),(127,132),(145,177),(192,194),(198,200),(204,204),(208,209),(212,215),(217,217),(221,222),(226,229),(231,231),(233,234)]:
 patients.update(range(a,b+1))
heads={9,42,55,59,64,69,74,78,86,92,97,126,133,135,137,139,141,143,188,190,195,197,201,203,205,207,211,216,218,220,223,225,230,232}
def nrm(s): return re.sub(r'[^\u3400-\u9fff]','',s).translate(str.maketrans('朮薑耆證','术姜芪症'))
def grams(s):return set(s[i:i+4] for i in range(len(s)-3))
source=[];inv=collections.defaultdict(list)
for name in ['nv','fl','nk']:
 p=Path('/workspace/shared/xj08-gong-b02')/(name+'.html'); h=html.parse(str(p));title=h.xpath('string(//title)')
 for e in h.xpath('//main/*[@data-sec="p"]'):
  t=e.text_content().strip(); n=nrm(t)
  if len(n)<15:continue
  i=len(source);source.append((title,e.sourceline,t,n))
  for g in grams(n):inv[g].append(i)
def nearest(t):
 n=nrm(t); q=grams(n); hits=collections.Counter(i for g in q for i in inv[g]); out=[]
 for i,_ in hits.most_common(25):
  title,line,t,s=source[i]; ratio=difflib.SequenceMatcher(None,n,s,autojunk=False).ratio()
  out.append((ratio,title,line,t[:90]))
 return [dict(score=round(r,3),work=w,html_line=l,opening_excerpt=s) for r,w,l,s in sorted(out,reverse=True)[:2]]
notes={
 1:'物理卷七250R，新安羅美澹生選評。電子卷八誤對物理卷次；經閉等分節也有電子增標。',
 9:'電子小標；原圖此處無獨立「薛立齋醫案」題字，上承252L薛立齋曰。',
 15:'254R–L見年四十，素性急。050電子重出，261L無第二次正文。',
 17:'錢思曾口述其室病況，四劑送至其家、告其姑。不得僅因余曰判定曾面診。',
 19:'圖255R首句「性善怒產後唇腫內熱月水不調食少作嘔」，早《女科撮要》99及《校註婦人良方》130保留初期清熱敗毒、降火化痰兩階段，羅美輯本省略。後續反覆發病是同一人。此異文關係初發/治後症狀分類。',
 22:'圖256R「每怒必太陽耳項喉齒胸乳作痛」，電子「每怒非太陽」；必/非相反，不得把初始部位排除。',
 26:'圖257R題作「治法綱曰」，上方短評另層不是獨立病人。',
 50:'電子重出；圖261L只到「而歿者多矣」後大幅空白；262R下一篇「食癥血癥心腹疼痛等症」。此段不能掛在261L作實見病例；可回接015（圖254R–L）及早《校註婦人良方》431，電子段仍保留。',
 53:'原圖262L「血氣心痛主經絡傷」，電子「主心絡傷」；與54連讀「飲食停滯消導之」，電子誤分段句號；非患者。',
 54:'續053，非獨立通論/患者。',
 57:'圖262L–263R，清理病程時不得分作多位患者。',
 60:'圖263R旁紅字小注疑「此火鬱於肺故以二物開之清之」，注者未定，不當成正文或新病人。',
 61:'圖263R–L見陸小邨母；電子陸小村母（村/邨異體），完整治程連續。',
 62:'原圖「一婦人小腹疼痛因氣寒血結用威靈仙散…」下接多條條件性處治，無具體患者轉歸；不獨立計案。',
 63:'圖末雖有一般脅痛、藥方論，不是患者病史。',
 71:'265R親見「吳江史玄年母」，電子誤「史元年母」；早《校註婦人良方》2449同史玄年，人物名應回接。',
 72:'圖265R「治心腹脹滿予嘗謂用…得效」，電子「余嘗獨用」；僅泛述治驗，未標單一患者。',
 83:'圖267R–L作放出宮人，實見「此婦為吾鄉湯氏妾」；早《女科撮要》167作放出宮女、同湯氏妾及死亡，這是見聞/評述患者，沒有薛氏親診過程；不能憑全節署名即定親診。另原圖「按積血篇云」非電子「精血篇」，末句仍作「觀其精血」。',
 102:'圖271L原「氣不損」旁補血字。主段首案後「常治此症」是一般經驗，不是一串新增病人；原圖「益氣養榮湯」電子末「益氣舉營湯」。',
 130:'與174重述同一病程高度相似，273L及279R各有實際正文；不可獨立相加，保留兩位置。',
 131:'與176重述同一妊娠反覆水腫，273L及279L實見；兩源位點不等於兩病人。',
 153:'276L原圖先心痛煩熱作渴（154），後心腹作痛胸膈作脹（153），電子顛倒；兩獨立患者，保留實際次序。',
 154:'原圖276L在153之前，兩種按之痛/不痛均實見，不擅改。早良方3657相應。',
 157:'圖277R「吳江史萬湖子室」，電子「吳江庠史萬湖子室」；早《女科撮要》383「吳江庠友史萬湖仲子室」，早《校註婦人良方》3767「吳江庠史萬湖仲子室」。保留晚本略庠/仲；不認為不同患者。',
 171:'圖278L題「邊太常側室」，單一患者。',
 172:'278L清楚「地官吳城之內」，電子「地官胡成之內」，早《校註婦人良方》4254「地官胡成甫之內」。敘事高度同源但人名異文，保留三層不擅選。',
 174:'與130前後兩位置皆實見，不能視為獨立新增。',
 176:'與131前後兩位置皆實見，不能視為獨立新增。279L原圖「先兩足腫」，電子「先每足腫」；早NV374、FL4400同兩足。',
 177:'279L李孟卿索方備用，未明示曾見孕婦，早NV406、FL4764平行。',
 190:'281R原圖起「胎衣不下」，電子題「胎衣不出」。',191:'一般胎衣不出論，末「即時而產」非具體患者個案。',
 200:'本案後附膿與瘀血之通論；早NV421相應案首、NV423後附尾句，後本合輯不代表另有患者。',204:'原圖282L–283R明確兩次「一產婦」：第一月餘因怒吐血，第二兩手麻木。電子一段混合；拆兩個來源子段，保留原段與第一案附論。第二病人起283R第4正文列，與早《女科撮要》432及《內科摘要》86平行。',
 209:'圖283L「余在吳江時」，早NV439具史萬湖第、某家人婦、出直廚；原圖末「遂甦」。同一急症施治故事，後本刪略背景。',
 221:'圖284L–285R先產後惡寒發熱，再飲食犯怒；屬同一患者。',
 231:'圖286R「一婦產后患瘧久不愈」，獨立患者，末百餘劑而瘥。',
 234:'286R–L完整首尾，五月患痢、七月再症屬同一人；286L後空白，女科篇收束。'
}
results=[]
for idx,r in enumerate(ps,1):
 pos=mapping[idx]; kind='patient_source_paragraph' if idx in patients else ('section_marker' if idx in heads else 'general_or_commentary')
 if idx==50:kind='electronic_duplicate_absent_at_claimed_location'
 attribution=None
 if idx in patients:
  attribution='羅美輯錄薛氏訊息層；逐案親診/轉述未全核'
  if idx in [17,177]:attribution='代詢或索方，未見面診證據'
  if idx==83:attribution='具體患者見聞及評述；未述親診'
  if idx==50:attribution='重出；非獨立病人'
 out={**r,'physical_volume':'七','pdf_locator':pos.split(':')[0],'image_check':'未見此段；見相鄰位置' if idx==50 else '電子增標未見獨立題字' if ':heading_absent' in pos else '實物半葉首尾定位讀；非逐字校定','record_type':kind,'attribution':attribution,'note':notes.get(idx,''),'source_match_candidates':nearest(r['source_text']) if idx in patients else []}
 results.append(out)
# keep source markup separate from the split narrative references; no mandatory global merge.
r=results[203]; t=r['source_text']; k=t.index('一產婦，兩手麻木')
split=[dict(source_record_id=r['record_id'],subrecord='A',source_text=t[:k].strip(),pdf_locator='282L-283R',boundary='至「而反助其脹耳」；第一病例後附病機論'),dict(source_record_id=r['record_id'],subrecord='B',source_text=t[k:],pdf_locator='283R',boundary='重新起「一產婦兩手麻木」；不同病人，早NV432、NK86')]
def write(p,rows):
 with (root/p).open('w') as f:
  for r in rows:f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n')
for i in range(0,234,39):write(f'V8_LOC_{i+1:03}_{min(i+39,234):03}.jsonl',results[i:i+39])
write('BOUNDARY_204.jsonl',split)
print(collections.Counter(x['record_type'] for x in results))
print('high score patient',sum(x['source_match_candidates'] and x['source_match_candidates'][0]['score']>=.85 for x in results if x['record_type']=='patient_source_paragraph'))
for r in results:
 if r['record_type']=='patient_source_paragraph' and r['source_match_candidates'][0]['score']<.65:print(r['record_id'],r['source_text'][:35], r['source_match_candidates'][0])
