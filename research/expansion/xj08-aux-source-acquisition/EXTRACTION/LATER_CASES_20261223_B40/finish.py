import json,hashlib,re
from pathlib import Path
from lxml import html
P=Path('follow-b60');D=P/'delivery'
p=html.parse('by.html').xpath('//*[@data-sec="p"]')
m={x['p']:x for x in json.load(open('follow-b59/scan.json'))}
source='https://jicheng.tw/tcm/book/保嬰撮要/index.html'
assetbase='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b40-20261223-v1/'
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def loc(e):
 d={}
 for x in e.itersiblings(preceding=True):
  a=x.get('data-sec','')
  if a in ('h1','h2','h3','h4') and a not in d:d[a]=x.text_content()
  if a=='h1':break
 return '/'.join(d[k] for k in sorted(d))
def wyg(v,a,b):return {'volume':v,'line_start':a,'line_end':b,'url':f'https://github.com/kanripo/KR3e0070/blob/WYG/KR3e0070_{v:03}.txt#L{a}-L{b}','text':'\n'.join(Path(f'follow-b59/KR3e0070_{v:03}.txt').read_text().splitlines()[a-1:b])}
groups=[
(5,63,264,323,{2792:'35L',2793:'35L–36R',2794:'36R',2795:'36R'}),
(7,67,116,132,{3842:'32R',3843:'32R',3844:'32L',3845:'32L'}),
(7,67,396,449,{3959:'43R',3960:'43R–43L',3961:'43L'}),
(7,67,659,687,{4043:'51L–52R',4044:'52R',4045:'52R',4046:'52R',4047:'52R–52L'}),
(8,68,789,825,{4394:'28L',4395:'28L'}),
(9,69,13,82,{4503:'3R',4504:'3R',4505:'3R',4506:'3L',4510:'4R',4511:'4R',4512:'4R',4513:'4R–4L',4514:'4L'}),
(9,69,806,832,{4761:'29R',4762:'29R–29L',4763:'29L'}),
(9,69,832,889,{4768:'30L',4769:'30L',4770:'30L–31R',4771:'31R',4772:'31R–31L',4773:'31L'})]
notes={
2793:('性悉多怒','性急多怒','原圖左半葉末欄實見性急，不是悉。十四歲至次年出嫁孀居為同一人。'),
2795:('六君子湯痊愈','六君子湯全愈','原圖全愈；十一至十七歲是同一患兒復病。'),
3959:('常補脾胃','當補脾胃','原圖「當」；末不起不可直接等同明載死亡，尾段夫銅金也為醫論。'),
3960:('','', '原圖明載「辭不治」，未明載結局；經云以下為醫論。'),
3961:('','', '治愈後因不謹變瘵而歿；不把一段多階段疾病拆案。原圖外傅/敷需保留字形差。'),
4043:('久而不食','久而不愈','原圖51L「久而不愈」，關乎症候；電子不食誤讀。'),
4044:('先用益氣湯','用益氣湯','原圖「余謂肝肺氣虛用益氣湯再用」無先字。'),
4506:('外用獨參湯四劑','先用獨參湯四劑','原圖3L先用而非外用；四庫069 37–44起首女子、東溪堂明署小兒傷足，後半高度相同但患者身份/部位不同，並列。'),
4510:('','','與同頁4512另起「一小兒」，治療日間八珍湯 vs 四君芎歸；保留兩位置，共同CORE候選不得自動合併。'),
4511:('','','四庫069 74–77與此及4514有平行。原圖連續獨立起案，4514明翌日接入，4511沒有翌日；兩段各存。'),
4512:('','','與同頁4510另起一小兒，不能僅以症候同而合併。CORE XJ-ZTLY-C-V1-P072-1候選。'),
4513:('血脫髮躁','血脫發躁','原圖發躁非髮躁。東溪堂折臂並令正體科續接，四庫069 67–73初段跌撲損傷/何處不詳，後段相合；保留不同施治主體及非患者事件的附論。'),
4514:('','','四庫069 74–77有強平行，與4511同頁另起案，是否一人待主線核對。'),
4763:('','','東溪堂一小兒潰瘍後瘈瘲因服牛黃丸；四庫069 812–818一女子停食服消導之劑，後段高度一致。不可直接把東溪堂患者性別補成女。'),
4768:('','','東溪堂與四庫069 840–842首段高度一致，後段施治及轉歸過程不同，非新增獨立病例。'),
4770:('','','若加附子一片等屬敘者反事實建議，非本患者實際用藥；保留原文分層。'),
4773:('','','東溪堂明載小兒臂癰，四庫069 865–872為女子瘰癧、素性生冷且善怒、經水不調，後段重合。不能借四庫給該小兒添加月經信息。'),
}
parallel={4503:'XJ08-BYCY20-WYG069-L0024',4506:'XJ08-BYCY20-WYG069-L0037',4510:'XJ-ZTLY-C-V1-P072-1',4511:'XJ08-BYCY20-WYG069-L0074',4512:'XJ-ZTLY-C-V1-P072-1',4513:'XJ08-BYCY20-WYG069-L0067',4514:'XJ08-BYCY20-WYG069-L0074',4763:'XJ08-BYCY20-WYG069-L0812',4768:'XJ08-BYCY20-WYG069-L0840',4773:'XJ08-BYCY20-WYG069-L0866'}
rows=[]; contexts=[]
for n,v,a,b,coords in groups:
 ctx=wyg(v,a,b);contexts.append(ctx)
 for i,pg in coords.items():
  e=p[i-1];t=e.text_content();x=dict(id=f'BY-DXT-P{i:04}',paragraph=i,heading=loc(e),html_line=e.sourceline,raw_electronic_text=t,raw_sha256=sha(t),source_url=source,scan_pdf=assetbase+f'WUL-ya09-00584-0009-{n:02}.pdf',scan_location=pg,review_status='image_checked_first_pass_not_final_collation',wyg_context=ctx['url'],status='parallel_or_variant_for_mainline_review' if i in parallel else 'witness_patient_passage_not_found_in_corresponding_WYG_section',known_candidate_id=parallel.get(i),original_voice='薛氏醫按/保嬰撮要治驗層；未據第一人稱強行確認親診',not_independent_new_case=True)
  if i in m:x['retrieval_hint']={k:m[i][k] for k in ['coverage','best_id','other']}
  if i in notes:
   old,new,note=notes[i];x['image_note']=note
   if old:
    assert old in t,(i,old)
    x['image_corresponding_corrected_text']=t.replace(old,new)
  if i in (3959,3960,4513,4770):x['commentary_end_hint']='末尾醫論或反事實，依原文案界另分'
  if i==4503:x['image_note']='原圖後因其母多食膏粱，四庫相應候選則父母責之後腹痛瀉，早期病程相似後段不同；待辨同一患者異文。'
  rows.append(x)
(D/'CASES.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
(D/'WYG_CONTEXT.json').write_text(json.dumps(contexts,ensure_ascii=False,indent=2)+'\n')
(D/'COVERAGE.json').write_text(json.dumps(dict(records=len(rows),parallel_variant=sum(x['status'].startswith('parallel') for x in rows),unmatched_in_corresponding_wyg_section=sum(x['status'].startswith('witness') for x in rows),all_image_checked=True,not_new_independent_cases=True,sections=len(groups)),ensure_ascii=False,indent=2)+'\n')
print(json.load(open(D/'COVERAGE.json')))
