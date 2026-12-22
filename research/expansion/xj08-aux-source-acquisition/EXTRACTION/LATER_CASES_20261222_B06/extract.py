from pathlib import Path
from lxml import html
import re,json,hashlib,collections
D=Path('follow-b06'); out=D/'delivery';out.mkdir(exist_ok=True)
names={'yizong':'醫宗必讀','huibu':'證治彙補','dasheng':'達生編','shen':'沈氏女科輯要箋疏','leizheng':'類證治裁','yishu':'醫述','yiguan':'醫貫'}
# all source paragraphs retained in memory; selected exact blocks only output
rx=re.compile(r'薛(?:[己已巳鎧氏案]|立[齋齊]|新甫|一桂|院判|太醫|治|曰|按)|薜立[齋齊]|立[齋斋齊]|新甫')
rows={};stats={}
for k,n in names.items():
 b=(D/(k+'.html')).read_bytes();m=html.fromstring(b).xpath('//main')[0];v='卷首';h={};p=[]
 for e in m:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={}
  elif d in ('h2','h3','h4'):h={x:y for x,y in h.items() if x<d};h[d]=s
  elif d=='p':
   p.append(dict(key=k,book=n,volume=v,heading='/'.join(h.values()),html_line=e.sourceline,raw=s))
 rows[k]={r['html_line']:r for r in p}
 stats[k]=dict(book=n,source_url=f'https://jicheng.tw/tcm/book/{n}/index.html',rights='https://jicheng.tw/tcm/copyright.html',bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),paragraphs=len(p),direct_markers=sum(bool(rx.search(x['raw'])) for x in p),heading_markers=sum(bool(rx.search(x['heading'])) for x in p))
# manual exact substring span boundaries, with roles; include cases cited under omitted names
selection=[
 ('yizong',4070,'薛新甫曰','脾胃虛者','late_explicit_case','一人，末句警戒多人，非追加病例。'),
 ('shen',179,'有婦患崩','又有久崩','late_explicit_case','第一婦，明有結局；接下來另一久崩。'),
 ('shen',179,'又有久崩','若泥痛','late_context_case','第二婦，崩頓止，末通論分離。'),
 ('shen',388,'一妊婦','此證蓋因','EARLIER_OTHER_AUTHOR','同前批宋嚴氏濟生方胎水舊案，不判為薛親診。'),
 ('shen',432,'一妊婦','', 'late_explicit_case','獨立妊娠久利，顯／劑及帶／等疑電子異字。'),
 ('shen',636,'一產婦','', 'late_explicit_case','有實際時間但數刻不發非全癒。'),
 ('shen',648,'一產婦','', 'late_explicit_case','立齊異體召回補漏，治驗簡述無明確終局。'),
 ('shen',652,'一產後','產後多有','late_explicit_case','已記而愈，後面一般論不屬此病人。'),
 ('shen',653,'（箋疏）','', 'COMMENTARY_OTHER_AUTHOR','箋疏包含對原案質疑及疏者另案，保留完整段但不得作薛親診。'),
 ('shen',697,'郭茂恂嫂','', 'EARLIER_OTHER_AUTHOR','前批原圖已證宋人金華君案，非薛親診；本晚書仍題薛立齋。'),
 ('leizheng',2958,'立齋治何孟春','十指麻木','late_explicit_case','置於通論內，獨立具名診療句。'),
 ('leizheng',4786,'薛氏','', 'PATIENT_NOT_PHYSICIAN','薛氏為孕六月患者，林氏醫案中不可據姓氏定薛己。'),
 ('leizheng',5047,'立齋治一婦','又治一婦','late_explicit_case','第一婦調理年餘而愈。'),
 ('leizheng',5047,'又治一婦','', 'late_context_case','第二婦三月餘諸症退，經調。'),
 ('yishu',1735,'王用之','若遺尿','late_explicit_case','卒中即蘇，後面一般辨治不當案內病程。'),
 ('yishu',1746,'薛氏治','', 'GENERIC_NOT_PATIENT','己任編概括處置，無單獨患者、時序、結局。'),
 ('yishu',2738,'太常邊華泉','（薛立齋）','late_explicit_case','具名病程，末二劑而愈。'),
 ('yishu',3046,'壬申秋','時師治痰','OTHER_AUTHOR_SELF','折肱漫錄作者自述，薛僅治法參考。'),
 ('yishu',3363,'劉允功','（薛立齋）','late_explicit_case','具名病程和結局。'),
 ('yishu',3638,'一人耳內','或用麻油','THIRD_PARTY_EXPLICIT_XUE','趙氏醫貫轉述，末麻油／炒芝麻為一般法。'),
 ('yishu',3975,'一婦患腿痛','一男子素有','late_explicit_source','第一婦有次年復發；下為另一男子。'),
 ('yishu',3975,'一男子素有','上舍俞魯用','late_explicit_source','第二男子兩證並瘥。'),
 ('yishu',3975,'上舍俞魯用','夫病邪深伏','late_explicit_source','第三人具名，後文通論另層。'),
 ('yishu',4694,'觀薛案有婦人','得其旨矣','COMMENTARY_SHORT_REFERENCE','蕭慎齋短引，非完整原案。'),
 ('yishu',4986,'一兒七歲','（薛立齋）','FATHER_SON_DISTINCT','七歲先君、十四歲余用、二十三歲復發；同一患者。'),
 ('yiguan',150,'有一婦人','', 'THIRD_PARTY_EXPLICIT_XUE','趙獻可轉述薛立齋診，症狀及復發完整。'),
 ('yiguan',447,'有一人耳內','或用麻油','THIRD_PARTY_EXPLICIT_XUE','卷五原圖15已證有一臭蟲非泛稱一蟲，且前一蟲入耳痛通法非另一患者。'),
]
R=[]
for i,(k,l,a,b,role,note) in enumerate(selection,1):
 r=rows[k][l];s=r['raw'];st=s.index(a);ed=s.index(b,st+len(a)) if b else len(s)
 R.append(dict(id=f'AUX-LATER-B06-{i:03}',**r,source_url=stats[k]['source_url'],source_sha256=stats[k]['sha256'],span_start=st,span_end_exclusive=ed,span=s[st:ed],role=role,note=note,not_independent_case_count=True))
