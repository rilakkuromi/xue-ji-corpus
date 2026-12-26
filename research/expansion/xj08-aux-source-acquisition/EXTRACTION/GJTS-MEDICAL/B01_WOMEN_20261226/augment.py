from pathlib import Path
from lxml import html
import json,hashlib
root=Path('.'); d=Path('/workspace/shared/xj08-gong-b02')
F={'xf':d/'xf.html','nv':d/'nv.html','fl':d/'fl.html','jy':root/'JY.html','js':root/'嚴氏濟生方.html','gs':root/'廣嗣紀要.html','zz':root/'證治準繩-女科.html'}
S={}
for k,p in F.items():
 t=html.parse(str(p));S[k]=(t.xpath('string(//title)'),hashlib.sha256(p.read_bytes()).hexdigest(),{e.sourceline:e.text_content().strip() for e in t.xpath('//main/*[@data-sec="p"]')})
mapping={
 'GJTS-409-374':([('js',2621),('gs',481),('zz',3932),('fl',3766)],'首一胎水死胎案在宋嚴用和《濟生方》完整具見，萬全《廣嗣紀要》明署濟生方，王肯堂《證治準繩》薛署下亦見。更早《普濟方》卷338電子539/555–558有平行文本（參考https://ctext.org/wiki.pl?chapter=644808&if=gb）；該前代源案不應認作薛親診，後一服剪紅丸墮胎案則另屬薛書。前代書影尚待核。'),
 'GJTS-414-581':([('xf',514)],'《外科心法》全文具見王時亨室，並有後續一般論被晚文略去；夫王時亨本人則為另案（xf410）。'),
 'GJTS-414-584':([('jy',3814),('zz',5061)],'濟陰綱目PDF47實圖生薑二兩，晚圖書集成與笈成電子生薑一兩。實圖明「一人教以」非明署薛親診；早期醫者仍未核定。'),
 'GJTS-414-608':([('jy',4903),('zz',6048)],'兩部早於圖書集成的後出編書均有此案，準繩有薛氏引題但第二患者不另署；薛氏親診尚未證實，不作新增獨立病例。'),
 'GJTS-419-446':([('xf',499)],'外科心法同段首婦，20餘歲，與後一畏針婦分立。'),
 'GJTS-419-447':([('xf',499)],'外科心法同段第二婦，明又有一婦，丹溪通論不算第三患者。'),
 'GJTS-419-448':([('xf',500),('xf',501)],'首乳勞個案、乳疽一般論、乳癰瘡口不合另一個案，三層；末案接外科心法501，不強合。'),
 'GJTS-419-449':([('xf',501)],'外科心法501第二婦，另良甫一般論，不作薛氏個人論。'),
 'GJTS-419-450':([('xf',498),('xf',503),('nv',219)],'郭氏妾45? 原文明四十，後二年再診死亡，晚短版女科219；後一乳癰婦另案。'),
 'GJTS-419-451':([('xf',394)],'外科心法具完整同案。'),
 'GJTS-419-454':([('xf',504),('fl',6031)],'三患者：兩乳痛、產次子無乳後乳復竭、產婦乳汁如湧昏昧。中間多條條件通論不作實際診治。'),
 'GJTS-420-457':([], '《續名醫類案》另有完整平行文，署立齋（https://ctext.org/wiki.pl?chapter=315502&if=gb 第101段）；《外科發揮》1239為方治非單獨案。早期原案/醫者尚待實圖，不能以晚署確定。')
}
allrows=[]
for f in sorted(root.glob('CASES-*.jsonl')):
 rows=[json.loads(s) for s in f.read_text().splitlines()]
 for r in rows:
  if r['source_record_id'] in mapping:
   refs,note=mapping[r['source_record_id']];r['targeted_source_review']=note.replace('郭氏妾45? 原文明四十','郭氏妾原文明四十');r['targeted_parallel_fulltext']=[dict(work=S[k][0],sha256=S[k][1],html_line=l,original_text=S[k][2][l],status='電子原段；原圖未核（濟陰綱目PDF47局部另實讀）') for k,l in refs]
  # avoid duplicating raw identical string; all raw byte assets stored separately, retain raw when differs
  if r['raw_paragraph']==r['source_passage']:del r['raw_paragraph']
  allrows.append(r)
out=Path('handoff');out.mkdir(exist_ok=True)
for i in range(0,len(allrows),16):
 p=out/f'GJTS-WOMEN-{i+1:03}-{min(i+16,len(allrows)):03}.jsonl'
 p.write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in allrows[i:i+16]))
print(len(allrows),sum(len(r['source_passage']) for r in allrows),len(mapping))
