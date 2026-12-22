from pathlib import Path
import json,zipfile,hashlib
exec(Path('b87-bridge/bridge.py').read_text().split('E=parse(EARLY)')[0])
E=parse(EARLY);A={r['index']:r for r in map(json.loads,open('b86-bridge/results.jsonl'))}
D=Path('b86-images');O=D/'delivery';O.mkdir(exist_ok=True)
tag='xj08-aux-wyg0763-0764-20261222-v1'
assets={}
for n,aid,count in [('0763',921283276,992),('0764',921283275,660)]:
 p=D/(n+'.djvu');assets[n]={'name':f'WYG{n}.djvu','id':aid,'bytes':p.stat().st_size,'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),'pages':count,'url':f'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/{tag}/WYG{n}.djvu','source_url':(D/(n+'.url')).read_text(),'rights':'Commons public domain (PDM), source 臺灣商務印書館','source_catalog':f'https://commons.wikimedia.org/wiki/File:文淵閣四庫全書_{n}冊.djvu'}
def block(v,a,b):
 d=E[v]
 return {'volume':v,'lines':[a,b],'raw_original_electronic':'\n'.join(d['lines'][a-1:b]),'file_sha256':d['sha'],'source_url':f'https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_{v:03d}.txt#L{a}-L{b}'}
def page(n,p,leaf,loc):
 return {'asset_id':assets[n]['id'],'file':assets[n]['name'],'file_sha256':assets[n]['sha256'],'djvu_page':p,'printed_page':p-5,'leaf':leaf,'body_location':loc,'image_replay':f'LD_LIBRARY_PATH=<djvulibre> ddjvu -format=ppm -page={p} WYG{n}.djvu page.ppm','source_page_link':f'https://zh.wikisource.org/wiki/Page:文淵閣四庫全書_{n}冊.djvu/{p}'}
P=[
(15,[block(52,103,108)],[page('0764',49,'6a–6b','下半圖右第5–7欄及左第1–2欄（脊右左各自計）')],'兩個案首：前「一小兒面黃頰赤發熱作渴睡中驚悸」至「而痊」；後「一小兒所患同前兼掌心發熱遍身如疥」至「而愈」。晚文合併前症及後施治，確認需分開。','confirmed_mixed'),
(37,[block(3,740,744)],[page('0763',81,'41b','下半圖左末五欄')],'前婦乳內結核年餘出清膿而歿，後郭氏妾放出宮女如栗、出水而歿，兩案分開。婦良卷24另匿名近似婦及後書重出，不擅自裁定同一人。','verified_source_boundary'),
(212,[block(18,73,81)],[page('0763',418,'4b','下半圖脊左起第二欄至末'),page('0763',419,'5a','上半圖右首二欄')],'早本髮漸落、發熱惡寒、吐痰頭運及足熱冷痙都在同一男子案；後紫癜風治驗一連續病程，晚書省略初段，保留圖證。','verified_full_trajectory'),
(234,[block(30,188,192)],[page('0763',708,'11a','下半圖右首兩欄案，後生地黃丸及許學士云')],'一室女久患寒熱月經失期至而痊，接生地黃丸、許學士云有一師尼為另一人。處方字串不混入本患者。','verified_source_boundary'),
(352,[block(2,290,292)],[page('0763',42,'16b','上半圖左第4–6欄')],'原圖確「少司空何瀟川」，非笈成「何瀟用」，晚書匿名。四庫原姓名應保留，另電子本異文。','confirmed_reading'),
(378,[block(3,138,145),block(26,495,500)],[page('0763',65,'8a–8b','上半圖右末四欄跨脊左首二欄'),page('0763',619,'28a–28b','上半圖右第2–7欄跨左首')],'女科撮要「西賔錢思習子室年三十尚無嗣」，校註婦人良方「儒者錢思習子室年三十餘無嗣」；兩圖均「果病愈次年生子」，晚文匿名省結局。年齡差保留。','confirmed_identity_and_outcome'),
(410,[block(45,217,220)],[page('0763',922,'12b','下半圖脊左第2–5欄')],'四庫原圖案中及其同葉方名均「抵聖湯」，不是晚出續名医类案／笈成婦良「抵當湯」。末「又用六君子湯而安」，無晚書加歸脾調理。實質方名差異，非OCR誤字。','confirmed_formula_variant'),
(414,[block(44,148,149)],[page('0763',910,'8b','上半圖左第4–6欄')],'四庫原圖「用失笑散一服下瘀血而愈次日復痛亦用前藥而安」，晚書「次日腹痛下利 用十全大補而安」不同。不得靜默合成同一治療經過。','confirmed_trajectory_variant'),
(424,[block(43,405,409)],[page('0763',905,'23a','下半圖右第2–8欄')],'原圖「而症後復作」字形可見症（笈成／晚書而痊）。保留原字疑義；後汗如水口噤、八味及加味歸脾湯、肌肉漸生確在同一連續病程。','verified_source_reading_uncertain_intent'),
(425,[block(45,85,89)],[page('0763',919,'5a–5b','上半圖右第5欄跨脊左首欄')],'原文「不信反用小柴胡湯」、「乃加附子四劑稍緩數劑而安」；晚文將拒治/反用與漸緩及再數劑節錄，不能寫成四劑即愈。','confirmed_timeline_variant'),
(445,[block(56,336,341)],[page('0764',134,'19a–19b','下半圖右第5–8欄跨脊左首')],'原圖確「先君令其恣飲人乳」「余令用肥厚紫河車」「至數具而愈」；固定電子「數其」為誤讀。七/十四/二十三歲同一人，父親與敘述者施治責任分層。','confirmed_role_and_ocr_correction'),
(447,[block(60,416,424)],[page('0764',240,'23b','下半圖左第3–8欄'),page('0764',241,'24a','上半圖右首三欄')],'原圖確「後不戒厚味患疳積消瘦少食發熱作渴用九味蘆薈丸」，固定電子「丸味」應標OCR誤讀，並保留中期未見於晚書之完整病程；後又不禁厚味另一次復發但同患者。','confirmed_missing_trajectory_and_ocr')
]
rows=[]
for k,b,pg,n,st in P:
 rows.append({'anchor_id':A[k]['id'],'previous_index':k,'late_raw_source_text':A[k]['raw'],'fixed_early_source':b,'image_locations':pg,'image_review':n,'assessment':st,'image_checked':True,'no_new_formal_id':True})
rows.append({'anchor_id':'XJ08-ZZZS-WYG060-B87-W0001-A002','fixed_early_source':[block(28,257,258),block(30,779,786)],'image_locations':[page('0763',674,'14b','上半圖左末兩欄'),page('0763',724,'43b','下半圖左末兩欄'),page('0763',725,'44a','上半圖右首五欄'),page('0763',726,'46a','上半圖右第4欄篇題')],'image_review':'原指針確作「詳見六卷第十六論」；實際完整平行案在六卷第十五論（婦人風痰積飲咳嗽方論），不是第十六論嘈雜。第十五論43b–44a同案完整至而康；第十六論題見後726頁，修正上批對指針位置的表述，保留原書互見誤差，不改原字。','assessment':'corrected_cross_reference_heading','image_checked':True,'no_new_formal_id':True})
for i in range(0,len(rows),5):
 (O/f'IMAGE_REVIEW_{i//5+1:02}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows[i:i+5]))
(O/'ASSET_RECEIPT.json').write_text(json.dumps({'repo':'rilakkuromi/xue-ji-corpus-assets','visibility':'Private verified by workflow','release_tag':tag,'release_url':f'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/{tag}','run':'https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51047798418','workflow_commit':'a6daf8d8634bcc368fd07b20a3633480f3f13e70','success':True,'remote_download_cmp':True,'draft':False,'assets':list(assets.values()),'review_count':len(rows)},ensure_ascii=False,indent=2)+'\n')
print(len(rows),len({(p['file'],p['djvu_page']) for x in rows for p in x['image_locations']}))
