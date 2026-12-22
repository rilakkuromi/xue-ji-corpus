import json, hashlib
from pathlib import Path
from lxml import html
D=Path('follow-b10');O=D/'deliver'
raw=Path('follow-b09/late/jy.html').read_bytes();sha=hashlib.sha256(raw).hexdigest();d=html.fromstring(raw).xpath('//main')[0]
v='';sections=[];n=0;B={}
for e in d:
 typ=e.get('data-sec');t=e.text_content()
 if typ=='h1':v=t;n=0;sections=[v]
 elif typ in ('h2','h3','h4','h5'):level=int(typ[1]);sections=sections[:level-1]+[t]
 elif typ=='p':n+=1;B[v,n]={'volume':v,'para':n,'heading':'/'.join(sections[1:]),'html_line':e.sourceline,'original_source_text':t,'source_url':'https://jicheng.tw/tcm/book/%E6%99%AF%E5%B2%B3%E5%85%A8%E6%9B%B8/index.html','source_sha256':sha}
old={int(x['id'].split('-')[-1]):x for x in map(json.loads,open('follow-b09/late/selected.jsonl'))}
R=[]
def insert(i,vol,p,asset,pages,notes,spans,edits=None):
 v=next(k[0] for k in B if k[0].startswith('卷之'+vol));x=B[v,p];t=x['original_source_text']
 if i is not None: assert t==old[i]['source_paragraph'];base_id=old[i]['id']
 else:base_id=None
 y={'id':f'XJ08-AUX-LATE-B10-{len(R)+1:03}',**x,'base_B09_id':base_id,'asset':asset,'scan_pages':pages,'observations':notes,'text_variant':edits or [],'spans':[]}
 for idx,(start,end,role,loc) in enumerate(spans,1):
  a=t.index(start) if start else 0;b=t.index(end,a+len(start)) if end else len(t)
  assert a<b
  y['spans'].append(dict(sub_id=y['id']+f'-S{idx:02}',source_offset_start=a,source_offset_end_exclusive=b,source_text=t[a:b],role=role,physical_location=loc))
 R.append(y)
