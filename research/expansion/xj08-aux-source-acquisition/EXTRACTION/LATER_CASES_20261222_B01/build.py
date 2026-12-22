import json,hashlib,re
from collections import Counter
from pathlib import Path
from lxml import html
D=Path('later-cases');O=D/'delivery';O.mkdir(exist_ok=True)
R=[json.loads(l) for l in (D/'review.jsonl').read_text().splitlines()]
assert len(R)==48
noted={
0:('explicit_xue','韩州同与《明医杂著》卷一90及《内科摘要》上67平行；不是新增病例。'),
1:('context_xue','与同书上十六131及《明医杂著》一92平行；王以道同一人，不加计。'),
2:('context_xue','十四岁童子，《明医杂著》一97、《保婴撮要》九12；丹溪为引用论者。'),
3:('reference_short','本书上八5有较完整叙事，本段仅短提。'),
4:('explicit_xue','《女科撮要》上70明确一妇人，改称一人并不改变身份为男性。'),
5:('explicit_xue','名医类案卷八30a物理535–537完整匿名段, 原图724上右；前一案明署薛立斋。吴澄本再明署薛氏，省体倦及再不复作。此为前次姓名与平行检索漏收的来源，尚不认定独立新患者。'),
6:('explicit_xue','陈国华，内科摘要上121，原作诸症渐愈，后选本诸症悉愈；经云以下后评/论。'),
7:('context_xue','张克明，内科摘要上129与明医杂著二121；本书上十七69匿名节录，疑同一来源。'),
8:('explicit_xue','王以道在上集卷八4已完整；同书重出。'),
9:('explicit_xue','上十五147具张克明名；本段匿名缩短并省肉果，保留来源位置，不拆新病例。'),
10:('third_party_letter','内科摘要上88长洲朱绍自述，后世选本匿名、改第三人称并省三年前问诊及签名；不能将患者自述标薛己自述。'),
12:('other_doctor','吴澄施治，仿薛氏方，非薛己。'),
14:('context_xue','后选本张海言、原内科摘要张汝翰；补中加生姜/姜桂，保留差异。'),
15:('indirect_consultation','内科摘要上34明儒者许梅村转询亲属马生，许往询证，后世匿名改成直接诊治语境，不能推定薛己亲切脉。'),
16:('explicit_xue','女科撮要上15同病程；原著有月经不止、复发连续过程，后选本省略。'),
17:('explicit_xue','内科摘要上81，另张氏医通卷四180；不是三位不同不食患者。'),
18:('context_xue','原校注妇人良方卷22/28及卷21/96「泥用」；此本「宜用」语义改变，不能当薛氏建议清痰降火。'),
19:('explicit_xue','校注妇人良方卷一85作年十七，本选本十六；明确拒从、误服后不救，保留年龄差。'),
21:('explicit_xue','内科摘要下19「腹大脅痛」，此本「腹大腳痛」，不擅改。'),
22:('explicit_xue','外科樞要卷一59，包含后因劳役再次发作，仍同一患者。'),
23:('explicit_xue','內科摘要上80三十餘歲三年，非下一妇两年。'),
24:('context_xue','內科摘要上81，二十餘歲两年，上一案为三十餘歲三年；二者不可合并。'),
25:('explicit_xue','內科摘要上6「麻屬氣盛」，張氏節引「麻屬氣虛」，医学语义相反，另明醫雜著卷四7可对读，不默改。'),
27:('context_xue','承前薛署；内科摘要下52。'),
28:('mixed_case','段首为虫入耳及异物通则，自薛立齋治一男子起才是患者；外科樞要二10为平行。'),
29:('context_xue','外科樞要二11另有梔子清肝散初治，後選本省略。'),
30:('explicit_xue','女科撮要上5原三月余，本月余；保留。'),
31:('context_xue','女科撮要上14原年四十及后复发，后世简为中年，不能漏续病程。'),
32:('explicit_xue','女科撮要上34：两月经行、百余剂康复，本选本缩为两月而愈。'),
33:('context_xue','女科撮要上41乾內錢氏50歲、校注婦人良方一204方健甫内。后世省家属名及年份，第一次与再次崩为同一患者。'),
34:('explicit_xue','校注妇人良方卷17/57与23/111同段文献见证；不计两患者。'),
35:('other_doctor_embedded','痘疹理论后载丹溪治一老人，不是薛氏诊治。'),
37:('explicit_xue','妇人良方卷14/30；后世删患者自行通经丸、昏憒及救治，截成二药愈，须保留原著完整病程。'),
38:('multi_narrative','第一妇与《妇人良方》一204方健甫内后续病程、女科撮要上41对应；第二妇与妇人良方一157王大成内对应。两人并非同一患者。'),
40:('reference_short','星士张东谷仅短提，本书上十三196为全文。'),
41:('explicit_xue','内科摘要下80包含后率其子以师余；本书省地、时与后事。'),
43:('explicit_xue','明医杂著三3、內科摘要下17及HCH-S2-B14-20，三见证。'),
44:('group_or_general','十中二三为群组或泛述，不立患者。'),
45:('editorial_short_quote','慎斋按中短引血崩如湧，可回妇人良方22/79原案：产妇、四剂稍愈后十全大补三十余剂痊；不能把后评截句当全部病程。'),
46:('general_theory','乳癰多因等泛论，无单一患者。'),
47:('mixed_case','前为阴冷通论，后一妇人对应妇人良方8/421，原著两月累计而愈，节录直接作愈。')
}
# fixed prior source no new upload
myla=next(z for z in map(json.loads,open('myla_all_segments_20261222.jsonl')) if z['v']==8 and z['start']==535)
myla['fixed_source']='https://github.com/kanripo/KR3e0075/blob/65c9674c2703f87b676a01e40e089a83c618d048/KR3e0075_008.txt#L535-L537'
myla.update(image_pdf='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-myla-wyg0765-20261222-v1',djvu_page=724,half='upper right half (卷八30a)',attribution='previous unnamed case; preceding case explicit 薛立齋; 不居集 explicit 薛立齋',note='原图确有体倦与再不复作，本书省略；不将其认定净新增。')
def row(d):
 i=d['row'];t=d['text'];role,note=noted.get(i,('explicit_xue','保留完整引案与候选来源；诊治者终审及全库重复关系待主线。'))
 spans=[]
 markers={28:['薛立齋治一男子'],35:['昔丹溪嘗治一老人'],38:['有婦人患崩','又有久患崩'],45:['觀《薛氏醫案》有婦人'],47:['又有婦人陰中寒冷']}
 if i in markers:
  st=[t.index(s) for s in markers[i]]
  for j,x in enumerate(st):
   end=st[j+1] if j+1<len(st) else len(t)
   if i==38 and j==1:end=t.index('若泥痛',x)
   if i==47:end=t.index('八味治血弱',x)
   if i==35:end=t.index('觀此可見',x)
   spans.append(dict(begin=x,end_exclusive=end,text=t[x:end]))
 line=(D/(d['key']+'.html')).read_bytes().decode().splitlines()[d['line']-1]
 node=html.fragment_fromstring(line,create_parent=True)
 assert node.text_content()==t,(i,d['line'])
 rec={'id':f'AUX-LATE-{d["key"]}-{i:03d}','source_url':f'https://jicheng.tw/tcm/book/{d["book"]}/index.html','volume':d['v'],'paragraph':d['i'],'section':d['heading'],'physical_html_line':d['line'],'raw_html_line_sha256':hashlib.sha256(line.encode()).hexdigest(),'passage':t,'role':role,'note':note,'case_spans':spans,'parallel_candidates':[{'title':m['book'],'url':f'https://jicheng.tw/tcm/book/{m["book"]}/index.html','volume':m['v'],'paragraph':m['i'],'match_ratio':m['ratio'],'source_coverage':m['coverage'],'opening':m['text'][:60]} for m in d['matches'] if m['ratio']>=.45]}
 if i==5:rec['earlier_fixed_myla']=myla
 return rec
out=[row(d) for d in R];files=[]
for i in range(0,len(out),16):
 p=O/f'PASSAGES_{i//16+1:02d}.jsonl';p.write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in out[i:i+16]));files.append(dict(file=p.name,records=len(out[i:i+16]),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
m=dict(screen=json.loads((D/'stats.json').read_text()),actual_captured=len(out),roles=Counter(x['role'] for x in out),fulltext_chars=sum(len(x['passage']) for x in out),files=files,not_claim='source records not individual patients or new corpus IDs')
(O/'MANIFEST.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n');print(m)
