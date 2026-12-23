from pathlib import Path
import hashlib,json,re,collections
from lxml import html
P=Path('follow-b61');D=P/'delivery'
p=html.parse('by.html').xpath('//*[@data-sec="p"]');r=json.load(open('follow-b59/align.json'))
source='https://jicheng.tw/tcm/book/保嬰撮要/index.html'
bases={2:'b38',4:'b41',5:'b40',6:'b38',10:'b41'}
def url(n):return f'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-{bases[n]}-20261223-v1/WUL-ya09-00584-0009-{n:02}.pdf'
def loc(e):
 d={}
 for x in e.itersiblings(preceding=True):
  a=x.get('data-sec','')
  if a in ('h1','h2','h3','h4') and a not in d:d[a]=x.text_content()
  if a=='h1':break
 return '/'.join(d[k] for k in sorted(d))
def h(t):return hashlib.sha256(t.encode()).hexdigest()
def basic(i):
 e=p[i-1];t=e.text_content();return dict(id=f'BY-DXT-P{i:04}',paragraph=i,source_url=source,heading=loc(e),html_line=e.sourceline,raw_electronic_text=t,sha256=h(t),not_independent_new_case=True)
def wyg(v,a,b):return {'volume':v,'lines':[a,b],'url':f'https://github.com/kanripo/KR3e0070/blob/WYG/KR3e0070_{v:03}.txt#L{a}-L{b}','text':'\n'.join(Path(f'follow-b59/KR3e0070_{v:03}.txt').read_text().splitlines()[a-1:b])}
group={771:(2,'36R',57,87,89,2),908:(2,'47R',57,440,442,2),2324:(4,'50L',61,589,590,2),2596:(5,'20L',62,584,587,4)}
rows=[]
for i,(n,pg,v,a,b,num) in group.items():
 x=basic(i);x.update(scan_pdf=url(n),scan_location=pg,wyg=wyg(v,a,b),status='B39_group_original_image_followup_not_new',patient_count=num,note='逐圖確認該段多個「一小兒」；共享後段治法與轉歸，不人工拆成互相獨立的完整病程。')
 rows.append(x)
x=basic(2335);t=x['raw_electronic_text'];k=t.index('史少參');x.update(scan_pdf=url(4),scan_location='51L',wyg=wyg(61,616,622),status='two_existing_cases_separated',patient_count=2,patient_subspans=[{'start':0,'end':k,'text':t[:k],'candidate':'XJ08-BYCY20-WYG061-L0616'},{'start':k,'end':len(t),'text':t[k:],'candidate':'XJ08-BYCY20-WYG061-L0618'}],image_note='東溪堂兩案相鄰，前案「面黧」非「麵黧」，一愈一歿；後案腰哭/腰曲異文（東溪堂似腰哭，四庫腰曲），疑字待核。');rows.append(x)
for i,pg,st,note in [
(3390,'50R–50L','parallel_existing_and_cohort','前段對應WYG065-L0517，後「癸丑歲患此症者」群體經驗，無明確患者數，不能納入個案。原圖癸丑年字形及後段見證差異可追溯。'),
(3391,'50L','witness_gap_candidate','原圖另起一小兒，非前案癸丑群體的延續；四庫相應下文為其他抱龍丸患者，未見該短案。'),
(3392,'50L','witness_gap_candidate','原圖另起一小兒，酒食後遍身如癍，母子服之而愈，四庫相應章節未見。未明載飲酒者必為母，不能補造。'),
(3393,'50L','explicit_cross_reference_not_separate_case','原圖「見傷發丹」，對應B39-2984/2985毒物敘事，未唯一確認。不可另計。'),
(3394,'50L','explicit_cross_reference_not_separate_case','原圖「見傷發丹」，與B39-2983母飲燒酒病例關係明確，非新全文。')]:
 x=basic(i);x.update(scan_pdf=url(6),scan_location=pg,wyg=wyg(65,515,529),status=st,note=note);rows.append(x)
x=basic(3390); # first segment span retained explicitly
for x in rows:
 if x['paragraph']==3390:x['case_text_span']=[0,x['raw_electronic_text'].index('癸丑歲')];x['candidate']='XJ08-BYCY20-WYG065-L0517'
