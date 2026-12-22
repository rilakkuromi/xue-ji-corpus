import json,re,collections,hashlib
from pathlib import Path
from lxml import html
from urllib.parse import quote
D=Path('follow-b09/late')
stats=json.loads((D/'stats.json').read_text())
books={}
for k,info in stats.items():
 b=(D/(k+'.html')).read_bytes();m=html.fromstring(b).xpath('//main')[0];v='卷首';h={};n=collections.Counter()
 for e in m:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={}
  elif d in ('h2','h3','h4'):h={a:b for a,b in h.items() if a<d};h[d]=s
  elif d=='p':
   n[v]+=1;books[k,v,n[v]]=dict(book=info['book'],volume=v,heading='/'.join(h.values()),para=n[v],html_line=e.sourceline,source_paragraph=s,source_url='https://jicheng.tw/tcm/book/'+quote(info['book'])+'/index.html',html_sha256=info['sha256'])
def v(k,prefix):
 return next(x[1] for x in books if x[0]==k and x[1].startswith(prefix))
R=[];seen=set()
def take(k,vol,a,b=None,why='',marker=None):
 if not b:b=a
 V=v(k,vol)
 for i in range(a,b+1):
  key=(k,V,i)
  assert key not in seen,key
  seen.add(key)
  row=books[key]
  R.append(dict(id=f'XJ08-AUX-LATE-B09-{len(R)+1:03}',**row,attribution_evidence=why,marker_paragraph=books[k,V,marker]['source_paragraph'] if marker else None,marker_number=marker,source_offset_start=0,source_offset_end_exclusive=len(row['source_paragraph']),status='source_paragraph_collected_not_final_case_segmentation'))
# Fixed range boundaries were read from rendered source paragraph list, preserve explicit trailing group
for a,b,why,marker in [
(82,82,'明署立齋；王德之',82),(91,96,'灸法立齋引論後患者組，以薛按結尾；93雙患者，96自述',96),(97,97,'史氏引證、瘍醫常器之，隔離非薛',97),
(108,108,'薛按曰，四明屠壽卿',108),(110,110,'薛按結尾',110),(113,119,'立齋圍藥論下連續患者、119薛按；116含兩段待切',119),
(128,128,'立齋引經及患者敘事混段，須核原文',128),(129,129,'羅氏衛生寶鑑；隔離非薛',129),
(132,134,'陽氣脫陷兩患者及另婦；133、134各薛按',133),(135,139,'135明「下俱薛按」起連續五段',135),
(152,154,'生肌收口章患者組，末薛按；153雙患者',154),(158,161,'槐花酒連續四患者，末薛按',161),
(163,165,'忍冬酒患者，未見獨立署名，需早源',None),(170,170,'新按，景岳長男，隔離',170),(171,171,'薛按結尾',171),(181,182,'兩患者，末薛按',182),(184,185,'兩患者，末薛按',185),
(195,197,'劉貴、王時亨、顧浩室人；196及197薛按',197),(204,204,'薛按結尾',204),(206,206,'薛按結尾',206),(216,217,'兩患者末薛按',217)]:
 take('jy','卷之四十六',a,b,why,marker)
for a,b,why,marker in [
(10,14,'發背患者組，末薛按',14),(15,15,'新按，景岳長男定位非獨立案',15),
(21,27,'腦疽七患者組末薛按',27),(29,29,'愚按內嵌患者，末薛按；聲部衝突需早源',29),
(42,45,'瘰癧四患者段，俱薛按',45),(51,52,'疔瘡患者兩段，末薛按',52),
(56,56,'羅謙甫記先師疫病，隔離非薛',56),(59,60,'時毒兩患者，末薛按',60),(67,74,'肺癰肺痿八患者，末薛按',74),
(79,83,'乳癰五患者，俱薛按',83),(84,85,'乳巖兩患者，末薛按',85),
(88,89,'腹癰兩患者，末薛按',89),(93,96,'腸癰患者四段，末薛按',96),(101,106,'附骨疽六患者段，末薛按',106),
(107,109,'附骨疽另三患者，末薛按；聲部須原始對讀',109),(114,118,'臀癰五患者，末薛按',118),(121,130,'流注十患者，末薛按',130),
(134,136,'鶴膝風三患者，末薛按',136),(139,139,'余自述處治，需區分景岳',139),
(141,144,'下疳組，俱薛按；141三患者共享結語',144),(155,163,'便毒九段、161多患者，末俱薛按',163),
(172,180,'楊梅瘡九段，末俱薛按',180),(183,187,'囊癰五患者，末俱薛按',187),(191,194,'懸癰四患者，末俱薛按',194),
(198,199,'脫疽兩患者，末俱薛按',199),(201,205,'腳發五患者，末俱薛按',205),(207,211,'足跟瘡五患者，末俱薛按',211),
(213,213,'薛循齋是患者、薛按結尾',213),(216,217,'臁瘡兩患者，末薛按',217),(220,222,'赤白遊風三患者，俱薛按',222),
(224,227,'翻花瘡四段，俱薛按',227),(231,234,'痔漏四段，俱薛按',234),(235,237,'臟毒下血三段，俱薛按',237),
(244,244,'跌傷內含居庸群體事件，保留一般方法與實際群體事件，非逐人',244),(246,247,'杖瘡兩段，末薛按',247),
(251,252,'破傷風兩段，末薛按',252),(255,256,'類破傷風兩段，末薛按',256),(261,266,'斑疹六段，俱薛按',266),
(267,270,'丹毒四段，俱薛按',270),(273,275,'景岳新按及刺灸見聞，非薛親診待隔離',273),(276,278,'薛氏按起三個患者段',276),(280,280,'疣多患者段，俱薛按',280)]:
 take('jy','卷之四十七',a,b,why,marker)
for vol,a,b,why in [
('卷之十六',61,63,'立齋治及又治三患者附按'),('卷之二十八',64,64,'明署薛立齋，含婦與小兒多患者'),('卷之三十二',30,30,'明署薛氏，含兩及以上患者'),('卷之三十九',7,7,'立齋醫按所載穩婆轉述，勿定親診'),('卷之四十一',10,10,'薛氏治小兒，早書先愈異文待對讀'),('卷之四十一',32,34,'薛氏治兒、又一兒、數小兒聚合')]:
 take('jy',vol,a,b,why,a)
take('bencao','卷之三',270,270,'明署薛立齋，兩患者分開；名下亦含他醫施治')
take('feng','雜症大小合參卷八',52,52,'立齋視之，明署但需核原書')
take('feng','女科精要卷十六',83,83,'立齋曰，二婦及一般論，需分界')
take('feng','女科精要卷十七',122,122,'立齋曰，通論與婦人病例混段')
# Retain exact content, IDs are source anchors only.
assert all(r['source_paragraph']==books[(next(k for k,i in stats.items() if i['book']==r['book']),r['volume'],r['para'])]['source_paragraph'] for r in R)
(D/'selected.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in R))
print(len(R),sum(len(r['source_paragraph']) for r in R),collections.Counter(r['book'] for r in R))
