from pathlib import Path
import json,re,hashlib,zipfile
from lxml import html
D=Path('follow-b03');O=D/'delivery'
Z=zipfile.ZipFile('jiyin-b01/zzzs.zip');X=zipfile.ZipFile('later-b02/xu-wyg.zip')
def get(z,v,a,b):
 n=next(x for x in z.namelist() if x.endswith('_'+v+'.txt'));raw=z.read(n);lines=raw.decode().splitlines()
 return {'first_line':a,'last_line':b,'source_raw_lines':'\n'.join(lines[a-1:b]),'file_sha256':hashlib.sha256(raw).hexdigest()}
zzspec=[
 ('068',199,202,'一産婦産後',None,'11b','XJ08-ZZZS-WYG068-B87-W0162-A002','薛條前置L186，個案未重署；另續名醫類案明署薛立齋。'),
 ('070',291,294,'一婦産後四肢',None,'16b','XJ08-ZZZS-WYG070-B87-W0129-A006','此前L283杜氏治張宣徽侍寵，非薛氏條直接承接；較晚俞震署丹溪、魏之琇署薛，歸屬衝突，禁止自動定為薛親診。'),
 ('069',411,414,'一婦人産後血風','産後因虚傷風','23a–23b','XJ08-ZZZS-WYG069-B87-W0363-A004','源文後續治法通論分離；前案薛氏條下，未單獨署名。'),
 ('069',1045,1046,'一婦産後三日',None,'58b','XJ08-ZZZS-WYG069-B87-W0998-A002','未單獨署醫者；前文薛氏長段，仍待主線裁定。'),
 ('069',1145,1146,'一婦産後惡露',None,'64a','XJ08-ZZZS-WYG069-B87-W1094-A004','前案明署吳茭山，本案未重署；不應納入薛親診。'),
 ('069',1147,1148,'又一婦産後','　一少婦','64a','XJ08-ZZZS-WYG069-B87-W1094-A005','前案明署吳茭山，本案未重署；另下一少婦診案不得合併。')
]
B=[]
for v,a,b,st,en,leaf,id,note in zzspec:
 q=get(Z,v,a,b);s=q['source_raw_lines'];i=s.index(st);j=s.index(en,i) if en else len(s)
 B.append(dict(q,anchor_id=id,source_url=f'https://github.com/kanripo/KR3e0078/blob/1c2e07fc6926d414b27425a2edc3865776cfc3a4/KR3e0078_{v}.txt#L{a}-L{b}',leaf=leaf,start_offset=i,end_offset=j,case_source_verbatim=s[i:j],role_review=note,status='existing_B87_anchor_text_span_missing_in_checked_B87_delivery',license='CC BY-SA 4.0'))
