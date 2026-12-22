import json,hashlib,zipfile,re
from pathlib import Path
from lxml import html
from urllib.parse import quote
from collections import Counter
D=Path('follow-b05'); O=D/'delivery';O.mkdir(exist_ok=True)
R=list(map(json.loads,open(D/'fullreview.jsonl')))
Z=zipfile.ZipFile('follow-b04/xue-wyg.zip')
F={f[-7:-4]:Z.read(f) for f in Z.namelist() if re.search(r'_\d{3}\.txt$',f)}
SHA='051f31b57f1d75235813ede19ab715293d124598'
def block(v,a,b):
 lines=F[v].decode().splitlines(); raw='\n'.join(lines[a-1:b])+'\n'
 assert raw.splitlines()==lines[a-1:b]
 return dict(volume=v,lines=[a,b],raw=raw,source_file_sha256=hashlib.sha256(F[v]).hexdigest(),source_url=f'https://github.com/kanripo/KR3e0070/blob/{SHA}/KR3e0070_{v}.txt#L{a}-L{b}',license='CC BY-SA 4.0')
# exact whole narratives (not automated hit windows)
bridges={
11:([('003',83,85),('030',181,184)],'眉批混合引薛與其他醫論；兩名婦人分列，第二案早本夫久出經商。'),
0:([('044',22,26)],'身腹作痛、脇痛、二三四劑等原書細節被節略。'),
1:([('044',27,29)],'前案另人，保持分界。'),
2:([('043',139,143)],'關無穴為轉錄疑誤，四庫關元穴。'),
3:([('004',319,321),('004',323,329)],'薛氏兩名產婦；夷堅志杜壬、敘述者之妻另兩人，不歸薛。'),
4:([('042',206,211)],'同一患者兩度復發，不分三案。'),
5:([('043',174,176)],'自汗昏憒、聞響，獨立於下段。'),
6:([('043',177,180)],'治驗止於二劑而愈，後泛論另層。'),
7:([('046',186,189),('046',190,192)],'兩產婦；首案四庫人參炮黑薑，晚本六君，不能默合。'),
8:([('046',135,136)],'早期平行文本。'),
12:([('026',716,727)],'匿名有婦最接近方健甫內多年復發案的末段；保留較早具名全文。'),

14:([('039',114,118)],'王天成之內，晚本省姓名、二便不通，非另人。'),
16:([('038',105,113)],'晚本經閉入月，四庫八月；晚本省誤服通經丸後危重及救治，勿按簡本逍遙歸脾即愈。'),
17:([('004',261,263)],'後一般論述不可併作另一患者轉歸。'),
18:([('044',301,311)],'早本具完整誤治與轉歸。'),
19:([('026',716,727),('026',568,572)],'兩婦：方健甫內病史末段與王大成內，晚本均省姓名。第一案可能平行，第二案直接。'),
11:([('003',83,85),('030',181,184)],'眉批混合引薛與其他醫論；兩名婦人分列，第二案早本夫久出經商。'),
20:([('046',53,55)],'三年用藥為同一患者病史。'),
21:([('044',301,311)],'原書另有師誤治和最終轉歸。'),
22:([('004',261,263)],'後段醫理另層；原書264起是另一患者。'),
23:([('026',716,727),('026',568,572)],'同卷兩具名早期平行，第一案可能平行；勿將兩例合一。'),
24:([('046',53,55)],'箋疏曰用/數刻，另一底本日用/數劑；四庫日用/數劑。'),
25:([('041',41,46),('004',170,175)],'穩婆轉述，女死亡與後御史室母子死亡是先後不同經歷；不是薛親診。'),
26:([('001',597,600)],'僅老人乳酒段為薛氏來源，前後其他醫者各案不歸薛。'),
31:([('039',81,84)],'地官胡成甫之內；晚本省具名。'),
34:([('039',81,84)],'同一早期具名，利／痢等異文。'),
35:([('004',261,263)],'患者與後醫理、箋疏195區分。'),
38:([('036',708,713)],'晚書省先試人參養胃湯後脹益甚；前後同一患者。'),
39:([('039',414,417)],'慎齋評述與附薛案分開。'),
11:([('003',83,85),('030',181,184)],'眉批混合引薛與其他醫論；兩名婦人分列，第二案早本夫久出經商。'),
40:([('039',442,443)],'早期只記淡竹茹湯佐八珍；後書引仲景方不可默補入薛氏實治。'),
41:([('046',186,189)],'慎齋實際引述，六君子加黑薑與較早人參炮黑薑不同。'),
43:([('021',615,621)],'晚書只引用醫理，較早明有患者及不信補脾後吐膿死亡，勿錄作單純成功治療。')
}
other={13:'薛氏只為前段理法；有孕婦暴渴是《大全》明署耿隅。不得歸薛。',9:'丹溪兩名患者，薛氏段為小產通論。',10:'褚侍中醫論，無個體病例。',27:'鮑錄飲敘事明記乾隆甲戌（1754），薛氏不可能是明代薛己；後段葛鏞兩小兒非薛。',28:'張三錫《醫學六要》匿名眉評，另有周公望、陳月坡及敘述者之女；薛氏僅理法引用。',29:'薛云胎死處置為歷史論述，吳鞠通等具名個案不歸薛。',32:'宋郭氏自述，非薛己詳見獨立原圖證據。',37:'宋郭氏自述，箋疏誤署薛；產十日與另外兩本七日不同，未改底本。',36:'此為箋疏者對前薛案的評論，不能另立病例。',42:'丹溪及立齋合評，四種陰脫描述不分配作者或當四個新薛案。',15:'眉批只有治一婦短引，患者詳情未足；待本源。',30:'嚴氏濟生方冬葵子散後已完整記載；醫方類聚亦見。宋代舊案，不因後來薛署而算親診。',33:'同沈氏上227，宋代濟生方舊案。'}
out=[]
for i,r in enumerate(R):
 key=r['key'];src=(D/(key+'.html')).read_bytes();nodes=html.fromstring(src).xpath('//main')[0];v='卷首';c=Counter();verified=False
 for e in nodes:
  if e.get('data-sec')=='h1':v=e.text_content()
  if e.get('data-sec')=='p':
   c[v]+=1
   if v==r['v'] and c[v]==r['i']:
    assert e.text_content()==r['t'] and e.sourceline==r['line'];verified=True;break
 assert verified
 base=dict(id=f'LC-B05-{i+1:03}',book=r['book'],volume=r['v'],paragraph=r['i'],heading=r['h'],html_line=r['line'],source_url='https://jicheng.tw/tcm/book/'+quote(r['book'])+'/index.html',original_text=r['t'],source_sha256=hashlib.sha256(src).hexdigest(),text_sha256=hashlib.sha256(r['t'].encode()).hexdigest(),license='中醫笈成公有領域古籍編輯CC0；https://jicheng.tw/tcm/copyright.html',image_status='電子全文，非逐字原圖終校')
 if i in bridges:
  bs,note=bridges[i];base.update(early_originals=[block(*x) for x in bs],review=note,status='EARLY_PARALLEL_WITH_ROLE_OR_TEXT_DIFFERENCE')
 else:
  assert i in other
  base.update(early_originals=[],review=other[i],status='EXCLUDE_PERSONAL_CASE' if i in [9,10,13,27,28,29,30,32,33,36,37,42] else 'EARLY_SOURCE_UNLOCATED')
 out.append(base)
(O/'SOURCE_PARAGRAPHS.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
(O/'SOURCES.json').write_text((D/'meta.json').read_text())
print(len(out),sum(len(x['original_text']) for x in out),sum(bool(x['early_originals']) for x in out),sum(len(x['early_originals']) for x in out),Counter(x['status'] for x in out))
