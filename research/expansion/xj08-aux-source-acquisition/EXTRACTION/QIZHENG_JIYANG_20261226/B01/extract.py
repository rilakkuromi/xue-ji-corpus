from lxml import html
import re,json,hashlib
from pathlib import Path
texts={}
for key,f in [('Q','q.html'),('J','j.html')]:
 p=html.parse(f).xpath('//div[@data-sec="p"]')
 texts[key]=[''.join(x.itertext()).strip() for x in p]
cases=[]
def add(k,i,n,source,review,start=None,end=None):
 t=texts[k][i-1]
 a=t.index(start) if start else 0
 b=t.index(end,a)+len(end) if end else len(t)
 cases.append({'source_record_id':f'{k}-P{i:05d}-{n:02d}','book':'奇症彙' if k=='Q' else '濟陽綱目','source_url':'https://jicheng.tw/tcm/book/'+('奇症彙' if k=='Q' else '濟陽綱目')+'/index.html','paragraph_ordinal_1based':i,'offset_0based':[a,b],'passage':t[a:b],'source_paragraph':t,'source_comparison':source,'attribution_and_boundary_review':review,'status':'source_witness_not_new_case_certification'})
q=[
(23,'1548 内科摘要及1591名醫類案，既有B04','明署薛己；後本通聖散、脈數與早本不同；不回填早本。',None),
(24,'CORE XJ-NKZY-C-V2-P076-1','前段續薛氏；單一儒者，不與前案合併。',None),
(218,'NCL-06017.pdf PDF20L；保嬰撮要電子P4560','明署薛己。早本舌斷案；後接十四歲疫後囓舌為另一患者、先君署。',None),
(271,'1591 名醫類案 ZHSY.pdf PDF558R；1548 NCL05933 57L；WYG075 6b–7a','明署薛己。晚本十劑/早本一劑，晚本省首次砭及翌日再治；保留差異。',None),
(272,'XJ-KCLY-C-H3-P024-1','薛偶至留藥，敘事中涉及吳江史生之內，非單憑薛字判親診。',None),
(273,'CORE XJ-NKZY-C-V1-P080-1','晚本四劑，早見不數劑；末若人通論非案。','遂飲食如常。'),
(331,'CORE XJ-NKZY-C-V2-P011-1','明署薛己，忽腫/微腫異讀；末亦有泛論不算病人。','而愈。'),
(332,'CORE XJ-NKZY-C-V2-P013-1；V3-P128-1 為比較位置','江節夫具名，月分異讀六月/七月；不判獨立新增。',None),
(391,'NCL-06016-1.pdf PDF562R；WYG063 38b L686–688','明署薛己；原圖黃連瀉心湯末二服，四庫電子未字及晚本省字，原圖為末。',None),
(746,'NCL-06017-1.pdf PDF914L；保嬰撮要電子P4098','明署薛己；後有一種發瘤是通論；早本前九歲患者另人。','而愈。'),
(747,'CORE XJ-NKZY-C-V1-P057-1','續薛氏；晚本腎胃虛寒與早本脾胃虛寒異文，不直接改早本。',None),
(817,'CORE XJ-NKCZ-C-V2-P041-1','明署薛己；早本腫大、方入，晚本歷大、方收。',None)]
for i,s,r,e in q: add('Q',i,1,s,r,end=e)
j=[
(1669,1,'SSID-12152830.pdf PDF42 卷八；CORE XJ-LZWKFH-C-V3-P034-1','薛氏曰下第一男子；硝黃後加劇，表邪。','一男子頭面腫痛','而痊。'),
(1669,2,'SSID-12152830.pdf PDF42 卷八；CORE XJ-LZWKFH-C-V3-P035-1','第二男子，表散後加劇且便秘脈沉實；不可與上案合併。','一男子服表散藥愈熾','而愈。'),
(1669,3,'SSID-12152830.pdf PDF42 卷八；CORE XJ-LZWKFH-C-V3-P031-1','第三老人，冬月表裏俱實；末一般醫論另層。','一老人冬月','而瘳。'),
(11096,1,'SSID-12152836.pdf PDF24–25 卷六十三；CORE XJ-WKSY-C-V3-P072-1','儒者善飲與第二患者分開；印本及電子均為三十餘劑而再不發。','一儒者，素善飲','而再不發。'),
(11096,2,'SSID-12152836.pdf PDF25 卷六十三；CORE XJ-WKSY-C-V3-P073-1','第二男子不納薛氏勸告；後若用屬反事實醫論。','一男子，每怒必便血','竟至不起。'),
(17540,1,'SSID-12152839.pdf PDF57 卷九十六；CORE V3-P077-1 待以全號核回','晚本匿名舉人，早本具名於時正；多次轉歸同一人。','一舉人素有痔','三十餘劑而愈。'),
(17540,2,'SSID-12152839.pdf PDF57 卷九十六；CORE V3-P078-1 待以全號核回','獨立男子，復作同人。','一男子脾胃素弱','兩月而安。'),
(17540,3,'SSID-12152839.pdf PDF57 卷九十六；CORE V3-P079-1 待以全號核回','獨立儒者；晚圖脾胃虛寒與早CORE脾腎虛寒並存，待早圖核。','一儒者面白神勞','諸證悉愈。')]
for i,n,s,r,a,b in j: add('J',i,n,s,r,a,b)
with open('CASES.jsonl','w') as f:
 for x in cases: f.write(json.dumps(x,ensure_ascii=False)+'\n')
screen={}
for k,p in texts.items():
 hits=[i for i,t in enumerate(p,1) if re.search(r'薛[己已巳氏按新]|立齋',t)]
 screen[k]={'paragraph_count':len(p),'name_search':r'薛[己已巳氏按新]|立齋','hits':hits,'selected_paragraphs':sorted({x['paragraph_ordinal_1based'] for x in cases if x['source_record_id'].startswith(k)}),'excluded':({215:'戴人治南鄰朱老翁；薛新甫只附論，非薛己親診'} if k=='Q' else {17953:'東垣治魏邦彥夫人，薛氏引論',17955:'樓全善、戴立齋非薛己','other_hit_paragraphs':'一般醫論，無逐一可辨患者'})}
Path('SCREEN_LOG.json').write_text(json.dumps(screen,ensure_ascii=False,indent=2)+'\n')
print(len(cases),sum(len(x['passage']) for x in cases))