def dump(name,a):(O/name).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in a))
dump('B87_FULLTEXT_BRIDGE.jsonl',B)
M=[]
for x in map(json.loads,open('myla_all_segments_20261222.jsonl')):
 if x['v']==11 and x['start'] in [1367,1371,1374,1381,1383,1385,1387,1389]:
  q=dict(x,source_url=f'https://github.com/kanripo/KR3e0075/blob/65c9674c2703f87b676a01e40e089a83c618d048/KR3e0075_011.txt#L{x["start"]}-L{x["end"]}',image={'release':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-myla-wyg0765-20261222-v1','djvu_page':876,'printed_page':871,'panel':'upper' if x['start'] in [1367,1371] else ('upper-lower' if x['start']==1374 else 'lower')},role='官修抄本個案各自另起，未明署醫者；前一案吳茭山，不得逕稱薛己親診')
  M.append(q)
dump('MYLA_11_POSTPARTUM_GROUP.jsonl',M)
# direct public domain scan transcriptions. Source readings preserved; body only (not modern OCR).
D1=[
 {'id':'ZZDH-CADAL02055082-089-A','volume':'醫學近編卷十一·嘔吐醫按','image_pages':[87,88,89],'body_page':89,'raw_image_transcription':'治一婦苦於生育孕及三月以面粉燒酒調服墮胎胎去下血不止嘔吐湯藥不納六脉細小欲絶作毒藥傷胃氣胃虚不能司納以人參二錢甘草五分水煎徐徐與服嘔止用八珍湯調理而安','role':'87幅薛立齋治一婦起，88–89幅未重署，為連續列案；前案結尾與此案分離。'},
 {'id':'ZZDH-CADAL02055082-089-B','volume':'醫學近編卷十一·嘔吐醫按','image_pages':[87,88,89],'body_page':89,'raw_image_transcription':'又治一孕婦用前藥患前症腹胸飽滿嘔吐不止用菉豆甘草湯飲之而安','role':'另起又治一孕婦，非前婦復發；重編本胸腹 vs 患前症腹胸。'}
]
for x in D1:x.update(source_url='https://commons.wikimedia.org/wiki/File:CADAL02055082_證治大還六種（十）.djvu',source_sha256='0fa0f93b14f8bcb721929ec3abf8df85688b9b9fb73a2e4303571ead567391d2',source_release='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-zzdh-cadal02055082-20261222-v1',archive_status='pending_remote_acceptance',transcription_status='original_scan_reading_first_pass_not_critical_edition')
dump('ZZDH_ORIGINAL_CASES.jsonl',D1)
# Compare original historical WYG text with source coordinates, not modern copyrighted edition.
xu=[]
for i,v,a,b in [(294,'032',684,687),(295,'032',688,689),(296,'032',690,693),(307,'034',193,197),(308,'034',245,247),(310,'034',390,394)]:
 q=get(X,v,a,b);q.update(modern_locator_id=f'XU-JC-{i:03d}',source_url=f'https://github.com/kanripo/KR3e0096/blob/c2a5a840685320b3d36dd5d5fb31722e736912ed/KR3e0096_{v}.txt#L{a}-L{b}')
 xu.append(q)
dump('XUMYLA_REFERENCE_SPANS.jsonl',xu)
jy=[]
for f,keys in [('jiyin-b01/v0.html',{('卷之十一',10),('卷之十一',11),('卷之十一',12),('卷之十一',13),('卷之十三',321),('卷之十三',322),('卷之十三',323),('卷之十三',324),('卷之十三',325),('卷之十三',326)}),('an.html',{('卷九',145),('卷九',217),('卷九',218)})]:
 v='';i=0
 for e in html.parse(f).xpath('//main')[0]:
  d=e.get('data-sec');t=e.text_content()
  if d=='h1':v=t;i=0
  elif d=='p':
   i+=1
   if (v,i) in keys:jy.append(dict(book='濟陰綱目' if f.endswith('v0.html') else '古今醫案按',volume=v,paragraph=i,source_line=e.sourceline,source_text=t,source_url='https://jicheng.tw/tcm/book/'+('濟陰綱目' if f.endswith('v0.html') else '古今醫案按')+'/index.html',source_file_sha256=hashlib.sha256(Path(f).read_bytes()).hexdigest()))
dump('JY_GJYA_CONTEXT.jsonl',jy)
s=Path('follow-b03/shidian-3.html').read_text();pp=[m[1] for m in re.finditer(r'<p class="i4upjN9E">(.*?)</p>',s) if '如豬肚' in m[1] or '苦於生育' in m[1]]
assert len(pp)==2
# Only locator and ancient case summary; page OCR might contain errors and is not independently transcribed from scan.
(O/'SHIDIAN_WITNESS.json').write_text(json.dumps({'source_url':'https://www.shidianguji.com/zh/book/NA06122/chapter/1m3rhh77wdmor','downloaded_html_sha256':hashlib.sha256(s.encode()).hexdigest(),'chapter':'濟陰近編卷三','source_edition':'清康熙貞白堂刊本，陳治','paragraphs':[{'topic':'子宮不收','source_page_id':'7641929794838085678','line_ids':[653,654,655,656],'sha256_of_visible_paragraph':hashlib.sha256(pp[1].encode()).hexdigest(),'result':'前文明署薛立齋云；病例敘事與續名醫類案卷34一致，另有着半邊、徐徐推入等字，剛臥疑OCR誤，未回原頁前不據以改字。'},{'topic':'小產','sha256_of_visible_paragraph':hashlib.sha256(pp[0].encode()).hexdigest(),'result':'同一墮胎後出血嘔吐病例的節錄，省麵粉等前史，獨參湯與卷十一人參甘草的差異需保留，不計獨立新患者。'}],'rights_note':'電子識別全文不轉載，保留原著古本已交四庫全文及公開頁面定位。'},ensure_ascii=False,indent=2)+'\n')
print(len(B),len(M),len(D1),len(xu),len(jy))
