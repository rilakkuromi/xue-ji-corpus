import json,hashlib,re
from pathlib import Path
from lxml import html
def load(f):return [json.loads(l) for l in Path(f).read_text().splitlines() if l]
def write(f,r):Path('handoff',f).write_text(json.dumps(r,ensure_ascii=False,indent=2))
def jsonl(f,r):Path('handoff',f).write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in r))
def hashf(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
m=json.load(open('WYG-manifest.json'))
ww={}
for x in m:
 n=x['volume'];p=html.parse(f'WYG-{n}.html').xpath('//div[@class="poem"]/p')[0]
 for im in p.xpath('.//img'):im.tail=im.get('alt','')+(im.tail or '')
 ww[n]=p.text_content().splitlines()
def wyg(n,i):return {'work':'四庫全書薛氏醫案','volume':n,'line_index_zero_based':i,'source_url':next(x['url'] for x in m if x['volume']==n),'sha256':next(x['sha256'] for x in m if x['volume']==n),'text':ww[n][i].strip()}
r={x['source_record_id']:x for x in load('records.jsonl')};new=load('novel_records.jsonl');recon=load('reconciliation.jsonl');ri={x['source_record_id']:x for x in recon}
by={e.sourceline:e.text_content() for e in html.parse('../xj08-gong-b02/by.html').xpath('//main/*[@data-sec="p"]')}
z=html.parse('ZZZS79.html').xpath('//div[@class="poem"]/p')[0].text_content().splitlines()
def earlyby(l):return {'work':'保嬰撮要','html_line':l,'source_url':'https://jicheng.tw/tcm/book/保嬰撮要/index.html','sha256':hashf('../xj08-gong-b02/by.html'),'text':by[l]}
fix={
'GJTS-453-221':('早四庫卷50 line79薛按末有完整患者；晚電子失署層，須保留編校關係，非新患者。',[wyg(50,79)]),
'GJTS-453-222':('早四庫卷50 line80, 早文異攻散、晚異功散；原文保留。',[wyg(50,80)]),
'GJTS-453-223':('早四庫卷50 line51完整薛按治驗，與line84另一三歲患兒的平行段各列；鼻準與年齡差不能偷補。',[wyg(50,51),wyg(50,84)]),
'GJTS-457-113':('B22已回國圖家居醫錄第1冊11L，原印愚治沈氏子、卷端薛鎧校註；這不是新患者。', [wyg(50,21)]),
'GJTS-457-118':('四庫卷51 line15四君，早保嬰L2035六君及吐乳；保留用方差，不視晚本為唯一標準。',[wyg(51,15),earlyby(2035)]),
'GJTS-459-335':('與462-439（已B34-GJTSJC-ART462-P359）為晚書兩來源位置，早卷52 line40恢復齒齦漸愈及其後治療而痊；早保嬰L1476更有三月餘。不可再計獨立患者。',[wyg(52,40),earlyby(1476)]),
'GJTS-460-352':('早四庫卷52 line33完整同文；晚題保嬰金鏡錄承前，不是薛鎧或薛己親診證據。',[wyg(52,33)]),
'GJTS-470-300':('原電子在升字斷尾。早保嬰L2303恢復升麻寒熱愈；下一段301從反服起，早L2304明另起十五歲小兒瘧後發熱吐痰，不能接前患兒。原段不強補；兩個早本完整段各列。',[earlyby(2303),earlyby(2304)]),
'GJTS-471-174':('B16 MACHINE 舊paragraph140只收續段盜汗久不愈；本輪恢復前半葉的年齡十二、形氣、面部色，早四庫卷52 line47完整。兩段為一患者。',[wyg(52,47),earlyby(3014)]),
'GJTS-471-177':('晚電子「飲食甚，少睡而露睛」可能錯斷，早四庫卷52 line49無標點「飲食甚少睡而露睛」，當回圖及上下文校定，暫保留兩讀。',[wyg(52,49)]),
'GJTS-472-359':('晚《薛氏醫案》承前署名可誤導，其短見證453-166明署竇漢卿瘡瘍全書；實物CADAL02093484第70幅（版心卷十二，冊標十一）確見七歲聞雷昏倒不知人事、以人參歸身麥冬少入五味盡一斤後聞雷自若。重校本非宋原刻；僅證另一文本傳承，不能證為薛己親診。',[{'asset_id':944355349,'page':70,'source_image_text':'一小兒七歲聞雷則昏倒不知人事以人參歸身麥冬少入五味盡一斤後聞雷自若','source_url':'https://commons.wikimedia.org/wiki/File:CADAL02093484_%E9%87%8D%E6%A0%A1%E5%AE%8B%E7%AB%87%E5%A4%AA%E5%B8%AB%E7%98%A1%E7%98%8D%E7%B6%93%E9%A9%97%E5%85%A8%E6%9B%B8%EF%BC%88%E5%8D%81%E4%B8%80%EF%BC%89.djvu','sha256':hashf('CADAL02093484.djvu')}]),
'GJTS-478-124':('四庫《證治準繩》卷79 line367保留紹興庚午（1150）、無為宰方梓字楚材及衛提轄宜人鄰女二案，宋代時點排除薛己親診；不進薛候選。', [{'work':'四庫證治準繩','volume':79,'line_index_zero_based':367,'text':z[367].strip(),'source_url':'https://zh.wikisource.org/w/index.php?title=%E8%AD%89%E6%B2%BB%E6%BA%96%E7%B9%A9_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7079&oldid=792920','sha256':hashf('ZZZS79.html')}])}
for x in new:
 key=x['source_record_id'];x['review_notes'],x['verified_earlier_witnesses']=fix[key]
 if key=='GJTS-478-124':x['status']='other_source_excluded_from_xue_personal_cases'
 if key=='GJTS-470-300':x['status']='late_truncated_full_early_text_attached'
 if key=='GJTS-471-174':x['status']='old_tail_extended_with_missing_opening'
 n=x['volume'];t=html.parse(f'GJTS-{n}.html').xpath('//div[contains(@class,"mw-parser-output")]')[0].xpath('.//h2|.//h3|.//h4|.//p')[x['html_dom_index']]
 x['source_pages']=[p.get('data-page-name') for p in t.xpath('preceding::span[contains(@class,"ws-pagenum")][1]|.//span[contains(@class,"ws-pagenum")]') if p.get('data-page-name')]
for i in range(0,len(new),6):jsonl(f'INCREMENT_{i//6+1:02}.jsonl',new[i:i+6])
# Important old source overlays, only materially corrected projections
over={}
for id,notes in {
'GJTS-478-32':'舊B34已保存，GJTS461第31幅下欄實印神鬼如故（早保嬰L3257神思如故），不默改電子；患兒拒砭後歿，非砭治死亡。',
'GJTS-478-33':'舊B34已保存；實印461第31幅下欄中段明先兄以為，早四庫卷50 line122及B24已回早圖；先兄施治，不計薛己親診。',
'GJTS-478-54':'舊B34已保存；461第32幅下欄實印經霜茅草研末、鋪於寢席；早四庫卷71 line334另有細末、令小兒睡卧於上，上一痘毒蝕陷患者分開。晚見證不是新案。',
'GJTS-478-61':'舊B34已保存；461第33幅中欄實印癤內出虱、便秘非內熱；早四庫卷52 line36便秘非內實，保留兩字。與前蟲動腹痛患兒不合。',
'GJTS-472-347':'B16已明楊永興子在早明醫雜著薛氏愚按後；晚署王綸，引案不可認作王綸；後言遲患兒另起薛氏醫案。',
'GJTS-471-382':'明署切換，前萬氏梁公子不與下薛書胎毒患兒合案；晚478-30具名史少參孫為B19既有互證，勿重做。',
'GJTS-470-301':'與前300之斷尾隔離，早保嬰L2304明十五歲瘧後發熱吐痰案首，余後療及婚後危證同人。',
'GJTS-459-333':'舊B16原段包括前錢乙及羅謙甫兩人；此處末明署薛氏保嬰撮要另記，案界切分而不增加患者數。',
'GJTS-462-433':'同一電子段後《體仁彙編》換源，前兩層不能合醫者。',
'GJTS-471-173':'前萬氏江蘭子、後明署薛書兩患兒，不同來源及患者。',
'GJTS-472-354':'王少參孫女與441-526敬臣女舊B43已確認同一位，保留晚出簡縮。',
'GJTS-469-468':'晚承前萬氏幼科發揮，而早保嬰撮要有平行；不以晚題自動認萬氏親診。',
'GJTS-471-385':'四患者分享治療、轉歸，保留共尾，不拆成四份獨立完整文本。'
}.items():
 x=r[id];over[id]={'source_record_id':id,'prior':ri[id]['old_source'],'source_url':x['source_url'],'notes':notes,'source_passage':x['source_passage']}
over['GJTS-478-33']['early_witness']=wyg(50,122)
over['GJTS-478-54']['early_witness']=wyg(71,334)
over['GJTS-478-61']['early_witness']=wyg(52,36)
over['GJTS-478-32']['early_witness']=earlyby(3257)
over['GJTS-470-301']['early_witness']=earlyby(2304)
jsonl('MATERIAL_OVERLAYS.jsonl',list(over.values()))
for i in range(0,len(recon),80):jsonl(f'RECONCILIATION_{i//80+1:02}.jsonl',recon[i:i+80])
write('RECONCILIATION_COUNTS.json',json.load(open('reconciliation_counts.json')))
write('GJTS_MANIFEST.json',json.load(open('GJTS-manifest.json')))
write('COVERAGE.json',json.load(open('COVERAGE.json')))
write('EARLY_WYG_MANIFEST.json',m)
write('RAW_ARCHIVE.json',{'private_repo':'rilakkuromi/xue-ji-corpus-assets','commit':'95ce538f4755094c45c4ddff85be1c6cb50429af','path':'XJ08-AUX/GJTS-20261226-child2/','remote_base64_readback_exact':True,'archives':json.load(open('raw-zips.json'))})
a=json.load(open('GJTS461-meta.json'));b=json.load(open('DOU-meta.json'))
write('IMAGE_ASSETS.json',[{'id':925647439,'title':'GJTS physical volume 461, ART478','source_url':a['descriptionurl'],'pages':a['pagecount'],'bytes':a['size'],'sha256':a['sha256'],'sha1':a['sha1'],'status':'既有原件B19；不重傳，獨立復取SHA成功','asset_url':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b19-20261223-v1/gjts-461.djvu','verification':'https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51894134125','viewed':[2,30,31,32,33],'derivative_hashes':{i:hashf(f'jitu{i}.jpg') for i in [31,32,33]}},{'id':944355349,'title':'重校宋竇太師瘡瘍經驗全書第十一冊，卷十二奇證','source_url':b['descriptionurl'],'pages':b['pagecount'],'bytes':b['size'],'sha256':b['sha256'],'sha1':b['sha1'],'status':'新增實物原件、公版、獨立遠端下載SHA成功','asset_url':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-dou-cangyang-20261226-v1/CADAL02093484.djvu','verification':'https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51894386384','viewed':[1,2,50,70,116],'derivative_hashes':{i:hashf(f'dou{i}.jpg') for i in [2,50,70]}}])
