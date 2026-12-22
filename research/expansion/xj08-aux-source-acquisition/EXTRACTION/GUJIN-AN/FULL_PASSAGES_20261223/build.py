from pathlib import Path
from lxml import html
from collections import Counter
from hashlib import sha256
import json, sys
from urllib.parse import quote
ROOT=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
OUT=Path(__file__).resolve().parent
names={'an':'古今醫案按','fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例','sy':'外科樞要','by':'保嬰撮要','nk':'內科摘要','nv':'女科撮要','my':'明醫雜著','kc':'口齒類要','ly':'癘瘍機要','zt':'正體類要','fl':'校註婦人良方'}
raws={}; rows={}
for k in names:
 raw=(ROOT/(k+'.html')).read_bytes();raws[k]=dict(work=names[k],url='https://jicheng.tw/tcm/book/'+quote(names[k])+'/index.html',sha256=sha256(raw).hexdigest(),bytes=len(raw))
 v='卷首';n=Counter();h={};p={}
 for e in html.fromstring(raw).xpath('//main')[0]:
  d=e.get('data-sec','');t=' '.join(e.text_content().split())
  if d=='h1' and t.startswith('卷'):v=t
  if d in ('h1','h2','h3','h4'):
   h={k:x for k,x in h.items() if k<d};h[d]=t
  if d=='p':
   n[v]+=1;p[v,n[v]]=(t,e.sourceline,'/'.join(x for k,x in h.items() if k!='h1'))
 rows[k]=p
old={(x['volume'],x['paragraph']) for x in map(json.loads,open(ROOT/'an_targeted_10.jsonl'))}
# These are reviewed source containers, not auto-identified patients; keep separate editorial and non-Xue layers.
comment={9,10,17,21,23,24,29,36,39,40,45,49,52,55,59,78,80,82,89,98,103,113,116,120,122}
other={19:'慎柔和尚診治其四弟，僅明引立齋方論；不是薛診治。',37:'語境前承羅謙甫，按語又引慎柔；早《外科心法》《外科理例》有並行短案，施治者未明，不作薛己親診。'}
special={
1:'早本內科摘要上8，患者是作者外舅；晚書改稱一人。',4:'同一患者，王竹西先施治，薛氏後續；不能將所有處置歸薛。',5:'個案後「立齋曰」為通論。',6:'早明醫雜著四29、校注婦人良方三3「靳閣老夫人」，晚本匿名，早本有姓名。',7:'內科摘要上64通安橋顧大有父，晚錄「一人」；與卷四65比較提示同人。',12:'內科摘要上99橫金陳梓園，明醫雜著二62橫金陳子復，晚本匿名；保留名號差異及甲辰夏死亡。',16:'先母及石閣老太夫人兩人分開。前者再劑而安，後者另醫而不起；不以共享段落混合。',18:'「又云」與內科摘要上96直接平行，俞震中插評語；按早案回接，不將俞震作治者。',33:'薛氏見與建議未獲採納；後果然，非施治後死亡。',38:'兩丸後小便如故，改方之後康，不能省略無效階段。',44:'薛預告危重，患者另服寒涼而卒。',58:'早內科摘要下76「眉發脫落」，晚書只作「發脫落」，案尾眉發復生；保留。',60:'具體患者案尾「而痊」；後「東垣云」屬引用醫論。早內科摘要下32案文和下33議論兩段俱在。',66:'同段其後通論不另立患者。',69:'先後飲食、怒氣、勞役引起復病，均是同一婦人。',71:'兩名患者，早內科摘要上23、24分段；兩人各未從言、共享死亡結語，不謂薛氏施藥致死。',74:'「亦有尺許者」「亦有生諸蟲物者」屬泛述。',75:'「若陰中」以後是假設通論。',76:'明署立齋自病；早內科摘要下54開頭甲戌年七月，晚本省年月，丁酉復病仍是同一人。',79:'主案陸上舍（早外科樞要三67陸子藩）；對其姪所言已逝舅氏只作比較，不另立完整案。',88:'「以上二證」是總結發病與群體轉歸，非獨立患者。',92:'病人死亡；後「按精血篇」一般引論分開。',94:'「若因怒」後是假設，非病人確有後續。',99:'重要聲部：女科撮要下20明載陳遜自署，大兒婦張氏，初診理氣及誤藥為陳遜自述，後迎立翁；校注婦人良方七287作上舍孫履學長子室且方量二劑，女科和晚本六劑。兩原著署名、劑次、敘述角色有差異，不能擅判。',100:'「至四十妊娠」不解讀成妊娠四十次；平行良方十七52有「至四十，妊娠」。',102:'與卷九158同類平行，早女科下54、良方二十70；保留兩位置而不重計。',107:'與九149可能同一患者，早良方二十70有下血而蘇；晚書149及158分錄。',108:'「產後多有此病」後系總論。',109:'「大抵此證」後是泛論。',115:'十全大補兩劑後益甚，加附子數劑稍緩再安；不省不良反應。',121:'「若初產」以下通論，不視為此患者藥後進展。'}
extra={('卷六',109):'六106明署薛，111薛曰，中間具名李悟山；早內科摘要下48作司馬李梧山。',('卷六',110):'六106–111同組，早內科摘要下52；後又畏寒喜熱飲食續治，末未記終局。',('卷七',96):'七97俞震明言前二條為立齋醫案，95張天澤及96婦人兩案分開；早婦人良方五57、女科撮要上6平行。',('卷七',113):'七112薛署腳病，113儒者另立；早外科樞要三113「作渴」，晚電子「作喝」。',('卷七',114):'同一腳病組另一儒者；晚有場屋不利後復病，早外科樞要三111平行。',('卷七',131):'七130立齋治一人，131又一男子，132又一婦人，133明示三案；早外科樞要二10，三人不合併。',('卷九',30):'九28明署汪，29明署立齋，30「又一妾」，31合評三案但無明確此妾醫者；保留承接疑點，不當薛親診。',('卷九',144):'九143立齋曰家人婦，144另一產婦。女科撮要下31作腹不脹痛，良方十八9作腹作痛，晚本腹中脹痛；不能合為同症。',('卷九',151):'151匿名產後飲酒血暈，152立齋云一般議論。早良方十八33同段並見患者和通論，晚書拆兩段。'}
overrides={6:[('my','卷之四',29),('fl','卷三',3)],12:[('nk','卷上',99),('my','卷之二',62)],16:[('nk','卷上',98),('my','卷之二',61),('fl','卷八',256)],37:[('ll','卷七',126),('xf','卷六',36)],60:[('nk','卷下',32),('nk','卷下',33)],71:[('nk','卷上',23),('nk','卷上',24)],99:[('nv','卷下',20),('fl','卷七',287)],102:[('nv','卷下',54),('fl','卷二十',70)],107:[('nv','卷下',54),('fl','卷二十',70)]}
def reference(k,v,i,score=None):
 t,l,h=rows[k][v,i];return dict(source=raws[k],volume=v,paragraph=i,heading=h,html_line=l,passage=t,sha256=sha256(t.encode()).hexdigest(),similarity=score)
