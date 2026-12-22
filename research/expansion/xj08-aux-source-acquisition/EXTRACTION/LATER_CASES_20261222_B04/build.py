from pathlib import Path
import zipfile,json,re,hashlib
from lxml import html
D=Path('follow-b04'); O=D/'delivery'; Z=zipfile.ZipFile(D/'xue-wyg.zip')
X=zipfile.ZipFile('later-b02/xu-wyg.zip')
SHA='051f31b57f1d75235813ede19ab715293d124598'
XSH='c2a5a840685320b3d36dd5d5fb31722e736912ed'
def get(z,id,v,a,b,sha):
 raw=z.read(next(y for y in z.namelist() if y.endswith('_'+v+'.txt')));ls=raw.decode().splitlines()
 ps=[(i+1,re.search(r'-(\d+[ab])>',l)[1]) for i,l in enumerate(ls) if re.search(r'-(\d+[ab])>',l)]
 return dict(volume=v,lines=[a,b],leaves=[next((p for i,p in reversed(ps) if i<=n),None) for n in [a,b]],source_url=f'https://github.com/kanripo/{id}/blob/{sha}/{id}_{v}.txt#L{a}-L{b}',source_raw='\n'.join(ls[a-1:b]),file_sha256=hashlib.sha256(raw).hexdigest(),license='CC BY-SA 4.0')
def dump(n,arr):
 (O/n).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in arr))
spec=[
(331,'050',469,471,'錢氏小兒直訣一','同一母子病程，薛按承接；原文余用，母為直接治療對象、子分飲，兩人不可混為一人，非兩個互不關聯案。'),
(344,'051',87,92,'錢氏小兒直訣二','早期原文愚治明署，吐瀉發搐、反覆灌服之病程完整。'),
(328,'051',105,107,'錢氏小兒直訣二','承前薛按；原文案尾而安，單一兒童，乳母為病因敘述不是另案。'),
(190,'031',809,812,'婦人良方','附治驗予以爲，較晚改薛以為，女患者明確。'),
(239,'002',338,341,'內科摘要','朱工部具名，較早原文保留漸愈，後用十全大補而痊。'),
(359,'052',443,444,'錢氏小兒直訣三','愚治明署；末隨後另一小兒不可混。'),
(437,'075',236,243,'外科精要中','附治驗；原图CADAL06040593第28–29幅确认余曰、辞不治後果歿；后代琇按另层。仅诊视拒绝施治，不是成功治疗病例。'),
(11,'001',21,30,'內科摘要','黃履素自身指麻案中轉引蔣大用；原書具名且記服別藥後歿，不能把黃履素13年無恙的病程歸蔣大用。'),
(274,'048',1351,1352,'婦人良方','後世加插方書製法，早期患者案文本身僅兩行；不能把方論混作親診給藥。'),
(189,'023',132,139,'明醫雜著','同段○清楚標示另一膏粱人及袁補之，源文失音案終而愈；早書尚有六味地黃丸，後世省略，前後病例另分。'),
(41,'032',720,724,'婦人良方','早書明一婦人，後世改一人，省降火化痰愈甚及六君三十餘劑；早書完整保存。'),
(141,'002',207,210,'內科摘要','原文前藥為六味地黃加白术當歸，前一男子另案；較晚選本稱胃虛、柴胡，與早書腎虛、白术有醫學語義差異，分版本不得混寫。'),
(24,'001',320,324,'內科摘要','候選強病史相符；但早書用八味丸及十全大補加炮薑，晚書四君子加薑附，治法差異，禁止自動等同。')
]
seen={x['id']:x for x in map(json.loads,open(D/'matches.jsonl'))}
rows=[]
for i,v,a,b,book,note in spec:
 id=f'XU-JC-{i:03d}';m=seen[id];bid=m['bid'];_,vol,c,d=bid.split('-')
 r=dict(locator=id,kind='likely_parallel_attribution_review' if i in [24,141] else 'direct_historical_parallel',early_book=book,earlier=get(Z,'KR3e0070',v,a,b,SHA),later=get(X,'KR3e0096',vol,int(c),int(d),XSH),review=note)
 if i==437:r['original_image']={'source':'https://commons.wikimedia.org/wiki/File:CADAL06040593_薛氏醫案·卷七十五~卷七十六.djvu','pages':[28,29],'sha256':'b54adbfc0614dca16dad67b31a8b1566ff5417dbdd1c55839c3b1860877c16b7','status':'viewed_original_archive_pending','role_reading':'原图第28幅第4栏始大尹陳國信，余曰；第29幅最右2栏尾后另起一男子。'}
 if i==189:r['source_case_boundary']={'start':'○一膏粱之人','end':'而愈○儀部袁補之','note':'首尾行含其他病例作为边界证据，不作本病程。'}
 if i==141:r['source_case_boundary']={'start':'一儒者酒色過度','end':'亦用前藥頓安','note':'207–208前患者仅作前藥定位。'}
 rows.append(r)
