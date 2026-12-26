import json,re,html,hashlib
from pathlib import Path
from urllib.parse import quote
def parse(book):
 b=Path(book+'.html').read_bytes();s=b.decode();rows=[];sec='';vol=''
 for m in re.finditer(r'<(div|h[1-6])\b[^>]*data-sec="(p|h[1-6])"[^>]*>(.*?)</\1>',s,re.S):
  t=html.unescape(re.sub(r'<[^>]+>','',m[3])).strip()
  if m[2]=='h1':vol=t
  if m[2]!='p':sec=t;continue
  if t:rows.append({'n':len(rows)+1,'section':sec,'volume':vol,'text':t,'html_line':s.count('\n',0,m.start())+1})
 return rows,dict(book=book,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),url='https://jicheng.tw/tcm/book/'+quote(book)+'/index.html',paragraphs=len(rows),name_hits=sum(bool(re.search(r'薛(?:己|已|巳|立|氏|按|先生|公|新甫|院判|太醫|太医)|立[齋斋]|新甫', x['text'])) for x in rows))
books={b:parse(b) for b in ['齊氏醫案','醫貫','馮氏錦囊秘錄']}
records=[]
def put(book,n,attribution,note,parallel=None,scan=None,span=None,identifier=None):
 rows,meta=books[book];x=rows[n-1];t=x['text'];start,end=(0,len(t)) if span is None else span(t)
 records.append(dict(id=identifier or f'{book}-{n}',book=book,source_url=meta['url'],source_sha256=meta['sha256'],paragraph=n,html_line=x['html_line'],section=x['section'],volume=x['volume'],source_text=t,span_start=start,span_end=end,passage=t[start:end],attribution=attribution,parallel=parallel or [],scan=scan,note=note))
