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
def reference(k,v,i,score=None):
 t,l,h=rows[k][v,i];return dict(source=raws[k],volume=v,paragraph=i,heading=h,html_line=l,passage=t,sha256=sha256(t.encode()).hexdigest(),similarity=score)
wanted=[3,*range(6,17),20,21,23,24,26,27,28,29,32,*range(36,42),*range(46,67),71,75,83,84,85]
special={
3:'晚本匿名男十六；內科摘要下63及癘瘍機要134稱余甥凌雲漢，保留親屬及完整復病。石印第3頁確見立齋治一男子。',
6:'早名醫類案九924–927明署薛已嘗治；外科樞要三126亦平行。石印4頁。',
7:'早名醫類案九887–890只承前「薛已治一老儒」，未單獨署名；晚石印4頁確讀薛用，非OCR擅加。早源已實圖再核；不將承接當獨立親診證明。',
8:'早名醫類案九891–893匿名，晚石印4頁亦匿名承接「用前藥」。保留完整案文和後世文獻關聯。',
9:'早名醫類案九894–896及外科樞要三133，早讀疣，晚電子作龐；石印4頁末至5頁首。不能按字形差異另立患者。',
10:'早名醫類案九897–903明署薛曰、薛用；晚石印5頁也實見；早外科樞要三139。病人因灸後腫熱再求治。',
11:'早外科樞要三124患者長州庠王天爵，晚本匿名儒生；石印5–6頁末「仍患虛寒之證而歿」，先愈後復病同人。',
12:'石印6頁，張美之病例後「此證果屬」通論。',
13:'石印6頁，早外科樞要二29及內科摘要下10具名楊澤之，晚匿名。',
14:'石印6末–7首連寫頸間大潰、鬢間核、左眉髮際三人；皆與…而並愈為共享結語。「此證亦有」後泛述。內科摘要下12三人、外科樞要二31二人；眉／鬢位置異文保留。',
15:'石印7頁第二欄，女科撮要上106相同。',
16:'石印7頁第四欄，女科撮要上107近相同；大凡潰後起為通論。',
21:'前段薛署劉華甫另案；此儒者獨立，末兼陰毛生蟲是附述。',
23:'早外科樞要二72有並行，晚書匿名；上段石山明署，不因相似度斷定薛親診。',
26:'石印11–12已回圖明署王宇泰，早外科樞要二77/良方二十四424相似，歸屬衝突不得覆蓋。',
27:'早外科樞要二78、良方二十四425平行；晚匿名且接王宇泰章，保留不判親診。',
32:'石印13頁實見丹溪治一女子，早外科心法平行有孫曰。隔離。',
36:'先治而愈、因勞復病再治而安，同人。',
37:'石印15頁已核各案分界；外科樞要二89與良方二十四457。',
38:'石印15頁另欄；外科樞要二90與良方二十四458。',
39:'石印15頁另欄；外科樞要二91與良方二十四459。',
40:'石印15頁另欄；外科樞要二92與良方二十四460用量三錢/五錢、脈洪數/滑數不同。',
41:'石印15頁另欄；「凡瘀血」以下為通論不另立患者。',
46:'呂滄洲治一小兒，僧提議針刺被阻止，並非薛親診；保留診療角色。',
51:'此段「邀薛診」雖未入姓名正則，明確後續薛診。早外科樞要二98記正德辛未仲夏。',
52:'邊云莊多次拒治，潰後脈象前後不同，最後瘡斂，完整長案。',
53:'石印19頁在55薛署前；外科理例四74，不能倒套署名。',
54:'石印19頁在55薛署前；外科理例四68，不能倒套署名。',
56:'石印19頁實作八味，較早外科樞要二60作八珍；原患者及後續眼症同一人。',
59:'石印20頁兩欄各起一婦，兩患者。早外科發揮卷八18/16、外科理例四51/35。',
60:'石印20–21頁；外科發揮八25有服敗毒藥熱反熾病程，女科撮要上117選本文字相同。',
61:'石印21頁，女科撮要上118及良方二十四496；末若未成膿屬通論。',
62:'先前僅查六種未定位。本輪女科撮要上120全段1.000、良方二十四498 .8983，實際早源已定位；石印21頁獨立患者。不是新案證據。',
63:'石印21頁，女科撮要上121；「若元氣」後通論。',
64:'石印21–22頁；女科上122；「夫乳汁」以下一般論。',
65:'石印22頁；女科上123、良方二十四504。',
66:'石印22頁實見「薛云」。早女科撮要上124乃尤至英來信記妻（「至英內」），先生給方，署「晚生尤至英頓首再拜書」；非薛己本人自述。婦人良方二十四500改「余謂」，保留聲部。',
71:'石印24頁實見「彼欲速效另用槐角丸之類諸證益甚仍以前藥更加桃仁赤芍至百劑而愈」，省去早明醫雜著五7的「遂求於施院長」及其名鑑、銀臺弟；不可把終局皆歸薛氏。',
75:'石印26頁實作「服鎮驚化痰等藥而愈後發搐益甚」，早保嬰撮要七82「服鎮驚化痰等藥後患益甚」，轉歸衝突。保留版本讀法。早本有四歲，晚本省年齡。',
83:'石印31頁前已核，獨立患兒曾至十三歲；保嬰撮要三105。',
84:'石印31頁前已核，七/十四/二十三歲同一患兒。早保嬰撮要三106先君／余角色切換更明白。',
85:'多名小兒總述，無法立一可辨患者。'}
pics={3:'3',6:'4',7:'4',8:'4',9:'4–5',10:'5',11:'5–6',12:'6',13:'6',14:'6–7',15:'7',16:'7',26:'11–12',32:'13',37:'15',38:'15',39:'15',40:'15',41:'15',53:'19',54:'19',55:'19',56:'19',57:'20',58:'20',59:'20',60:'20–21',61:'21',62:'21',63:'21',64:'21–22',65:'22',66:'22',71:'24',75:'26',83:'31',84:'31',85:'31'}
newpic={3,6,7,8,9,10,11,12,13,14,15,16,66,71,75}
override={14:[('nk','卷下',12),('sy','卷二',31)],59:[('fy','卷八',18),('fy','卷八',16),('ll','卷四',51),('ll','卷四',35)],62:[('nv','卷上',120),('fl','卷二十四',498)],66:[('nv','卷上',124),('fl','卷二十四',500)],71:[('my','卷之五',7)],75:[('by','卷七',82)],84:[('by','卷三',106)]}
selected=[]
for v,i,h,mark,hash_,rank in map(json.loads,open(ROOT/'follow-b13/an_v10_full12.jsonl')):
 if i not in wanted:continue
 t,l,_=rows['an'][v,i];assert sha256(t.encode()).hexdigest()==hash_
 layer='late_named_or_context_patient'
 if i in (26,32,46,53,54):layer='other_or_unresolved_clinician'
 elif i in (14,59):layer='multi_patient_container'
 elif i==85:layer='aggregate_no_individual'
 elif i in (7,8,23,27):layer='attribution_context_or_separate_witness'
 cand=[]
 if i in override:
  for k,v2,j in override[i]:cand.append(reference(k,v2,j,rank.get(k,[None])[0]))
 else:
  for k,x in sorted(rank.items(),key=lambda y:-y[1][0])[:2]:
   if x[0]>=.4:cand.append(reference(k,x[1],x[2],x[0]))
 spans=[]
 if i==14:
  starts=[0,t.index('又一男子'),t.index('又一婦人'),t.index('皆與'),t.index('此證亦有'),len(t)]
  roles=['patient1','patient2','patient3','shared_outcome','general_discussion']
 elif i==59:starts=[0,t.index('一婦人稟實性躁'),len(t)];roles=['patient1','patient2']
 elif i in (12,16,41,56,61,63,64):
  cue={12:'此證果屬',16:'大凡潰後',41:'凡瘀血停滯',56:'若用清熱',61:'此證若膿未成',63:'若元氣虛弱',64:'夫乳汁'}[i]
  starts=[0,t.index(cue),len(t)];roles=['patient','general_discussion']
 else:starts=[];roles=[]
 for j,role in enumerate(roles):spans.append(dict(start=starts[j],end=starts[j+1],text=t[starts[j]:starts[j+1]],role=role))
 selected.append(dict(source_record_id=f'GJYA-20261223-卷十-{i:03d}',source=raws['an'],volume=v,paragraph=i,heading=h,html_line=l,passage=t,source_paragraph_sha256=hash_,literal_name_hits=mark,voice_layer=layer,review=special.get(i,'逐段读晚源完整文；保留早源候选；未判新案或排他亲诊。'),early_candidates=cand,subspans=spans,scan=dict(source='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-gujin-an-69431-20261222-v1',pdf_page=pics.get(i),status='this_batch_observed' if i in newpic else 'earlier_targeted_image_evidence' if i in pics else 'not_independently_viewed_this_round'),not_counted_new_independent_patient=True))
assert len(selected)==len(wanted)
for a in range(0,len(selected),20):
 (OUT/f'PASSAGES_{a+1:03d}_{min(a+20,len(selected)):03d}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in selected[a:a+20]))
stats=dict(rows=len(selected),chars=sum(len(x['passage']) for x in selected),layers=Counter(x['voice_layer'] for x in selected),early_source_rows=sum(bool(x['early_candidates']) for x in selected),early_blocks=sum(len(x['early_candidates']) for x in selected),new_image_record_count=len(newpic),sources=raws,selection=wanted)
(OUT/'STATS.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in stats.items() if k!='sources'},ensure_ascii=False,indent=2))
