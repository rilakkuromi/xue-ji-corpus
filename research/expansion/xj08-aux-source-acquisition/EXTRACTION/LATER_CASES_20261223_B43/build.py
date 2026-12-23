import json,re,hashlib,glob
from pathlib import Path
from lxml import html
P=Path('follow-b63');D=P/'delivery'
r=json.load(open(P/'hits.json'))
x={a['p']:a for a in r}
by=html.parse('by.html').xpath('//*[@data-sec="p"]')
R={}
for f in glob.glob('follow-b29/main/*.jsonl'):
 for l in open(f):
  z=json.loads(l)
  if z.get('candidate_id'):R[z['candidate_id']]=z
imgs={'03':('https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b43-20261223-v1/WUL-ya09-00584-0009-03.pdf',927663402),'05':('https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b40-20261223-v1/WUL-ya09-00584-0009-05.pdf',927579010),'06':('https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b38-20261223-v1/WUL-ya09-00584-0009-06.pdf',927369157)}
a=[
(1368,'XJ08-BYCY20-WYG059-L0138','03','27L–28L','張慕渠以父親身份記述，27L原圖「犬子麟孫」非電子「大子」；父親署名、直接提及立齋先生，甲寅復病同一患兒；勿將父親或復發另立案。',''),
(1369,'XJ08-BYCY20-WYG059-L0168','03','28L–29L','王敬臣親筆述女十二歲，原圖「其氣甚腥」為氣味而非意識甦醒「甚惺」；29R一服如脫、獨參薑附湯，四庫重「參」；保留見證差異。',''),
(2919,'XJ08-BYCY20-WYG063-L0626','05','46R末欄–46L','同王敬臣女案，原圖王少參孫女年十二歲，末明「詳見發熱」，核心症候及先後相合；後文六味地黃丸料二服，發熱長案一服，勿混合劑數或重計。',''),
(1552,'XJ08-BYCY20-WYG059-L0618','03','42R','吳江史萬言子六歲，早先治愈後復病而歿；原圖「變慢風而歿」，四庫增加「脾」；與同頁史萬洲子不同。',''),
(1557,'XJ08-BYCY20-WYG059-L0635','03','42L','吳江史萬洲子，三日後復感風寒而愈；原圖「予謂」保留第一人稱，與史萬言子不同患兒，勿按姓氏及咳嗽合案。',''),
(1640,'XJ08-BYCY20-WYG059-L0806','03','48R–48L','附按中第一個母子關聯中毒事件，翌日方甦。施治者未明，不作薛己親診。','昔一婦人服截瘧丹，內有砒者，兒飲其乳，良久，子母昏憒，遍身發赤，翌日方蘇。'),
(1640,'XJ08-BYCY20-WYG059-L0809','03','48L首兩欄','第二婦人的兒子另發吐瀉，原圖無轉歸；其後一般性批評與處置說明不等於實施給該患兒。','又一婦人亦服前藥，其子吐瀉大作。'),
(2600,'XJ08-BYCY20-WYG062-L0597','05','20L末欄–21R首欄','電子整段黏連兩患兒，原圖首案「一小兒」非「一小子」，母子同服、兩月餘而痊；第二患兒另起。','一小子稟肝腎虛弱，睪丸常腫，用六味地黃丸料加柴胡，母子並服，兩月餘而痊。'),
(2600,'XJ08-BYCY20-WYG062-L0599','05','21R第2–3欄','劉武庫子另起一欄、另有轉歸，不能與前一無名患兒合併。主線兩ID均已存在。','劉武庫子，睪丸作痛，小便赤澀，寒熱作嘔，用小柴胡湯加山梔、車前子、茯苓而愈。'),
(2953,'XJ08-BYCY20-WYG064-L0068','06','4R–4L','兩歲史少參孫丙申正月、六月及丁酉正月為同一患者；原圖末「此症若不行砭法或作破傷風治必死」是假設性評論，實際轉歸為愈，不可標死亡。','')
]
rows=[]
for n,cid,im,coord,note,span in a:
 t=x[n]['text'];span=span or t;assert span in t,(n,cid);old=R[cid];url,asset=imgs[im]
 rows.append(dict(id=f'B43-{n}-{len(rows)+1:02d}',earlier_candidate=cid,prior_attribution=old.get('attribution_status'),prior_original_text=old.get('original_text'),prior_source=old.get('source'),prior_spans=old.get('source_spans'),electronic=dict(paragraph=n,html_line=x[n]['line'],text=span,start=t.index(span),end_exclusive=t.index(span)+len(span),full_paragraph=t),image=dict(pdf=url,asset_id=asset,position=coord,review='源圖案界、關鍵字及歸屬核實；非逐字終校'),note=note,independent_new=False))
(D/'EVIDENCE_CASES.jsonl').write_text(''.join(json.dumps(z,ensure_ascii=False)+'\n' for z in rows))
# reproducible coverage of exact bounded screen, not human read of all 206 low recall records
special={113:'已收見聞: XJ03-WYG054-C014;另見明醫雜著二變差文;不重收',368:'已收他醫湯氏: XJ08-BYCY20-WYG055-L0472',1640:'已收兩段母子關聯事件，原圖核實',2600:'已收兩個分案，原圖核實',1:'序言訪談，非患者',2025:'群體經驗通論',2197:'一般經驗論及引文',4682:'群體警示非可辨個案',5615:'禹太和一般方論非特定患者'}
for n in [1368,1369,2919,1552,1557,2953]:special[n]='實圖覆核，既有候選附原文校勘'
logs=[]
for z in r:
 n=z['p']
 status=special.get(n,'已有高平行候選，非新增' if z['coverage']>=.65 else '低匹配，診療論說/方藥/泛述或未能辨認個案；定向標記篩查非全段人工終校')
 logs.append({k:z[k] for k in ('p','line','coverage','other','best_id')}|{'text_prefix':z['text'][:65],'disposition':status})
(D/'SCREENING.jsonl').write_text(''.join(json.dumps(z,ensure_ascii=False)+'\n' for z in logs))
print('rows',len(rows),'chars',sum(len(z['electronic']['text']) for z in rows),'screen',len(logs))
