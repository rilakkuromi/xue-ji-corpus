import json, pathlib, hashlib, urllib.parse
P=pathlib.Path
def rows(name):
 return {r['index']:r for r in map(json.loads,P(name+'.jsonl').read_text().splitlines())}
def rd(name,idx):
 path=P(name+'.html'); r=rows(name)[idx]; return {"work":path.stem,"url":"https://jicheng.tw/tcm/book/"+urllib.parse.quote(path.stem)+"/index.html","html_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"dom_paragraph_index":idx,"physical_html_line":r['line'],"full_paragraph":r['text']}
def k(vol,a,b,leaf):
 f=P(f'compare/kanripo/{vol:03}.txt'); lines=f.read_text().splitlines(); return {"work":"四庫《薛氏醫案》所收校註婦人良方","kanripo_file":f'KR3e0070_{vol:03}.txt',"url":"https://github.com/kanripo/KR3e0070/blob/master/"+f'KR3e0070_{vol:03}.txt'+f"#L{a}-L{b}","sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"physical_line_start":a,"physical_line_end":b,"leaf":leaf,"raw_lines":lines[a-1:b],"source_text":"".join(x.strip().rstrip('¶') for x in lines[a-1:b] if not x.startswith('<pb:'))}
ncl="https://upload.wikimedia.org/wikipedia/commons/2/2d/NCL-06023_%E5%A5%B3%E7%A7%91%E6%92%AE%E8%A6%81.pdf"
nclsha="cb716698c064f60a172be13bc5212e9559c2bfc0e6ea530aa85fb10dde072e57"
w4="https://upload.wikimedia.org/wikipedia/commons/7/74/WUL-ya09_00584_0021_%E5%A9%A6%E4%BA%BA%E8%89%AF%E6%96%B9_4.pdf"
w8="https://upload.wikimedia.org/wikipedia/commons/6/6a/WUL-ya09_00584_0021_%E5%A9%A6%E4%BA%BA%E8%89%AF%E6%96%B9_8.pdf"
wygurl="https://commons.wikimedia.org/wiki/File:CADAL06040578_薛氏醫案·卷四十四~卷四十六.djvu"
def img(url,page,side,quote,sha=None,**kw): return {"source_url":url,"physical_pdf_page_or_djvu_image":page,"side":side,"visual_reading":quote,"original_sha256":sha,**kw}
out=[]
def add(id,idx,focus,related,refs=[],images=[],notes="",status="parallel_source_not_new_independent_case"):
 s=rd('資生集',idx); text=s['full_paragraph']; assert focus in text
 out.append({"record_id":id,"status":status,"counts_as_new_independent_case":False,"late_source":{**s,"patient_or_comment_span":{"start_char":text.index(focus),"end_char_exclusive":text.index(focus)+len(focus),"text":focus}},"related_existing_ids":related,"earlier_or_parallel_passages":refs,"image_evidence":images,"interpretation_or_action":notes})
t=rows('資生集')
p45=t[45]['text']
add("ZS01",45,p45[p45.index('薛新甫治一婦'):p45.index('《大全》云')],["XJ-NKCZ-C-V1-P013-1"],[rd('compare/女科撮要',15),rd('compare/濟陰綱目',45)],[img(ncl,13,'L',"一婦人耳內或耳後項側作痛寒熱口苦月經不調余以為肝火氣滯而血凝用小柴胡加山梔川芎丹皮治之諸症悉退",nclsha,reused_already_archived=True)],"晚書省耳內、項側，山梔改黑梔、氣滯改氣鬱；不是新個案。早本具體部位及方名優先顯示，晚書眉批獨立保存。不能與另一本具結核的婦人合案。")
add("ZS02",45,p45[p45.index('一婦因夫久不歸'):p45.index('《良方》云')],["XJ-NKCZ-C-V1-P079-1","XJ04-WYG30-L0181"],[rd('compare/女科撮要',81),rd('compare/校註婦人良方',1283),k(30,181,184,'10b'),rd('compare/濟陰綱目',47)],[img(ncl,31,'R',"一婦人因夫經商久不歸發寒熱月經旬日方止服降火涼血反潮熱內熱自汗盜汗月經頻數余曰熱汗氣血虛也經頻肝脾虛也用歸脾湯六味丸而愈",nclsha,reused_already_archived=True),img(w4,8,'L',"一婦人因夫久出經商發寒熱月經旬日方止服降火涼血藥內熱益甚自汗盜汗月經頻數余曰內熱自汗乃脾氣虛弱也月經頻數乃血不歸脾也用歸脾湯六味丸而愈","0f1a6c1c65579056dcc8d872c28b81c356dbc6df96f27666999d3ea3fc1a7b47")],"凍結CORE P079實作「旬余」，1546女科及WUL婦人良方均原印旬日；應提交校勘建議而不改凍結層。兩直接著作病機用語不同（氣血虛/肝脾虛 vs 脾氣虛弱/血不歸脾），非同義硬併。後接常治兼症句為一般治則。")
add("ZS03",335,t[335]['text'],["XJ-NKCZ-C-V1-P041-1"],[rd('compare/女科撮要',43),rd('compare/校註婦人良方',219),rd('compare/濟陰綱目',409)],[],"晚書匿名摘要為此前已知方乾妻錢氏復病一段，不把1544復發當初發，不新計患者。早《女科撮要》自署方乾，施治薛己、敘述方乾，不能把全段第一人稱歸薛。")
add("ZS04",830,t[830]['text'].split("（子懸")[0],["XJ04-WYG36-L0708"],[rd('compare/校註婦人良方',2953),k(36,708,713,'39b–40a'),rd('compare/濟陰綱目',1932),rd('compare/續名醫類案',3663)],[],"晚書刪曾用養胃湯及加味和惡化，原文脹益甚后胎上攻，不能把這組後果當初發。括號「子懸」為評語。XJ04 RE34既有NCL1654 PDF472L已定位，非本輪實讀。")
add("ZS05",910,t[910]['text'],[],[],[],"眉批僅記服藥與愈，所在妊娠小便淋痛語境屬評述，缺案首和個別患者詳情。八味丸加車前子尚無可靠同例回接；不把一般腎氣丸治則變成具體病例，不把相似加味逍遙散等同。",status="unresolved_short_attributed_fragment_not_complete_case")
add("ZS06",1255,t[1255]['text'][t[1255]['text'].index('附薛案：'):],["XJ04-WYG39-L0414"],[rd('compare/校註婦人良方',3490),k(39,414,417,'23b'),rd('compare/濟陰綱目',2136),rd('compare/續名醫類案',3662)],[],"原四庫脾氣虛，晚書脫虛；寬中/寬胸為差文；原書附治驗胎下墜后中氣漸健、胎漸安、末調理痊。XJ04 RE35既有NCL1654 PDF541R已定位。")
add("ZS07",1269,t[1269]['text'],["XJ04-WYG39-L0440","XJ04-WYG39-L0442"],[k(39,440,441,'25a'),k(39,442,443,'25a')],[],"後世《資生集》同既交馮氏、越南晚本，把前案仲景方與後案淡竹茹/八珍牽連。2026-12-26 QI_FENG_YIGUAN B02 NCL1654 p542L已兩案回圖，不重做；新晚源僅做平行見證。")
add("ZS08",1747,t[1747]['text'],["XJ-NKCZ-C-V2-P046-1","XJ-NKCZ-C-V2-P047-1","XJ-NKCZ-U-V2-P047-1"],[rd('compare/女科撮要',305),rd('compare/女科撮要',306)],[img(ncl,77,'R',"一產婦小腹作痛服行氣破血之藥不效其脈洪數此瘀血內潰為膿也以瓜子仁湯二劑痛止更以太乙膏下膿而愈；另起一產婦小腹痛疼小便不利用薏苡仁湯二劑痛止更以四物加桃仁紅花下瘀血而愈",nclsha,reused_already_archived=True)],"實圖第一案瓜子仁湯二劑痛止、太乙膏後而愈；第二另起，薏苡仁湯後四物加桃仁紅花，後續大抵此症/若脈/宜用蠟礬丸等屬一般治則。晚書取第一例案首、借第二例後之一般方論，不能作第一位患者實施全部方。凍結CORE P047 treatment_quote只有第一方，全文另有第二方，後續結構化應補第二階段。")
add("ZS09",1766,t[1766]['text'],["XJ04-WYG44-L0301"],[rd('compare/女科經綸',609),rd('compare/校註婦人良方',4146),k(44,301,311,'17a–17b'),rd('compare/濟陰綱目',4050),rd('compare/續名醫類案',3773)],[img(w8,34,'R–L',"一產婦腹中似有一塊或時作痛而轉動按之不痛；又認以為血鱉；遂用八珍湯逍遙散歸脾湯加減調治而愈","436af019f0c53ad752bd4635dc9dd9a5bc7da9b78862a3199046b8daf9cbd745"),img(wygurl,35,'17a',"一産婦腹中似有一鼈或時作痛而轉動按之不痛（此前B01已查圖並全文轉錄）","7584291607d804dc2bb3f2ce76cad692dc472b2656dbdf711288bed0b194ac01",prior_review=True)],"WUL實印似有一塊、早態按之不痛；四庫電子及既有CADAL影文讀法鼈（保留異文）；誤信鱉是患者等認識，不是實際病原；晚書省藥后去血甚多/形氣愈虛及治愈，亦省『似』字。兩直接見證分層。")
add("ZS10",1905,t[1905]['text'],["XJ04-WYG46-L0186"],[rd('compare/校註婦人良方',4399),k(46,186,189,'10b–11a'),rd('compare/濟陰綱目',3161)],[img(wygurl,103,'10b',"一産婦血崩小腹脹痛用破氣行血之劑其崩如湧","7584291607d804dc2bb3f2ce76cad692dc472b2656dbdf711288bed0b194ac01",reused_already_archived=True),img(wygurl,104,'11a',"四肢不收惡寒嘔吐大便頻瀉余用人參炮黑薑四劑稍愈又十全大補三十餘劑而痊","7584291607d804dc2bb3f2ce76cad692dc472b2656dbdf711288bed0b194ac01",reused_already_archived=True),img(w8,55,'L',"一產婦血崩小腹脹痛用破氣行血之劑其崩如湧四肢不收惡寒嘔吐大便頻瀉余用六君加炮薑四劑稍愈又十全大補三十餘劑而痊","436af019f0c53ad752bd4635dc9dd9a5bc7da9b78862a3199046b8daf9cbd745")],"重點：兩原印真有『人參炮黑薑』/『六君加炮薑』不同，並非只電子OCR錯。晚書慎齋評述縮為六君子加黑姜而愈，掩蓋四劑稍愈、另十全大補三十餘劑方痊，禁止拿初治當最終轉歸；不同版本不可合為單一確定方。")
add("ZS11",1944,t[1944]['text'],["XJ-NKCZ-C-V2-P041-1","XJ04-WYG47-L0284"],[rd('compare/女科經綸',787),rd('compare/濟陰綱目',4437),rd('compare/濟陰綱目',4438),rd('compare/濟陰綱目',4440),rd('compare/女科撮要',300),k(41,202,204,'11b'),k(47,284,287,'16a–16b')],[img(ncl,75,'R–L',"一婦人子宮腫大二日方入損落一片殊類豬肝已而面黃體倦飲食無味內熱晡熱自汗盜汗用十全大補湯二十餘劑諸症悉愈仍復生育",nclsha,reused_already_archived=True)],"慎齋為合論非一案。手帕/合缽兩例在濟陰綱目承丹溪條，沈氏女科輯要兩例皆明丹溪；肉線例未重署醫者，不能僅憑混列就歸薛；第四子宮損落豬肝為女科撮要既有病例，兩處良方平行。不得生成四條薛己新案。",status="mixed_attribution_commentary_not_new_independent_case")
with open('SOURCE_CASES.jsonl','w') as f:
 for x in out:f.write(json.dumps(x,ensure_ascii=False)+'\n')
j=json.load(open('screen_correct.json'))
screen=[]
for x in j:
 screen.append({key:val for key,val in x.items() if key!='hits'}|{"named_hits":len(x.get('hits',[]))})
P('SOURCE_SCREEN.json').write_text(json.dumps({"scope":"exact title (including prior accessible witnesses) electronic machine screen, not full human screening", "titles":screen,"new_source":"資生集, actual 6 volumes, author page 董熿輯 張萬選校刻; particular printed edition not confirmed; not counted as new Xue work", "selected_groups":len(out),"independent_new_cases_confirmed":0},ensure_ascii=False,indent=2)+'\n')
P('SOURCE_CASES.jsonl').stat()
print("groups",len(out),"chars",sum(len(x['late_source']['patient_or_comment_span']['text']) for x in out),"complete source chars",sum(len(x['late_source']['full_paragraph']) for x in out))
