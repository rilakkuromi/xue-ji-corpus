from pathlib import Path
import json,re,collections,hashlib,zipfile
from lxml import html
exec(Path('b87-bridge/bridge.py').read_text().split('E=parse(EARLY)')[0])
D=Path('b86-bridge');O=D/'delivery';O.mkdir(exist_ok=True)
A=list(map(json.loads,open(D/'results.jsonl')));S={x['index']:x for x in map(json.loads,open(D/'secondary.jsonl'))};T={x['index']:x for x in map(json.loads,open(D/'target.jsonl'))};E=parse(EARLY);L=parse(zipfile.ZipFile('later-b02/xu-wyg.zip'))
manual={
3:('possible_parallel','兩個近似保嬰條：齒遲形體壯實及不能行屬三陰，半年/年餘異；不強作一人。'),
12:('parallel_variant','癘瘍機要完整長文，腎肝/腎疳、後停食吐瀉赤癗病程被晚書省略；另短平行不合併。'),
15:('mixed_two_source_cases','晚書把前小兒面黃頰赤發熱作渴睡中驚悸與後小兒掌心熱遍身如疥拼接。固定卷52 L103–108兩個案首，各自保留，並列卷61 L609–613。'),
23:('parallel','外科發揮短案完整，五味子麥門冬對應五味麥冬。'),
37:('mixed_multiple_and_doctrine','婦良卷24 L6644兩婦；外科發揮放出宮女另段，四庫卷3 L740–744見郭氏妾。晚窗三個患者標記與乳巖通論混合；郭氏妾與第二婦近似但不能提前合併。'),
42:('parallel_with_formula_tail','外科發揮完整因怒左乳案止數劑而消；後復元通氣散藥方非案文。'),
44:('mixed_two_cases_and_other_author','兩婦分界：一已潰、另一未潰，第二至三劑而消；陳良甫云後是醫論。'),
45:('other_source','濟陰綱目明載康祖（廣德宰、溫倅），晚書搓菴小乘引文不明薛。'),
58:('other_source','晚書末廣筆記，道人教方，非薛署。'),
59:('parallel_with_doctrine','臟毒下血至歸脾湯四劑而痊；大抵以下及丹溪云通論分層，不當新患者。'),
63:('parallel_variant','外科理例與發揮平行，痔漏/痔、四劑/數劑保留異文。'),
95:('parallel_with_doctrine','原案至數劑而消；大抵另段通論。'),
100:('parallel_short','外科理例短案相應，匿名不能因見薛所編即定薛親診。'),
102:('parallel_variant','外科理例手臂/晚書手背、灸壯數增刪，匿名原案，待圖核。'),
105:('other_practitioner','晚書明載一方士施治，非薛；無早源。'),
120:('parallel_with_doctrine','外科發揮及理例原案至得以收斂，後齊氏云另醫論。'),
140:('unresolved','女肩臂腫如覆杯治則，無明確結局或早期來歷。'),
149:('possible_parallel_variant','外科樞要與癘瘍機要善嚏患者；後半症候、方藥差異實質，勿默補或合案。'),
155:('parallel_short','外科發揮短案完整；外科理例歸身異於歸梢。'),
160:('parallel_variant','外科心法、外科發揮並有紫筋病例，診療細節差異保留；後上體為通論。'),
165:('other_source','李樓怪症（原字李摟）及方士，非薛；保留原署。'),
170:('unresolved','熱水浴、紫白疙瘩與反復作癢未確定早源。'),
176:('parallel','癘瘍機要及婦良兩來源全文，日晡身痒為節錄。'),
195:('parallel','外科發揮與外科理例同文。'),
199:('mixed_two_cases_shared_outcome','外科理例兩個患者、同一共享結局：至皆愈；張子和曰為通論。'),
203:('parallel_variant','外科樞要明玉莖、脈象後詳述肝膽脾胃等聲部；晚書大幅節略。'),
211:('mixed_two_cases','外科發揮兩段956–957：背腫三年及另一勢熾男子，非一人。'),
212:('fixed_full_case','四庫卷18 L73–81完整。晚書只說足三陰虧損治愈，早文起初髮落、發熱惡寒等病程完整。'),
229:('parallel_variant','婦良原文先四物等熱搐頓止、後八珍等調理，晚書合併方次，兩步不得混為一步。'),
233:('unresolved','士人惡寒右尺獨滑未定位早源。'),
234:('fixed_full_case','卷30 L188–189原案完整；後生地黃丸及許學士師尼為另一來源，不能混為室女。'),
235:('unresolved','湯藥入口即吐、蜜導未定早源，不因前薛署認定。'),
248:('parallel_variant','明醫雜著和婦良同主病，晚書加喪子、八珍，原篇無該細節。'),
298:('parallel_variant','外科心法、外科理例，早有二十餘劑；案後胃氣不足是通論。'),
300:('mixed_two_cases_and_doctrine','外科發揮869/870兩男，丹溪云後醫論；須分層。'),
316:('parallel','外科發揮/外科理例，日午後、治法次序一致。'),
321:('mixed_two_cases_and_named_examples','外科發揮864–866：首男子畏針藥不能下；次患者色已絕，鮑符卿喬侍御為例舉，不據以立新病例。晚氣已絕／早色已絕須圖校；後大抵通論。'),
325:('other_source','晚書明引外科正宗，不能歸薛。'),
336:('unresolved','腰間常冷三服全愈未定早源。'),
351:('unresolved','下體腫痛未定早期醫者。'),
352:('fixed_named_case','四庫卷2 L290–292少司空何瀟川；笈成何瀟用為不同字，晚書匿名，需圖核姓名。'),
357:('parallel_variant','外科樞要回接，早文面部見發疽，晚書未記部位；末句不信不起為泛述。'),
358:('possible_parallel_two_sources','內科摘要白濁夢遺及素遺精足跟作痛兩案近似，配方六味/加減八味差別，勿合併。'),
367:('other_source','末署廣筆記，夢傳方，非薛親診證據。'),
378:('fixed_named_case','四庫卷26 L495–500及卷3 L138起錢思習子室，晚書無名及省去次年生子等病程。'),
379:('parallel_variant','婦良兩方中晚本加黃連等異文；轉歸不復發。'),
386:('unresolved','前藥指前墮胎嘗試；未獲早文，勿推測方藥。'),
387:('unresolved','三月墮胎後病情，未定早源。'),
396:('parallel','婦良妊婦酸水，兩階段方。'),
399:('parallel_variant','明醫雜著勞役便血/婦良下血，生熟地/當歸熟地差，保留不裁。'),
408:('parallel','婦良素有肝火產婦，晚書補陰蝕疳瘡，早書用患此承前。'),
410:('parallel_variant','婦良抵當後重墜，早止六君子安，晚本多歸脾調理；勿默加。'),
414:('parallel_variant','婦良與準繩早文次日復痛用前藥；晚出腹痛下利用十全大補，病程差不能默改。'),
422:('other_source','末本草綱目，華佗愈風散通方及李時珍經驗，非薛署。'),
424:('parallel','婦良完整多階段病例，不以轉歸拆人。'),
425:('parallel_variant','婦良明余以氣血俱虛、不信反用；後四劑稍緩再數劑安，晚書四劑愈為節略。'),
445:('fixed_multi_practitioner','四庫卷56 L336–341：七歲先君令，十四歲余令，二十三歲復發；同一患者跨年、父子診治分層。'),
447:('fixed_full_case','四庫卷60 L416–424完整三次發作，中間疳積期被晚書刪去；不可把復發拆新患者。'),
451:('unresolved','小兒尿濁短方，未核明確早出及施治者。')
}
assert set(manual)==set(T), (set(T)-set(manual),set(manual)-set(T))
fixed={15:[(52,103,108),(61,609,613)],37:[(3,740,744)],212:[(18,73,81)],234:[(30,188,192)],352:[(2,290,292)],378:[(26,495,500),(3,138,145)],445:[(56,336,341)],447:[(60,416,424)]}
def src(v,a,b):
 d=E[v];return {'volume':v,'lines':[a,b],'raw':'\n'.join(d['lines'][a-1:b]),'sha256':d['sha'],'url':f'https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_{v:03d}.txt#L{a}-L{b}','leaf_start':d['leaves'].get(a),'leaf_end':d['leaves'].get(b)}
