from pathlib import Path
import json,re,hashlib
from lxml import html
D=Path('follow-b27')
R=list(map(json.loads,(D/'hits.jsonl').open()))
stats=json.loads((D/'stats.json').read_text())
notes={
  9:'早《外科樞要》一儒者，晚一男子並明病名患痔；早文列柏知連，晚省連，保留原載。',
  11:'早文一男子療程後另有吳江史萬湖轉述男女偶合者，非同一患者，晚本省史語。',
  13:'桃仁承氣/桃核承氣，原見證名相異，暫不裁定。',
  17:'兩跟/兩腿，應保留足跟與腿部定位差異。',
  19:'早誤治清熱止血，晚省止血；早虛火/晚濕火，勿統一診斷欄。',
  21:'早本逐列藥味，晚改方名加味；不是同一方名的逐字轉錄。',
  22:'胸腹/胸脅，不改寫早文；後因怒惱是同一婦人復發而非新案。',
  25:'腹間/腰間、肋/脅，晚本仍載而愈；與壽世卷七5404第一段平行。',
  33:'晚省面黃腹大、少食體倦、脾經血病，會丟失區分病機的重要敘事，並非另案。',
  44:'患者自云的神怪夢妄為患者話語，不是醫者對病因的確證；來源早晚字句不同。',
  50:'逐字正規化後同文；早保嬰撮要有實證平行，但續名醫類案另題龔子才（參WAKAN B03-05既有歸屬衝突）。',
  53:'晚原圖末次四物，早文四君，並見消食/消導丸差；確保兩次療程分開。',
  57:'早本後傷食，晚省傷食成後吐瀉；同一患兒兩段病程。',
  59:'原圖子母俱服，母是治療涉及者；不自動計為兩案。',
  60:'原圖實見脫肛，早電子脘肛待回早圖；乳母病情與患兒結局分欄，不能拆成無關二案。',
  65:'早本後傷食用瀉疑斷句/異文，晚後傷食作瀉；續發屬同患兒。',
  69:'晚電子不久愈，原掃明見久不愈，與早本一致；電子將病程轉為相反意思。',
  71:'晚原圖汗出、早電子汗不出，並省早文後復痰喘及半載後再發，不裁定早圖或見證差；不可按晚本初愈代最終病程。',
  72:'明載母子並愈且母遇勞即發，治療關係不是兩個獨立無關病案。',
  76:'晚本省倍用，保留先後治療與小便由不利至自利。',
  79:'二便清利/便清利，晚省二，不擴大早文或改結局。',
  80:'晚生耆而早參耆白朮，療程中藥味差異；尾部仍同一患者。',
  84:'連續四次一小兒是四患者共結，早文明載方名及並愈，晚用此立愈承前方；非新四病例。',
  87:'冰果/水果；兩個患者，一愈一死，分別記錄，不能把死亡歸首位或當共結。',
  90:'仲秋病例與萬病回春1393仲夏不同（早《明醫雜著》另有仲夏體肥儒者），不可僅憑痰喘相似合併；早本仲秋貝母，晚知母。',
  92:'早文大參李北泉，晚一人；吐瀉不止/不上，電子差文未定，不把危重過程誤解為無吐瀉。',
  93:'同卷另一仲秋段落，與卷三早晚同一平行文（上條）；省結局，不重計。',
  94:'早有兼帶下，晚刪。患者愈後「凡截瘧」與以下生薑一味屬泛論而非新增病人。',
  96:'首一人對應早儒者；次一人五更泄屬另一敘事，後東垣云屬通論。次患者暫未確定早源，保留未決，勿合案。',
  99:'早脾腎/晚脾胃，前次化痰/消導差異、晚省最後八味；多次治療屬同人。',
  100:'早通安橋顧大有父及仲冬少妾入房，晚匿名保留79歲，非顧大有本人；同卷六4499再見，勿重新計案。',
  102:'早余甥凌雲漢庚子夏，晚男子16，早諸症愈而瘵症具，晚瘵症俱用前藥而愈；婚後復發不能省略。',
  103:'早儒者劉允功，晚匿名；同書卷五3999再見，勿計兩人。',
  105:'十四歲未室少年案至瘥，晚續後因勞怒吐紫血塊與內科摘要362另一男子相似，晚合兩病程，勿把後段作十四歲患者的確證。',
  108:'早段三名男子共結，第二尿血/晚便血，不能直接等同；三患者仍各有獨立案界。',
  111:'早為外舅，晚一男子；治痿/治痹、口噤/口斜，且此電子段末余曰，下段續答，保留後段，勿誤作截斷。',
  113:'早末計服過藥量（歷史記錄，非用藥指引），晚省；兩個療效階段非兩人。',
  118:'卷五再次三患者共結，第二保留尿血，與本書3074便血異文，不另外計三人。',
  122:'同顧大有父晚轉載再次匿名，省年齡及發病背景，已至於死/已濱於死，不能解讀為已確認死亡後復生。',
  132:'晚兩患者，首20歲男子對內科320，次為給事張禹功，對內科309及明醫563，明確拆案；次早畏明重聽晚劇而重聽。',
  136:'早本20餘劑，晚30餘；省面黃腹大少食體倦脾經血病；勿覆寫早文。',
  140:'第一婦人與明醫115同，晚省歸脾而愈；後「一女子」以下為泛述及通論可能性，暫不作具體患者計數。',
  141:'第二婦人是錦衣楊永興之內，晚本匿名，早晚均延誤不可治，第一婦人經行太過為一般治則可能，不合案。',
  147:'早荊婦及鵠兒，晚匿名且截去其後一二歲和穩婆轉述其他產婦；親屬聲部、患者邊界不丟失。',
  149:'早四劑稍緩、續數劑而安，晚四劑而安，初步改善與最終轉歸分列。',
  151:'兩婦人，一已潰不合、一未潰，早數劑/晚四劑；末良甫云為引論，不計第三案。',
  156:'早肝脾虛甚，晚肝經血氣虛甚，保留病機差文。',
  160:'乳母與患兒相關、原圖證據參萬病回春p28，不作獨立兩案；脫肛/脘肛待早圖。',
  162:'早形色悉屬肺腎不足、晚形瘦痿，保留差異，年許能言不是立刻見效。'
}
imgs={53:(24,'左中欄至左第三欄','確見「後因勞心發熱少食用四物升麻柴胡而愈」'),59:(28,'右首二欄','前患兒因驚久瀉，明載子母俱服而愈'),60:(28,'右第三至第五欄','原掃小兒久瀉兼脫肛，審乳母憂鬱傷脾，調治其母，不兩月子母俱愈'),65:(32,'右中起三欄','後傷食作瀉復脫肛不入，前後為同一兒'),69:(33,'左第二至第三欄','原掃明見每午前先寒後熱久不愈，電子不久愈字序倒置'),71:(35,'左第四、五欄','原掃明載汗出而喘益甚，用異功散頓愈又用六君子湯而全愈，晚本不載後再發'),72:(35,'左首二欄','另起一小兒有哮病，其母遇勞即發，兒飲其乳亦嗽，母子並愈')}
urls=lambda t:'https://jicheng.tw/tcm/book/'+t+'/index.html'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ht=lambda s:hashlib.sha256(s.encode()).hexdigest()
def decorate(x):
 p=D/(x['key']+'.html') if x['key'] in stats else Path(x['key']+'.html')
 return x|{'source_url':urls(x['book']),'html_sha256':sha(p),'passage_sha256':ht(x['text'])}