original=list(map(json.loads,open(ROOT/'an_v1_9_full12.jsonl')))
selected=[];count=0
for v,i,h,mark,hash_,rank in original:
 if v=='卷首' or (v,i) in old:continue
 score=max([x[0] for x in rank.values()] or [0])
 tagged=bool(mark) or score>=.80
 if not tagged and (v,i) not in extra:continue
 if tagged:count+=1;num=count
 else:num=None
 t,l,h2=rows['an'][v,i];assert sha256(t.encode()).hexdigest()==hash_
 if num in comment:layer='editor_or_medical_discussion_not_individual_case'
 elif num in other:layer='other_clinician_or_uncertain_attribution'
 elif (v,i)==('卷九',30):layer='individual_narrative_attribution_unresolved'
 elif num==76:layer='explicit_self_illness'
 elif num in (16,71):layer='multiple_patient_container_shared_or_separate_outcomes'
 elif mark:layer='explicit_late_attribution_or_named_mention_not_early_adjudicated'
 else:layer='unsigned_parallel_or_context_narrative'
 cand=[]
 if num in overrides:
  for k,p,j in overrides[num]:cand.append(reference(k,p,j,rank.get(k,[None])[0]))
 else:
  for k,x in sorted(rank.items(),key=lambda y:-y[1][0])[:2]:
   if x[0]>=.5:cand.append(reference(k,x[1],x[2],x[0]))
 # Mark case subspans only when the boundary is explicit; keep unsegmented as source containers.
 spans=[]
 if num in {16,71}:
  second='時石閣老太夫人' if num==16 else '一婦人腿足無力'
  cut=t.index(second)
  if num==16:
   stop=t.index('此取證不取脈也。');spans=[dict(start=0,end=stop,role='患者：先母'),dict(start=stop,end=cut,role='醫論'),dict(start=cut,end=len(t),role='另一患者：石閣老太夫人')]
  else:
   shared=t.index('俱不從其言');spans=[dict(start=0,end=cut,role='男子；薛氏建議，未見其服'),dict(start=cut,end=shared,role='婦人；薛氏建議，未見其服'),dict(start=shared,end=len(t),role='兩患者共享末句；各不從言，另服藥而殞')]
 elif num in {5,60,66,74,75,88,92,94,108,109,121}:
  cue={5:'立齋曰。若',60:'東垣云',66:'此皆鬱結傷脾',74:'亦有尺許者',75:'若陰中有蟲',88:'以上二證',92:'按精血篇云',94:'若因怒',108:'產後多有此病',109:'大抵此證',121:'若初產'}[num]
  cut=t.index(cue);spans=[dict(start=0,end=cut,role='具體患者敘事'),dict(start=cut,end=len(t),role='通論、病理總結或引書，不另立患者')]
 for z in spans:z['text']=t[z['start']:z['end']]
 selected.append(dict(source_record_id=f'GJYA-20261223-{v}-{i:03d}',source=raws['an'],volume=v,paragraph=i,heading=h,html_line=l,passage=t,source_paragraph_sha256=hash_,literal_name_hits=mark,selection='prior_index_completion' if tagged else 'adjacent_context_manual_addition',voice_layer=layer,subspans=spans,review=special.get(num) or other.get(num) or extra.get((v,i)) or ('保留評語／醫論，不另立患者。' if num in comment else '完整晚源正文；署名或上下文、平行早源供核，不以此確定獨立新案或親診。'),early_candidates=cand,not_counted_new_independent_patient=True,source_status='电子原文，未独立回图定校'))
assert count==122 and len(selected)==131
for a in range(0,len(selected),30):
 p=OUT/f'PASSAGES_{a+1:03d}_{min(a+30,len(selected)):03d}.jsonl';p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in selected[a:a+30]))
stats=dict(rows=len(selected),chars=sum(len(x['passage']) for x in selected),layers=Counter(x['voice_layer'] for x in selected),context_additions=sum(x['selection']=='adjacent_context_manual_addition' for x in selected),early_source_rows=sum(bool(x['early_candidates']) for x in selected),early_blocks=sum(len(x['early_candidates']) for x in selected),sources=raws)
(OUT/'STATS.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in stats.items() if k!='sources'},ensure_ascii=False,indent=2))