dump('EARLY_SOURCE_BRIDGES.jsonl',rows)
# High-impact group source and role. Keep each paragraph complete, with subspans recorded only as source cues.
fx=[]
names={'fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例'}
targets={'fy':set(range(787,797)),'xf':{332,430,637},'ll':{965}}
for f,lines in targets.items():
 for e in html.parse(f+'.html').xpath('//main/*[@data-sec="p"]'):
  if e.sourceline in lines:
   fx.append(dict(book=names[f],html_line=e.sourceline,text=e.text_content(),source_url=f'https://jicheng.tw/tcm/book/{names[f]}/index.html',source_sha256=hashlib.sha256(Path(f+'.html').read_bytes()).hexdigest(),license='CC0 public-domain editing',role_note='原段保留。需按不同患者、引用、一般醫論做聲部分層。'))
dump('EXTERNAL_SURGICAL_PARALLELS.jsonl',fx)
groups=[dict(id='XU-JC-047',later=get(X,'KR3e0096','012',650,673,XSH),earlier_group=[{'location':'外科發揮卷五HTML L789,790,792,793','status':'four direct or close case parallels; third/fourth wording differences not resolved, no forced attribution'},{'location':'外科發揮L795、外科心法L430及四庫076 L274–280','status':'李氏引案層與薛按明確不同；兒時聞父士夫為轉述中的轉述，晚本薛兒時不能自動採用'}],early_quoted=get(Z,'KR3e0070','076',274,280,SHA),image={'pages':[102,103],'id':'CADAL06040593','reading':'第102幅明确李氏云及一贵人，103幅食加倍后另起愚按；李氏叙事不能归到薛己。'},note='富商潰而雖愈與較晚重編本難愈不同；外科發揮原電子本文字雖愈；此處未回發揮原刻本，不逕行定版本。'),
dict(id='XU-JC-043',later=get(X,'KR3e0096','012',310,314,XSH),early_parallel={'source':'外科心法L637，外科理例L965','status':'具名十歲楊錦衣子和一兒十歲之食粽病例，對較晚匿名食粽可列可能相關但非確同；另水晶團子病例未定位早文'},note='兩位患者分列；早書患者有年齡、脈證，食粽同方不能證明同一人；醫說續編題署在前王海藏案後，不作薛案出處。'),
dict(id='XU-JC-544',later=get(X,'KR3e0096','056',263,268,XSH),early_parallel={'source':'外科心法卷三L332','status':'找到整段中的單一患者，素嗜欲且勞神至數劑而消；前腦疽後張錦衣為其他患者。'},note='完整來源分案界，不將連續整段當1例。'),
dict(id='XU-JC-290',later=get(X,'KR3e0096','032',568,569,XSH),note='本輪七十七卷六字匹配及定向外部檢索未定位早期一婦子腫三服案；仍保留完整晚期短案，不用同名方把不同妊婦歸並。')]
dump('GROUP_SOURCE_REVIEW.jsonl',groups)
# Validate every original raw span independently against source zip.
for r in rows:
 for x,z,id,sha in [(r['earlier'],Z,'KR3e0070',SHA),(r['later'],X,'KR3e0096',XSH)]:
  assert get(z,id,x['volume'],*x['lines'],sha)==x
print(len(rows),len(fx),len(groups))
