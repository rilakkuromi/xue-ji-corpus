import json,hashlib,re,collections,urllib.parse
from pathlib import Path
from lxml import html
exec(open('follow-b29/map.py').read().split('index=collections')[0])
D=Path('follow-b30');out=D/'delivery';out.mkdir(exist_ok=True)
rows=list(map(json.loads,(D/'segments.jsonl').read_text().splitlines()))
R={x['id']:x for x in R}
def manual(id,ids,comment):
 a=next(x for x in rows if x['id']==id)
 for iid in ids:
  if any(m['id']==iid for m in a['matches']):continue
  x=R[iid]; a['matches'].append(dict(id=iid,collection=x['collection'],file=x['file'],ref=x['ref'],loc=x['loc'],early_text=x['text'],early_text_sha256=sha(x['text']),method='manual_context'))
 a['manual_alignment_note']=comment
manual('LATE30-022',['XJ-NKZY-C-V2-P008-1'],'《醫宗必讀》方後省人名和治疗句，《內科摘要》原图 WYG0763 第35幅下栏跨半叶均见一男子及饋送泛述，与LATE30-010同一原案。')
manual('LATE30-024',['XJ-NKZY-C-V2-P043-1'],'20岁男子、酒色、双眼、两尺洪大、六味加麦门五味、顿明对应；晚省闭目不能辨天日，数剂与一剂有别。')
manual('LATE30-040',['XJ-NKZY-C-V2-P080-1'],'张东谷早完整文本；晚仅保留病因及方，未说明复诊，不将其他汪姓患者合入。')
notes={
'001':'同一薛氏先兄也在LATE30-011复见；不作为两名患者。',
'004':'关键：四库0763物理17幅下栏实见陈禅亭、左尺微细；萧京电子作陈禅林、右尺。四库末为辞不治，后文经云属按语；病革与劝告不构成观测死亡。',
'005':'《古今醫案按》及现有CORE已载，晚神劳/早神劳等原字分存。',
'010':'四库0763物理35幅下栏确为一男子，饋送后脾胃虚者受害是群体见闻，不增患者。',
'011':'同001，停药后一月余复发，非痊愈。',
'017':'黄伯鄰晚仅初治，早案还记背癤、郭主政及后续间歇反复；不可将初愈当成整个患者终局。',
'021':'四库0763物理17幅下栏左半叶起林二守，扬喜原文明确，叙及原医谎言；并非萧京亲诊。全文后评另为萧京。',
'023':'早文明确给事张禹功，晚伏神/早茯神、末次补中益气加前药在晚本截掉。',
'025':'既有主线MYZ与XJ04候选；后多次怒后发病是同一患者，晚本不同用词单独保留。',
'026':'早为辛丑在嘉兴；晚翼/翌、一七/一匕均待晚本原图，不改写。',
'027':'早明确南银台许函谷，晚匿名。候选提升为原案复述，不凭晚本扩增患者。',
'028':'早有表弟方健甫内；女科稿明确「兄方浙歸診之」「仍屈兄診之」，后署「嘉靖甲辰季秋表弟方乾頓首拜書」。方是时间副词，浙歸是从浙江归来，不是医者方浙；CORE已标作者方乾自述、治疗者兄指薛己。保留方乾书信声部与薛氏诊疗分层，不能把后本立齋曰视作薛氏自述。',
'029':'早大尹王大成之内，晚匿名，不能与上一方健甫内合并。',
'030':'早正文只记淡竹茹加八珍；晚加入「用仲景方」而愈，方论与实治需分层；丈夫为询问者。',
'031':'晚本止初治愈，早本为稍愈后通经丸致昏憒、继救治；非妊娠，是鉴别诊断。',
'033':'早「嘔吐不食」，晚署患痢且省自用大黄等；同一太常边华泉。保留病名增写。',
'034':'早明秀才、阳气虚热且后劳役入房复发，晚作阳气内虚、只载初愈。',
'035':'此前B06已查醫貫原扫卷五15；此新晚本匿名，WKXF既有记录明百户张锦，低分但语境高度对应；不强作全库身份唯一。',
'036':'四库外科理例原图0765第233幅下栏实见獨活寄生湯四劑，晚醫述与早汪编同，CORE發揮为加味敗毒散；B06已核嘉靖本，新增四库独立证人。医者归属依各底本，不因汪编/薛署直接定亲诊。',
'037':'四库理例原图作一人素有脚氣又患附骨癰，晚作男子/疽；患者独立。',
'038':'四库理例仅一人素有疝、未署俞名；發揮、醫述有名。下接太安人臂痛和一女惊风为旁案，不能加入三个患者。',
'039':'同一患者七、十四、二十三岁，首治先君，后治余；末早文八味丸兼十全大补而晚省八味，不能把三段拆案。',
'040':'张东谷并非同段汪子轶干；后者为怀远本人治疗。',
}
src={}
for r in rows:
 k=r['key'];i=r['html_line'];s=r['source_text'];p=D/(k+'.html')
 key=f'{k}-L{i}';src[key]=dict(source_id=key,book=r['book'],volume=r['volume'],heading=r['heading'],html_line=i,paragraph=r['paragraph'],url='https://jicheng.tw/tcm/book/'+urllib.parse.quote(r['book'])+'/index.html',source_text=s,source_text_sha256=sha(s),html_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 assert s[r['start_char']:r['end_char_exclusive']]==r['case_text']
 r['source_id']=key;r['source_text_sha256']=sha(s);r['case_text_sha256']=sha(r['case_text']);r.pop('source_text')
 r['review_note']=notes.get(r['id'][-3:],'')
 if r['attribution_layer']=='later_author_case':r['intake_disposition']='exclude_from_xue_personal_diagnosis'
 elif r['attribution_layer']=='xue_generic_or_case_uncertain':r['intake_disposition']='uncertain_case_or_general_statement'
 elif r['matches']:r['intake_disposition']='prior_source_link_candidate_not_final_dedup'
 else:r['intake_disposition']='unresolved_source'
for j in range(0,len(rows),12):
 (out/f'CASES_{j//12+1:02}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in rows[j:j+12]))
ss=list(src.values())
for j in range(0,len(ss),8):
 (out/f'SOURCE_PARAGRAPHS_{j//8+1:02}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in ss[j:j+8]))
stats=json.loads((D/'stats.json').read_text())
for k,v in stats.items():
 d=html.parse(str(D/(k+'.html')));headers=d.xpath('//main/header')
 v['source_url']='https://jicheng.tw/tcm/book/'+urllib.parse.quote(v['book'])+'/index.html'
 v['provided_header']=headers[0].text_content().strip() if headers else None
 v['catalog_links']=headers[0].xpath('.//a/@href') if headers else []
 v['note']='HTML header metadata as supplied; not independently authenticated; 0 paragraph is directory not text' if k=='yzws' else ('網站將程杏軒誤標元1314年，此處不採該年代；所保存為原正文' if k=='ys' else 'HTML data-sec=p count, targeted marker scan, not comprehensive manual read')
(out/'SOURCE_MANIFEST.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
print('sources',len(ss),'segments',len(rows),collections.Counter(r['intake_disposition'] for r in rows),'covered',sum(x['paragraphs'] for x in stats.values()),sum(x['named'] for x in stats.values()))
for p in out.iterdir():print(p.name,p.stat().st_size)
