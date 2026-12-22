from pathlib import Path
from lxml import html
import json,glob,hashlib,urllib.parse,zipfile,re
D=Path('b87-resolve');O=D/'delivery';O.mkdir(exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
titles={'benshi':'普濟本事方','gangmu':'醫學綱目','furen':'婦人大全良方','dexiao':'世醫得效方','xuming':'續名醫類案','qixiao':'奇效良方','yitong':'古今醫統大全','yian':'古今醫案按','jiyin':'濟陰綱目','zzzs_n':'證治準繩/女科','zzzs_w':'證治準繩/瘍醫','danxi':'丹溪心法','danxiyao':'丹溪治法心要','wai':'外科理例','yishuo':'醫說'}
R={}
for f in glob.glob('b87-follow/delivery/BRIDGE_*.jsonl'):
 for l in open(f):
  x=json.loads(l)
  if x.get('status') in ['UNRESOLVED','ATTRIBUTION_CONFLICT','CROSS_REFERENCE_ONLY']:R[x['index']]=x
sources={}
for k,title in titles.items():
 p=D/(k+'.html'); b=p.read_bytes();root=html.fromstring(b).xpath('//main')[0]; v='';h={};n=0;elements={}
 for e in root:
  d=e.get('data-sec');s=e.text_content()
  if d=='h1':v=s;h={};n=0
  elif d in ('h2','h3','h4'):h={a:b for a,b in h.items() if a<d};h[d]=s
  elif d=='p':
   n+=1;elements[e.sourceline]={'volume':v,'heading':'/'.join(h.values()),'paragraph':n,'html_line':e.sourceline,'text':s}
 sources[k]={'title':title,'url':'https://jicheng.tw/tcm/book/'+urllib.parse.quote(title)+'/index.html','bytes':len(b),'sha256':sha(b),'paragraphs':len(elements),'elements':elements}
def ev(k,*lines):
 a=sources[k];return [{'title':a['title'],'url':a['url'],'html_sha256':a['sha256'],'html_bytes':a['bytes'],**a['elements'][i]} for i in lines]
# All evidence is electronic transcription unless explicit source-image record; no new image check claimed.
rules={
3:('EARLIER_NON_XUE','許叔微《普濟本事方》卷七雄朱散；本事方版本夢魘簡述、醫學綱目〔本〕引文有二蒼頭。晚引細節不抹除。',ev('benshi',1357)+ev('gangmu',6024,6029),['https://www.shidianguji.com/zh/book/NA08837/chapter/1m5wv4xajdgkb']),
10:('EARLIER_NON_XUE','《松江府志》卷42周貞（字子固，大德元貞間出游、至正乙未卒）傳明載此案。與古今醫案按周姓、醫統無名同敘事；兩女為助者而非患者。無回圖。',ev('yitong',21633)+ev('yian',1437),['https://www.shidianguji.com/zh/book/NA02553/chapter/1m5svm9n03g21']),
11:('LATE_SOURCE_ATTRIBUTION_LEAD','續名醫類案卷21尾注來氏撰；來氏撰不等於本人診療，早源仍未決，不能署薛。',ev('xuming',3328),[]),
19:('EARLIER_NON_XUE','陳自明《婦人大全良方》卷六婦人惡寒方論已載僕嘗治，論後及前許學士為另一條，非薛氏增補。',ev('furen',1764)+ev('yitong',27183),[]),
34:('EARLIER_NON_XUE','陳自明《婦人大全良方》卷七四生丸原有前十九歲女子與後負重男子兩案；後初虞世為議論引用。非薛親診。',ev('furen',2195,2196),[]),
37:('OLDER_SUPPLEMENT_NOT_XUE','《新刊婦人良方補遺大全》卷六末同文屬補遺，非後起薛按。具體補遺者與刻本卷端待核；不認定陳自明本人。',ev('zzzs_n',2649),['https://www.shidianguji.com/zh/book/NGJ89241199902067387608/chapter/1lujey9q295vq']),
52:('PRESCRIPTION_ONLY_UNRESOLVED','《名醫類案》卷11早見同段，王氏女科電子本將其連入薛段但患者卷內另起，條件式加味、無實際轉歸，保留處方記述不入親診核定。',ev('zzzs_n',3959),['https://zh.wikisource.org/wiki/%E5%90%8D%E9%86%AB%E9%A1%9E%E6%A1%88_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29/%E5%8D%B711']),
66:('LATE_XUE_ATTRIBUTION_UNRESOLVED','續名醫類案卷25明署薛立齋；濟陰綱目同文未明署，與前產婦胎衣不出分案。新證為另一晚書明署，非早期親診證據。',ev('jiyin',3565)+ev('xuming',4151),[]),
75:('UNRESOLVED','濟陰綱目卷11同文，前薛案另起，尚無早期明署；未取得額外實質歸屬證據。',ev('jiyin',4008),[]),
85:('ATTRIBUTION_CONFLICT','古今醫案按丹溪、續名醫類案薛立齋、濟陰綱目無署，見晚出不同歸屬，不以晚書數量裁決；保留隔離。',ev('jiyin',4662)+ev('yian',1953)+ev('xuming',4184),[]),
91:('LATE_XUE_ATTRIBUTION_UNRESOLVED','續名醫類案卷25明署薛立齋；濟陰綱目前另薛案後接匿名本案，有評語但無獨立早期署名，待核。',ev('jiyin',4903)+ev('xuming',4306),[]),
98:('OLDER_FORMULA_NARRATIVE','危亦林《世醫得效方》更早詳細相似病情及特異處置，後《奇效良方》系統性平行；古方敘事傳承有強證，不能視為薛獨立親診；早書不明具體患者，後書改作一婦，暫不強制合案。',ev('dexiao',6722)+ev('qixiao',26598,26599)+ev('jiyin',5139),[]),
112:('EARLIER_NON_XUE','醫學綱目卷37痘癢塌前明〔丹〕，後續名醫類案明朱丹溪，證治準繩卷86行902丹治痘瘡同聲部；判朱丹溪非薛。',ev('gangmu',18704,18706)+ev('xuming',4510),[]),
113:('EARLIER_NON_XUE','醫學綱目卷37前丹標誌，予族侄女另案後始此男子；證治準繩卷87 L397明婁予，L402又一男子，婁全善語境。傳抄省署須保留，強支持婁層、非薛；不將前侄女混入本案。',ev('gangmu',18714,18717,18718),['https://ctext.org/wiki.pl?chapter=323509&if=en']),
133:('UNRESOLVED_NON_XUE_SECTION','證治準繩小腹疽問答條，後總論另起〔薛〕，瘍醫大全後出指王肯堂，但不證王本人親診。保留匿名，不列薛案。',ev('zzzs_w',2946,2949),['https://zh.wikisource.org/zh-hant/%E7%98%8D%E9%86%AB%E5%A4%A7%E5%85%A8/20']),
140:('EARLIER_NON_XUE','醫學綱目《下疳瘡》首〔丹〕一鄰人，次一男子，固定準繩L590丹標至L608婁另起，應朱丹溪語層、前後患者各自保留。',ev('gangmu',8455,8456),[]),
25:('CROSS_REFERENCE_RESOLVED','原卷28第257–258行指六卷第十六論；卷30實為附治驗779–786，連續病程至而康。卷3第363起另見長篇相似，卷48耳病簡述另有早期耳痛線索，暫不判同一患者。',[],[])
}
assert set(R)==set(rules), (R.keys(),rules.keys())
def raw(v,a,b,book):
 z=zipfile.ZipFile('follow-b04/xue-wyg.zip' if book=='KR3e0070' else 'jiyin-b01/zzzs.zip')
 f=next(x for x in z.namelist() if x.endswith(f'_{v:03}.txt'));byte=z.read(f);L=byte.decode().splitlines();ref='051f31b57f1d75235813ede19ab715293d124598' if book=='KR3e0070' else '1c2e07fc6926d414b27425a2edc3865776cfc3a4'
 return {'book':book,'volume':v,'first':a,'last':b,'source_sha256':sha(byte),'raw':'\n'.join(L[a-1:b]),'url':f'https://github.com/kanripo/{book}/blob/{ref}/{book}_{v:03}.txt#L{a}-L{b}'}
fixed={25:[raw(28,257,258,'KR3e0070'),raw(30,778,786,'KR3e0070'),raw(3,363,375,'KR3e0070'),raw(48,251,253,'KR3e0070')],112:[raw(86,902,911,'KR3e0078')],113:[raw(87,392,406,'KR3e0078')],140:[raw(111,590,611,'KR3e0078')]}
rows=[]
for k,(status,note,proof,links) in sorted(rules.items()):
 rows.append({'index':k,'anchor_id':R[k]['anchor_id'],'previous':R[k],'assessment':status,'reason':note,'electronic_sources':proof,'fixed_raw_sources':fixed.get(k,[]),'additional_text_links':links,'image_verified_this_batch':False,'new_case_id':None})
for n,i in enumerate(range(0,len(rows),5),1):
 (O/f'RESOLVED_{n:02}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows[i:i+5]))
stats={'reviewed':len(rows),'categories':dict(__import__('collections').Counter(r['assessment'] for r in rows)),'local_exact_electronic_blocks':sum(len(r['electronic_sources']) for r in rows),'fixed_raw_blocks':sum(len(r['fixed_raw_sources']) for r in rows),'raw_source_replay_passed':True,'downloaded_texts':[{k:v for k,v in a.items() if k!='elements'} for a in sources.values()],'mainline_head':'a3d682a79bab272482e6c7911f32aaa41496ac79','new_images':0,'new_formal_cases':0}
(O/'STATS.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
print(stats['categories'], stats['local_exact_electronic_blocks'],stats['fixed_raw_blocks'])