for i,pg,st,note in [
(5406,'24L','witness_gap_candidate','腿內側患處，實圖完整；四庫該門其他腿膝痛病例不能等同。'),
(5407,'24L–25R','witness_gap_candidate','跨頁，左脅近腹與前案腿內側分案，終於而痊。'),
(5408,'25R','witness_gap_candidate','另起一小兒，未明示部位，不承前案左脅。'),
(5409,'25R','parallel_variant','四庫另見卷十八另一篇WYG071-L0423，四肢痘毒和口疳相合；早本各二劑、四庫各一劑；獨立保留原文。'),
(5410,'25R','witness_gap_candidate','臂腫痛→膿成→膿潰→將愈後發熱惡寒；四庫該門未見。'),
(5411,'25R','named_case_parallel_candidate','CORE XJ-BYCY-C-V5-L0428署表姪方位，腿臂腕及不能舉動、黃豆末及活命飲相合；東溪堂未署名，不可強行將名字回填。')]:
 x=basic(i);x.update(scan_pdf=url(10),scan_location=pg,wyg=wyg(71,702,764),status=st,note=note)
 if i==5409:x['parallel_wyg']=wyg(71,423,426);x['candidate']='XJ08-BYCY20-WYG071-L0423'
 if i==5411:x['candidate']='XJ-BYCY-C-V5-L0428'
 rows.append(x)
(D/'EVIDENCE_CASES.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
# All remaining low scoring B39 source units with long attached doctrine/group descriptions:
done38={516,3076};done39={x['paragraph'] for x in map(json.loads,open('follow-b59/delivery/CANDIDATES.jsonl'))};done40={x['paragraph'] for x in map(json.loads,open('follow-b60/delivery/CASES.jsonl'))};done41={x['paragraph'] for x in rows}
boundaries={393:'其時有患',1551:'大凡外邪',1634:'補肺散',1861:'先君嘗云',1978:'余見患',2472:'凡肝木之症',2473:'凡脾胃之症',2475:'仲陽先生云',2476:'大凡腠理',3038:'蓋小兒元氣',3240:'夫護心散',3602:'夫石灰',3770:'《機要》云',3951:'夫肺者',4118:'余治此症',4321:'夫胃氣',4422:'大凡瘡瘍',4494:'夫肺者',4612:'凡傷損',4857:'凡三四日',5243:'同時亦有',5836:'同時患是',5986:'其時患是'}
rr=[]
for x in r:
 i=x['p']
 if i in done41:status='B41 original/evidence disposition'
 elif i in done38:status='B38 original'
 elif i in done39:status='B39 original or exact WYG group'
 elif i in done40:status='B40 original'
 elif i==3545:status='general_doctrine_no_distinct_patient'
 elif i in boundaries:status='known_patient_with_doctrine_or_group_tail'
 else:raise ValueError(i)
 row=dict(paragraph=i,status=status)
 if i in boundaries:
  t=x['text'];e=t.index(boundaries[i]);v,a,b=x['wyg'][1:];row.update(candidate_id=x['best_id'],case_text=t[:e],case_text_span=[0,e],tail_text=t[e:],tail_text_span=[e,len(t)],wyg_locator=wyg(v,a,b)['url'],note='患者正文與附論/群體/父親引論分層，電子原文對照，不聲稱此輪逐圖。')
  if i==1861:row['note']='先君嘗云之後為引論，並非本個案施治。'
  if i==5986:row['note']='原案明載先君謂腎經虛熱，不能直接標作薛己個人辨治；末句群體失治非該患者死亡。'
 if i==3545:row.update(wyg_locator=wyg(66,13,28)['url'],note='雖以一小兒開始，但後續為多條若…者通用方論，無特定患者病程，不作患者案。')
 rr.append(row)
assert len(rr)==79 and len({x['paragraph'] for x in rr})==79
(D/'RESIDUAL_DISPOSITION.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rr))
(D/'COVERAGE.json').write_text(json.dumps(dict(original_evidence_passages=len(rows),witness_gap_candidates=sum(x['status']=='witness_gap_candidate' for x in rows),all79_residuals_disposition=collections.Counter(x['status'] for x in rr),known_case_tail_count=len(boundaries),not_full_manual_screen=True,not_independent_new_case=True),ensure_ascii=False,indent=2)+'\n')
print((D/'COVERAGE.json').read_text())
