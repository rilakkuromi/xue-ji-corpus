import re,json,hashlib,zipfile,collections
from pathlib import Path
from lxml import html
D=Path('later-b02');O=D/'delivery';O.mkdir(exist_ok=True)
Z=zipfile.ZipFile(D/'xu-wyg.zip');fixed='c2a5a840685320b3d36dd5d5fb31722e736912ed'
R=[json.loads(l) for l in (D/'wyg-review.jsonl').read_text().splitlines()]
manual={
0:'黃履素治從弟，薛立齋王進士只作對照，不署薛己親診。',
1:'王士雄重編本文段把黃履素論與其從弟個案連接；四庫相似段與第0條相同，不重複入底本；本段非薛己親診。',
33:'魏玉橫治鮑淥飲，他醫敘事，薛氏僅評參。',
37:'沈太尹/沈大尹，早本《明醫雜著》卷一81另有更詳細復發飲食畏寒等病程。',
43:'同段食粽與水晶團子2患者；早本楊錦衣子另有年齡及病脈，不能僅因方同合併。待進一步來源判定。',
47:'六名具體患者分別記述，末一士夫另為聞父轉述；前後通論不能算患者；腳面發疽對電子本發痘；富商段四庫潰而雖愈，重編本潰而難愈，病程矛盾待原圖。',
109:'楊乘六治孫氏女；與薛氏病例同法非同一患者。',
160:'盧不遠治李某，用薛氏法，非薛親診。',
215:'徐靈胎評論薛立齋開風；患者不是因此就可歸薛。',
253:'四庫最佳候選為黃吏部肩毒，患者性別及病症不同；不接受錯配。',
262:'括評對薛氏治法批評，非據此歸薛。',
271:'四庫保留琇按五十之年經宜止，疑五為四。原本女科撮要上23及婦人良方一236均作五十，不擅改年齡。',
275:'同患原文至歿於木旺之月，此後褚氏通論另層。',
278:'早本外科發揮卷二17完整案文後有通論，後世截略非新患者。',
288:'沈堯封評論諸家，未定位四庫可接受同段；不得據評論含薛氏歸患者。',
290:'單一簡略患者引案，非一般用方描述；早期文本未定位。',
294:'四庫明署病例完整，12種早期文本相似檢索未定位；保留優先待主線比對，不直接認定獨立新案。',
299:'四庫與重編本文字有差，早期平行未定。',
307:'四庫明署病例完整，12種早期文本未定位；不與其他胞衣不下個案合併。',
308:'四庫明署病例完整；原文浴之、徐徐即入與重編本治之、徐徐推入不同。',
310:'四庫原文末明載未選入；原作者歸署與未選入的文獻意義待主線研判。',
320:'呂東莊治錢氏子，不因引述薛氏改歸。',
323:'沈明生治沈翰臣婦，他醫。',
329:'吳氏治兒、援薛新甫理法，不可列作薛案。',
331:'四庫其母因勞役發熱，重編本作瘀熱；母子均愈，不拆為兩個獨立新案。',
359:'原案同保嬰撮要卷六352，重編本另附錢氏方，四庫正文無該附方。',
365:'原圖0785第153幅上半卷47叶33原書薛東明，後文蔣曰、蔣命；本為江南通志引案且署名未定，排除薛己親診，不能把蔣字校成薛。',
421:'外科心法卷三16中乳核婦與左脇男子兩者共用草藥致不救結語；後世拆為2案，保留患者個別病情/共用結語。',
431:'與421同原書卷三16共用結語，不消除不同患者。',
437:'陳國信病例後四庫雙行琇按，非薛氏話語；早期12書未定位該具名全文。',
454:'重編本將痔成漏與痔漏肛門脫兩案內容混合；四庫卷53叶13分列2位患者，0785第225幅下半實見，外科發揮七109/110分列並互證。',
544:'四庫原文案尾而消，重編本雄按為後世評，不混為原醫者；早本待定位。',
546:'四庫前一婦病例後為泛述嘗治此，非新增患者；外科心法四35及外科理例三99平行。',
565:'重編本一儒者患疥合入下一男子腿日腫夜消病程；四庫57叶2–3、0785第282幅下半與283幅上半清晰分列兩人；外科樞要二140/141、癘瘍機要中23/24各分列。不能用混合重編段做單一案。',
595:'魏玉橫治吳性全，他醫。',
634:'四庫同段兩名男子，第二位跨行「一／男子患之勢熾」；不能把前一人背腫病程歸第二人。',
662:'四庫卷60先個案後針灸經通論兩個原排版段；重編本合併。保留兩段分列。',
}
manual2={37:[('my','卷之一',81)],278:[('fy','卷二',17)],271:[('nv','卷上',23),('fl','卷一',236)],359:[('by','卷六',352)],421:[('xf','卷三',16)],431:[('xf','卷三',16)],454:[('fy','卷七',109),('fy','卷七',110),('ll','卷四',114),('ll','卷四',115)],546:[('xf','卷四',35),('ll','卷三',99)],565:[('sy','卷二',140),('sy','卷二',141),('ly','中卷',23),('ly','中卷',24)]}
titles={'my':'明醫雜著','fy':'立齋外科發揮','nv':'女科撮要','fl':'校註婦人良方','by':'保嬰撮要','xf':'外科心法','ll':'外科理例','sy':'外科樞要','ly':'癘瘍機要'}
prim={}
for k in titles:
 v='';i=0
 for e in html.parse(k+'.html').xpath('//main')[0]:
  t=e.text_content();d=e.get('data-sec')
  if d=='h1':v=t;i=0
  elif d=='p':i+=1;prim[k,v,i]={'book':titles[k],'volume':v,'paragraph':i,'html_line':e.sourceline,'source_url':'https://jicheng.tw/tcm/book/'+titles[k]+'/index.html','text':t}