put('齊氏醫案',1036,'明署薛立齋','晚本省辛丑夏、嘉興屠內翰第；印本作一劑及健脾固肺，電子文本相應。',['XJ-NKZY-C-V2-P080-1'],{'file':'SSID-12656665.pdf','page':20,'cols':'右3—7'})
put('齊氏醫案',1037,'承接薛案，非齊氏親診','晚本末次歸脾湯與早內科摘要補中益氣不同；印本實見，不能覆寫早案。',['XJ-NKZY-C-V2-P079-1'],{'file':'SSID-12656665.pdf','page':20,'cols':'右8—10'})
put('齊氏醫案',1038,'承接薛案，非齊氏親診','同十四歲童子；末另起愚謂為齊氏通論，勿併患者。',['XJ-NKZY-C-V2-P078-1'],{'file':'SSID-12656665.pdf','page':20,'cols':'右11—15'})
put('齊氏醫案',1054,'明署薛立齋','原頁印痰中見血、咳嗽，不二旬而愈、後不謹慎瘵症復劇；早本凌雲漢先疥瘡、針膿、瘵症具、晚本又加數十觔與補中益氣三百劑。明確後世大幅改寫病史及藥量，不能增案，不能把晚本初發回填早案。',['XJ-NKZY-C-V2-P063-1','https://zh.wikisource.org/zh-hant/薛氏醫案_(四庫全書本)/卷02'],{'file':'SSID-12656665.pdf','pages':[25,26],'cols':'25左3至左1—26右1；後治驗曾榮慶另案'})
put('齊氏醫案',1,'齊氏自述讀薛書自療','晚作者讀書自療，非薛己親診；非新薛案。')
put('齊氏醫案',904,'齊氏／沿趙獻可敘事，非薛己親診','參考薛氏方例非本人診療；與醫貫302平行。')
put('齊氏醫案',1056,'齊氏治驗，非薛己親診','印本26頁另起治驗；曾榮慶為齊氏所治，不連接上條。',scan={'file':'SSID-12656665.pdf','page':26,'cols':'治驗題起；本輪僅核案首分界'})
put('醫貫',64,'明署請薛立齋診','早明醫雜著具名靳閣老夫人、飲食難進、自汗如水；醫貫匿名化、頗進、如雨；馮氏懶進。兩次復發仍同人。',['XJ08-MYZ-V04-L0238-C06','https://www.shidianguji.com/zh/book/SK1482/chapter/1kgemjsjzsw1f'])
put('醫貫',119,'明署薛立齋','張東谷同案，省時間地點。',['XJ-NKZY-C-V2-P080-1'])
put('醫貫',120,'引案承接','與齊氏1037同，歸脾 in late vs 補中益氣 in CORE。',['XJ-NKZY-C-V2-P079-1'])
put('醫貫',121,'引案承接','同十四歲童子，與晚書齊氏1038及早本對讀；下一段愚謂不是原案病程。',['XJ-NKZY-C-V2-P078-1'])
put('醫貫',280,'丹鉛續錄引王萬里／魏文靖，非薛氏','前句只稱薛論，後例明他醫，不混署。')
put('醫貫',297,'明署薛立齋','此前B06已核原圖，僅回接，不重複新增。',['LATER_CASES_20261222_B06'])
put('醫貫',302,'趙獻可自述，非薛己親診','貴人案稱愚獻、薛氏家藏方；齊氏904平行。')
put('醫貫',328,'考之薛按；末尾患者','已知許函谷；P045與P066同人不同案文位置，晚本症狀及山藥山茱與P066較近。', ['XJ-NKZY-C-V2-P045-1','XJ-NKZY-C-V2-P066-1'],span=lambda t:(t.index('考之薛按'),len(t)))
put('馮氏錦囊秘錄',1598,'明署立齋','靳閣老夫人匿名晚本，懶進與早難進／醫貫頗進有相反意。', ['XJ08-MYZ-V04-L0238-C06','醫貫-64'])
put('馮氏錦囊秘錄',2201,'明署立齋先生','張東谷同案；視之果在、得公一七、翼早皆保留電子原字，不據晚字改早本。',['XJ-NKZY-C-V2-P080-1'])
put('馮氏錦囊秘錄',3218,'丹溪治一老人，非薛己親診','薛氏思想比較不等於薛治；B36既有歸屬衝突的反證之一。')
put('馮氏錦囊秘錄',3528,'立齋曰，第一患者','原頁102–103跨頁；方乾妻錢氏晚匿名省年齡／前復發時間。不可合下久崩案。',['XJ-NKCZ-C-V1-P041-1','https://ctext.org/wiki.pl?chapter=522638&if=en'],{'file':'SSID-12654390.pdf','pages':[102,103],'cols':'102左三欄立齋曰—103右1而愈'},span=lambda t:(t.index('立齋曰'),t.index('又有久患崩者')),identifier='FENG-3528-a')
put('馮氏錦囊秘錄',3528,'承接立齋曰，第二患者','原頁103另起又有久患崩者至而崩愈；早文王天成之內，名姓還原，不併前人；崩且水瀉起一般論。',['XJ08-ZZZS-WYG056-L0874-C9','https://www.cntcm.org/shu/614-9-5.html'],{'file':'SSID-12654390.pdf','page':103,'cols':'右1—4'},span=lambda t:(t.index('又有久患崩者'),t.index('崩且水瀉')),identifier='FENG-3528-b')
put('馮氏錦囊秘錄',3720,'明署立齋，醫案夾於仲景通論與馮評之中','晚本加入用仲景方；較早《校注婦人良方》原文將無故自悲用大棗湯與悲哀煩躁用淡竹茹八珍的兩名孕婦分列。後人用仲景方的增加不能回填後一案，更不能合併兩患者。',['XJ08-MYLA-WYG011-L0838','https://www.shidianguji.com/zh/book/NA06104/chapter/1m7npxlxwmd63','https://ctext.org/wiki.pl?chapter=425998&if=gb'],span=lambda t:(t.index('立齋治'),t.index('故妊娠')))
put('馮氏錦囊秘錄',3737,'立齋曰後獨立患者','經閉八月肚腹漸大，非妊娠八月；早期及主線平行。',['XJ08-XMYLA-WYG032-L0845','https://zh.wikisource.org/zh-hant/女科證治准繩'],span=lambda t:(t.index('一婦經閉'),len(t)))
put('馮氏錦囊秘錄',4369,'馮氏自診，引用薛論','余診及此薛氏之論明分；非薛己親診。')
put('馮氏錦囊秘錄',4400,'馮氏引用薛論後自己友人','張子芳非薛己患者；引用不構成醫者歸屬。')
put('馮氏錦囊秘錄',6499,'後代本草概述，非足夠獨立患者','早前議論為婦人氣血盛無兒飲，泛化；晚本喪子不一定具體個案。保留未定，不計。',['https://jicheng.tw/tcm/book/濟陰綱目_1/index.html'])
Path('cases.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in records)+'\n')
Path('electronic_manifest.json').write_text(json.dumps([m for rs,m in books.values()],ensure_ascii=False,indent=2)+'\n')
print(len(records),sum(len(x['passage']) for x in records),[(m['book'],m['paragraphs'],m['name_hits']) for _,m in books.values()])
