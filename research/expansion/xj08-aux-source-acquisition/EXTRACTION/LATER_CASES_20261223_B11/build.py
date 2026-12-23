import json,re,hashlib,collections,difflib
from pathlib import Path
exec(open('follow-b29/map.py').read().split('index=collections')[0])
D=Path('follow-b30')
rows=list(map(json.loads,(D/'named.jsonl').read_text().splitlines()))
seg=[]
def add(i,start=None,end=None,status='quoted_case',note=''):
 r=rows[i];t=r['text'];a=t.index(start) if start else 0;b=t.index(end,a+len(start or '')) if end else len(t)
 assert a<b,(i,a,b)
 seg.append(dict(id=f'LATE30-{len(seg)+1:03}',book=r['book'],key=r['key'],volume=r['volume'],heading=r['heading'],html_line=r['line'],paragraph=r['paragraph'],start_char=a,end_char_exclusive=b,source_text=t,case_text=t[a:b],attribution_layer=status,note=note))
# 1644 Xiao Jing: independent clinical voice vs quoted Xue.
add(259,'先兄體貌豐偉','據此則','xue_quote_relative_patient','先兄是被引薛氏原叙事的亲属；不误归为萧京兄。停药复作不算终愈。')
add(260,'判官汪天錫','此等元氣','xue_quote_case','明署薛氏医案；前文梁帝、后文葛可久等另属他医。')
r=rows[263]['text']
starts=['一儒者雖盛暑','工部陳禪林','光祿鄺子涇','表弟婦咳嗽','羅工部仲夏','一儒者體肥','都憲孟有涯','一男子素厚味','先兄體貌豐偉']
ends=['又曰工部陳','又云光祿','又云表弟','又云羅工部','又云一儒者','又云都憲','又云一男子','又云先兄','以上十條']
for a,b in zip(starts,ends):add(263,a,b,'xue_quote_case','原文自称以上十条，但实际可辨九条患者叙事；不人为凑十。萧京曾奕昭、陳泰宇皆前文自己的患者。')
add(263,'甲申季春','乙酉季夏','later_author_case','萧京亲诊曾奕昭；非薛氏案。')
add(263,'乙酉季夏','先是五月內','later_author_case','萧京亲诊陈泰宇；非薛氏案。')
for a,b in [('秋官張碧崖','又云若腎虛'),('大參李北泉','又云上舍陳道復'),('上舍陳道復長子','庶吉士黃伯鄰'),('庶吉士黃伯鄰','一男子腿內'),('一男子腿內','又云按內傷'),('舉人陳履貞','以上十五條')]:add(266,a,b,'xue_quote_case','后引原文有一般医论间隔；可辨独立患者六人，不把作者所谓十五条当作病例数。')
add(266,'甲申首春','再錄立齋','later_author_case','萧京诊连翔梧，终死亡；后六位患者属薛氏引案。')
add(272,'辛丑年餘','此立齋先生言也','xue_quote_case','林二守原医先阳喜，后诈称黄连解附子、阴仍参附；萧京后评奸医另归。')
# other late works, explicit voice or uncertain source
add(6,'薛新甫曰',None,'xue_quote_case','药方后的具体患者；修合馈送受害者为泛述。')
add(64,'張給事目赤','一少年','xue_quote_case','张给事二次病程；先后药物、复发从属于同一人。')
add(64,'一少年酒色','此皆治本','xue_quote_case','第二位少年独立患者，不并张给事。')
add(65,None,None,'xue_quote_case','妇人后续怒复作，再见睡中搐搦，晚段保留全过程。')
add(68,None,None,'xue_quote_case','张东谷与薛氏对话，翌早说明此前用药与服后反应。')
add(71,'有因勞發熱','故不禁之病','xue_quote_candidate','来源明确薛按，晚文未记患者身份，保留候选。')
add(74,'有婦人患崩','又有久患崩','xue_quote_case','第一位患者。')
add(74,'又有久患崩','崩且水瀉','xue_quote_case','第二位患者；后文一般治法不附会其个人。')
add(78,'立齋治一妊婦','故妊娠無故','xue_quote_case','妊妇悲哀煩躁，丈夫询问，不是丈夫患病。')
add(80,'一婦經閉',None,'xue_quote_case','原文辨为非胎，不可标作已妊娠。')
add(88,None,None,'later_author_case','冯氏援引薛氏一般论，实际余为冯氏／本书编者声部。')
add(110,None,None,'xue_quote_case','太常邊華泉痢案。')
add(116,None,None,'xue_quote_case','刘允功原段。')
add(119,None,None,'reported_xue_treatment','据《赵氏医贯》转引，明确立斋诊耳痛；此前已有相关原扫证据，不计新案。')
add(123,'一婦患腿痛','一男子素有腳氣','xue_quote_case','第一妇人次年复发，同一位。')
add(123,'一男子素有腳氣','上舍俞魯用','xue_quote_case','第二男子同时脚气及附骨疽。')
add(123,'上舍俞魯用','夫病邪深伏','xue_quote_case','第三位俞魯用素疝，后泛论另归。')
add(166,None,None,'xue_quote_case','单一患儿7岁、14岁、23岁三阶段，先君与余诊疗分开。')
add(192,'立齋治張東谷','非補脾肺乎','xue_quote_case','仅这一句是张东谷早事，后汪子軼干为怀远自身案。')
add(192,'余治一友','非補命門乎','later_author_case','怀远治汪子軼干，不属于薛己。')
add(102,None,None,'xue_generic_or_case_uncertain','己任编二手转引，未给具体患者或独立病程，不计。')
add(93,'立齋用治婦人喪子','其破氣','xue_generic_or_case_uncertain','药性条目，是否是具体患者不可确认。')
# Compare only target segments to existing candidate records, preserving raw strings
index=collections.defaultdict(list);norms=[];gs=[]
for j,x in enumerate(R):
 t=norm(x['text']);g=grams(t);norms.append(t);gs.append(g)
 for z in g:index[z].append(j)
for a in seg:
 t=norm(a['case_text']);g=grams(t);hits=[]
 if a['attribution_layer'] not in ('later_author_case','xue_generic_or_case_uncertain'):
  cnt=collections.Counter(j for z in g for j in index.get(z,[]) if len(index[z])<120)
  for j,n in cnt.most_common(20):
   if n<5:continue
   b=norms[j];m=sum(x.size for x in difflib.SequenceMatcher(None,t,b,autojunk=False).get_matching_blocks());c=m/max(1,len(t));d=m/max(1,len(b))
   if m>=15 and max(c,d)>=.63 and min(c,d)>=.20:
    x=R[j];hits.append(dict(id=x['id'],collection=x['collection'],file=x['file'],ref=x['ref'],loc=x['loc'],matched_chars=m,late_coverage=round(c,3),early_coverage=round(d,3),early_text=x['text'],early_text_sha256=sha(x['text'])))
  hits.sort(key=lambda x:(min(x['late_coverage'],x['early_coverage']),x['matched_chars']),reverse=True)
 a['matches']=hits[:4]
 print(a['id'],a['key'],a['html_line'],a['attribution_layer'],a['case_text'][:28],[(x['id'],x['late_coverage'],x['early_coverage']) for x in a['matches']])
(D/'segments.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in seg))