raws={};maps=[];reviews=[]
def add(m):
 a,b=m['lines'];v=m['volume']; key=f'WYG-{v}-{a}-{b}'
 n=next(q for q in Z.namelist() if q.endswith('_'+v+'.txt'))
 ls=Z.read(n).decode().splitlines();assert '\n'.join(ls[a-1:b])==m['source_raw']
 t=m['source_raw']; first=t.splitlines()[0]
 role='source_block_attribution_not_adjudicated'
 if re.match(r'^(?:薛立齋|立齋|薛新甫|薛氏)(?:治|曰|云)',first):role='starts_with_xue_title_or_statement_check_scope'
 raws[key]={'source_block_id':key,'book':'續名醫類案','volume':v,'lines':[a,b],'leaf_start':m['leaf_start'],'leaf_end':m['leaf_end'],'role_hint':role,'source_text':t,'source_sha256':m['source_sha256'],'source_url':f'https://github.com/kanripo/KR3e0096/blob/{fixed}/KR3e0096_{v}.txt#L{a}-L{b}'}
 return key
for x in R:
 i=x['row'];m=x['wyg']; chosen=[]
 if m and m[0]['ratio']>=.75 or i in [271,275,359,454,565,634,662]:
  chosen=m[:2] if i in [454,565,662] else m[:1]
 elif i==1:chosen=m[:1] # same block only contextual reference
 ids=[add(y) for y in chosen]
 a={'modern_locator_id':f'XU-JC-{i:03d}','modern_volume':x['v'],'modern_paragraph':x['i'],'modern_html_line':x['line'],'modern_text_sha256':hashlib.sha256(x['text'].encode()).hexdigest(),'source_url':'https://jicheng.tw/tcm/book/續名醫類案/index.html','name_signal':x['marked'],'source_blocks':ids,'matching_status':'strong_candidate' if m and m[0]['ratio']>=.75 else ('manual_review' if ids else 'unmatched_do_not_merge'),'similarity':[y['ratio'] for y in chosen],'primary_candidates':[{'book':y['book'],'volume':y['v'],'paragraph':y['i'],'ratio':y['ratio'],'coverage':y['coverage'],'html_line':y['line']} for y in x['matches'][:2]]}
 if i in manual:
  a['review_note']=manual[i];a['manual_primary_evidence']=[prim[p] for p in manual2.get(i,[])]
  if i in [365,454,565]:a['visual_source']={'file':'WYG-0785.djvu','pages':{365:[153],454:[225],565:[282,283]}[i],'printed_pages':{365:[148],454:[220],565:[277,278]}[i],'release_tag':'xj08-aux-xumyla-wyg0785-20261222-v1'}
  reviews.append(a.copy())
 maps.append(a)
chi=[]
lines=(D/'chi.html').read_text().splitlines()
for x in map(json.loads,(D/'review.jsonl').read_text().splitlines()):
 if x['key']!='chi':continue
 t=x['text'];assert html.fragment_fromstring(lines[x['line']-1],create_parent=True).text_content()==t
 chi.append({'book':'赤水玄珠','volume':x['v'],'paragraph':x['i'],'heading':x['heading'],'source_url':'https://jicheng.tw/tcm/book/赤水玄珠/index.html','html_line':x['line'],'source_text':t,'source_line_sha256':hashlib.sha256(lines[x['line']-1].encode()).hexdigest(),'status':'exclude_general_theory' if x['row']==700 else 'candidate_full_source_paragraph','attribution':'needs_case_level_voice_review','primary_candidates':[{'book':y['book'],'volume':y['v'],'paragraph':y['i'],'ratio':y['ratio'],'coverage':y['coverage']} for y in x['matches'][:2]]})
def output(name,rs): (O/name).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rs))
S=list(raws.values())
for i in range(0,len(S),65):output(f'WYG_{i+1:03}-{min(i+65,len(S)):03}.jsonl',S[i:i+65])
for i in range(0,len(maps),100):output(f'LOCATORS_{i+1:03}-{min(i+100,len(maps)):03}.jsonl',maps[i:i+100])
output('MANUAL_REVIEW.jsonl',reviews);output('CHISHUI.jsonl',chi)
print('counts',len(S),len(maps),len(reviews),len(chi),'block links',collections.Counter(x['matching_status'] for x in maps),'chars',sum(len(x['source_text']) for x in S),sum(len(x['source_text']) for x in chi))