rows=[];mrows=[]
for x in A:
 k=x['index'];s=S.get(k);t=T.get(k)
 row={a:x[a] for a in ('index','id','source','previous_aux_overlap','anchor','attribution')}
 if x['status']=='strong':
  row['status']='strong_wyg_recall_not_final_attribution';row['primary_match']=x['early'][0] # exact lines and context
 elif s['secondary_status']=='strong':
  row['status']='strong_electronic_recall_not_final_attribution';row['primary_match']=s['secondary'][0]
 else:
  status,notes=manual[k];row['status']=status;row['manual_notes']=notes
  # source with before and after retained in targeted record, not automatic authorship
  row['fixed_raw_sources']=[src(*z) for z in fixed.get(k,[])]
  row['extra_source_candidates']=(t['candidates'][:2] if t else [])
  mrows.append(dict(**row,late_source_raw=x['raw'],old_early=x['early'][:1],old_secondary=s['secondary'][:1]))
 rows.append(row)
# 451 lightweight index with source coordinates; no duplicate raw for 392 candidates; more detailed exact source evidence in blocks, split for upload.
for i in range(0,len(rows),25):
 group=[]
 for r in rows[i:i+25]:
  q=dict(r)
  if 'primary_match' in q:
   c=q['primary_match'];q['primary_match']={k:v for k,v in c.items() if k not in ['raw','before','after','text']}
  q.pop('extra_source_candidates',None);q.pop('fixed_raw_sources',None)
  group.append(q)
 (O/f'INDEX_{i//25+1:02}.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in group))
# Store full raw sources for strong candidates in grouped files; each is evidence to earlier body (not repeated late bytes)
for i in range(0,len(rows),25):
 group=[{'index':r['index'],'id':r['id'],'primary_match':r['primary_match']} for r in rows[i:i+25] if 'primary_match'in r]
 if group:(O/f'EARLY_{i//25+1:02}.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in group))
# thin manual file (large target context potential); only full paragraph + essential next or previous for specific mixed records
for i in range(0,len(mrows),5):
 group=mrows[i:i+5]
 for r in group:
  for c in r['extra_source_candidates']:
   if r['index'] not in [37,44,59,95,199,211,300,321,378,414,445,447,15]:c.pop('before',None);c.pop('after',None)
 (O/f'MANUAL_{i//5+1:02}.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in group))
stats={'anchor_count':451,'unique_anchors':len({x['id'] for x in rows}),'late_raw_replay':451,'previous_aux_overlap':sum(bool(x['previous_aux_overlap']) for x in rows),'strong_wyg':sum(x['status']=='strong_wyg_recall_not_final_attribution' for x in rows),'strong_electronic':sum(x['status']=='strong_electronic_recall_not_final_attribution' for x in rows),'targeted_manual':len(mrows),'manual_categories':dict(collections.Counter(x['status'] for x in mrows)),'source_scope':'77 vols KR3e0070, 13 full electronic books, 20 references for targeted 59, fixed KR3e0096','new_case_id_count':0}
(O/'STATS.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
print(stats)