def fetch(k,line):
 p=Path(k+'.html');doc=html.parse(str(p)); e=next(e for e in doc.xpath('//main/*[@data-sec="p"]') if e.sourceline==line)
 title=doc.xpath('//title/text()')[0]; return decorate(dict(key=k,book=title,line=line,text=e.text_content().strip()))
# include independently located second patient and separate copied late course
extra={105:[('nk',362)],132:[('nk',309),('my',563)],147:[('fl',4688)]}
out=[]
for i,note in notes.items():
 x=R[i];a=decorate(x['late']);b=decorate(x['matches'][0])
 o={'id':f'GONG-SCREEN-{i+1:03}','late':a,'earlier':[b]+[fetch(*x) for x in extra.get(i,[])],'assessment':note,'disposition':'保留早晚見證，非新增獨立案；晚本第一人稱不自動歸龔氏或薛己','verification':'電子正文定向人工對讀；未回圖不得稱校定'}
 if i==111:
  doc=html.parse(str(D/'ss.html')); e=next(e for e in doc.xpath('//main/*[@data-sec="p"]') if e.sourceline==a['line']);sib=e.getnext()
  if sib is not None and sib.get('data-sec')=='p':
   o['late_continuation']=decorate(dict(key='ss',book='壽世保元',line=sib.sourceline,text=sib.text_content().strip()))
 if i in imgs:
  p,loc,obs=imgs[i];o['image']={'source':'萬病回春卷七 SSID13388057','private_asset': 'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b86-attribution-witnesses-20261222-v1','asset_id':921405938,'pdf_sha256':sha('b86-follow2/wanbing.pdf'),'pdf_page':p,'location':loc,'observation':obs}
  o['verification']='晚本已回原圖指定位置，早文電子見證'
 out.append(o)
# machine-only index covers residual retrieval candidates; not adjudicated
idx=[]
for i,x in enumerate(R):
 a=x['late']; b=x['matches'][0];idx.append({'id':f'GONG-SCREEN-{i+1:03}','late':{k:a[k] for k in ('key','book','line','volume','heading','paragraph')},'early_best':{k:b[k] for k in ('key','book','line','volume','heading','paragraph','coverage','whole','common')},'reviewed':i in notes})
dest=D/'delivery'
for j in range(0,len(out),15):
 (dest/f'REVIEWED_{j//15+1:02}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out[j:j+15]))
(dest/'SCREEN_INDEX.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in idx))
(dest/'SOURCE_MANIFEST.json').write_text(json.dumps({'late_sources':stats,'downloaded_at':'2026-12-23T08:00+08:00','copyright_url':'https://jicheng.tw/tcm/copyright.html','copyright_statement_sha256':sha(D/'copyright.html'),'metadata':{k:html.parse(str(D/(k+'.html'))).xpath('//main/header')[0].text_content().strip() for k in stats},'early_sources':{k:{'sha256':sha(k+'.html'),'title':html.parse(k+'.html').xpath('//title/text()')[0]} for k in ('by','nk','my','fy','xf','fl','nv','zt','kc','ly','sy')},'machine_hits':len(R),'reviewed':len(out),'image_reviewed':len(imgs)},ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(out),'image',len(imgs),'remaining',len(R)-len(out))