insert(210,'二十八',64,'CADAL06055397.djvu','137–138','卷28咽喉附按，首薛立齋治，四個圈號分界，末按此方為通論；第二例乳母亦服藥，並未獨立成病案。第三例兩次稍愈及復發都屬同一男子。',[
('薛立齋治','又一彌月','薛氏引案','137c4–6'),
('又一彌月','又一男子','薛氏組引案，母子介入不拆','137c6末–8'),
('又一男子','又一婦人','薛氏組引案','138c1–4'),
('又一婦人','按此方','薛氏組引案','138c4中–5'),
('按此方','','方論','138c5–6')],[
{'source':'又一男子以生廣瘡','scan':'又一男子生廣瘡','location':'138c1','note':'電子多一以，原圖無'},
{'source':'投以萆薢湯','scan':'投以萆薢湯','location':'138c3','note':'處方字樣實見'}])
insert(211,'三十二',30,'CADAL06055399.djvu','126–130','卷32腳氣附按首薛氏治，原圖圈號共十名具體患者。後段醫者署名不逐一明示，保留組引案而非一律親診；金二守女遂自用，明示自用，勿改為薛己予藥。同一婦人次年復病仍為一人；附骨癰/腳氣及疝/腿痛均不拆。第4案後、6案後與尾段為一般性論述，分別保留。',[
('薛氏治','一男子腳軟','薛氏明署治者','126c6–8'),
('一男子腳軟','一婦人肢節','薛氏組引案','126c8末–127c2'),
('一婦人肢節','一男子兩腿','薛氏組引案','127c2末–4'),
('一男子兩腿','夫濕痰','薛氏組引案','127c4末–7'),
('夫濕痰','一男子右腿','通論','127c7–8'),
('一男子右腿','一婦人患腳氣','薛氏組引案','127c8末–128c3'),
('一婦人患腳氣','凡腎經虛寒','薛氏組引案','128c3末–6'),
('凡腎經虛寒','一婦人患腿痛','通論','128c6–8'),
('一婦人患腿痛','一男子素有腳氣','薛氏組引案，次年復發同一人','128c8–129c2'),
('一男子素有腳氣','上舍俞魯月','薛氏組引案','129c3–4'),
('上舍俞魯月','留都金二守女','薛氏組引案','129c4中–6'),
('留都金二守女','夫病邪深伏','引述既往他醫與自行用藥，不署薛己親診','129c6中–7'),
('夫病邪深伏','','通論','129c7–130c2')])
insert(212,'三十九',7,'CADAL06055404.djvu','8–9','立齋醫按所載穩婆口述，穩婆親生女未產而死；侍御內室第二位產婦因威嚇致穩婆未施手，子母俱不能救。兩位產婦/兩次事件，不是薛氏親診，也不另外把第二嬰兒作獨立治療病例。',[
('立齋《醫按》','後見侍御','穩婆轉述第一事件／未產而死','8c5–7'),
('後見侍御','由此觀之','穩婆轉述第二事件／未處置，子母不能救','8c7–9c2'),
('由此觀之','','按語','9c2–3')])
insert(213,'四十一',10,'CADAL06055405.djvu','106','薛氏治，服鎮驚化痰等藥而愈後復發，原圖與電子此處一致，這是同一患者；慢慢加服後乃愈。前篇為景岳新按另案，不要混署。', [('', '', '薛氏明署治者','106c3–7')])
insert(None,'四十一',11,'CADAL06055405.djvu','106–107','B09未收到附按第二個小兒：原圖106c8起，107c2末而痊，與前後俱獨立。', [('', '', '薛氏組引案','106c8–107c2')])
insert(None,'四十一',12,'CADAL06055405.djvu','107–108','B09未收第三個九歲小兒，原圖107c3起至108c2止，一再復發均同一患者。原圖食（電子會）、蘆薈（電子蘆蒼）、末異功丸（電子異功散）。', [('', '', '薛氏組引案','107c3–108c2')],[
{'source':'會炙爆','scan':'食炙煿','location':'107c3','note':'食清晰，後一字為煿/燥異讀保留'},
{'source':'大蘆蒼丸','scan':'大蘆薈丸','location':'107c7'},
{'source':'仍服肥兒丸、異功散','scan':'仍服肥兒丸異功丸','location':'108c1–2'}])
insert(214,'四十一',32,'CADAL06055405.djvu','138','癲癇附按首明薛氏治，十三歲頻發。', [('', '', '薛氏明署治者','138c5–8')])
insert(215,'四十一',33,'CADAL06055405.djvu','139','七歲初發、十四復發、二十三又發為同一人，不能拆三個患者。原圖無其他圈號或病案起首。', [('', '', '薛氏組引案，三時點同一患者','139c1–4')])
insert(216,'四十一',34,'CADAL06055405.djvu','139','又治數小兒為群體概括，無可逐一定位者，不應為多個獨立患者。', [('', '', '經驗合述，不分拆患者','139c5–6')])
insert(None,'四十一',38,'CADAL06055405.djvu','145','B09未收薛立齋曰之下「余嘗見一小兒」不救的見聞。原圖145c5–6明文，投藥者無署名，不能稱薛己施方。其前是全嬰方論及評論，後為條件論述。',[
('','余嘗見一小兒','引論及薛氏評論','144–145c5'),
('余嘗見一小兒','若不熱不驚','薛氏明示見聞／投藥者無署名','145c5中–6'),
('若不熱不驚','','通論','145c6–7')])
# ensure exact span order + nonoverlap, full source retained
for x in R:
 t=x['original_source_text'];assert all(z['source_text']==t[z['source_offset_start']:z['source_offset_end_exclusive']] for z in x['spans'])
 assert all(a['source_offset_end_exclusive']<=b['source_offset_start'] for a,b in zip(x['spans'],x['spans'][1:]))
(O/'JINGYUE_SOURCE_AND_SPANS.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in R))
print('rows',len(R),'spans',sum(len(x['spans']) for x in R),'chars',sum(len(r['original_source_text']) for r in R),'new source paragraphs',sum(r['base_B09_id'] is None for r in R))
