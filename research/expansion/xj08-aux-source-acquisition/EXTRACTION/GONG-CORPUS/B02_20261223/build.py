import json,hashlib,re,difflib
from pathlib import Path
from lxml import html
D=Path('follow-b28'); P=Path('follow-b27')
R=list(map(json.loads,(P/'hits.jsonl').open())); I=list(map(json.loads,(P/'delivery/SCREEN_INDEX.jsonl').open()))
new=list(map(json.loads,(D/'expanded_new.jsonl').open()))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def deco(x):
 p=P/(x['key']+'.html') if x['key'] in ('wb','ss','gj') else Path(x['key']+'.html')
 return x|{'url':'https://jicheng.tw/tcm/book/'+x['book']+'/index.html','source_html_sha256':sha(p),'text_sha256':hashlib.sha256(x['text'].encode()).hexdigest()}
def rowline(k,line):
 d=html.parse(k+'.html')
 e=next(e for e in d.xpath('//main/*[@data-sec="p"]') if e.sourceline==line)
 return deco(dict(key=k,book=d.xpath('//title/text()')[0],line=line,text=e.text_content().strip()))
def diff(a,b):
 n=lambda s:re.sub(r'[^\u3400-\u9fff]','',s)
 a,b=n(a),n(b)
 return [{'earlier':a[i:j],'late':b[k:l]} for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal']
notes={
 3:'晚本另增花蕊石製法、服法，保存見證差文；與十四歲男案晚本拼接問題相聯，勿合患者。',
 5:'周歲後仆地、婚後復發是一患者跨長時病程，不可作兩名患兒。',
 23:'女科載哭母、三月經不行；晚本另卷4188同文省三月，與壽世5512平行，不另計。',
 32:'早患前症需承章節，晚明勞嗽；保留同患者病程。',
 34:'通論無具體患者；母子死的診候不當案例。',
 35:'早本「凡婦人」一般斷乳法，晚改一婦人，仍泛例；壽世卷七6029及原圖85明一論，排除具體案例。',
 37:'陰陽失於傳送/陰盛失於傳送，保留診斷異文；不另立患者。',
 40:'後因勞役或怒氣為同一婦人復發；末亦有尺許/生蟲為泛例，不新增患者。',
 41:'黃柏/黃連兩個文本見證，非自動同義；末若誤用屬醫論。',
 47:'早補脾肺，晚補脾氣；保留差異。',
 48:'晚添腹中一塊或移動；早四味肥兒丸晚簡稱肥兒丸。原見證未校，不能據晚補早。',
 52:'晚卷七24頁原圖見傷寒、胃經虛血，早電子傷食、胃經虛熱；「熱赤未退」與熱亦未退另待早圖。病因、辨證差異重大。',
 77:'早便結燥/晚燥緒；末自服劑後瀉不止與治後瀉止，非新增第二人。',
 81:'夏月飲食所傷一般病因，無獨立患者。',
 82:'男女未定的古代術說，非實證患者敘事，不納臨床案例。',
 83:'妊娠胎動通論，否定特定患者。',
 95:'與萬病回春4089及婦良159同案；晚仍保留口乾唇裂，不因雙書載入新增。',
 104:'前兩段「一論」為泛論或縮寫，末一男子鰥居具體敘事與內科357強匹配；拆分保留。前兩段不可與末患者自動合案。',
 106:'早午前用歸脾，晚新增午前補中、午後歸脾；血即汗/然而即汗。療程差異及電子疑讀待原圖，不能默默改寫。',
 107:'與萬病回春2438晚見相同善飲者，早有三十餘劑不再發，壽世省轉歸。',
 109:'同萬病回春2611及保嬰撮要713；方後不拘老幼為泛論。',
 112:'早「先母七十有五」是薛氏母親，晚匿名七十餘，原掃72確見；晚省愈及次一男患，早同段兩位不可混案。',
 120:'原圖136為風熱，壽世電子風濕錯讀；兩尺脈為晚圖實見，早電子未限尺。',
 121:'原圖136確見重按散亂、諸藥百餘碗、若服前藥；早電子微細、飲食百餘碗、若間前藥。保留見證與反向病程，不裁定早文。',
 123:'早內科、萬病回春同為眉發，晚改鬚髮；病變部位異文。',
 125:'早噁心困倦，晚惡食倦怠且省二十餘劑；末醫論分離。',
 126:'腎經虛熱/腎胃虛熱，與壽世4807同一男子而不同章。',
 127:'早年三十餘，晚匿名省年齡；舌與口舌不同。',
 129:'同壽世4732，第二次轉載非新一男子；腿膝/腿腳保留。',
 130:'「每足發熱」變「每遇發熱」，局部足熱與泛發熱不可混作症狀。',
 131:'早儒者，復發午後目澀體倦；晚一人熱倦，先後療程分列。',
 135:'晚忽項微腫，早左項，具體左右信息省略；亦有以下為泛論。',
 137:'早各百餘劑，晚省劑量及語氣；同一病程。',
 138:'早二劑/晚一帖，保留字句差，膈和飲食進及經行屬同患。',
 142:'早濟生歸脾，晚婦脾湯，疑異文，不等同方名。',
 143:'晚省早末治療二十餘劑和轉歸；與萬病回春4162同一婦人。',
 144:'晚通論主要對應早本引寇宗奭及張氏，早本另有17歲室女死案未被晚抄；不可將所述泛論歸具體患者。',
 145:'晚省思傷脾、朝夕、愈；與萬病回春4188為同一來源敘事。',
 148:'一般死胎診候，原早文唇舌皆黑，晚皆青，非病例與醫療建議。',
 150:'乳勞一婦案跨卷七82–83，原圖隔蒜，末亦有乳疽是泛論；晚電子部分節略。',
 152:'晚卷七84實圖十餘劑奏效後截斷，早同一婦人二十餘服乳遂生，後因勞役復竭，不能把初效當最終治癒。',
 153:'原圖85一論，非具體一婦；據早「凡婦人」排除。',
 157:'早吐乳，晚嘔吐，並數服/再劑異文；不擅定。',
 158:'同保嬰撮要1621及萬病回春4570，末蓋病氣有餘為通論。',
 159:'早患兒五歲，晚省年齡；症狀/病機添改不作新患者。',
 164:'早氣血俱實、晚察其血氣虛實；首例實虛資訊不可互換，後蓋此症初起為泛論及方名差異。'
}
newnotes={
0:'職坊盧抑齋匿名為男子，與同書壽世921平行，早比小兒慢驚不是兒科患者。',
1:'洞庭馬志卿母，晚一婦人，母親身份還原，米飲盞許/米湯少許。',
2:'儒者楊文魁，晚匿名；胸腹/胸膈，末自飲/酒待校，壽世1946同案。',
3:'儒者王清之，早面目黧色，晚面耳黎色；保留跌傷及腎虛辨識。',
4:'先太宜人為母親稱謂；與內科80先母七十五/壽世3755並參，不另計病人。',
5:'早竊謂為一般交骨不開與產門不閉論，晚起一孕婦仍無個案病程，不作獨立患者。',
6:'儒者王文遠室，晚加有孕、小便不利，殆/殞不等於死亡；患者是其室。',
7:'舉人余時正子，早目瞤晚目潤；與WAKAN身份改寫相參，未作新案。',
8:'暑病證候通論，早若無病之人、晚一人仍泛指，排除病例。',
9:'憲幕顧斐齋，首次施治者王竹西晚改一醫；後薛氏接診，不能痊愈非死亡或成功治癒。',
10:'職坊盧抑齋，晚匿名中風痰嗽，刪如小兒慢驚及部分結局；與萬病回春1394同案。',
11:'馬生、許梅村轉詢及往詢，晚匿名省溝通角色；汁/汗；另後凡人為通論。',
12:'進士王汝和，晚匿名；凡人以下通論，後另一人面紅不食另立待歸屬叙事，並非同案。',
13:'光祿柴黼庵，晚一人；識別首例，早末若濕熱壅滯為泛論。',
14:'喉中痰結治法，早若喉中有物，無具體患者；排除。',
15:'閣老梁厚齋，晚一人；早腎虛而痰飲晚腎氣丸補飲，末仲景先生云為引論。',
16:'鴻臚蘇龍溪，晚匿名，原案同一病程分次。',
17:'晚一人實為早段第二羅給事，首崔司空另案未轉載；早脾腎/晚脾胃，末死亡泛例並非個案。',
18:'少宗伯顧東江，晚一人，原案在服疏導後變化。',
19:'太常邊華泉，晚一人，服大黃是患者原先服藥，勿作薛己處置。',
20:'儒者楊文魁，同萬病回春1629；目/足差異待校。',
21:'通府薛允頫，晚一人。保留姓名以免與薛己醫者混淆。',
22:'早一上舍，晚匿名；兩/三劑等差異保留。',
23:'廷評張汝翰，早姓名省略，與喉痛5033是同名不同來源療程，後續全庫判斷。',
24:'首馬生案與1506及內科103同，末凡人與內科104原文平行；同一患者的書內再次收錄，晚頓進/早頓退不默改。',
25:'前方製法為一般方目，後一人足熱為少司空何瀟用；與3842同一段。',
26:'儒者楊啟元，晚匿名；而痊愈/痙愈疑近字，不將發痙當再次發作。',
27:'晚首六月怕風婦人來源尚待定，第二明署羅工部且反服藥而歿，不能合案或把前婦愈當羅的結果。',
28:'都憲孟有涯，晚一人，病程保留。',
29:'孫都憲，晚匿名且省右三脈洪而無力，左右反證缺失；若人少有老態以下一般經驗。',
30:'府庠徐道夫母，晚一婦人，具體親屬，不歸徐本人；末一般反問單列。',
31:'錦衣楊永興，晚匿名；卷五76原圖有以後連生七子，電子省略，後引外科精要不可視另一病例。',
32:'少司空何瀟用，同卷2873；末一論風濕氣泛論。',
33:'大尹沈用之；王太僕言論另角色，非王患者。',
34:'司廳陳石鏡，晚一人，原案病程完整。',
35:'少宰汪涵齋，晚匿名，後因勞心是同患者復發，不拆案。',
36:'朱工部，晚一人，與4130早口齒107同名同類病程，保留兩來源而非二患者。',
37:'朱工部，與4126對應，異文甚齒/其齒保留。',
38:'大司徒許函谷在南銀臺時，晚匿名，後一般多種條件治法屬醫論，不計病例。',
39:'廷評曲汝為，晚匿名，喜熱飲食是重要反證。',
40:'周上舍，晚匿名省服敗毒藥嘔吐、月餘轉歸，泛論夫養胃湯以下分離。',
41:'蒲田吏侍御，晚只載開口及膽礬，早續吐痰、再投藥而愈；嘗見以下泛述。',
42:'於縣尹，晚匿名，金鑰匙/前吹喉散，經曰與河間云分離。',
43:'廷評張汝翰，晚一人，與2316同名，後每入房復發仍同一段。',
44:'早一妊娠三月晚一婦人，具體後果然，但無具名，保存候選而不新增。',
45:'吳江庠友史萬湖仲子室，晚匿名，時咳/時刻；非史萬湖本人。',
46:'王汝道室，晚匿名；卷七82原掃實見腫毒、血被損，與早書腫痛、氣血被損差異，不能覆寫。',
47:'劉貫卿，晚匿名，原名已在外科心法，非新增病例。'
}
imgs={52:('wb7',24,'左中欄','實見傷寒、胃經虛血；此前早文傷食、虛熱。'),112:('ss5',72,'左三四欄','原圖一婦人年七十餘，末水煎服，不載早本諸症悉愈或第二男子。'),120:('ss5',136,'右首三欄','原圖老儒素有風熱，電子風濕；明見兩尺脈洪大而虛。'),121:('ss5',136,'右第四至第六欄','重按散亂、計所進諸藥百餘碗、若服前藥飲食不進諸症復作。'),150:('ss7','82–83','82左首欄至83右首兩欄','原圖隔蒜灸；末乳疽一般論，沒有另一具體患者。'),152:('ss7',84,'左第四、五欄','明十餘劑奏效，後直接斷乳篇；不載早後因勞役復竭。'),153:('ss7',85,'右三至五欄','原圖一論婦人血氣方盛、條件性語氣，非專案。')}
newimgs={31:('ss5',76,'右第二至第五欄','原圖三月餘而痊以後連生七子壽踰（字形近躋）七旬，電子漏連生七子；外科精要云為引論。'),46:('ss7',82,'左第二至第四欄','原圖一婦人年踰三十，腫毒、血被損，末元氣易復而愈。')}
assets={'ss5':{'id':924794131,'name':'SSID-13388099.pdf','pages':156,'bytes':37379277,'sha256':sha(D/'ss5.pdf'),'url':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-gong-shoushi-20261223-v1/SSID-13388099.pdf'},'ss7':{'id':924793681,'name':'SSID-12152200.pdf','pages':92,'bytes':49283198,'sha256':sha(D/'ss7.pdf'),'url':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-gong-shoushi-20261223-v1/SSID-12152200.pdf'},'wb7':{'id':921405938,'name':'SSID-13388057.pdf','sha256':sha('b86-follow2/wanbing.pdf'),'url':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b86-attribution-witnesses-20261222-v1'}}
def im(x):
 k,p,l,n=x;return {'asset':assets[k],'pdf_page':p,'position':l,'observation':n}
out=[]
for i,n in notes.items():
 x=R[i]; a=deco(x['late']); b=deco(x['matches'][0]);o={'id':f'GONG-SCREEN-{i+1:03}','late':a,'earlier':[b],'assessment':n,'character_diff':diff(b['text'],a['text']),'verification':'完整電子原段及差文核讀，早文未作逐字校定'}
 if i in imgs:o['image']=im(imgs[i])
 if i in (34,35,81,82,83,144,148,153):o['disposition']='非具體個案部分隔離'
 else:o['disposition']='早晚見證回接，不計新增獨立案'
 out.append(o)
more=[]
for i,n in newnotes.items():
 x=new[i];a=deco(x['late']);b=deco(x['matches'][0]);o={'id':f'GONG-NAMED-{i+1:03}','late':a,'earlier':[b],'assessment':n,'character_diff':diff(b['text'],a['text']),'verification':'電子原段及字符差文人工定向審讀；未回圖不得稱校定','disposition':'一般醫論隔離' if i in [5,8,14] else '早文平行，保留患者與醫者聲部，不計新增獨立病例'}
 if i in newimgs:o['image']=im(newimgs[i])
 if i==24:o['earlier'].append(rowline('nk',103))
 if i==4:o['earlier'].append(rowline('nk',80))
 more.append(o)
# Remaining compact index: not full-character review, mark the reason no additional research is prioritized.
tri=[]
for i,(x,y) in enumerate(zip(R,I)):
 if y['reviewed']: status='B01-reviewed'
 elif i in notes:status='B02-reviewed'
 else:status='screened difference, defer low-increment parallel; not final verification'
 z={'id':y['id'],'late':y['late'],'early_best':y['early_best'],'status':status}
 if status.startswith('screened'):z['character_diff']=diff(x['matches'][0]['text'],x['late']['text'])
 tri.append(z)
dest=D/'delivery'
for tag,rows in [('RESIDUAL',out),('EXPANDED',more)]:
 for j in range(0,len(rows),15):(dest/f'{tag}_{j//15+1:02}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows[j:j+15]))
(dest/'DISPOSITIONS.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in tri))
u=dict(json.loads((D/'urls.json').read_text()))
(dest/'ASSET_RECEIPTS.json').write_text(json.dumps({'run':'https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51209012203','release':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-gong-shoushi-20261223-v1','verified':'two PDFs independently re-downloaded, cmp and SHA confirmed, non-draft','assets':[assets[k]|{'source_url':u[k],'rights':'Wikimedia Commons PD-scan/PD-old', 'rights_page_sha256':sha(D/(k+'-rights.html'))} for k in ('ss5','ss7')]},ensure_ascii=False,indent=2)+'\n')
print('B01 residual reviewed',len(out),'expanded',len(more),'triage defer',sum(x['status'].startswith('screened') for x in tri),'new images',len(imgs)+len(newimgs))