# source evidence from actual original scans, retain uncertain hand-written chars
release='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b86-attribution-witnesses-20261222-v1'
img=[]
for p,region,t,n in [
 ([186],'左三欄','薛立齋治一婦因怒嘔噦時或昏憒口噤舉體肉瞤面色或青或赤作肝火熾盛傷脾用小柴胡湯加山梔鈎藤黃連治之愈','薛立齋明署，與此前B86關聯組直接相接；前一東垣案另人。'),
 ([187],'右四欄','又治一人病後嘔噦諸藥入口即嘔脉洪大按之虛細作渴引湯此脾胃虛寒不能司納以参术炮姜各一錢飯丸米飲不時下至三兩聞藥氣不嘔以六君子湯調理而安','承186薛署，另一患者；非235閉結患者。洪大而按虛細與下一案洪大有力不同。'),
 ([187,188],'187左末欄至188右三欄','又治一婦苦於生育孕及三月以面粉燒酒調服隨胎去下血不止嘔吐湯藥不納六脉沉細欲絶作毒傷胃氣胃氣不能司納以人参貳錢甘草五分水煎徐徐與服嘔止用八珍湯調理而安','跨頁一婦，與下一孕婦立止案分開；隨胎去讀法疑，原圖沉細與晚本細小有異。'),
 ([188],'左五欄','又一小兒因食積用消導通利藥過多致嘔吐湯藥不納將成慢驚百治不効此因過用寒凉剋削之劑傷脾胃氣耳遂用半夏生姜各二錢切作小塊同炒令熟入官桂三分再炒加姜三片炒之末一撮濃煎與服而安','承薛署患者；半夏二字、再炒等手寫字待校，保留疑。189起方論，不延伸病例。')
]:
 img.append(dict(image_release=release,asset='SSID-12755012.pdf',sha256='a1d8846fcb35dd0eb5af3e55fa3ff21a1110116f6eb2fcbdf0a5252813f51414',pages=p,region=region,visual_first_reading=t,attribution='EXPLICIT_XUE' if p==[186] else 'CONTEXT_XUE',note=n))
img.append(dict(image_release='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-yiguan-ssid12153006-20261222-v1',asset='SSID-12153006.pdf',sha256='ca14e55745ba02c68239cae3c1a6b124684bf84ca7e2aa390d128233f8074b49',pages=[15],region='自右第8至11欄及下題消渴前',visual_first_reading='有一人耳內不時作痛痛而欲死痛止如故就診于立齋先生診之六脉皆安非瘡也話間痛忽作意度其有蟲令急取貓尿滴耳果出一臭蟲遂不復痛或用麻油滴之則蟲死難出或用炒芝麻枕之則蟲亦出但不及貓尿之速也',attribution='THIRD_PARTY_EXPLICIT_XUE',note='實圖臭蟲、就診于立齋先生；電子醫述省臭，且將上一欄一般操作改為括注內語；不要把前一蟲入耳一般法列為一案。另14頁有一小兒患耳膿，不署薛己，另存隔離。'))
img.append(dict(image_release=img[-1]['image_release'],asset='SSID-12153006.pdf',pages=[14],region='右第一、二欄',visual_first_reading='有一小兒患耳膿經年屢月服藥不效殊不知此腎疳也用六味丸加桑螵蛸服之即愈',attribution='UNSIGNED_ZHAO_BOOK_NOT_XUE',note='独立患者，趙書未署薛，不能與15頁薛立齋案合併，亦不當薛親診。'))
# local exact replay
assert all(rows[r['key']][r['html_line']]['raw']==r['raw'] and r['raw'][r['span_start']:r['span_end_exclusive']]==r['span'] for r in R)
for f,d in [('FULL_CASE_SPANS.jsonl',R),('IMAGE_VERIFIED.jsonl',img)]:
 out.joinpath(f).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in d))
out.joinpath('SOURCE_MANIFEST.json').write_text(json.dumps(dict(sources=stats,unique_paragraphs=len({(r['key'],r['html_line']) for r in R}),spans=len(R),characters=sum(len(r['span']) for r in R),all_spans_exact=True,method='Seven HTML files named-marker scan and targeted reading; no claim of complete manual review. Four newly read handwritten cases and two printed page records. Wang title HTTP404, not included. No added case IDs.'),ensure_ascii=False,indent=2))
print(len(R),sum(len(r['span']) for r in R),len({(r['key'],r['html_line']) for r in R}),sum(x['paragraphs'] for x in stats.values()),sum(x['direct_markers'] for x in stats.values()))
