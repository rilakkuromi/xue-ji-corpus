# XJ-08-AUX｜审计后第一批主线接收包（2026-12-22）
 
## 交付内容与用法
源数据冻结于 ddc8435d275ab25ea2c7c687287f1f915405ca11；本包不替换既有原文文件。统一字段 passage、source_record_id、location、source_image_or_pdf、speaker_or_clinician_as_recorded、attribution_review、frozen_source_record，原字段留在 source_fields。对跨页案保留起讫与原有疑字、附记，不把友人见闻、评语、后序等计入薛氏亲诊。标点为录入所加，**不是终校、不是正式新案号，也不是新增独立医案数。**

| 文献 | 数据文件 | 源记录 | 带案文或评语的文本 | 仅指针 |
|---|---|---:|---:|---:|
| 台北黄承昊 HCH-06024 B05–B17 | [HCH.jsonl](HCH.jsonl) | 347 | 343 | 4 |
| 胡正心二卷 NDL 851-56 | [NDL85156.jsonl](NDL85156.jsonl) | 69 | 69 | 0 |
| 村上勘兵卫四卷 NDL 851-57 | [NDL85157.jsonl](NDL85157.jsonl) | 319 | 319 | 0 |
| 台北 B02、B03 评语早批（指针接回及全文备查） | [HCH_EARLY.jsonl](HCH_EARLY.jsonl) | 20 | 20 | 0 |
| 合计 | | 755 | 751 | 4 |

343=原B05–B17带正文342条+本次实际补全文1条；四条指针全部在本包内解析，其中一条指向早批五则，另三条指向B05。早批20条含续尾、短评等，不能一概作为完整病例。751条是带原文首录的分层记录而非751个完整、互不重合的病例。四卷319条按卷59/89/79/92；二卷68条正文候选+1条后序群体。四卷两组字面完全相同的B10-04/06及05/07保留各自位置并相互链接。合刻后附二卷已有[见证回接表](../NDL-851-57/NDL85157_SUPPLEMENT_CASE_CROSSWALK.csv)，不再抄一遍。

## 本轮原图核实与缺口修复
- 851-56 B03-01：已复看38R c6–7，原录漏「疳」，修成「肝腎有疳症」。交接字段保留原稿、勘误和[复核入口](../NDL-851-56/NDL85156_B03_MAINLINE_HANDOFF.jsonl)；其他疑读未擅改。
- HCH-S2-B09-01：原称已有完整来书，实际查回 HCH-VIS-080L-082R-001、HCH-B03-14 均只是锚点。本次从[同藏本公开原件](https://commons.wikimedia.org/wiki/File:NCL-06024_%E8%96%9B%E6%B0%8F%E9%86%AB%E6%A1%88.pdf)获取300页PDF，SHA-256与[私有归档](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-a02-20261215-v1)同为 034c067c0fdc612bd5ee594c218ecf0d2e12ba75831c09ee1953e83a8bea2f5f，重新渲染80–82页至400dpi，补全沈大雅记母病至落款。不从 CORE 补字；署名别号一字标疑。原文称「先生」；沈大雅是来书者、其母是患者。已有 CORE V1-P054-1 关系只作已知参照，不算新增案。

## 主线收件方式
先读取四份JSONL，验证每个来源ID、书影坐标及首录状态；仅用 source_record_id 作见证记录键，不能当正式病例键。已知早期锚点、前后案界及旧ID关联保留在原字段，供主线后续统一比对。不要用本包代替原书、专家点校或词句完整性终验。只读取可归属、可用的文本，未决者单列，主线回执应注明接收数量、排除项、未决及实际落地的正式成果文件。
- 早期 HCH B01 是[逐栏图录](../HCH_VISUAL_B01.jsonl)及[23条候选定位](../HCH_CASES_VISUAL_B01.jsonl)，B03 [19条定位](../HCH_TARGETED_B03.jsonl)以锚点为主，先保留为独立支持材料，不混入全文数。后续优先发现真正缺正文的旧锚点，核书影补全再交。
- 本批4份文件已分别从固定远端提交逐行回读比对，均完全一致；尚未收到主线B批次回执。

## 接续纪律
先把现有高价值案文送主线并对接回执，按整卷或连续大段处理。后世引案优先《古今医案按》《古今医统大全》，不再泛搜低收益版本。十竹斋四卷本、东洋文库魏校一卷本保留精确[馆藏查档记录](../SOURCE_LEADS/EXACT_WITNESSES_ACCESS_20261221.md)，只有新的馆号、目录实物或合法取件入口时再主动推进；无授权不得发信或付费。原始资料取得、正文收集、校订质量、主线接收和独立病例统计分列。未改main或主线分支。

### 2026-12-22 12:35 即时续批｜旧锚点交接与患者层纠偏

[42条旧定位到正文的接收映射](HCH_EARLY_LOCATOR_CROSSWALK.jsonl)覆盖B01 23条、B03 19条；41条接已有同见证原文（含前批已补沈大雅全文），余1条75R短案虽原锚点本来就是全文，未入首交包，现据原图补入口。[7组书影修订](HCH_TARGETED_REPAIR_01.jsonl)：69R补黄武选案首并标两处疑字；180R纠正史瞻之「每至春」误认其母；218L保留两名患者各自不同转归；274L三条共用结语不重复计；29L与30R区分已愈个案和死亡可能性通论；47L末「予」与48R家属见闻拼接坐标。另75R短案界确认。不更改冻结原文或既有正式案号。该7组并非7个新案，原图为前轮校验同藏本。此批在13:00自动轮之前实际完成；后续先继续查其他仅有锚点或正文未全入主线的实质缺口，若无再处理后世引案。

### 2026-12-22 14:08｜後世引案補漏
[名醫類案卷一11條完整見證原文及實圖座標](../GUJIN-AN/MYLA_UNNAMED_V1_20261222.jsonl)，對應主線既有91署名窗之外的227–293行；其中艾郭武有俞震明示歸薛、較早原書本案未署等關鍵證據，待全庫比對及歸屬裁定。[古今醫案按9組敘事線索＋1組非薛己排除](../GUJIN-AN/TARGETED_V1_V9_20261222.jsonl)分離後世節錄、其他醫者及評語。原始見證[私有資產](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-myla-wyg0765-20261222-v1)已重取逐字節相符。此批不是新增21案；接收狀態待主線回執。詳[進度](../PROGRESS.md)。

### 2026-12-22 14:36｜《名醫類案》整書漏收段補交
[355個完整電子原文見證段與20組定點原圖核查](../GUJIN-AN/MYLA_20261222_B02/README.md)，固定 d8fb20008895dda12a5859d092922cdd6fffb742。以主線91窗及前批11條為排除基線，新增的是文獻位置，非355新案。128段含薛氏診療簡稱、5段混合層、209段無署名或編校書相似候選、13段他醫／姓薛患者／引用隔離。先採收完整原文及明署/聲部證據，再統一比對；主線尚未回執。

### 2026-12-22 15:00輪｜名醫類案低匹配歸屬修訂、景岳全書外科鈐案文收集
[完整數據及交接](../JINGYUE_20261222_B01/README.md)，固定 a312618456615c4184a119f7229a871d5652ecd3：B02既有25條定向查源，張恒山、朱陽山妻、顧大有、陳魯山、鄭朝用等找回《外科精要》對應全文；新增實圖核788–789、799、804、807幅確認張恒山、蔡東之、東侍御、匿名腦疽男案界。尤其朱陽山妻由匿名選本回接具名來源；腦疽男後患中風及背疽而歿，仍保留為未定位薛氏較早原著的明署見證，不算新獨立病例。另從《景岳全書》卷46–47原始HTML連續7067–7745行完整保存，499段段首尾與署名組篩查，193個完整候選段（43上＋150下），其中4個聲部衝突隔離。193/193按原HTML物理行逐字回放、分段原源hash及遠端回讀通過。主線 a3d682a79bab272482e6c7911f32aaa41496ac79 尚未回執。下一輪查卷28、32、41等明署患者敘事及聲部疑點，勿重跑已收499段；兩指定刻本仍無新入口。

### 2026-12-22 15:30輪｜景岳全書 B02 原圖糾錯及其餘卷補收
[完整交接](../JINGYUE_20261222_B02/README.md) 固定 9cb4c95bb85a59863544faac34b48eed09fb3e48：取得0778冊原始893幅並[私庫歸檔、遠端復取逐字節通過](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51001086549)。原圖281、299–300幅證明卷47四條聲部疑段末實為「新按」，笈成誤作「薛按」，四位張景岳患者正式在AUX覆蓋稿隔離，不修改前批凍結原文。卷46原圖回生／四生、下俱薛按，卷41吐瀉「附按」及大蘆薈丸／大蘆蒼丸另核。193條既有案文全部定向回接固定漢リポ物理行及葉碼（175≥.90、18≥.75），非逐字校清。外科鈐以外127明署段及相鄰承接檢視，補19段完整原文、31個案文／見聞子跨度，另有其他醫者、群體及一般引論，不算31新增薛案。19/19原HTML與31/31子跨度逐字回放，數據遠端一致；主線 a3d682a79bab272482e6c7911f32aaa41496ac79 尚未回執。下一輪轉向《古今醫統大全》尚未覆蓋的實質案文，先排主線與已有卷80–81，確無新取件線索不重尋兩缺本。
## 16:06 续交｜《古今醫統大全》正文及卷92
[可直接接收的B02正文、角色与证据清单](../GUJIN-YITONG/B02_20261222/README.md)，固定efe7d26216eb5ebc583f34ee8c6605f8f6832c04；原227定位现具完整正文；另14个定向完整段，合241个来源段（非新患者）。原刻明确卷92三十余／二十剂差别；两案为《心法》卷二马益卿论所收引案，不能署薛己亲诊。原扫097远端逐字节复取成功。待主线验收。

## 16:09 续交｜大阪及全九集、台北回图修订
[49个大阪定位、4条京都首录、6条9处HCH定点勘误](OSAKA_QJJ/README.md) 固定 1df893987025097809e0b3a7b1d993d63a27406c。台北对应全文与大阪片段区分，台北人名及身体部位等原图修正供主线接收。不计净新增医案。

## 16:12 续交｜三本后世医籍及名医类案新归属证据
[48段完整来源文本](../LATER_CASES_20261222_B01/README.md)，固定1f5acbcf5101d3cdadb3950db2c9ccddea65840d。一男子每饮食劳倦便血之早期名医类案匿名源文，已有书影724回图，后世不居集明确薛署，原案较长；另朱绍具名自述、许梅村转问及数处实质文字/病程省略。待主线验收，非正式独立新医案。

## 16:21 续交｜济阴纲目十四卷定向全文及B87三个正文缺口
[158段与三条主线固定原文桥接](../JIYIN_20261222_B01/README.md) 固定 ece4b9342e6603d6aabaec071caa27d369b722d2。中医笈成14卷4,840段定向机筛及人工补收19段，全文16,721字符，三条《证治准绳》B87既有定位补完整四库原行、起讫偏移、叶码，主线可直接读取 MAINLINE_B87_FULLTEXT.jsonl。卷十四573实际回图PDF184确认餘不信而非余不信，另分开卷七三组共8位患者，非独立病例净增。原扫描206页已实际取得，私库[归档复取工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51008938000)排队，尚未验收。待主线接收。

### 2026-12-22 16:30 原件歸檔驗收更新
[正式私有Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-jiyin-ssid12987009-20261222-v1) 已發布，非草稿；SSID-12987009.pdf，Asset ID 920433209，37,725,581 bytes，SHA256 8e79c72d9663ca673aaef5b02c10ee5b7461b4643b012d859531ff2758191f74；[工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51008938000) success，遠端重下載與原件逐字節比對通過。前批原件歸檔缺口關閉，不重傳。

## 2026-12-22 16:38｜續名醫類案四庫完整原段及赤水玄珠定向補收
[固定交接](../LATER_CASES_20261222_B02/README.md) 78da528d63af6ca48ae9fa3b3c698501fca9be6f。三種底本30,062段定向機篩，668個重編本候選位置回接四庫665原段（73,276含頁行標記字符，非新增病例），另赤水玄珠33個全段（2,944字符），醫學入門姓名命中4、患者段0。37組定點審讀，重編本兩處合案錯誤由四庫原圖及早期薛氏編校文獻雙重核清：痔成漏與肛門下脫2人（0785第225幅）；患疥儒者與腿日腫夜消男子2人（第282、283幅）；王生子相思案原圖第153幅明寫薛東明及蔣曰、蔣命，非薛己親診。另四庫卷32、34四個明署妊產病例在12書中未可靠回接，完整原文交主線後續比對，勿視為新案。所有文件遠端回讀一致。主線HEAD仍a3d682a79bab272482e6c7911f32aaa41496ac79，未回執。710幅原始DJVU已取得，私庫[歸檔工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51012199218)仍排隊，下一輪先核驗收結果，不重傳。前輪濟陰綱目原件已正式私庫發布並遠端復取通過。兩指定受阻刻本無新線索不重搜。

2026-12-22 16:44補記：文淵閣0785冊710幅原件已[正式私庫歸檔](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-xumyla-wyg0785-20261222-v1)，[工作流遠端復取及逐字節比對通過](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51012199218)，Asset 920506090、96,508,196 bytes，SHA256與本地一致。

## 2026-12-22 16:50｜四個婦產案追源及名醫類案匿名群組回圖
[固定交接](../LATER_CASES_20261222_B03/README.md) b70cc82d44c45c968f68a3073f088297796c0bff。上批四個優先病例均追至更早文獻：墮胎後嘔吐和子宮脫出兩案在清康熙《證治大還》找到，前者實取CADAL02055082第87–89幅，另起孕婦確認兩人（97幅原檔待私庫遠端驗收）；後者識典NA06122濟陰近編卷三具實際頁ID，尚未目驗圖。胞衣不下回接證治準繩卷068及濟陰綱目；產後浮腫原先明署薛，實查名醫類案、證治準繩（在杜氏條後）匿名，古今醫案按署丹溪，故改列歸屬衝突不算薛親診。名醫類案卷11 L1367–1390八條原文前批355段未涵蓋，原圖765冊876幅確認各案分立，含已知平行案。主線B87六條已有定位補完整原文（含兩條承吳茭山條，勿機械歸薛）。所有交付遠端回讀一致，主線仍未回執；不改主線/main。前輪0785冊710幅已遠端驗收成功。本輪CADAL97幅[歸檔工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51014685652)仍排隊。後半冊原圖429暫停請求，續轉高價值全文與接收缺口。


### 2026-12-22 17:00 原件驗收補記
《證治大還六種（十）》97幅原件已[正式私庫歸檔](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-zzdh-cadal02055082-20261222-v1)，Asset 920565541，2123410 bytes，SHA256 0fa0f93b14f8bcb721929ec3abf8df85688b9b9fb73a2e4303571ead567391d2；[工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51014685652) 完成，私庫檢查、重新下載及 cmp 逐字節比對均成功。非草稿；前批此原件缺口正式關閉，不重傳。


## 2026-12-22 17:06｜四庫薛氏醫案早期原文、聲部及案界再補收
[固定交接](../LATER_CASES_20261222_B04/README.md) ba8770aa9f81ce6fc89fdf8ab8940b393c642177。固定77卷加提要定向檢索前批低匹配明署引案，補13組早晚完整原文（11直接平行、2差異待決）、14個外科原段、4組特別追源，非新增病例數。**陳國信原案**回接外科精要中卷75 13b–14a，CADAL原圖28–29確認余曰、辭不治後果歿；琇按是魏氏另層。卷76第102–103幅貴人疽渴案明李氏云，後另起愚按；不能自行稱薛親診。蔣大用服其他藥而歿與黃履素自述存活分開；兩源腎虛／胃虛、白术／柴胡及治方差異保留；錢氏小兒直訣四條原案、婦人良方三卷、明醫雜著原文案界補足。新書影CADAL06040593 164幅已[正式私庫歸檔](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal06040593-20261222-v1)，[重新下載cmp驗收](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51017669960)成功。7個文件遠端逐字回讀一致。前批97幅亦已正式入庫。主線仍B87待接收，食粽及水晶團子、子腫早出處未決，不反覆泛搜兩指定刻本。下輪優先真正未收的案文或歸屬缺口、已有候選全文完整性，不重作本批77卷定向比對。


## 2026-12-22 17:38｜五種後世醫籍完整案文及兩條舊案誤署訂正
[固定交接](../LATER_CASES_20261222_B05/README.md) eb03e9e5fc5c0239abe68511d8417ee56914958b。五書4,362段定向初篩與人工補漏，44完整來源段9,504字符（31段有37個早期全文橋接、12隔離、1短引未決）。**郭茂恂嫂金華君**後書原掃142明刻薛案，早書卷十八原圖114–117明宋建中靖國元年郭茂恂記、崇寧元年郭忳序，排除薛親診；**胎水死胎鯉魚湯**薛署晚書可追宋嚴氏濟生方完整舊案及醫方類聚，主線B87實際anchor XJ08-ZZZS-WYG066-B87-W0461-A001 應隔離。胡成甫內、王天成內、王大成內及方健甫內（後者可能平行）回接較早具名全文；經閉八月等後半病程被節略的問題有橋接。兩原掃179+202頁幅已[私庫發佈](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-guo-case-two-witnesses-20261222-v1)並[獨立復取逐字節比對成功](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51023536035)。十個文本逐檔回讀一致，主線仍B87待接收。不改main及主線、不增正式ID；下輪優先主線實際未決歸屬或原文缺口，不盲目增加重引。


## 2026-12-22 18:07｜B87主線直接接收：562個既有定位追源及65組案界/歸屬校核
[固定交接](../B87_SOURCE_BRIDGE_20261222/README.md) b8b31ff74b41c008a94808801344d3836ed2918e。562個已有anchor一一對應，212/212機切原文從固定《證治準繩》實際重放一致，77卷原書306強平行，252弱／無配對者再查17個電子底本補87強平行，合393位置有可靠文字來源線索（212候選中200）；仍非病例數或正式歸屬。四個截窗/括注錨點原文人工全部復原，其中卷111匿名三十歲男子實為南濠沈克章子。65個定點人工覆核，11機切候選有混合患者或通論含入，包含虞恒德、李生、薛張廷用三醫家、四位頤毒患者、兩妊婦與兩小兒；八條先君/先兄原案、錢春林及丹溪/龎安常等聲部清分。卷086桂附/肉桂、卷107毛石峰子二十/二十二及傷血/傷筋等不可默改。原嘉靖汪機《外科理例》06028 313頁已[私庫正式歸檔](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-ncl06028-wkll-20261222-v1)，[遠端下載cmp驗收成功](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51029043698)。第7幅自序明言采薛心法發揮，9條外科理例來源不得因汪編即定汪親診；實圖79、112、118六案與案界/內疏異文。28檔逐字回讀通過。主線最新 a3d682a79bab272482e6c7911f32aaa41496ac79，仍待接收；未改main及主線、不增正式ID。後續優先169個未達強匹配位置中具有完整敘事及明確聲部價值的部分，不重跑已交比較。


## 2026-12-22 18:35｜B87其餘150定位補全文與歸屬隔離
[固定交接](../B87_REMAINING_20261222/README.md) d80b700f0af4d797fb555c3e9f731c17654b152f。前批169弱/無匹配去除19已人工核查後，150全部再定向讀案首與原段界限。88有早期原段（83完整患者敘事、另5指針／其他醫者／見聞／多聲部等），62晚源分層，24明署其他醫者、4其語境、8外科理例匿名、5非患者標記、15未決、其餘舊源/見聞/衝突。全部238原文塊逐行重放一致，12文件遠端逐字回讀一致。孫彭山轉述老醫診治、小兒腸癰的僧、產子之男及助手不另計患者。承應《外科樞要》已存私庫原件復取sha一致；第96左沈克章子初見色夭、後色赤（早電子七天疑誤），第47左毛石峯子年二十與肝火傷血（晚二十二／傷筋），第71右肝腎非肺腎，第141左背瘡未痊斂非已愈歛。嘉靖06028第80、111、112頁共六定位原圖確認匿名獨立患者及小注，勿定薛親診。14條回圖結果共13 anchor。主線最新a3d682a79bab272482e6c7911f32aaa41496ac79，仍B87待接收。尚15歸屬未決、1衝突、1跨章指針待精確追源，下一輪只繼續實質缺口或主線新待辦，不重刷150或393已交段；不改main、不新增正式案號。


## 2026-12-22 19:05｜B87最後17個定位精確追源
[固定交接](../B87_ATTRIBUTION_FINAL_20261222/README.md) 47514d4cbdc1d9a74d6be54a5347a2f8038f1c5f。全部17個未決/衝突/指針已定向追源，7條早期非薛聲部（許叔微、元周貞、陳自明兩案、丹溪兩案、婁全善語境一案）、2條古方傳承/補遺隔離、1條跨章指針完整恢復（四庫薛氏卷30 L779–786），7條仍保留分層未決或衝突；其中續名醫類案晚出薛署兩案、丹溪/薛衝突一案，不能以晚署代早證。15部電子全文下載並計哈希，34完整來源段及7固定原始行塊。8文件已固定提交回讀完全一致；本批沒有新的書影或逐字影文終校，未新增正式案號。主線仍B87 a3d682a79bab272482e6c7911f32aaa41496ac79，等待接收。下一輪優先主線新接收或未收完整原文及高價值歸屬，不重複此17處或阻塞兩種指定刻本泛搜。


## 2026-12-22 19:30｜B86續名醫類案451匿名承接窗口全文橋接及59個低匹配定點核查
[固定交接](../B86_ADJACENT_BRIDGE_20261222/README.md) dca9de266635ccd8625062feece3d82cfcb0f5be。主線固定B86 451個窗口原文與Kanripo固定c2a5a840685320b3d36dd5d5fb31722e736912ed逐段重放451/451一致，356與既有AUX區段重疊，95無舊AUX區段重疊。早期四庫77卷245強平行，其他13電子古籍147強平行，392是來源回接候選非終審。餘59全部定向實讀，確認7處他醫/引書、9處未決、餘43各分完整原案／異文／多聲部／可能平行。固定卷52 L103–108揭晚書合兩小兒；卷56 L336–341七歲先君、十四歲余令、二十三歲復發，父子分層；卷2 L290–292何瀟川（電子何瀟用）及卷26 L495–500錢思習子室恢復姓名，卷60九歲瀉案補中期疳積，卷18紫癜風補初發病程。乳巖、乳癰、咽喉、筋疝等窗切分患者和通論。56檔全部遠端逐字回讀一致。未新圖校、未全庫去重、未改main或主線。主線仍待接收；下一步優先其最新接收狀態、實質完整案文漏收，已處理451／B87不重複泛比。

## 2026-12-22 19:40｜B86/B87十二加一高價值定位原圖核證
[固定交接](../B86_WYG_IMAGE_REVIEW_20261222/README.md) 51f854fb01e5ad06a69116cd86b102ecc1c71d4e。文淵閣763冊992頁、764冊660頁原始DJVU共183493626字節已[私庫正式歸檔](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-wyg0763-0764-20261222-v1)並[兩包遠端重新下載cmp成功](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51047798418)。核實13個定位、19個原圖頁：抵聖湯非抵當湯（763 p922），原圖何瀟川非電子何瀟用（p42），錢思習子室原圖年三十/三十餘且次年生子（p65/619）；764 p49兩小兒確分開，p134先君/余令及數具非數其，p240–241九味非丸味及中期疳積被晚書省略。763 p910次日復痛前藥、p919四劑稍緩數劑安，未將晚本異文作早案病程。B87指針p674明第十六論、對應案實第十五論p724–725（第十六論題p726），修正上一批對章次的說明，不默改原書。7檔全部回讀完全一致，主線仍B87 a3d682a79bab272482e6c7911f32aaa41496ac79 待接收；不增正式案號，未改main或主線。下輪可著重剩餘有實質差異的具體醫案或主線新的未覆蓋候選，不重作已回圖13處。


## 2026-12-22 20:09｜B86第二批完整病程、案界及醫者來源回圖
[固定交接](../B86_FOLLOWUP_20261222/README.md) fc4e82e65c28b65125838501241fc7dc1e420e1d。14個既有定位實質覆核：7個回四庫原掃12個來源區、3個新原件回圖、3個電子來源、1未決。原圖證明149兩儒者案合寫，358兩早本分立文字，140/170復得完整後續病程，12/229/399方藥或階段差異不得默改。235及386見《證治理會》卷三186–188頁薛立齋署及連續又治（抄寫年代未決）；451《增補萬病回春》卷七15頁第一人稱余及末未見愈，非可靠薛親診；336《治法彙》張三錫自述及圖書集成引書分層建議隔離（原PDF404，電子來源可查）。233《證治大還》、351《外科心法》電子來源待圖，387仍未決不再泛搜。兩份完整原件278頁已[私庫歸檔及獨立逐字節復驗](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b86-attribution-witnesses-20261222-v1)，[驗收](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51053230020)成功。五檔遠端逐字一致。主線最新a3d682a79bab272482e6c7911f32aaa41496ac79。不改main或主線、不增加正式案號。下一輪優先主線新接收／確有新增患者敘事的文獻，或未完整的早期底本明確缺口。


## 2026-12-22 20:37｜七種後世醫籍電子補收及《醫貫》原圖
[固定交接](../LATER_CASES_20261222_B06/README.md) 50ae868074e9fb570c1f01608560ce78987ed649。七種20,011段機篩、182姓名召回，23個原段27個完整敘事/隔離聲部跨度(2,726字元)，全文原段重放一致；14個定位補24早期完整原段，非新增病例。方健甫妻復發、胡成甫妻妊娠久痢、汪中翰側室產腹痛、靳閣老夫人中風樣症恢復完整病程及姓名；沈書數刻/早本數劑待圖，滑數/洪數及其他讀法保留。《證治理會》185–190頁逐圖補四患者（186薛署及187–188承接，疑字標明）；《醫貫》卷五14–15頁另2記錄，p15實圖「就診于立齋先生」「一臭蟲」且前一普通法不計患者，p14小兒耳膿匿名隔離。原始PDF44頁9,709,759字節已[私庫發布](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-yiguan-ssid12153006-20261222-v1)及[遠端cmp驗收](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51058662583)成功。外科理例06028 176–177實圖確獨活寄生湯，發揮作加味敗毒散；三患者分列。8檔遠端逐字回讀一致，主線仍B87待接收。不改main/主線、不增正式案號。下輪優先主線接收及新明確缺口，勿重掃這七書及兩受阻刻本。


### 2026-12-22 21:06｜B86 末批四组原图补证
- [固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/bba7a3c6610f7e1cb87812e5654bfcc5cb5ccfb5/research/expansion/xj08-aux-source-acquisition/EXTRACTION/B86_FINAL_IMAGE_20261222/README.md)：102、160、233、351 联接早本实物，5个物理页；四条均为既有主线候选，非净新增独立案。102臂/背异文，160个案与后续通论界限，351两位不同患者及原早本病程，233原图具名薛立齋连续案组（末案未独立署名）。
- 新归档 CADAL02055080 原始104幅，资产921677176，Action 51064853693 远端复取cmp与SHA通过；其余资产复用。未改主线或main。


### 2026-12-22 21:09｜后世散见 B06 七组回图
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/25435198191d3daf5cb595ae18727cbc252c912e/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_B06_IMAGE_20261222/README.md)：8物理页7组完整案文，靳阁老夫人「飲食難進」与电子「飲食頗進」相反；左□尤甚实为左關尤甚；边华泉「服痛」原字实见，保留异文。其他病例复发病程及案尾均留存。未计净新增，未改主线。


## 2026-12-22 21:41｜B07 後世醫籍引案及早期原圖補充
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/456198d778e4b27b4ddd5a1870a526b238ab7934/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261222_B07/README.md)。11書12電子見證58,947段定向機篩、114姓名命中，22個完整引案/短引/隔離跨度共2523字元，29早期電子原段與16固定原始行窗。重點：李時珍《本草綱目》卷十五寒疝、卷52居庸七人受傷引案（原圖確認薛己，早《外科心法》完整病程，群體事件不得拆七案）；黃承昊《折肱漫錄》原圖回接徐克明、王進士王汝和（非王車駕王用之）、李北川、高如齋。王汝和早圖升麻/晚引山梔；四歲兒早《保嬰撮要》服鎮驚藥後益甚，晚書作先愈；《審視瑤函》兩眼症患者早本分開；乾隆十九年同姓薛氏隔離。四原件589頁幅已[正式私庫歸檔](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b07-bencao-zhegong-20261222-v1)，[獨立下載cmp及SHA校驗](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51071260023)通過。11檔逐字回讀相同；不稱新增22個獨立病例，不改主線、main。主線仍B87待接收；後續只在實質性案文／歸屬缺口或新主線接收上推進，不重查此11書。


## 2026-12-22 22:10｜B08 後世原刻查證及HCH疑字案界覆蓋層
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/49c3e6325392b1b3b14d5e29e4d72232423db420/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_B08_IMAGE_HCH_QA_20261222/README.md)。8組後世原刻與早本、20個HCH既有源ID的定點校核（19實圖頁、22處文本／疑字／標點操作，包含同見證重複ID修訂及保留疑字）。《景岳全書發揮》原刻確記鎮驚藥而愈後復搐，早《保嬰撮要》為服藥後患益甚，電子未獨自誤錄；附按小字評疏與患者案文拆分。《審視瑤函》原刻確寫日晡，早本兩位患者各自成案。冷廬原刻頭偏非顧偏、遂非逐；右脇痛晚書略去死亡轉歸，WYG 0763 p494與HCH 177L–178R（絲客姚〔荃？〕）復得完整病程。HCH 73歲婦、痰喘昏憒、發癍、口噤、導濕臂痛漫腫、肝火血燥、亡陽、山茱山藥等實圖訂正並保留疑讀；不默補版本差異。五份公版原掃494頁幅、83443839字節已[私庫正式歸檔](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b08-jingyue-lenglu-shenshi-20261222-v1)並[遠端重下載cmp及SHA](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51077124692)成功。五檔遠端逐字回讀一致。主線仍B87待接收；不改main/主線，不增正式病例號。下一輪優先主線新回執或其餘HCH實質疑字，避免已完成引案重查和兩受阻刻本泛搜。


## 2026-12-22 22:17｜HCH 疑字及歸屬二次續批
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/893a25a667e232f594badedda98a5330c4386722/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_04_20261222/README.md)：26個既有源ID、27個物理頁（含278前批重用），28項字／疑讀／標點修訂及19組早期固定原行窗。最重大修正70R馬生案：『癸卯春人日』是日期不是『父邵春人曰』；下堡顧氏會間梅村（早文許梅村）傳問，患者馬生，舊人物署名不再沿用。151L明先母而非先姊，石閣老太夫人另一病例且不治。顏僉憲非夏某；牙病八個短記獨立子跨度，沈大尹B15-18既有，不重收。李序菴、機房蔡一素、僉憲高如齋等辨名及多項案尾/評語分離；汪涵齋藥名、盧氏穴名及部分漫漶仍疑，不補造。全5檔逐字讀回一致，無新增原件、複用既有私庫。主線未回執，不改main/主線、不增案號。此批與22:10批合計46個既有源ID定點核對，成果為修訂及歸屬，不是46新增患者。


### 2026-12-22 22:18｜HCH四層勘誤機讀接收總入口
[固定總索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/33811c9cd6722d6f532aa029e7df9221d2a2f4f8/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_CORRECTIONS_20261222/README.md)，61不重複source_record_id（其中60出自B05–B17，1為早批舊定位補全文），含4批來源資訊、原首錄、修訂稿、案界與共享結語，全部有文字前提之覆蓋項與原首錄完全匹配，未發現衝突。三分片加說明4檔均從固定SHA逐字回讀一致。這是主線直接聯接HCH.jsonl的接收層，不改原稿、不算61新增醫案，尤須注意馬生案錯認邵春人、先母、藥物及病情差異等修訂。主線B87尚未回執。


### 2026-12-22 22:35｜黄承昊本长案完整叙事增补 QA05
[固定接收入口](https://github.com/rilakkuromi/xue-ji-corpus/blob/bd40ccb14c0da5d83509b8733767f2458383f72c/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_05_COMPLETE_NARRATIVE_20261222/README.md)。实际回图11个物理页，六个既有源ID完整叙事修订另补一处相邻评段，1685字符（含标点及分层提示）不计净新案。沈察非沈榮（早本同），评者右腎非左腎、补原漏某司理转述及沈孝廉、自身试药比较尾评；梁厚齋重扫及仲景理论与病程分界、小引陈月坡真实建议者、父亲与评者相隔的叙事及通论恢复。修订稿保留旧文和疑读，未改main或主线。主线仍B87待接收。


### 2026-12-22 22:39｜《全九集》首筛覆盖欠明确位置补核
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/58a520e4c774c82c3b069b1cbdfd31b55699d5e9/research/expansion/xj08-aux-source-acquisition/EXTRACTION/QJJ_COVERAGE_CLOSURE_20261222/README.md)。17幅旧记录仅标至少一侧，本轮逐幅核读34个半叶，未见独立具体患者叙事，原250幅首筛台账的这17处已补明确；两处旧漫漶继续保留，不重复取图。

### 2026-12-22 23:51｜后世医籍 B09 景岳全书病例语境、署名和完整来源段落
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/b598f24b9adb1f5b6e7e1ea51dcce7040c3d519a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_B09_JINGYUE_20261222/README.md)。实际收集220个完整来源段落、28221字（含标点），216景岳、3冯氏及1本草。七书45467段完成机器定向筛查，不是全量人工通读。早源相似召回192段，不能据此自动合并；28段未达阈值，也不据此算净新案。四库原图明确卷47耳病儒者及魏生、陈姓、茅姓共四患者为景岳「新按」，与电子版「薛按」不同，隔离为非薛氏亲诊；另五条核实薛按及早书对应。两件原扫476幅、14788944字节，[正式私库](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b09-jingyue-20261222-v1)及[远端重下载比对](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51086433774)成功。35个文本、代码、清单文件从固定提交回读与本机Git内容哈希一致。不改main或主线、不分配正式病例号。

主线截至23:51仍B87（a3d682a79bab272482e6c7911f32aaa41496ac79），未见新回执。请主线优先接收HCH冻结347条及61-ID覆叠、QA05六原ID加一相邻评段；保留两条非基表ID，勿用inner join丢弃，QA05在重叠HCH-S2-B17-T14优先并保留双重来源；四个null文本条目为案界/共享转归，不得抹掉文本。独立复核合计67个源ID（65基表ID、2非基表附段），不是新增67案。待主线输出接受/排除/未决回执；两个指定刻本无新线索时不重复泛搜。

### 2026-12-22 23:55｜B09未强命中段落原图实证补充
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/1119dfb2e4b359af01133adeef7f4670d8760d8f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_B09_JINGYUE_20261222/SUPPLEMENT_IMAGE/README.md)：原图复查8个来源段，1588字符、13个子跨度（12个具患者/见闻及1个经验合述），不计新增案。206朱宏仁、沈氏、无名男子、妇人4案被电子版连为一段，原图圈号明确分界，且2处「庥」实为「疣」；092太乙膏丸电子少丸；018两件误治死亡未署诊者；199单患儿与经验性合述分层；163虽自分必死但实愈。八源段原文不覆盖，原图位置、异文及子跨度为独立覆叠。无新增原件，无main或主线修改。下一批应优先处理未回图的高价值候选、主线新回执，停止重复检查已确认的文本。


### 2026-12-23 00:19｜B10 后世医籍完整叙事与误署溯源
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/00548e08bd08628708ed928bc501f7b82b732678/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_B10_ATTRIBUTION_20261223/README.md)；[资产及回读凭证](https://github.com/rilakkuromi/xue-ji-corpus/blob/00548e08bd08628708ed928bc501f7b82b732678/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_B10_ATTRIBUTION_20261223/ASSET_RECEIPT.json)。13个完整来源段、2436字符、37个子跨度（27具体患者或具象事件、10泛述），景岳10段中补齐B09遗漏3段；原图区分多人混段、医者与见闻，纠正药名字形。东京大学本草彙言原图明列薛立斋曰两案；本草纲目原图注明张子和，儒门事亲原图实见早文苦苣及患者自思食，后世变为胡卢巴及一医教服，眼案不可直接归薛己。寒疝系既有明刻外科心法所见，不重计。冯氏实际卷16/17三患者补完整原段。六个正文/程序文件固定SHA回读逐一一致。景岳四件645页、22242474字节私库[远端复验](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51103771751)通过；冯氏两件、东京三幅及儒门事亲原件已本地取得、归档工作流51106239218/51106583394尚排队，不报告已经远端归档。下一轮先复核这两项工作流，再接续HCH QA06长案（124–128、212–214页）原图，主线B87仍待接收。无净新增医案计数、未改main/主线。

### 2026-12-23 00:22｜B10 远端验收完成；HCH QA06长案复核
B10全部10件原件已通过三个工作流独立远端重下载校验，共44,716,613字节、1085扫描页/幅（东京三幅仅为关键页，不是全书）。[更新后固定资产凭证](https://github.com/rilakkuromi/xue-ji-corpus/blob/637f2a9b7c385348d03086b9d565396468a47ab8/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_B10_ATTRIBUTION_20261223/ASSET_RECEIPT.json)，[本草彙言/冯氏](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51106239218)，[儒门事亲](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51106583394)。所有大小及SHA-256与本地原件一致；不需再重跑。
[HCH QA06固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/f9adc1b9eef74325884a7d3e5a07bc77f79740a4/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_06_LONG_NARRATIVE_20261223/README.md)复读124–128、212–214八物理页，共4个既有源ID、1422字、7处纠偏（两项实质修订、两项边界/医者确认），两文件固定回读一致。沈大方妻赵氏「未竟夕」而非「未竟劑」、山妻等确为原读，庚子及甲辰病期为同一患者，署名丈夫；秉字仍疑。朱绍证词为立斋治，评者自述不作薛亲诊。累计独立复核71个不同HCH源ID（65+4基表ID、2非基表），非新增医案。主线仍待接收。下批优先补未覆叠且有完整性/归属疑点的HCH案，并查主线是否有新回执。未改main与主线。

### 2026-12-23 00:25｜HCH QA07：完整长案、亲属称谓与相邻医论
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/5d202fd4ac4d688e7b9006e96a2b05907047a35d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_07_LONG_NARRATIVE_20261223/README.md)，14物理页、11个先前未列入QA01–06源ID，2323字符，4处实际修订（3项B06-04、1项B08-17），另2段相邻评论；三文件远端回读一致。25R父号为葵陽公非蔡陽公；原漏邪氣及一段评论已补，后见假设不能作实际治验。75L「陽山之內」由前段太守朱陽山明确为其妻，非地名或前案本人。沈尼文敝止原字确认；韩用之及陈履贤等完整病程和独立案界、末附评论确认。B06-06此前QA04已有修订，不重复计。累计82个不同HCH源ID（80冻结基表ID、2既有附段），不计为新增医案；QA07新增相邻泛论单独保留，不计入82。下一轮接续仍未覆盖长案，检查主线接收，不泛搜受阻指定本。

[QA01–07机器可读统一接收索引（82个不重复源ID）](https://github.com/rilakkuromi/xue-ji-corpus/blob/7e8b211fdb2f4b0c6d8757477d8935b4255813be/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json)：固定路径、行号、优先级与字段名已逐条收集；唯一重叠T14保留双来源，四个null仅案界/角色，不可删除原文；两个基表外源ID保留。该索引远端回读完全一致。主线可直接使用，避免逐批拼接遗漏。

### 2026-12-23 00:28｜HCH QA08：亲属、官职与多期病程
[固定接收](https://github.com/rilakkuromi/xue-ji-corpus/blob/6eedb7263d19adb4f79bef5ebf0559ad73cca14a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_08_LONG_NARRATIVE_20261223/README.md)，7物理页、5新增复核源ID，910字符，2项实质修订及3项案界核实，2文件固定SHA回读一致。黄伯邻末段为盐法、道出于苏（督字疑），非药物文字；吴公南肌肉尽削，评者家属见闻；凌云汉婚后复发属同一人，凌云霄是不同患者。更新[QA01–08统一可机读索引87项](https://github.com/rilakkuromi/xue-ji-corpus/blob/cfe148598c3b194cf9a3d4be856428b7b671833f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json)，全部固定回读一致。累计85/347基表记录有定点原图复核或改订，另2基表外源ID；这不是全书逐字终审比例或新增患者数。B10十原件已验收；下轮继续未覆盖高价值长案，不重复QA01–08；可优先B12-12(164R–L)、B12-02(158L–159R)、B12-15(171L–172R)、B12-23(175L–176R)、B13-09(179L–180R)，查主线新回执。

### 2026-12-23 00:34｜HCH QA09：病名和早源归属
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/da79242fe725d835761eb518820713968d53ecba/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_09_SOURCE_ATTRIBUTION_20261223/README.md)，9原页、9新增复核源ID、1291字符，3处实质修订、6处边界/声部，另完整评语1段；4文件固定回读一致。苏龙溪小便短少原为肺腎虛非肺脾腎虛；李北川误汗为變痙（四库痓）非變症；钱东圩繼又非繼一。四则早源薛氏个案及李北泉后评中嵌入评者自身咳嗽经历分层，保留四库行窗。更新[QA01–09统一索引96项](https://github.com/rilakkuromi/xue-ji-corpus/blob/26b80ac796065ad3c9eef950e726de2fb05eab0d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json)，94/347基表记录有定点复核，非最终字校或净增病例。主线仍B87未回执。开始查漏：用冻结347条定位计算尚无病例记录的页面，重点抽查连续无定位段，原页逐幅筛查是否漏患者叙事，不自动认定未覆盖或新增独立案。

### 2026-12-23 00:45｜HCH 来源定位与 QA10 实证差异
[早源辅助索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/15cce4e8c6d6bc147477ed5032c48c89bafcb327/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_SOURCE_LOCATOR_20261223/README.md)：用四库卷1/2/3/4/20固定文本12字连续锚点定位，343有正文来源记录中232个候选（148强、84部分/歧义），111未达门槛、4 null不参加。不是全库去重或实际新案认定，提供出处行窗、覆盖率及代码；5文件固定SHA回读一致。依据此索引定向回图，发现真正原录误字与版本异文须区分。
[QA10固定成果](https://github.com/rilakkuromi/xue-ji-corpus/blob/d367a5eb2915d145e9a9e6d20d95a656ec75ecaf/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_10_TARGETED_DIFFERENCES_20261223/README.md)：22物理页、26源ID（25首次覆叠、1续纠正）、2974字符、37组改动含旧修订两项，另2段附注。实际回图发现100R小字「二顧是父子也」说明前后两患者有亲属关系但不合并；陈梓园与朱阳山是舅甥非翁婿；三十二日而非二十二，兩顴赤色非糞赤色、蓯蓉非茯苓；補水母系HCH实印（旧火母、四库土母）；62L方中山梔非四库升麻，289R煎非四库導，保留独立版本。另生薑二兩等临床重要字形订正。4文件固定回读通过，[统一机器接收索引121项](https://github.com/rilakkuromi/xue-ji-corpus/blob/ed36fc58ba3b9fa560c0e160bb6b405cfd552e69/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json)，119个基表ID（34.3%）经定点影文复核或改订、2基表外记录，不能作全书终校百分比。B17-T29追加煎字且保留先前校订；同图的重复历史ID都保留，勿报新增病例。主线B87未回执。下一批继续按早源差异择取高价值原图，不做无差别重查。

### 2026-12-23 00:54｜HCH QA11 及无定位页查漏
[QA11固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/2bb32057924712f5d1de11a7f20c51f66849c623/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_11_TARGETED_DIFFERENCES_20261223/README.md)：26原页，21个首次覆叠源ID，2201字符完整案文覆叠，17组修订（含1疑字提示与1标点）、2条编者附注。朱佐患者自署原日期为嘉靖甲辰十二月望后二日，非二月；111R–L后评“先生为子”明确早层母子关系，122R明确吴北川案由咳嗽门移入伤酒，供跨门案界及归属识别。两足肿、精神善怒、热从腹起、导湿等确切订正。四文件固定回读相同。[QA01–11统一接收索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/2e93f44470a543121f3450b2e21b5eb16f8182e0/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json)累积142不重复源ID，包含140/347基表记录（40.3%）及2基表外记录；不是全书终校率或新增独立医案计数。
[无定位页查漏](https://github.com/rilakkuromi/xue-ji-corpus/blob/0f99099b13cd057a845a1833668429dfa2f14ef6/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_GAP_BODY_REVIEW_20261223/README.md)：103页未有源记录定位，按原覆盖台账过滤后72页待针对性复读。实阅25页49有字半叶，未发现可独立提取患者，269L一段编者自述试用经验单列；尚47页未复读（之前已有首筛），不宣称全量已复核。下一批先处理未覆叠且高价值早源差异，若发现疑似漏案补全文，再核主线接收；不重复取件、不改main/主线。

### 2026-12-23 00:55｜HCH QA12：更大批量定向回图，自校纠偏
[QA12固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/d66420bbafb77f9d9aedd8bfb09e8cc651691d44/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_12_TARGETED_DIFFERENCES_20261223/README.md) 18原页、24源ID（23首次覆叠，1补充QA11的B09-08），2389字符及17组修订（含疑字与标点），3文件远端回读一致。沈大雅署名鑊潭、後投原图确认；杨启元素勤苦：姓名断句、发痙非发瘧、治后痙愈；李蒲汀案得子为同患者后续；賀立庵转述賀岳孕妇诊治与评者本人内人另案。黎仰之、芎非芩，黑點及辭不治而非難治；原图3000px放大复核QA11“必兼食”应为“必煎食”，自校纠偏并保留旧记录。不同版本明确异文不得强行替换。更新[QA01–12统一接收索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/112d15b51f4594ce04938a4ba9bfcd5dd083d588/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json) 165不重复源ID（163/347基表，47.0%；2基表外），固定回读一致。并非全书逐字终校，非净新增医案。继续处理剩余高价值未覆叠源段；主线接收仍须独立确认。未改main或主线。

### 2026-12-23 00:58｜HCH QA13：未定位早源的病案及评者叙事
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/f99235aa2e708bed476138c99e6ddd655f560171/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_13_UNLOCATED_ATTRIBUTION_20261223/README.md) 15原页、11新源ID、1381字符、3处字词订正，3文件固定回读通过。7条评者/亲属见闻与自观察分层，如吴公甫病程非敘者诊治、表兄沈鸿生为见闻、四十五六岁指麻遵先生遗教、六旬目痛自治等均不能归薛己亲诊，另4条患者病程保留余声部未定。机器未定位早源不意味着新案；请主线阅读各条boundary_notes（不仅corrections字段），保留原图坐标、原文及声部证据。更新[QA01–13统一机器索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/df53095f5fb4577ca69b12ccd97a67c18df9bac8/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json) 176源ID（174/347基表，50.1%；2基表外）。剩173基表记录尚无这一类定点覆叠记录，非全书未阅读；下一轮优先未定位早源长案、评者声部和可能漏录的实际患者段（不得以净新增数量衡量），并继续检查主线接收。未改main/主线。

### 2026-12-23 01:05｜HCH QA14 与明医杂著早源定位扩展
[早源定位增量](https://github.com/rilakkuromi/xue-ji-corpus/blob/780a7514640e2bb9c44ba1393799052f1f3c0f7e/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_SOURCE_LOCATOR_DELTA_20261223/README.md) 补入固定四库卷21–24（皆明医杂著，4原文blob验收），以同一规则重跑：40此前未定位候选（29强、11部分），另9条候选重排；总272/343有文记录有候选（169强、103部分），未定位71不等于新案。3文件固定阅读一致。不是全库去重或主线重复提取。
[QA14固定成果](https://github.com/rilakkuromi/xue-ji-corpus/blob/12974e2e0a3ac74cd2b0472c0ff3a6382bc4d1e2/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_14_ATTRIBUTION_20261223/README.md) 45原页、45个首次覆叠源ID、3518字符完整覆叠、13组调整。53R「妾媵素多」原图放大与明医杂著卷23 L334–337同证，患者为陶天爵本人而非其妾，气恼非气惫；178L无名儒者与甥范允迪相邻两段，分别可定位卷21/23，保留两文献位而非强合。208R羌活非芍药，152L李宜散非李宜斋，288R唾痰非嗽痰，196R–L原注「今移入痰嗽後」补齐，26–27页补评者初犹间服句；同位历史ID及相邻评语分层。3文件固定回读一致。新增机器字段attribution_after_review并列原来归属，区分其他施治者（陈月坡、金尚明、賀岳引用等）与患者自述，未授权推断不得归薛亲诊。[QA01–14统一索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/9161ac85aee1f40f7a5a9055e9d9ebf49408c553/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json) 221源ID（219/347基表，63.1%；2基表外），远端回读成功。主线HEAD B87未变，仍待接收。后续继续剩余高价值正文，不重复已交45条和早源查询。未改main/主线。

### 2026-12-23 01:12｜HCH QA15：卷上、卷中案界及医者声部
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/d6e8295e297c00855e111a2d18d09d0d97bbd1a9/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_15_ATTRIBUTION_20261223/README.md)：31原始PDF页、37首次覆叠源ID、2344字符完整案文、7组修订（含原印异文和疑字）；另4条原位评语/小字记录。43R原印中風不同于四库中氣；101R补漏小字，116R保留生〔養？〕与四库生發的读法；51R男子与51L妇人共享「俱不從余言，各執…而殞」结局，两患者不合并、未采用建议不当作已治疗。44L先母与早源卷1一致，88L明确许学士引案；120L–121R李少宰回引、122R吴北川移门、78L/230R–L谭侍御跨门重出；79R编者自述划出。四文件从固定提交回读一致。[QA01–15统一索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/b9f4396c5f5ae28e6d37ea293cf4d8daaee8a745/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json) 共258源ID，含256/347基表（73.8%）与2基表外。剩91基表ID尚无定点覆叠；另有47无定位页待复读，早前皆有首筛。目前仍非全书最终逐字校定、净新医案或已被主线正式接收。继续剩余未覆叠高价值案文，复核主线新回执，勿重做已交批次。未改main/主线。

### 2026-12-23 01:14｜HCH QA16：共有转归、治疗指代与跨册原文
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/363a9680bff1002a4d306491e4387c079c76465a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_16_REFERENCE_BOUNDARIES_20261223/README.md) 实阅42物理页，47首次有文源ID（3179字符、10组字词调整）、3 null指针真实回接、3附注。197L–198R陆中舍「用前丸未数服而歿」的指代由前文碑记丸及后文黑丸子证实，并非之前武职用而愈的八味丸。207R两男子共享「悉用…而愈」结局，同位重复ID保留但不重计。15L「立斋先生云」连至16R「尝治陈湖一男子」为薛氏引语；154R回评153R曲汝为和153L老人非另案；182R–188L跨册间隔183–187均为封面空页，原文接续；208L刘天锡「小便如故」后换方愈，不误作先治即愈。5文件固定回读全部一致。[QA01–16统一索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/497717b4d06104fa5317a724a3ea05a070c6fe5b/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json) 308源ID（306/347基表，88.2%，其中3指针；2基表外）。尚41基表ID无定点覆叠，非最终字校或净新增病例；另47无定位页此前首筛已完成、仍待复读。继续剩余41条及主线接收核查，不重复找版本。

### 2026-12-23 01:19｜HCH QA17 与整库可直接接收版
[QA17固定成果](https://github.com/rilakkuromi/xue-ji-corpus/blob/bd0fdd2a1f704403b82cc6adca4a2cc1508fb386/research/expansion/xj08-aux-source-acquisition/EXTRACTION/HCH_QA_17_FINAL_SOURCE_IDS_20261223/README.md) 实阅30原始PDF物理页，最后40个有文基表ID（2309字符、11组订正）及1个null指针回接，2处附注。227R原图及四库同为两目如緋非如綿；272L柴黼庵非柴蒲庵；263R明载四条由下部瘡腫門移入，供主线处理重出现象；212R后者只说後果然，不能沿用前男子歿；285R–L吴江史万湖云属见闻无药自愈。112–114原图及已有B02第8–12条各自正文核对，最后指针完整解析。五文件固定回读相同。[QA01–17统一索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/e2ca303c118d1261fa3c63a117259c5546a8566d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_OVERLAY_INDEX_20261223.json) 349不重复记录键，347/347冻结基表（343有文、4指针），2基表外，所有ID有影文复读或修订、案界或指针记录。**100%是冻结记录的接收索引覆盖，绝非全书逐字终校或新病例完成率。**
[整合接收包](https://github.com/rilakkuromi/xue-ji-corpus/blob/9efb9e4680277fbca37bfd012af2dc53302a8d7b/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_READY_20261223/README.md) 不需主线再拼17批：实际读取18份固定覆叠文件，按行逐一校验键与优先级，得到14份可直接导入JSONL、369个源记录（347基表、20早期未重新覆叠支撑记录、2辅助），365有文/4指针全部可解析，146条基表实际文字改变、197条有文未改，全部保存原录、复核角色及证据链。14数据文件与清单从固定提交回读逐字节一致。25带疑字/编辑标记源记录单列，不以完整性掩盖疑读。主线HEAD a3d682a79bab272482e6c7911f32aaa41496ac79 B87仍未回执。后续优先补47个无定位页的实际漏案和25处残留疑读/人为省略（不必逐一最终终校）；再转其他已有高价值见证，不重复HCH已完成覆盖。未改main/主线。


## 2026-12-23 01:43 痘疹源案接收补强
[固定完整交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/2f1728567f4308e7a82107eeca8233363e120d3a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/DOU_READY_20261223)。65条嘉靖NCL06167候选从既有锚点升级为附图栏坐标的完整叙事；388条NDL冻结记录皆有双电子源候选定位状态；六条四库范围未定位的案文在早稻田底本完整电子文中实见；WUL E1445 13组原图对读，分开保留版本异文与疑读，不新增正式案号。主线可直接读取本包，勿以定位数替代净新病例数。


## 2026-12-23 01:49 后世《古今醫案按》补强
[完整交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/eaffe2988d313c5b58810143948ae6d4404ad0de/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GUJIN-AN/FULL_PASSAGES_20261223) 131原段全文（卷一至九姓名及相关承接，包含9个前索引外段、25评议隔离），13段显式患者/评议边界、173早源关联完整段。重点注意卷九115不同版本姓名和叙述施治者，以及九144腹胀痛否定冲突；不得把晚源当作新独立病例或从命中词自动认薛亲诊。


## 2026-12-23 01:54 《古今醫案按》卷十补强
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/9511a5bb4188c0e350b3f6a174dc58544ea1138f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GUJIN-AN/V10_FULL_20261223)。53完整来源段，两个此前未纳入AUX355条的名医类案早源病例全文及原图（卷9 L887–890、L891–893），晚本一条明署薛用、另一条承接，不宣称净新增。乳瘍62早源已定位；尤至英妻来信、李閣老子第二施治者、四岁患儿治疗前后异文都有交接。结合上一轮卷一至九131段，相关源文可直接读取。


### 2026-12-23 01:58｜《名醫類案》早源回溯补交
[固定12条原文及晚源映射](https://github.com/rilakkuromi/xue-ji-corpus/blob/1e68329df7100ebaef2583d3e9631302b52c25be/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MYLA/AN_BACKTRACE_20261223/SOURCE_SPANS.jsonl)。以已交《古今醫案按》184段限定回溯范围；14个未入早期355基表且本地索引未覆盖的强匹配位置，排除刚补的卷9两条后，本次12条完整原段（卷6、7、8、10）。其中10段含候选叙事（包括1段三人共享转归），2段隔离（匿名鬼击、明署吕沧洲）；卷10 L675–678、832–836、1062–1068原图实际复读，物理页809、813、819，9段固定电子叶码已定位、尚未逐图校。卷7二十岁耳痛、卷8怒便血和阴门不闭三条早本未署名而晚本明确署薛，保持异文；三患者共享结果及小字评语区别。全部固定JSONL远端逐字回读一致；只作为来源补充，不计净新增病例。下一轮先查主线有无新接收，之后可对9段电子定位回图以及仍未交付的具体早源漏项，不重复泛查。


### 2026-12-23 02:10｜回圖補強早源、景岳引案病程及案界
[《名醫類案》9條回圖覆疊](https://github.com/rilakkuromi/xue-ji-corpus/blob/43d3dd454062ea8b43cf99ad10cb066151602199/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MYLA/AN_BACKTRACE_20261223/IMAGE_REVIEW_09.jsonl)：前批12早源中最後9段已原掃物理656、661、680、725、733、744、821對讀，另核679、724、732前文。卷六腳發、卷七耳、卷八便血及陰門相關數段，前面實見「薛已治／薛立齋治」承接案群，屬原段無單署但有語境證據；卷七20歲耳痛原圖確為加減地黃丸料，與其他早本方名差別保留。卷八鬼擊無姓名、卷十呂滄洲明署，仍隔離。12/12現均有原圖和案界定點，非逐字終校。
[景岳8段完整來源與18子跨度](https://github.com/rilakkuromi/xue-ji-corpus/tree/a52a591bee64a432ab1a50d10b599f9f44dea492/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_JINGYUE_QA_20261223)：13個患者跨度、14早源完整窗口，8個晚段原圖核對；嘉靖心法WKXF-2第1–2頁及24頁實見早原文。陸司廳子仁初愈後冬脈復數、果殁火旺之月，晚《景岳全書》只留初愈，不能當最終成功。便毒凌待之、王文遠、胡判官三人各有早完整案文及嘉靖原圖，之前強召回僅胡；疣四患者晚本合段、早本分段，原圖俱薛按確認。其餘方名、脈象、歸屬異文單列。原件復用不重傳，四個新交付文件均固定回讀一致。主線HEAD仍a3d682a79bab B87無新接收，不改主線/main。下一輪轉可實際補新全文的具體線索，避免反覆核同一案。


### 2026-12-23 02:17｜《嚴氏濟生方》胎水案原圖及後世四案完整回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/43cc26e0ba3918b8d3ca8e26ca6d2645341d38aa/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_WITNESSES_20261223)：前次B05已識別胎水死胎案為濟生方舊引，今實取早稻田ya09 00558第五冊48頁PDF，第11幅左右半葉完整案文實見，存[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-jisheng-wul-ya09-00558-5-v1)，16,487,699 bytes，遠端重下載cmp+SHA一致（Action 51133219543）。宋代方書早源、1445醫方類聚電子舊引與廣嗣紀要明引共同支持主線 XJ08-ZZZS-WYG066-B87-W0461-A001 不應歸薛親診；1781日刊本年代本身不能證明早於薛。逐半葉原文、疑字、來源及歸屬證據已存。另醫碥、雜病源流犀燭四個具體患者全文和一個無署名泛例，六个早本完整文本窗口：顧大有父79歲、靳閣老夫人末次搐搦復發、經閉八月婦人終段未見於晚本；墜梯男子/墜樓小兒兩早本不同，不強合。17書定向電子標記篩查，22,499段；醫宗金鑑入口無正文，另16有文，未作全書人工審。五文件固定回讀一致。不計新增獨立案，未改main/主線，等待主線接收。


### 2026-12-23 02:39｜黃承昊本接收包剩餘疑標收斂，QA19
[固定接收補丁](https://github.com/rilakkuromi/xue-ji-corpus/blob/3f278ce159a0c46a1a7041e5809ecdf23d923080/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/HCH_READY_20261223/QA19_README.md)：13源ID（1組同位），12段舊案正文定向回掃及早本對照，18個實見物理頁。姚荃案原圖「單衣亦不敢著肉」訂正舊誤斷「著。內用」，屬鑑別反證；母病原圖心字與朱點、四庫苦水異文並列；斵喪太早原字，非斷喪；楊君爵生發諸經、張東谷嘘血歸源等閉合。徐克明舉沸/舉拂、汪涵齋單解疑形/萆薢早本不強改。50L男子是否承後兩患者共結未定，不自動死亡。25標記既定台賬統一為16閉合、6保留或部分修正、3結構標記；不重複同圖疑字泛查。不新增獨立案，3文件已固定回讀一致。主線HEAD B87仍未見回執，保留待接收。下一步有確切新原件或缺失案文再做，避免低收益覆核。


### 2026-12-23 02:40｜兩個婦產未決錨點回接與《醫方類聚》原書題署
[四錨點直接映射](https://github.com/rilakkuromi/xue-ji-corpus/blob/98095ec7c2cc931e2307376da58e5b3fec875755/research/expansion/xj08-aux-source-acquisition/EXTRACTION/B87_ATTRIBUTION_FINAL_20261222/POSTPARTUM_ANCHOR_LINKS_20261223.jsonl)：此前B03早本匿名八案已回圖，本輪不重做。直接把B87第75（六月產後多汗）和91（產後痢）未決ID與名醫類案卷十一L1381–1382、1371–1373完整早文及已驗原圖765冊876幅相連；另回接第66、85既有爭議，四案均不因較晚署薛而視為親診。識別早本同位、非新增四病人。
[胎水舊引原始證據](https://github.com/rilakkuromi/xue-ji-corpus/blob/bad485553d8d1384457fc650eb19a75bd5a6ea31/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_WITNESSES_20261223/YIFANG_V224_IMAGE_SOURCE.json)：本輪實取國圖醫方類聚第222冊90頁（實際卷224；識典的「卷八十九」是網站章節序號，已更正），江戶學訓堂1861重刊。原圖第1幅卷端、第46R明標嚴氏濟生方、52L–53R完整胎水案實見；區別OCR反止/原圖反吐、皺脚、分免。原PDF 24,740,425 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-yifang-v224-nlc-82150-v1)獨立遠端下載cmp及SHA一致（Action 51138080830）。結合宋方書原掃及早期引書證據，主線B87 W0461-A001應保留先代舊引層。1445/1477源書的1861傳本有限制，未聲稱親見1477原刊，宮內廳館藏圖像欄無公開圖。兩新數據文件固定回讀一致。主線仍B87無接收回執；後續不反覆搜尋同一書影，集中真正可解決的源文缺口。


### 2026-12-23 03:08｜《古今醫統大全》34条完整早期平行案文补足与归属核查
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/ab6c7e63904140585e2cb3db8e6eacd1b9a97c8e/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GUJIN-YITONG/B03_20261223)：B02此前已交晚本241段，本轮不重做，选定34条外科理例高匹配而薛氏心法/發揮弱匹配的段落，完整保存早期正文、来源和跨段续文，核明汪机原序载纳入薛新甫心法發揮故31条归属仍待定。3条在新取得的日本国立公文书馆卷十八书影实见早期署名：附骨疽王世祥（垣，7L）、好酒老妇腦疽（丹，23R）、鄭經歷丝竹空角生（丹，36L）。保留十五/五日、数尺/数寸、二月/三月等差异。另恢复張通北人案身份锚点、足疽次年续段；不将相同来源位置、一般方论计为新医案。67页原PDF已进入[私库正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-gangmu-najda-301-0020-09-v1)，18,174,135 bytes，远端重新下载逐字节验证通过（Action 51144178743）。3文件均固定回读一致。主线接收待回执；其余164条B02未决仍按真实价值筛选，先处理有可复核早期署名或缺失完整案文者，不机械复查低收益项。


### 2026-12-23 03:33｜《古今醫統大全》B04：38条案文早期回接及主线ID映射
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/a44176f05fe78e53436ec85510efbf5f0d7046c8/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GUJIN-YITONG/B04_20261223)：剩余164条中定向计算与实际全文对读38条；35条回接已有WKXF主线分段ID（B49–53）、3条保存發揮/理例完整平行未指配ID。恢复17处被晚本省略的身份称谓；蔡经本WKXF-2.pdf现存第2、3、22、24页回图核实刘贯卿、胡同知（非衚衕知）、凌待之、胡判官、王文远五处。胡判官初平新婚后复发至死亡属同一人；五处同段另起患者已映射既有独立ID，避免错误合案。早晚本作膿/作癢、蔥湯/前湯、肺證/脈症等及治疗环节省文均分列，未回晚本原图不判OCR原因。38条为案文/归属/案界处理，不计新增；B02 198条累计72条定向处理、余126条。三文件固定回读验证通过，原图沿用已验私库，不重新上传。主线HEAD B87仍待新接收回执；下一轮优先处理余126中实质性正文缺项和明确源案，不把一般匹配变成新研究。


## 2026-12-23 04:04（UTC+8）｜GJYT B05：完整早晚案文及实质差文
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/43fc575e8e2bd4e75fb4e4e9f6d8cec629510d8f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GUJIN-YITONG/B05_20261223)。40条（10条原无机器匹配，皆已取得早期平行；30条有正文、角色、案界差异）；7条恢复姓名并回接现有WKXF候选ID，附完整早晚源文。本批晚本书影实见24条，其中19新核、5复用既有B01原图，私库原件不重复上传。隆庆刻本证实多力/无力、一妇/一男等不同见证的实质差异；乳癰「敗毒」实图为「敗膿」，瘰癧痰盛脱「倍」；原电子底稿保持不变，修订建议另列。4个文件固定回读一致。B02待处理198条累计112条定向处理、余86；主线HEAD a3d682a79bab272482e6c7911f32aaa41496ac79（B87）尚无接收回执。本批非新增独立病例40，继续处理剩余有实质叙事/归属增量的条目。


## 2026-12-23 06:30轮｜WAKAN-EIDO B04：卷八及三卷接收小结
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/f723201c31284e25a7eb6904355b4c1e7b9cce0f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WAKAN-EIDO/B04_20261223)。实读卷八物理7–48幅（47卷終、48封底），接B01；22个完整相关叙事单元，20个有早文平行，两处匿名眼案归属待定（未算薛氏亲诊）。15岁肝疳案原《保嬰撮要》余，晚本出现求松氏并添难哺乳啼哭、神秘散等；《校注婦人良方》尿血一婦人晚本变一女，复发有增写；两例稟父省为稟气/稟腎氣；43R吐血女子末次人参药名省略，不能据省文形成临床方案。4文件固定回读一致，原PDF复用已验私库。卷三、八、十定向首读已完成，B01–04共62来源叙事段，非62新增病例；三卷整体非全书所有匿名患者的逐字终校。主线HEAD a3d682a79bab272482e6c7911f32aaa41496ac79 B87无新接收回执。下一轮优先将62段列出可直接接收的医者归属/身份/疗程冲突索引，避免重复处理既已确认的早文；其余卷仅在有实质性线索时继续。两种指定刻本仍按精准取件条件等待，不重复泛搜，不改main与主线。


## 2026-12-23 07:00轮｜WAKAN-EIDO 三卷接收索引及两条新早文回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/912ed32c262935e325a3d4cadac4c94c2d60efcd/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WAKAN-EIDO/INTAKE_20261223)；62段逐一链接B01–B04固定全文和原书影坐标，四原JSONL与GitHub全文回读相符。针对原6个无平行文段以本地15种书检索加正文复核，找到B02-11《保嬰撮要》痘喑L6532（明确先君，不是L6533），及B04-02《內科摘要》L105、314一儒者（晚本童子，添后治），另见《古今醫案按》L1395。58条有平行文、4条仍待定；B03-10仅方论匹配，B03-11可能一般方论，不强认患者。父亲诊疗或父子声部7段、明确归属冲突3段、身份改变16段、案界提示16段（标签可重叠），均有结构化接收建议。五文件固定回读一致。主线仍B87待回执。后续仅处理仍有实际案文或归属增量的目标，暂不重复三卷、已知匹配及受阻刻本。


## 2026-12-23 07:30轮｜WAKAN-EIDO 再补原始声部及案界证据
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/160bbaf76478bbbb55b13b861fb2e3526fbf3677/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WAKAN-EIDO/ATTRIBUTION_20261223)。B04-03眼角出烟雾定位《萬病回春》卷五50–51及《續名醫類案》卷十七13（四庫本卷22）原图，后者明署龚子才；保留他医层。B04-02《萬病回春》50页中一儒者及一般眼目昏暗治法分列，日本本童子合为后治之疑点有图证。B03-05/06万病回春卷七23页重见相邻两个独立病例，前案尚有龚署及《古今圖書集成》万氏幼科发挥引题冲突，非薛己亲诊定论。回日本原图改B04-03頓頓→頻頻、B03-10三陽→二陽；五条有完整补丁，62中59可回接、3待定。新原扫214页 [私库Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-wakan-gong-20261223-v1)，两文件逐字节重下载与SHA一致（Action 51198582790，成功）；卷七已验原件复用。三文件远端回读一致。主线HEAD仍B87无接收回执。当前三卷有效成果收敛；后续优先寻找前期尚未覆盖、明确有引薛或新增病例的文献，如龚氏医籍的定向正文查漏及来源比对，不重复这组62条。


## 2026-12-23 08:00轮｜龚氏医籍匿名转载查漏 B01
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/cc99711579da15b4ceacf4cf891c15f882468892/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GONG-CORPUS/B01_20261223)。三书18,475电子正文段，436广义病例候选、165个与11早书五字窗机器相关（萬病回春81、古今醫鑑4、壽世保元80），本次实际对读49个完整早晚来源段，7条复用已验卷七5个物理页书影。33页原图「久不愈」电子倒成不久愈；24页末次四物与早本四君；35页汗出与早电子汗不出、晚省后来复发。壽世保元4911早文分别20岁男子及给事张禹功、2954十四岁童子后段接另一男子，勿混案。恢复李北泉、凌雲漢、劉允功、顧大有父、楊永興之內、外舅、荊婦與鵠兒等身份。49条不等于新增独立病例，116条仅机器召回，下一轮筛选有价值的剩余项（完整案文/归属/案界），不机械增加后世重复。9文件远端逐字回读一致。主线HEAD仍B87无新接收回执；未改main和主线、未重复归档原件。


## 2026-12-23 08:30轮｜龚氏医籍 B02：匿名案恢复具名来源
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/8f5340c5d17da414795bd4cb764eda59c6c9d8bd/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GONG-CORPUS/B02_20261223)。B01余116条字符差文筛分，46条完整早晚原段定向对读、70条低增益平行仅索引保留；扩大早书至11种全部电子正文，新增48个机器相关位置并逐项原段/差文审读（3泛论排除），本轮94条完整来源单元、9条指定位置回图。恢复盧抑齋、馬志卿母、楊文魁、王清之、王文遠室、余時正子、顧斐齋、許梅村轉詢馬生、羅給事、楊啟元、孫都憲等，顧斐齋先由王竹西治、再薛氏且未全愈。壽世保元五136原圖風熱而電子風濕；73歲婦重按散亂、若服前藥與早微細/若間前藥分存；五72先母身份晚匿名，五76楊永興後連生七子原圖明載而電子漏；七84十餘劑奏效後截斷早本復竭，七85一論非病例。两份248页原扫 [私库Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-gong-shoushi-20261223-v1)正式发布并独立下载cmp与SHA一致 (Action 51209012203)。13文件固定回读一致。两轮213机器相关位置共143定向正文、70低增益索引，不计新独立患者。主线仍B87无接收回执；下一步仅整理实质身份、医者声部、案界、原图纠偏为可接收补丁，随后优先真实缺失来源/原文而非重复低收益转抄。未改main或主线。


## 2026-12-23 09:00轮｜龚氏医籍 B01–B02 实质成果回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/fcc449b3024e7588a4949b034ee8c83bccd0da7a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GONG-CORPUS/INTAKE_20261223)。以CORE及XJ08、XJ04、XJ05 61份固定来源解析4315条现有记录（含CORE1532案），对已交143段完整早晚来源建立便于主线接收的对应：131段有文本候选或人工回接，1段接回原四患儿群组，11段无确认具体案链接或为泛论。人工补回两位同病不同转归、三位共用转归等短段，标注邻案、第二患者和不能完成的对应，未判定全库最终重复。两个已归档《明醫雜著》原件重新下载，核图上海PDF229L「項間結核、兩眼連劄」、NCL PDF241R「莖間結核、兩眼連劄」，四庫电子为「莖間結核、兩腿連劄」；明确为涉及症状部位的源层差异，四库两腿尚待原图确认，不改写原文。11个文件固定回读逐字一致。B87主线仍无接收回执；无需再重复本组143段，下一轮优先尚未覆盖且可实际补足的明确薛氏叙事、原图证据或主线缺失全文。两种阻塞刻本不泛搜。


## 2026-12-23 09:30轮｜B11 萧京《軒岐救正論》及后世引案接收
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/3d9b5ce3814545796382fde5b81c891c7a9663f1/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B11)。26个电子正文79,739段定向姓名機篩273命中（并非逐段人工读，另1总目录及8路径404）；实际提取22完整原段43个叙事或声部分层，36有早源候选，5后医自身治案排除，2泛论或不明患者待定，不计新独立案。萧京卷五集中引录两段分别辨九及六个患者，并非书称「十条」「十五条」即病例数。曾奕昭、陈泰宇、连翔梧是萧京自己的患者；薛氏引案中的陈禅亭、罗工部、先兄及林二守各分层。四库0763原图17幅下栏实读陈禅亭、左尺微细，晚电子禅林、右尺微细；35幅一男子、先兄分案及邻文；四库0765第233幅《外科理例》独活寄生汤四剂，与此前嘉靖见证同、發揮CORE加味败毒散不同。方乾书信自述妻病、兄从浙江归诊（既有CORE标明兄指薛己），不可改为薛己自述。另黄伯邻和胎似非胎妇人晚本截断后续病程，七/十四/二十三岁发痫为同一人（先君/余声部）。14文件远端回读逐字相符，旧原扫复用不重传。日本公文书馆1079605直接403，识典古籍卷五仅文字可读；待有新合规书影入口再查。主线仍B87无接收回执；继续优先能补完实质全文或改变归属的明确缺口，不再广刷低收益37类方论。


## 2026-12-23 10:00轮｜B12：关键原图差文与跨书案文回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/f28ea4591c66e2076b58ff1d1b47e5c5f219022f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B12)。实际回图10幅（含定位页），8项可接收的结构化证据：7条既有内科病案与1个四患儿组，不计新增患者。四库卷24 34b原图确是莖間、兩腿連劄，另两见证为兩眼，排除四库电子转录误字的解释；保持版本症状差文。表弟婦在《校注婦人良方》卷30 26a实图找到明确胸痞及全見女科撮要，连接XJ04-WYG30-L0463和CORE P132-1；与具名方乾内钱氏长信的身份同一仍待确认，不强合。汪天锡原图引冷及或半，晚本引飲、減半；陈履贤原图非履貞，末复作而歿；李北泉与另起李北川分案，罗工部建议和他医实际服药分开，陈道复长子非父本人。两文件固定回读完全相同，私库已验原件复用无重传。另据2026年版本论文，1647初刻、1674重刻为有证据的研究判断，1644不可直接当刊年；只在新合规原图入口出现时追萧京晚本。主线HEAD仍B87未接收。后续优先新原件/完整缺失案文及能证明归属、案界的证据，不重复低收益泛搜。


## 2026-12-23 10:21–10:35轮｜B13：明代文集独立患者自述两案、张碧崖实名及卒年
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/c7ca526aa89111ff712216fb89d9acdaa00540d4/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B13)。定向转向明代非医学文集，检出张宽《归闲集》卷下《醫說贈薛新甫》，实际取得明万历庚子重刻《娄上编》第2册完整原扫描61页，13L目录、15L作者、38R–39L全篇及51R、54L–55R行状、60R刊记实读。两则具具体时点的诊疗叙事：正德癸酉1513张宽本人归省患外疾、新甫治愈；嘉靖戊子1528张氏子在南雍应试前患阴疾、新甫治愈、遂領薦，同行状廷臣戊子中式证据高度相符，但本篇未具名；两案均无详细方药不臆补。附录明署张宽德宏号碧崖、丙申1536年九月忽患疽返家就医十月十九日卒，与CORE XJ-WKSY-C-V1-P100-1僉憲張碧崖腰疽死亡相互印证，不另外计病例。2新历史叙事候选+1既有案独立身份时间证据；定向检索已取得CORE及主线候选未见前两事件全文相同，但不定最终新案数。原文件18,987,766字节，[私库正式发布](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-loushang-20261223-v1)，Asset925290859，独立下载cmp与SHA256一致，Action51229195390成功，非草稿；五文件固定回读通过。主线仍B87未接收；下一轮优先这种同期独立文献患者自述与确切引案，而非后世重复转载。不改main和主线。


## 2026-12-23 10:35轮｜B14：薛己本人受治与薛氏妇科传承辨析
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/5d221e31cfe0c1a7520d4b6df110637ef6c6a854/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B14)。新取日本国立公文书馆別043-0011《程氏醫彀醫類》第12数码册63页原图，卷六第51页左半叶实见「薛新甫云」：与主线B53 XJ08-WKXF-JC-L0630-2/3/4及共同转归-7逐项回接，薛己本人患脾胃病、盧丹谷治，兄与另一脾虚发肿患者为两人、共同转归、诊者未明，严禁均计薛己亲诊。另定向下载5种明人文集共968文本，9组宽口径命中；归有光《自生堂记》原段明记郑生传薛氏带下医，妇人及归氏家眷由盛徴伯治疗，属传承而非薛己病例。5结构化记录（3既有候选佐证，1传承，1排除），0确认新独立病例；本轮并非人名机筛等同全文人工。私库正式Release xj08-aux-cheng-yigou-20261223-v1，Asset925321775，63页12,494,481字节，SHA及独立远端复取cmp相同，Action51230532727成功。6个交付文件固定回读逐字一致。主线B87尚未接收。两受阻指定痘疹刻本不反复泛搜；下一轮继续有效缺口/完整案文或具名当事人自述。


## 2026-12-23 10:44轮｜B15：《古今圖書集成》醫案前25卷及早源歸屬修正
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/e7eb0f145f7c6ad9a596633b2e18a14eddfbc390/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B15)。实际从醫部目录确认101个有独立醫案子目的卷次，取前25卷固定维基文库版本，对14,233早文段比对，465条机器召回（非独立病例/非全人工）、23个含薛氏姓名段、27个重点记录；全段和原图锚点均已入库。卷170 原图436册94确署「薛己醫案云」的李叔和眼案，先哲治驗与金元《東垣試效方》卷五眼门853原段、卷首序66/69及四库卷9 12a–13a互证：系羅天益輯錄先師李杲診論，患者李叔和，不得认定薛己亲诊；前面孙姓医者所治仁廟才人为另一病例。卷153原图435册65–66读「黃蘖」，与《外科理例》黄柏/《外科心法》黄耆区别登记，回接XJ08-WKXF-JC-L0323-1崑山高举人同案；同册66原图陈用之、熊棟卿，电子误川/楝。卷190原图438册17下欄「一點寒三日後」标点应在寒之后，陈履学妻与长子室不同，接四库卷75 16a-b；另卷149妇人头项肿与外科樞要差文、卷245分离钱台石张可真与薛氏声部。3件古籍原DjVu407幅正式[私库Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-gjts-med-20261223-v1)，实际回图6幅，3件原字节复取及SHA一致Action51231992990成功；16文件固定回读完全一致。主线HEAD仍B87未接收。无确认新增独立薛案。下一轮接续目录剩余76个醫案卷，先20-30卷批量定向筛查并优先有效新增/早源归属证据。阻塞两指定刻本继续不泛搜。


## 2026-12-23 10:56–11:04轮｜B16：集成所有101個醫案卷定向首篩及張碧崖補證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/c2166919f8ff9b774eacdd8440cdd24c87be6599/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B16)。剩余76卷固定电子正文取得并做定向机器召回；前批25卷合计101/101个独立醫案子目已定向筛查，累计1,504个机器候选原段（不是全卷人工逐读、不等于新增医案）。本批1,039原段、64个明示薛氏段保存，13组实质归属与病程比对；453册75原图确认斑痒第一妇人与前鮑允中、第二妇人 分别独立，连早《外科發揮》及四库景岳卷47；453册63原图都成慶与外科精要都承慶/外科心法畢上舍保留差文不自动合并；446册82原图确认逆能亲火，早文遂能另存。楊永興子晚本署王綸，上海明醫雜著212L–213L原图确认案在薛氏愚按之后、下一标题前完整跨叶，对应XJ08-MYZ-V05-L0297-C11及XJ08-BYCY20-WYG063-L0579；不可据晚本书名认定王綸诊治。卷287儒者便结年许安、孟有涯另案；卷257薛氏自述同一人物多个时间阶段；卷331虞摶族兄、劉天錫分开及景岳陶氏排除。B13張寬自述《乞歸疏》1512眩暈痰嗽、1513外疾与既有XJ08-MYZ-V04-L0644-C08可能相接，已回图张氏文集27–29/38/51/53和上海194L，暂保持LSB-01可能重复，不计新案；1528子、1536腰疽分别保留。两册新原件446/453合264幅，私库非草稿Release远端复取cmp与SHA相符，[Action51233580188](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51233580188)成功，22个文件逐字回读相同。主线HEAD仍B87，尚未接收本批。下一轮仅优先可补实质全文、明确案界或归属的具体候选/独立明代患者证言，不再无差别重复晚书；受阻两指定本无新线索不搜。


## 2026-12-23 11:06轮｜B17：魏莊渠卒年冲突与两条既有医案全段回图
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/17ad31e7ce9f52ed7373eed1ef255c386a438f12/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B17)。两早《外科樞要》原图确认魏莊渠「頤耳之分」而非順耳；癸卯仲冬至明年季春死亡与徐中行墓碑癸卯卒、陸鰲行狀明确嘉靖癸卯三月乙丑（1543）冲突，系原始资料冲突而非单一OCR错误。独立行状记录子孙早逝与设嗣背景相合，不证明治疗本身。原书实际用六味丸料并有即时转归、砭膿未实施、最终死亡应分别标记。姜時川两原图均仲春二十八日，口齒類要另见乙巳孟春，保留两篇全文和靜調養/靜調理差文。不计新增病例。20种明代文集672文本定向机筛4069267字，无准确姓名命中、8宽匹配均无相关案文，并非全人工通读。2份PDF共258页私库独立复取成功（Action51235242571），第三件NCL02476.07《皇明名臣墓銘》826页234078792字节已经下载、核哈希及回读相关原图，远端归档Action51236045845仍排队，尚不能记验收；下轮首查该Action并补Asset ID及复验。8交付文件已按固定SHA逐字回读。主线仍B87未接收。后续优先真正新完整案文或明确有资料缺口，避免重复泛搜两指定本。


## 2026-12-23 11:30自动轮｜B18：南巡諫官群案五个完整案文与独立实名证据
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/142df5b0b418b5667e65313a2b3619b923164004/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B18)。复核上一轮B17《皇明名臣墓銘》826页原始PDF已经正式私库远端复取、cmp及SHA256一致，Asset925475820、Action51236045845成功，更新[B17清单](https://github.com/rilakkuromi/xue-ji-corpus/blob/4c72944c3f266e56693ff2da5c15b3a8d75b2/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B17/SOURCE_MANIFEST.json)。本轮五卷嘉靖《外科心法》WKXF-3.pdf 2L–4R及嘉靖《外科理例》06028第204L–206L实图，补齐主线XJ08-WKXF-JC-L0572-1/3/4/2、L0573-1完整源文。「伏闕諫南巡」原图非南尋；万历府志31L实图明署文明字用晦，实录确认其历刑部主事等职；对应文刑部实名。明武宗實錄卷172原图397、403、406、412确认1519年三月南巡进谏事件；江暉、姜龍、南壽、吳山有姓与职和事件关联史料，候选未确定患者身份；姚繼巖明史与通鑑考异有冲突、四姓暂未确定。九名同事共享病程、七名覆车伤者另事件、薛本人车伤徐东濠给方、夏凤独立不并案。外科理例原图匿名平行，不因此重复计病人或断定汪機另治。4件公领域关键历史原件共1050页私库正式Release [xj08-aux-nanxun-20261223-v1](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-nanxun-20261223-v1)，独立远端复取逐字节与SHA256一致，Action51239651976成功；5文件固定回读相同。不计新增独立病例。主线仍B87待接收；继续优先尚缺实质案文或明确证据，不宽泛重复检索。


## 2026-12-23 11:56–12:07轮｜B19：后世误署与跨年同一患儿证据
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/61756353f09c9d7229505e4aaa5734ed2bad8895/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B19)。在剩余明确薛氏引案中回图：上海《明醫雜著》116R–L确认僕人与另一夏熱婦人同属原論、位于愚按之前，支持王綸原論層（XJ05 C003/C004）；集成447册73幅实图直接署薛氏醫按，属晚出题署冲突，不能算薛己亲诊。王治中及朱陽山弟分案回接CORE P026/027。早稻田崇禎序《保嬰全書》卷九2L明署薛鎧纂集、男薛己治驗，24L九歲患兒原图惡非畏，晚本电子署薛鎧不能据此判父亲亲诊。457冊129幅不对应实际案文，保留晚本原图缺口（不报通过）。卷十一6R–7R核实史少參孫二歲丙申至丁酉完整病程；卷九39L–40R匿名患儿、明醫雜著匿名案、集成461册31幅具名晚本高度相合，强同一患者候选，末句必死为反事实非真实转归。六个结构化记录及四件原始扫描共380幅/页全部私库正式发布、独立复取cmp与SHA相同（Action51243030402），3文件固定读回一致。主线仍B87未有接收回执。后续优先同类型有实质归属或完整案文缺口，不重复已验原件和两受阻指定本。

### 2026-12-23 B20｜完整案文、跨版本差異與醫者歸屬
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/4736c0e2da4203b384916d8d6f0f9fa19169e09e/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B20)：8條完整來源/案界/歸屬記錄（不計新增獨立案）。郭氏嫂金華君：宋代原記1101/1102與晚沈氏女科輯要標薛立齋案矛盾，隔離親診候選；早書影已下載、未定位及私庫驗收，下一輪優先閉合。另恢復不得於姑婦人後段病程、王大成/天成實圖異文、楊永興夫人未及治而非明載死亡、女科兩階段及保嬰兩兒原文。5份原件經私庫 Actions 51247910811 回讀驗收，復用既有WYG0763。三文件從固定提交逐字回讀一致。等待主線實際接收；不重做已確認資料、不泛搜阻塞刻本。

## 2026-12-23 12:53–13:03輪｜B21：晚刻本六組定向原圖及案界、病程修正
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/41bc7baeb4e5265cc88935d94d9116ead7e6a601/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B21)。B20的郭氏嫂金華君早本書影缺口現已定位112–117，發現B05前次已有早本和另一晚本證明；直接重用原私庫CADAL，B21新增《潛齋醫學叢書》SSID-12151939 270頁，79實見薛案與抓臂、41實見胎水薛立齋案云，兩者早出宋代，僅補晚見證不重計。新四組完整案文回接：胡成甫之內（晚匿名）、三年頭痛與二年頭痛分案、腹中似鼈（早文清楚他醫誤認及失血並最終而愈）、產婦小腹痛（後世將其他病例後的醫論接在首案，勿混入患者病程；四庫原圖已有洪，晚本已有膿）。兩份原件私庫獨立回讀SHA及cmp通過（Action51251393297；CADAL復用、SSID新傳）；三文件固定SHA回讀相同。六組不計新增獨立患者，主線HEAD仍a3d682a79bab未有接收。下一批不重查B05/B20/B21兩舊案，優先未處理的高價值案文與獨立明代證言，不泛搜兩指定受阻刻本。

- 2026-12-23 13:30 B22：[9組完整案文及原圖歸屬/案界證據](https://github.com/rilakkuromi/xue-ji-corpus/tree/2b29173d804f92ae87707a9e1bf82611efaa508e/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B22)。錢氏小兒直訣卷首明署薛鎧校註，薛按下兩童分案；晚本省按語聲部，死亡案不能自動認定錢乙或薛己。其餘圖集案界與差文保留，無新增獨立病例確認；主線待接收。


## 2026-12-23 14:00自動輪｜B23：錢氏小兒直訣卷一原圖37則完整敘事
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/1ca31dccb81fdc0ee1f573ea006839e5002c2158/research/expansion/xj08-aux-source-acquisition/EXTRACTION/QIAN-ZHIJUE/NLC1_B23)。實讀國圖家居醫錄第一冊15R、19L、20–32頁兩半葉，高分辨率原圖初錄37則2509字符，35則可連舊魏校電子索引，含六則宋代錢乙原書經電子全文直接核對（王氏子、李寺丞子、廣親七/八使、徐氏子、朱監簿子五歲、李司戶孫），不得計薛氏親診。原圖七歲非電子十歲，20L一服/一劑非十服/十劑，30R又一劑非十劑，31R一劑非十劑；先君與自用及敘者、先兄與敘者、正體科與敘者、施院長後治、母子治療及見聞死亡分層。B22酉戌兒早本28R完整定位。原PDF已B22正式歸檔復驗，直接復用；四文件固定回讀一致。主線仍B87待接收，不計新增獨立病例。下一輪從33頁癲癇症治續進，6–10及12–19R概覽後補核，直至卷一卷尾，不反覆泛搜受阻刻本。


## 2026-12-23 14:30自動輪｜B24：錢氏小兒直訣卷一案文首篩閉合
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/293b10a51d7b28a88ab69a51c55090c82f913360/research/expansion/xj08-aux-source-acquisition/EXTRACTION/QIAN-ZHIJUE/NLC1_B24)。26組完整原圖敘事1932字符、24組可連舊魏校本電子定位。卷一原實物6L–48R共84半葉（卷末實題），60半葉高分辨率読圖，24半葉概覽+電子段比對；181電子段首篩，B22兩案、B23 37、B24 26合計65來源記錄，非獨立病例計數。六宋錢乙早案陸/睦親大王、五太尉、十太尉、朱監簿子、齊姓者子、曹宣德子電子原文直證；丹溪老人痘明代轉引，先兄治兩足腫兒、下患兒依圈點分案。史少參孫一劑非十劑、跨年而愈（若延誤而死為假設），臀患案補電子欠復赤及犀角解毒段，史孔修子初愈後復患而歿，史玄年子一劑非十劑。5文件固定回讀一致，原PDF B22已遠端復驗、直接復用。主線尚B87無接收回執；不計新增獨立案。下一輪從48L卷二開始，優先舊索引補完整案文和實物聲部；不重搜兩指定本。


## 2026-12-23 15:00自動輪｜B25：錢氏小兒直訣卷二原圖案文首篩閉合
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/296fbcdfba04993a2dfdbf33ca69ca2b15d7d39f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/QIAN-ZHIJUE/NLC1_B25)。卷二48L–59R共22半葉全部高清實讀，NA08411 48電子段交叉定位，26條完整來源敘事1710字；卷一65＋卷二26＝91條來源記錄。7條宋原書明確錢乙（五太尉、七太尉、馮承務子、杜氏子、李運使孫、張氏孫、段齋郎子），不計薛氏親診。電子11、15、47多患者分案；58L原圖復得母食膏粱及東垣清胃散前文，52L–53R及59R一劑非十劑。卷二匿名三案與卷一具名史孔修、史安卿、史玄年子高度平行，不重計；史孔修子先愈後殁。題署薛鎧校註；先君嘗云為醫論，不把泛述死亡改作患者敘事。五文件固定回讀一致，復用已驗私庫原PDF。主線仍B87待接收；下一輪59L卷三起，不反覆泛搜兩指定受阻本。


## 2026-12-23 15:30自動輪｜B26：錢氏小兒直訣卷三第一段52電子段與27半葉原圖
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/71064744bc66fe0012bc6606d19c5be3496497c1/research/expansion/xj08-aux-source-acquisition/EXTRACTION/QIAN-ZHIJUE/NLC1_B26)。59L–72L逐圖首篩，38條完整來源敘事2122字；累計129條來源記錄，不計新增獨立病例。電子7、28、46、49多患者黏連已分；64R/64L一小兒非二；63R兩童共末句不硬配；72L張氏三子和69R辛氏子（宋原書女子）明確早文錢乙。66R停食兒缺末病程、67R保和丸先治而非直接異功散、71L–72R另一痞案缺末段、64L下疳潰爛等缺文已回原圖補齊。卷三第一人稱仍待辨薛鎧校註層具體醫者。五文件固定回讀一致，復用B22已驗原PDF。主線HEAD未變B87，接收未確認。下一輪73R起，讀至卷三末。


## 2026-12-23 16:00自動輪｜B27：錢氏小兒直訣卷三閉合，第一冊正文首篩完成
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/32d41e6e6caa275d4fb669ab4b8af72924578dc9/research/expansion/xj08-aux-source-acquisition/EXTRACTION/QIAN-ZHIJUE/NLC1_B27)。73R–83R共21正文半葉高清首篩，83L–84L非正文，22完整案文1165字；卷三累計60條，三卷共151來源記錄（卷一65、卷二26、卷三60），不是獨立新增患者數。82L–83R原圖恢復電子本98–99只餘亂碼的七歲左腿細短及脫肛半載兩個完整患者敘事，另恢復三歲言步未能案牙髮漸落、半載而愈；77R一小兒非十小兒，77L–78R先兄治十四歲顱解而婚後復發。75L丹溪必死為泛論而非本兒死亡。四文件回讀一致；復用已驗原PDF。卷一24半葉概覽＋電子比對，其餘高分辨率首篩，非逐字終校。主線仍B87未有接收回執。卷四未在第一冊，已有NA08411卷四首篩無患者候選；下一輪確認第二冊及保嬰粹要的增補正文和既有取件狀態，不重做已驗資產。


## 2026-12-23 16:10即時輪｜B28：保嬰粹要完整原件及前四門案文
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/d375c8bb8635b8344fd50ac6b9c4333bd21938b7/research/expansion/xj08-aux-source-acquisition/EXTRACTION/BAOYING-CUIYAO/NLC2_B28)。國圖家居醫錄二種第二冊109頁37,627,803字節原PDF正式私庫[Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b28-20261223-v1)，asset926692862、SHA f9ecf908080702d66e024b5356722aff9b31890b2ce809d1157c637fda4f2060，Action51283772573獨立重下載cmp與SHA一致，來源Commons公有領域。全冊概覽定位卷四方論及保嬰粹要，52L卷端明署「吳郡立齋薛己著」，與前冊薛鎧校註有別。52L–60L高分辨率17半葉篩查，29來源敘事（其中一群體泛述）2122字；含寒熱瘰癧、驚搐瘰癧、流注、鶴膝風。張羅峯孫與嗣中書分辨死亡病程、六匿名兒不同結核部位保留共同治法、賈學士子後段遠醫失治及辭治死亡。史籍薛居正暴卒非薛己治驗。不確認獨立新增患者、不重計全庫；四文件固定回讀一致。主線仍B87待接收；下一輪61R胎毒發丹續至正文末，必要時重審卷四實際患者敘事而非方論。


## 2026-12-23 16:18即時輪｜B29：保嬰粹要第五至十門
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/f6b8b636ddb7f6ea6efca6b327461fcaef9a4ad9/research/expansion/xj08-aux-source-acquisition/EXTRACTION/BAOYING-CUIYAO/NLC2_B29)。61R–70L共20半葉高分辨率逐圖首篩；44條來源敘事2291字（含一群體泛述），累計73條（非新增獨立病例）。六門胎毒發丹、傷食發丹、斑疹、五臟疳瘡、口瘡、瘡瘍治驗提取。史南湖孫乙未至丁酉同一患兒；62R相鄰兩匿名兒分為一愈一死；張掌科子後由異醫治至瞽；王涵峯幼子不從余言而歿。疑字明示，未進行專家終校。四文件固定遠端回讀均一致，原PDF復用B28已驗私庫資產。接收仍待主線確認。下輪從71R起續讀至治理正文末，附方另篩實際患者，不以公式方論充案。


## 2026-12-23 16:22即時輪｜B30：保嬰粹要十九門正文首篩閉合
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/82da6f326ed22a17fd3ee295d812ad515974e706/research/expansion/xj08-aux-source-acquisition/EXTRACTION/BAOYING-CUIYAO/NLC2_B30)。71R–79L共18半葉高清首篩，37條來源敘事1884字（含一群體觀察），B28–30累計110條來源敘事；52L–79L全55半葉及十九門治驗已首篩，79L「附方并註」起，80–107共28頁圖像逐頁候選首篩未見獨立患者敘事；末葉附避難止小兒啼，題署義烏朱用中、保嬰粹要終，泛述戰亂非治驗。表姪方兩條同名待合併，肛門作痒及下疳各有多患者共享轉歸；黃久菴子初生至弱冠不分案；史玄年前一字原圖疑讀保留。四文件固定遠端回讀一致。未進行全書逐字終校，不計新獨立案；主線待接收。下一輪審第二冊卷四2–51頁實際是否有漏收患者，若無則兩冊首篩收束，轉其他高價值未完文獻。


## 2026-12-23 16:28即時／16:30接續輪｜B31：家居醫錄二種全冊候選首篩閉合
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/84d7b30ff2f77518ea8aa5eb381bc1abad3629e5/research/expansion/xj08-aux-source-acquisition/EXTRACTION/QIAN-ZHIJUE/NLC2_B31)。第二冊2L–51R卷四共98半葉逐幅1500px候選篩查；2L題署薛鎧校註、51R卷四末；49L放大回讀「余每以…諸病自退…治驗見前」屬一般臨床經驗，引前卷不重立案。0個具體患者新增候選，既有卷四電子本首篩結論獲原圖支持。兩冊來源敘事261條（151+110）統一建成261行固定版本ID/原始檔行號指針，9個批次文件標明SHA；不重複存正文或宣稱261新增薛己病例。5新文件固定遠端回讀一致。主線HEAD a3d682a79bab272482e6c7911f32aaa41496ac79，接收仍待確認。此次兩冊首篩收束；下輪轉其他高價值尚未覆蓋患者案文，優先核對主線書目及其未處理的原件，不泛搜已阻塞兩指定本，不接管XJ02等分支。

- 2026-12-23 B32：[《保嬰金鏡錄》魏校本44個既有ID書影案文及差文](https://github.com/rilakkuromi/xue-ji-corpus/tree/a5e1163e31b909cc7533600207d3c902de5e0405/research/expansion/xj08-aux-source-acquisition/EXTRACTION/BAOYING-JINJING/WUL_B32)（24個B45無舊圖讀記錄；另3條通論）。不是新增病例，待接收；先前261家居醫錄案文保持原樣。


## 2026-12-23 17:00接續／17:03即時輪｜B33：保嬰金鏡錄全卷收束及兩部後出文獻
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/db0d7a09d8f3ca275327f5a054f75c0314157f56/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B33)。東溪堂《保嬰金鏡錄》42L–75R共66半葉候選首篩完成，57L–75R附方與圖式為泛論，未發現超出B32的44條具體患者。取得識典NA06117《薛立齋醫書十種》20章2715段並核對館目，實為李盛春、黃昌等編纂之其他醫籍合集，4命中無明確新增薛氏患者，不能認為薛氏新增十作。另取得《古今名醫匯粹》固定電子修訂2600209，全頁1657非空段落機檢，兩署薛立齋醫案段群提取20條完整來源案文，均有早期候選對應。用已驗臺北06023原圖實核7處，包括月經如湧之前的『仆』與『脾氣虧損』、錢思習子室、參芪脫漏、產後唇腫案先後與最終愈（非泛論死者）、乳病色赤時間及歷史原方差文，保留早晚本分層。8文件固定遠端回讀一致。不新增獨立案數，不替主線定讞。主線B87尚未見接收回執；下一輪優先真正未覆蓋的高價值患者敘事及來源，不重新尋已受阻兩種指定刻本。


## 2026-12-23 17:30自動輪｜B34：《古今圖書集成》四個漏列醫案子目及短段補錄
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/8e8178ff14674728c798e627126c3a976e06aee0/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B34)。重新按醫部520卷實際總目核出105個具「醫案」含一/二子目的卷，先前B15/B16 101卷漏198、199、218、219。四卷固定電子正文全部取得，原101卷復用，對前批1504個機器召回只交未有的新來源段。新交四卷165原段（含他醫隔離4段），其他28個先前漏召回短段或跨頁尾句，共193個來源記錄28225字符，非独立新病例。133有強候選平行、44待核、16機器未召回（其中若干已手動定位早本）。實見10幅原圖11項證據：438冊85陳魯山聲部與申天益兄；87陳鳴岐先愈後卒較早四庫75有省文；88相鄰兩男子分案；89–90趙太守跨頁漏尾文補至「不治亦死」；440冊12史料前段與姚海山分隔，15趙子固母宋淳熙甲辰排除薛己親診，18欽天薛循齋與張天澤各自病程，19蘇子遇之內為其妻，20尹老早源東垣。虞太孺人回《證治準繩》王肯堂自述，外科正宗及古今醫統段落隔離。440冊129幅22,261,844 bytes原件已[私庫正式歸檔](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b34-20261223-v1)、asset927082188、遠端cmp及SHA一致，[Action51299603788](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51299603788)。14檔逐字遠端復驗一致。主線仍B87待接收。105卷目錄缺口關閉，不再反復查此書全卷，之後僅補有明確缺全文或歸屬待核的高價值原件。

- 2026-12-23 17:46 B35：[取件及接收入口](https://github.com/rilakkuromi/xue-ji-corpus/tree/68b2e10674f8bc3137486a7eed93685bba7b84a2/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B35)。17條《證治理會》卷六原圖案文、3條《醫碥》完整電子案文均附早文候選；5組B34疑難早源回接，其中丹溪署名及三男子共享轉歸為實質歸屬／案界證據。203頁新原件已獨立驗收（私庫）。等待主線實際接收，不計新增獨立病例。

- 2026-12-23 18:00 B36：[固定接收入口](https://github.com/rilakkuromi/xue-ji-corpus/tree/bb43d573b7824927a2e1e47f89e4e0fc9e0b8080/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B36)。27個完整患者敘事，157頁首輪定向篩查；含司空何燕泉恢復、虞恒德明署、丹溪歸屬衝突、程仁甫明署、交腸兩案分存。正文區199/199首篩，非逐字終校，未計獨立新增，請主線接收。


- 2026-12-23 18:23 B37：[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/9d0f3f24fc4d5102b3e8acd3025e1f58d9c2dfe4/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B37)。B36的11段完整晚本患者敘事定向尋早源：4組實質補證（虞摶長兄非薛親診、八旬患者丹溪與王肯堂歸屬衝突、程仁甫汪尚新父非薛親診、轉脬兩婦分案），1組後出平行，6組未獲直接早源。名醫類案卷9–10原PDF109頁、公領域54,790,167 bytes，私庫asset927300635，[正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b37-20261223-v1)，[Actions 51308323443](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51308323443)原件及遠端下載SHA與cmp全過。實見PDF6、9–12頁。3檔固定回讀一致，主線實際接收未確認，未計獨立新增。下一輪優先新完整患者案文或尚待主線使用的實質來源缺口；不重掃已完成卷六，不泛搜受阻刻本。


- 2026-12-23 B38：[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/345945a07821d371ad415cd3605f76228ff75345/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B38)。新得《證治準繩·幼科》完整電子正文9706段，署薛區段全文機檢，保存40原段與148候選敘事11687字符，143機器回接、3人工回接、2優先缺口。實圖核實《保嬰撮要》卷三癇案兩患兒十歲七歲共轉歸（四庫56卷18b行328–330既有索引未召回），卷十一胎毒瘰癧乳母肝熱、兒耳前後患之獨立短案（東溪堂原圖及準繩均見，四庫64同段群缺文）。這是版本覆蓋與案界實證，不宣稱新增獨立病例；先君、錢春林及後附醫論分層。兩冊東溪堂原PDF共126頁56,904,101 bytes，公領域、私庫asset927368588及927369157，[Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b38-20261223-v1)及[Actions51310957471](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51310957471)遠端復下載SHA及cmp均通過。9文件固定回讀一致。主線HEAD仍a3d682a79bab272482e6c7911f32aaa41496ac79，接收待確認。下一輪重點幼科準繩未署薛而承接的治驗段、實際未覆蓋短案及歸屬，不重抄已匹配案，不重搜受阻兩本。


## 2026-12-23 19:00自動輪｜B39：東溪堂《保嬰撮要》卷十一、十二缺文與黃承昊本回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/71aaaad63817b8911d351e917df8a8bc27f78685/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B39)。6056段機篩1495具患者/治療標誌段、79低覆蓋線索，未全人工閱讀。15組完整源段：11組復用已驗東溪堂PDF06於7L–8R、57L–58L實圖查看；其中10個匿名患兒敘事四庫相應章節不同，固定候選索引未強匹配；卷十一傷食發丹3、卷十二頭面瘡7。表甥凌雲霄十五歲壬寅至甲辰與HCH-S2-B16-12明確回接，東溪堂春/黃本夏及兩次判斷先後差文；不重計。原圖甘草末非電子未，一處疑字另列。四庫另4多患者共轉歸段共十個患者位置，第二患兒等有舊候選，不獨立計數。20個四庫卷電子原文讀取完整、上下文及固定blob保存。原PDF復用B38已驗私庫資產，不重傳。8文件固定遠端回讀一致；主線HEAD a3d682a79bab272482e6c7911f32aaa41496ac79，待接收。下一輪先卷十下氣及卷十四腸癰、翻花瘡、卷十六外傷等具體缺文，核實其他低召回患者敘事；不重查B38兩案、受阻刻本或已證實原件。


## 2026-12-23 19:15即時輪｜B40：東溪堂保嬰撮要四卷八門版本缺文
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/d9b4a1028df2dc50d5144d54703637e0933303ac/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B40)。36組完整來源案文，26條四庫相應章節未見、10有平行或重疊候選。全部實圖定位，非終校，非新增獨立病例數。下氣、腸癰、便癰、翻花、作渴、跌僕外傷、瘈瘲、顫振八門。三組兩本患者身份/病灶不同而後段高度相同（女子vs小兒傷足、女子停食vs小兒潰瘍後、女子瘰癧經水不調vs小兒臂癰），不得融合不同見證的症狀。原圖性急非性悉、久不愈非久不食、先用非外用；兩閃足及兩接骨各自起案；辭不治不標死亡，若加為假設，折臂正體科續接。4冊東溪堂原PDF共208頁91,080,299 bytes，[正式私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b40-20261223-v1)、[Actions 51319109364](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51319109364)四件獨立遠端復取SHA及cmp全部一致，asset927579010/927579406/927579797/927580186，私庫可讀。6交付文件固定讀回一致。主線HEAD仍a3d682a79bab，待接收。下一輪卷十八痘後癰毒（PDF10尚未取得）、卷十二斑疹及其他B39未查殘留，繼續核實具體缺文與多人案界，不重做前批。


## 2026-12-23 19:22即時輪｜B41：東溪堂卷十八、發癍與79低召回殘餘首篩收束
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/d30a5537fdacd45f89f1785049cc9abc59007c01/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B41)。16組原圖來源證據：6段四庫對應章節未見之候選（發癍2、痘後癰毒4）；卷十八痘密口疳二劑/四庫一劑、兩腿臂膝腫回CORE表姪方位候選，非新增獨立患者。原圖2條明示「見傷發丹」短引回B39，不重立案；癸丑群體不計患者。B39四組多人共享轉歸（10患者位置）已全數實圖確認；段2335一愈一歿兩案分層並連舊ID，面黧非麵黧，腰哭/腰曲疑字另列。79個低召回段逐一處置完畢：B38 2、B39 10、B40 31、B41 12、23個既有患者附醫論/群體尾段、1個喉痹通論。僅此篩選殘餘閉合，非6056段全人工通讀或全庫去重。新原PDF04/10共137頁60,324,349 bytes，[私庫正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b41-20261223-v1)，assets927608868/927609800，[Actions 51320378366](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51320378366)遠端復取SHA及cmp一致；6文件固定回讀相同。主線仍B87待接收。下輪定向《幼科準繩》未署薛段或無顯式患者標記的真實醫案，避免重抄已回接的段及反覆泛搜受阻刻本。


## 2026-12-23 19:32即時／自動接續輪｜B42：幼科準繩未署名治驗與早源歸屬
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/6e099987a4eef6170742a3c269e54d788b6815ba/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B42)。9706段中先前未取的患者標記與6056段早書做機篩；36機器片段8原段，人工讀七組、排錢乙一段，補漏並分界後保存38完整患者敘事4412字符及早書4440字符，38皆有主線既有候選回接，未計新獨立病例。五軟9337段最近標籤〔曾〕實屬戴氏論，後八案與保嬰撮要卷三治驗逐一平行；早稻田東溪堂PDF02第29–32頁回圖8案，首案見「余適在彼」後書省略；老年得子為患兒非老翁，父腿軟為背景。虛羸段錢氏鄭人案與薛氏十三歲至二十歲縱向敘事分開，胎毒瘡疥括注後兩患兒分開。復用已驗asset927368588、不重傳，6檔固定回讀一致。主線HEAD仍a3d682a79bab272482e6c7911f32aaa41496ac79，待接收。機篩非9706段全文人工終校。下一輪優先實際未回接缺文與有明確歸屬衝突的候選，避免重抄已回接段與泛搜受阻刻本。


## 2026-12-23 19:38即時輪｜B43：非典型案首補漏與原圖親署證言校核
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/b8448ad1075b2d82fcfa4a36725104b49912e1f3/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B43)。在B39/B42之外236段寬觸發機篩，30強平行、206低匹配，發現6具體患者敘事位置悉有主線既有ID，低匹配多為論說方藥，非逐段人工終校。本輪實圖補證10個來源片段，1826字符：王敬臣女和王少參孫女原書明「詳見發熱」同患，長篇一服/短篇二服不能融合，原圖「其氣甚腥」非電子「惺」；張慕渠「犬子麟孫」非「大子」，兩年復病同患；史萬言子歿、史萬洲子愈分案；史少參孫多期為同人，末「必死」是反事實；兩中毒事件第二無轉歸，疝氣兩個獨立起案。新原冊03共59頁26,705,277 bytes，公領域、私庫asset927663402，[Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b43-20261223-v1)及[Actions 51322518098](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51322518098)原件與獨立遠端重下載SHA及cmp均一致。7檔固定回讀一致。主線HEAD仍B87，接收待確認。 未計新獨立病例。保嬰撮要目前已完成兩層高價值標記殘餘定向掃描，不再反覆重抄；下一輪轉向尚無病例正文或明確未覆蓋的其他文獻，或主線回傳實質缺口。


## 2026-12-23 20:00即時／自動接續輪｜B44：獨立《外科經驗方》卷末實治補漏
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/5e71be0f04da224a54bba9e391af5ed0eca032e5/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B44)。準繩女科／瘍醫／雜病12,078段有標記定向機篩336患者跨度，兩部曾用於B87個案回接，不冒稱全部新取得或實讀。瘍醫269段回接《外科經驗方》183段，另181昔有女子。早稻田東溪堂ya09_00584_0039第25L原題外科經驗方、吳郡薛己著、吳玄有校，40–42頁原圖案界；不是嘉靖五卷外科心法附方。11完整患者敘事／共享轉歸組，19處患者位置（1傳聞、2方士診治、16余治組候選）；固定CORE／B87／XJ04/05文字索引無高平行既有ID，保留待主線全庫去重，非19獨立新案。原圖三男子且一死，續名醫類案二男子及陳自明歸屬與早源不同；三兄弟先亡、兩存者方士治，分層，不計全部五人親診。原圖第41R明余治，圈點分組。新原PDF43頁18,674,832 bytes，[正式私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b44-20261223-v1)，asset927767891，[Actions 51326530249](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51326530249)原件及獨立遠端復下載SHA及cmp一致，11檔固定回讀一致。主線HEAD仍B87，接收待確認。 下一輪先尋其他獨立方書中具有實治而未被正文案首收錄的段，並核準繩其他高價值未回接跨度，不重抄普通方論或已收個案。


## 2026-12-23 20:30自動輪｜B45：《錢氏小兒直訣》署名序及151條注層歸屬證據
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/42552e852963dc24714aa51fb567a248714c9ae8/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B45)。國圖第一冊卷端署薛鎧校註而無序；新得早稻田東溪堂0019原圖2L–3R明見嘉靖辛亥薛己署名，自述將自己所得治驗補注於錢文之下；5L明列明薛己註、魏一元校。秋田屋01108本相同序末無署名、卷端薛鎧校註，並列實物差異。151源記錄逐ID分層，63第一人稱標記获注層證據補強，56未明個別醫者，21宋錢乙、1丹溪、3先兄、1見聞、3判斷未施治、1父子分期、2多醫者；14定向原圖回接。兩新原PDF共127頁59,682,053 bytes、[正式私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b45-20261223-v1)，asset927949832/927950263、[Actions 51333866831](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51333866831)遠端重下載SHA及cmp通過。《外科經驗方》25L–42R共34半葉完整人工患者候選首篩閉合，無超B44十一組；各/始、憒/潰、膿/膽三差字另存、一疑字保留。5檔固定回讀一致。主線HEAD仍B87待接收，不計獨立新案。下一輪優先新實質患者正文，或主線回傳確切缺口；不重掃已閉合文獻、不泛搜兩受阻指定本。


## 2026-12-23 21:00自動輪｜B46：雙患者案界修正及同姓異代排除
[固定接收](https://github.com/rilakkuromi/xue-ji-corpus/tree/c34a3e596f1623a95ca1b26cd9bc05eb4c2a4364/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B46)。確認CORE XJ-NKCZ-C-V2-P023-2將穩婆親女（未產而死、胎兒結局不明）與侍御室中另一產母（穩婆不敢施手、母子俱死）合為一患者，原A01嘉靖本PDF73R–L及《婦人規》《冷廬醫話》確證，提出偏移117:159／159:234的雙患者覆疊；原圖威顏非威言。兩者均非薛己親診。另《冷廬醫話》1754年同姓薛氏誤命中排除；《準繩類方》實圖回接厚味男子及群體評語，另外四組已知案文對應，未增加獨立新案計數。37部電子全文128,052段定向機篩340命中，非逐段人工閱讀；本批僅7組實質覆疊。新增兩原書349頁63,858,241 bytes，asset928118167／928118630，[正式私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b46-20261223-v1)，[Actions 51340683845](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51340683845)兩源檔SHA及獨立遠端下載SHA、cmp通過。A01嘉靖本復取SHA與既有私庫憑證一致、不重傳；6交接檔固定回讀完全一致。主線HEAD仍B87待接收。下一輪優先實質案文缺口、現有資料錯配和醫者歸屬；不重做B46機篩，不泛搜兩受阻指定本。


## 2026-12-23 21:30自動輪｜B47：固定CORE案界、共用轉歸、患者角色糾偏
[固定接收](https://github.com/rilakkuromi/xue-ji-corpus/tree/74633bd2a4508f5b984c77564d86447386ba7bf3/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B47)。實際解析1532個唯一既有病例ID，全形空格後單字錯歸前案9處（涉及16案），逐個以電子原段切片重放及早稻田原圖圈點核實修正偏移，分隔空格不遺失；上舍俞魯用、西蜀彭黃門大安人、留都金二官女還原，原印金二守非官另記。7組共享轉歸涉及15既有ID（含前述兩重合），卷七P065–067三患者及P068–069兩患者明示共同處置與轉歸，前案空欄用共享證據鏈補，不誤配兩人各自方名。癘瘍機要P049兩婦誤合，原圖58L–59R和外科樞要85L–86R確證，兩者分別回接WKSY P132/133，並歿共享；非新增兩病例。外科發揮V6-P017原印氣非色，鮑符卿/喬侍御反覆經驗從匿名患者分層。保嬰粹要L0366戚侍御子實際膿出即安，後凡小兒是通論；L0400為乳母及患兒共同治驗、不推定生母。四組特別覆疊，合計33不同原病例記錄涉及修訂或關係證據，另2既有平行案回接。原固定CORE 6614合格引文字段均字面命中，非語意正確率。29案定向Python測試16切片及7共同結語均通過。三新原PDF153頁64,615,868 bytes，asset928245020/928245557/928246013、[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b47-20261223-v1)、[Actions 51345837077](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51345837077)獨立復下載SHA及cmp通過；另3件原已驗收CORE來源復取哈希相符不重傳。8交接文件固定遠端回讀相同。主線HEAD仍B87待接收。未改main，不計獨立新案。下一輪不再重做本批機篩，優先實際未覆蓋患者正文與可處理的主線缺口。


## 2026-12-23 22:00自動輪｜B48：晚出引案歸屬及完整早文補證
[固定接收](https://github.com/rilakkuromi/xue-ji-corpus/tree/9579d7a336c557732bea7a8729a3d3d0cdb3c34b/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B48)。在B46已取得而未處理的命中中選取七組22完整來源段3359字符，實圖核對五組；未重跑B46機篩。晚婦人規「立齋曰」毗陵血瘕，原圖NCL06159卷十196L署儀真許叔微述，203R實見完整許氏親診，排薛親診；初夏數墮胎概括為立齋法，天一閣嘉靖格致餘論27R–L明見丹溪所治賈氏婦，不能據晚方論新增薛患。女科撮要75R–L子宮腫大案二十餘劑且仍復生育，晚電子子富／三十劑／漏後果；74R另一胎死婦人實有調補而愈；內科摘要63L張禹功三階段及65L二十歲男子翌早失明一劑頓明回接兩案，合計4既有CORE ID。明醫雜著喪子乳脹是經驗群體未有個別人、女科指掌胎兒哭下一段施治者實為老穩婆（此兩條僅電子）。兩新原PDF385頁88,711,049 bytes，assets928398079／928407395，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b48-20261223-v1)，Actions 51351864118、51352201196皆成功，原件與遠端復取SHA及cmp一致；另復用A01及CORE原件。3交付文件固定回讀一致。主線仍B87未見接收，不計新獨立病例。下一輪續B46尚未處理的高價值患者原文或主線明確缺口，避免重掃已閉合範圍。


## 2026-12-23 22:30自動輪｜B49：晚出引案、症狀與轉歸關鍵字義回圖
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/69268b5907fc8a451d6b42fc268fdbb66a611333/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B49)。六書968既有案記錄經限定高相似段的關鍵字義差異機篩16組，逐個實圖核對；3個女科嘉靖本記錄提出4字句見證覆疊：寒熱退、全愈、莫能投、飲水漸進（CORE與電子均作飲食，嘉靖實印水）。13組指定字義以原圖支持CORE或保留衝突：外科樞要脈有力非無力、作渴非不渴、血虛非血熱；顧東溪首右尺後左尺為原書自身不一致；王天爵八味非七味，末期歿非中期即愈。朱紹、尤至英和陳遜署名回圖，署名附證不算獨立病例。《類證治裁》兩婦晚引對應女科撮要兩完整案文，另兩外科樞要近似段不合併；4來源段及晚引保存。20可解析電子頁43861段、60姓名命中、24個患者標記上下段（非全書人工讀），未見可確認新增案；3原PDF復用固定存檔，SHA與舊驗收一致，不重傳。6交付文件固定逐字回讀一致。主線HEAD a3d682a79bab272482e6c7911f32aaa41496ac79未見接收。不重跑本次篩查、不泛搜兩受阻刻本；後續應優先主線實際缺文、獨立未覆蓋原文或能改進歸屬的具體線索。


## B50：晚出痘疹引案的实质差文、父亲归属与乳母角色
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/6b4f09e4a18b239226331dd51233f97734edcafe/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B50)。8组源段（其中5个直接图证定位），晚本便血/吐血、早本14岁/晚本13岁及方名差异，先君明确署名；另晚本20余岁承接引案未确切对应早源，保留待审。母子黄疸原图明确乳母，另幼科证治大全嗜食泥土对应QZJ-NLC1-B26-015；太宜人援引及秦昌遇治验避免误归薛己。新独立患者数待主线归并，原件3册均复用已验私库版本，不重传。5文件固定读回一致。主线B87尚未确认接收。


## 2026-12-23 23:30自動輪｜B51：徐靈胎《女科醫案》晚引差異與完整疑案
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/dfe52defe4eafe1579e63d3ea8a6df69bb707254/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261223_B51)。取得56頁公領域原PDF，34,633,513 bytes，私庫asset928831692，[Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b51-20261223-v1)，[Actions 51370050807](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51370050807)遠端重下載SHA及cmp成功。p2–56定向逐頁檢視，9頁高分辨率再讀，15完整來源段1934字（14有早本電子平行，1明薛診而未見確切早源；p2–3/p14重收，非獨立新增）。七十歲婦晚本崩下紫黑血、早本吐紫血及後續急性出血；同書同案半年/年餘；方健甫妻即方乾書信錢氏，不是方乾本人；何恭人晚本季秋厥脫、早本季冬卒；史仲子室年甫二十因疫墮胎明請薛診；穩婆之女P026-1母活，非P023-2死亡患者；王天成/王大成差文、楊永興未明言終末死。40餘歲血崩婦晚本明見薛診、百餘劑結局，列待核引案，不以歸脾湯方論當早源；140個本地HTML檔名集合短語查找与定向外網未定位直接早證，不反復泛搜。14电子书8417段12姓名命中无直接新增患者。4檔固定回讀一致，主線HEAD a3d682a79bab仍B87未見接收。下一輪僅接續確有高價值未取正文或實質歸屬線索，不重做本書已核案、HCH已覆疊全部347源ID及兩受阻指定本。


## 2026-12-24 00:00自動輪｜B52：《倭漢嬰童醫按會萃》卷七與趙吏部身份衝突
[固定接收](https://github.com/rilakkuromi/xue-ji-corpus/tree/df454b3ccf18f42edf7d78e040055e562081692b/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B52)。網路六號PDF實際卷七，49頁原件，p2–48定向逐頁檢視，p49封底；24組完整原段初錄（23患者敘事、1方論），24均回接早本電子原段，非新增獨立病例。26R明印趙吏部文卿子，NCL-06248-0008《內科摘要》28R原圖明趙吏部文卿本人、尺脈非足脈，末後撫陝右回蘇訪談；CORE XJ-NKZY-C-V1-P071-1身份和尺脈正確，不能據晚引新增兒子病例。31R晚本冠薛己治小兒，早文2901為條件式方論，排除新病例。母子各自症狀、共享服藥及相鄰匿名案界保留；第34頁晚末方名異於早本。新原件15,232,413 bytes、asset928997645、[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b52-20261224-v1)、[Actions 51376945997](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51376945997)獨立下載SHA及cmp成功；Commons API公領域確認。三文件固定回讀一致。檔名7實為已完成卷八不重傳；卷六只核目錄未首篩。主線HEAD仍B87待接收。下一輪有明確正文或實質歸屬線索時再續其餘卷，勿重掃既閉合素材或兩受阻指定本。


## 2026-12-24 00:30自動輪｜B53：《倭漢嬰童醫按會萃》卷六案界與症狀改寫
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/af4b0d742948f303c60cc9078830b5b74f9a17ec/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B53)。網路五號PDF實際卷六，53頁原件，p3–52共50幅定向首篩，18組完整入選患者敘事初錄（1601字）配早源完整段；均有早源平行，不計新增獨立患者。41L–42R余時正子與44L匿名病例高度同源，晚本同卷「傷食發丹」改「傷寒發斑」；34R王文遠子晚本增四歲、刪瘰癧；15L–16L十三歲至二十歲、18L–19R五歲至婚後分別為同一長程患者；28R–L早文「生肝補脾」晚本實印「涼肝補脾」，23R王舉人女增加四物湯後續，13L–14R增傷食泄瀉復發。差異分層，未逐字專家精校。原件17,152,005 bytes，asset929144036，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b53-20261224-v1)、[Actions 51383213014](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51383213014)獨立下載SHA及cmp成功；Commons該文件PD-old確認。三文件固定回讀一致。主線HEAD仍B87，未接收。後續僅高價值未取早源、未完整患者病程或歸屬線索；其餘晚出卷不以重複抄錄數量為目標，避免重跑已搜範圍及兩受阻指定本。


## 2026-12-24 01:00自動輪｜B54：縣尹背瘡原圖明署薛按，B82與B44逐案回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/c3401be52eb4f36066beb74823be7d8374b9a5ab/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B54)。新補1則實質完整引案：NAJDA301-0064《瘍醫準繩》卷二46R原圖明印薛按嘗治一縣尹背瘡；四庫準繩卷103 L906–910明署、背癰、桃紅散；續名醫類案卷51 L611–614本案無另署、作紅桃散。原圖判定喜飲食頗進、負漸輕，案末愈，與後醫論分層。已定向核固定78文件薛氏醫案六短語、120個既有電子書名及B82/B86/B87/B44既有定位，未強見本案早源；不是全庫去重，不計新獨立病例。原件62頁21,728,107 bytes、asset929318649、[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b54-20261224-v1)、[Actions 51390306549](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51390306549)獨立下載SHA及cmp成功，Commons API公領域。另4條電子定位/歸屬覆疊：另起蜞鍼法兩病例無單獨薛署，牛乳二便案早源婦人良方卷47，陳氏婦張與史仲子室分案；不重做兩已覆核病例。B44既有10組對接主線B82窗口XJ08-ZZZS-WYG101-W0746逐組固定行碼，不重抄已交正文。四文件固定回讀一致。主線HEAD仍B87，待接收。下一輪以新具體來源缺口或可改正歸屬為主；若無實質增量，靜默而不循環重跑晚出材料。


## 2026-12-24 01:30自動輪｜B55：修正B54早源漏檢、確定申僉憲之兄的患者身份
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/5f143f7d656bb67936217dd48fa2c32a4c433b53/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B55)。**更正B54**：縣尹背瘡已由12月16日B19 OUT-YJ-B19-10《癰疽神秘驗方》上海石印17頁、萬歷55–56幅回圖，B54只是晚出明署補證，非未定位早源；已在B54 README追加更正並保留歷史。新取NAJDA301-0061《瘍醫準繩》卷一後冊98頁，21R明薛按，21L實印「吳江申僉憲兄」與B19萬歷第24幅一致；四庫準繩電子作命憲，續名醫類案卷51 L174–179刪兄，不能誤認僉憲本人或立新案；保存完整案文、歸屬與早晚來源。25–26頁復核B45四處差字：各進、俱憒、如膿狀、穵口疑字分存，方士非薛親診。121文件定向查B82/B87共335窗口外的明示薛氏治療標記，6命中，一條B54、一條B19-01，餘4標記回接9已有CORE案（卷22、55）；不重複計案、不把機篩當人工閱讀。新資產31,520,775 bytes、asset929446876，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b55-20261224-v1)、[Actions 51395642625](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51395642625)重下載SHA及cmp一致，Commons公領域。五文件固定回讀一致。主線HEAD仍B87未見接收。下一輪須先檢查整個AUX原有獨立編校書索引，避免僅查近批和四庫導致重做。此次明示標記缺口已收斂，不重跑；只續確定有未覆蓋案文/實質歸屬的來源，無有效線索則靜默，不泛搜兩受阻本。


## 2026-12-24 02:00自動輪｜B56：新取得黃承昊《醫宗撮精》四卷，凡例證實醫者聲部分層
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/7d86b8b893d6a5eadd411153916b81c7e4d59ac5/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B56)。Commons 13376267–70四檔書名誤題折肱漫錄，原卷端、總目及白鍾麟乾隆戊子序實為醫宗撮精四卷；第26頁崇禎己卯黃承昊自序明載親歷診治附入，第27頁凡例明頂格為內科摘要與明醫雜著，低一字為黃氏管見。卷二至四3–7頁定向初錄21完整案文／案群，回接固定HCH READY23個既有源ID，不計獨立新案。王錄之本版胃氣虛與HCH/四庫腎氣虛相異，沈大尹二劑與HCH一致、四庫一劑；汪少宰萆薢支持HCH疑讀，黃氏少時自病非薛診、三男子共享結語另分。新原PDF四卷全494頁103,342,898 bytes，asset929615896/929616349/929616886/929617408，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-yizong-20261224-v1)、[Actions 51402717490](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51402717490)獨立遠端復取SHA及cmp一致。3檔固定讀回一致。主線HEAD仍B87，接收待確認。下輪優先《醫宗撮精》各卷低格評者親歷及附錄未回接HCH的完整案文，與實質差異，避免整書重抄已知病例。先前癰疽灸經已歸檔，重檔查得asset918268311、未重傳，空Release不算成果，勿再重掃。


## 2026-12-24 02:30自動輪｜B57：《醫宗撮精》低格親歷、脾俞與盧丹谷及嶺南附論
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/45105df4175652400237c578c4b9cc82d21c2bd6/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B57)。新增14組原圖定向案文/案群（回接22既有HCH源ID，1531字符含疑字和分隔標記，不作獨立新案計數），本版136–137頁明印「脾俞」「盧丹谷」，支持HCH B09-10兩處疑讀，黃氏引薛自病、盧氏施治，非薛親診他人；卷三賀岳、黃氏內人、僕婦三患者由不同醫者處理；吳公甫八月間與HCH八月朔、勝胞/約胞等異文分存。林二守QA18「又詐云」「陰仍用」旁證，末次結局不虛構；女男三案共享結語不可自動給首案死亡。卷四29末–38中附論嶺南諸病實閱，甲申春南都疫敘述無可分單一患者；附方/方論不計案。自序漸涵、陳某齋憂其有旁證，仍保留原HCH疑字和名字差異。四卷494頁只渲染，縮圖上端目覽非全文閱讀；選定高清頁範圍見COVERAGE，非全書首篩。四件已歸檔原PDF不重傳，4檔固定回讀驗證。主線HEAD B87待確認接收。下一輪只處理未收錄完整患者敘事與實質歸屬缺口，無有效線索則安靜停低收益重複查找。


## 2026-12-24 03:00自動輪｜B58：《醫宗撮精》卷二的左右側別、病機及醫者歸屬
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/0ca4a250d7231be9707c4e297d0816984e57df0f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B58)。卷二8–118頁上段目覽（非全文首篩）、27個指定高清原頁實見，11組完整選定案文1769字符含分隔、15既有HCH源ID。**部位衝突**13頁黃氏少時「左腎不時覺熱」，HCH B09-21右腎，不能合併為確定側別；賀立菴/賀立藩分存。20–21頁母65歳頂格、低格「非先生為子豈不殆哉」直接證明薛母而非黃母；心字清楚，四庫水及句讀仍存。110頁第一儒者「脾胃甚虛」異於HCH脾胃腎虛，後接具名范允迪脾肺腎虛，保持不同段與身份未定；李北泉不嗽與黃氏自病咳嗽分層。婦人乳房脹痛喪於/喪子異文、不強定既往喪子；朱紹清本省正式署名、姚案條件反證、母80歲與石閣老太夫人不同轉歸。4檔固定回讀一致；無淨新增獨立病例，原件B56均已驗收不重傳。主線HEAD仍B87未見接收。後續只針對可改變實質案文或歸屬的線索，勿重抄已有案；兩指定受阻本不泛搜。

## 2026-12-24 03:30自動輪｜B59：《醫宗撮精》四卷定位與重要案界、語義覆疊
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/2617b6d011ed26946d8d1c00ae68f5009daa9cf1/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B59)。實際完成四冊486頁繁體直排OCR定位（非逐頁人工閱讀），原機器輸出、199標記窗口、369既有HCH匹配輸入及實際腳本全部保存；109低分或無匹配窗口非新病例數。10組原圖初錄完整來源段（1153字符，18既有HCH源ID）交主線：顧桐石、孟有涯、陳東谷三人分辨；眉間/鬢間部位及二人共享結語；楊澤之生肝火/生肝血、江節夫肝水/肝木和楊啟元脾腎/脾胃保留見證差文；江孝廉承接江節夫，末明喪生；夏月食冰兩人不強定匿名者為劉華甫。黃氏弱冠自述上下文確為咳血/痰帶血，後論治非本人結局；兩處編者自述移類提供重出直接證據。四本B56原件已歸檔不重傳。13文件固定逐字回讀一致。主線仍B87待接收，未計新獨立案。後續只用已存定位追具有實質案文或醫者歸屬價值的缺口，不重跑全卷或泛搜兩受阻刻本。

## 2026-12-24 04:00自動輪｜B60：《醫宗撮精》先兄及痰症身份、碑記丸指代原圖補證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/f5f29d72ae46cf565a4138d33fe384faa1113366/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B60/)。7組完整原圖案文及1個B59早源回接，10既有HCH來源ID，非獨立新增：先兄回接《內科摘要》卷下署薛巳撰，薛己先兄非黃兄且無明示施治者；盧抑齋「如小兒慢驚」類比非兒童；儒者盗汗/HCH益汗及仲夏/仲秋異文；江商/汪商姓名衝突與死亡/泛論復生分離；四種見證支持陸中舍「前丸」指碑記丸又名黑丸子、非八味丸，武職/陸/蔡三人結局不同；婦人「惑於衆言」及「口禁」原圖和四庫一致。B59的夏月食冰匿名者直接回接四庫002 L170–171，不能硬定劉華甫。兩份《明醫雜著》原PDF分冊95頁、23,786,435 bytes、assets 930181574/930181811，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b60-20261224-v1)、[Actions 51426759405](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51426759405)獨立遠端SHA及cmp均成功；Commons API公領域。三文件固定逐字回讀一致。主線仍B87待接收。B59低分窗口已定向補核部分，勿將剩餘機器窗當未收病例，停止無差別平行重抄；尋真正完整缺文及新歸屬證據，兩受阻指定本不泛搜。


## 2026-12-24 04:30自動輪｜B61：57組優先正文與來源修訂統一接收包
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/0e07d9c7892e3539f99d005d344a1a58e5d23d5a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/B38_B60_READY_20261224)。實際逐文件讀取B38–60固定AUX資料，30份結構化來源檔共500條來源/覆疊/回接記錄（含151注者歸屬，非病例數）。合併優先57組完整來源資料：保嬰撮要44組（B38 2、B39 10、B40 26、B41 6）、外科經驗方11組（逐條綁定B45/B55原圖修訂及B54主線窗口回接）、兩條晚出明署而早源未定候選。三份JSONL保留原來源欄位、固定blob/行碼與關聯修訂；餘全索引可直接定位。五文件固定遠端回讀一致。本輪不是新增案文或原件，目的為主線直接接收，避免多批拼裝漏項。主線B87 HEAD仍a3d682a79bab272482e6c7911f32aaa41496ac79（compare identical），待接收。勿把所有來源記錄作新病例、勿重複搜索受阻版本；只有可改變語料覆蓋/歸屬的確定缺口再續，否則停止低收益重複。


## 2026-12-24 05:30自動輪｜B62：葉崧案疏補遺與錢臨六卷著錄、兩組評語歸屬補證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/e0459af85b7d8c634cb2cefa457e1a8c85108235/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B62)。新定向取件對象清抄《蓮齋醫意立齋案疏》二卷補遺一卷（中國中醫科學院，兩冊；2009影印ISBN9787801747068，2016校注ISBN9787513233675，出版目錄稱256則，不能直接與B83段數相減）；乾隆四十七年錢臨/錢本瑜四卷《立齋醫案疏》。實圖1800嘉興府志卷51 PDF64R確見纂書、1879卷81 PDF10L明著「薛立齋醫案疏六卷」，非證六卷今存。2016公開試閱阮君聘後評、陳國華患者及後評，回接XABS B83 L0273–276、四庫001/021、HCH B12-21，葉本明具崧疏署名且與XABS匿名疏高度平行，不能一概歸錢臨。兩地方志原PDF（非目標案疏原件）171頁19,901,694 bytes，asset930580959/930581279，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b62-20261224-v1)、[Actions51443269547](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51443269547)遠端獨立SHA及cmp成功，Commons公領域。三檔固定回讀一致。兩目標案疏未取得全本，依法取得補遺/影印本或館方授權才續，不重複泛搜、不冒稱新增病例。主線仍B87待接收。


## 2026-12-24 06:30自動輪｜B63：東京大學1714年外科奇方抄本取得、兩個實際敘事歸屬分層
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/69a7339299428f23312d8b831f197eda0e07334c/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B63)。A04待取精確實物 V11:1090、DIGTOKY01752、DOI10.20730/100347081；153幅官方取閱衍生圖實取、逐一驗圖，24,405,239 bytes；原尺寸官供JPEG [Actions51454004527](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51454004527)下載歸檔、獨立校驗進行中，尚未驗收。35L「外科群書拔萃集相傳誓詞之案」、151R正德四甲午年六月五日寫終，明為日本傳承拔萃抄本而非整本薛著。88–153連續細讀66幅、前段定向讀；95R魏戶部16歲子鼻目蝕爛三年病實例，醫者未明；132R陶節庵月經不行腹結塊案，明署他醫且《攝生眾妙方》《醫便》平行，隔離不計薛案。兩完整敘事初錄及官方圖定位、疑字均入庫，非獨立新增薛案。下輪驗收原尺寸Release，補39–87未細讀之正文，再僅查95R源頭。主線B87仍未接收。

B63同輪補完：[正文112幅首篩全部完成](https://github.com/rilakkuromi/xue-ji-corpus/tree/c1d9bf8fb4dab93d6c0615796ab944cdc9aa62c7/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B63)（39–150），未見第三則具體患者。33–38及151–153亦細看；8–32圖版總覽，非全文逐字轉錄。原尺寸初次工作流51454004527下載8幅後連接超時而失敗，尚未發布；本地第9、10幅原尺寸HTTP200已實取。已改成每8幅獨立發布及遠端校驗可接續工作流 `d5f5cf0d2b422c354aabc92461d0bdda7318a9fa`，Actions 51455313538，下輪交接以實際遠端完成分包為準；正文不再重抄。


## 2026-12-24 07:00 自動輪｜B63補證：查明魏戶部子案早源；19幅原尺寸已在私庫
**95R 歸屬已查明。** 《立齋外科發揮》「下疳・附方・蘆薈丸」電子全文 L1786–1788 與抄本具體患者、年齡、鼻目蝕爛、肝脈、三年病程、服後轉歸完全相符；《續名醫類案》四庫卷48明署薛立齋治。此為薛氏原案晚出摘錄見證，不另計獨立案；原抄本疑字仍留原尺寸回校。固定回接[ATTRIBUTION_UPDATE.json](https://github.com/rilakkuromi/xue-ji-corpus/blob/49220e09bee88874cccc6edb430c1bab375cf40d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B63/ATTRIBUTION_UPDATE.json)。附方案文存在CORE漏收風險，本地1413條CORE快照未命中姓名，非全庫證明，交主線精確回接。132R仍陶節庵他醫案。
**原件傳輸實進展：** 51455313538在第11幅連接超時，先前1–8已獨立驗收。改用本地官方原尺寸下載（9–19均完整JPEG、尺寸相符）→私庫Git Blob，逐個Git SHA與本地一致→獨立GitHub Actions讀取、SHA-256驗證、發布及再下載比對。私庫[正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b63-20261224-v1)已有1–16幅兩包（26,481,493 bytes，資產930877470、930986632）及原manifest（930875914）；17–19幅在[私庫固定傳輸分支](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/9cf2fec49f4cfc3bc1bf853c4a9f188ab0ae2f51/B63)已獨立SHA驗證，[Actions 51459497106](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51459497106)成功。**全153幅未完成**，第20幅本地curl 28，35秒零字節、未收到HTTP回應；停止本輪原站連續請求，下一輪從20續接，不修改已驗收包。SOURCE_MANIFEST.json保存精確斷點、分支tree SHA與各包驗收數據。正文112/112首篩已完成，毋須重抄。主線HEAD仍B87，等待明確接收。


## 2026-12-24 07:30–07:56 自動輪｜B63結項：全153幅原件正式歸檔，確認CORE未獨立建案的具名患者
**完整原件已取得且遠端驗收。** 從第20幅續接，正常間隔5秒逐幅下載，末第152幅HTTP200傳輸逾時後正常重試，152–153完整。145幅雲端原尺寸（9–153）逐幅PIL驗證、Git Blob SHA匹配；首8幅為此前已獨立驗收批。153幅官供原尺寸JPEG總247,535,614 bytes，全書[正式私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b63-20261224-v1)共20個原圖ZIP、官方manifest、全書逐幅SHA-256清單，22資產247,840,484 bytes。最後[Actions 51467823954](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51467823954)成功，從正式Release重下載20包、CRC/逐幅SHA驗證，總153/153，清單遠端重讀一致、非草稿。[固定傳輸分支](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/a0c20332e2acfee61af3c8af2e8852c4793dafc4/B63)及SOURCE_MANIFEST.json含所有資產ID、大小、雜湊、逐幅下載位置；不再重傳或重驗整書。
**醫案補全的實質結果：** 在CORE固定ccfee0a原稿L78549明確發現「魏戶部邦寧子」已留於方劑單元，未析獨立case_id；L79729的XJ-LZWKFH-V7-P077、formula_text、區間[67:114]是完整47字符具名患者敘事。保存[CORE_FORMULA_CASE_GAP.json](https://github.com/rilakkuromi/xue-ji-corpus/blob/fa0c0f39b671c33937550594afac7a647adc2214/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B63/CORE_FORMULA_CASE_GAP.json)，此為CORE既有原文的結構化漏項（非新發現獨立患者），由主線核其他專項再建正式案號。95R、132R兩則已用原尺寸逐字復看，邦寧、恚、後隨前云、治證等原疑字確認，保留原文及他醫歸屬。[FULL_RESOLUTION_READBACK.json](https://github.com/rilakkuromi/xue-ji-corpus/blob/302f8e6f2900850f2ecc95d11e06e48917bd2448/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B63/FULL_RESOLUTION_READBACK.json)。正文112/112首篩隨A04原件缺口閉合。主線B87仍未接收，勿擅自新增正式案號、勿重新掃描本書。下一輪轉向真正有實質患者敘事或原文缺口的文獻；無有效增量不泛搜兩受阻指定本。


## 2026-12-24 08:00自動輪｜B64：CORE明示方後、通論中未析患者敘事的精確補漏
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/d45cdd786779013fe6fa599f1c1a5507c1fdabe7/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B64)。承接B63，定向查固定CORE L1–140000章節結案明示未析患者、未拆案標記，7個對應源段及兩個平行ID，回既有正式歸檔早稻田、國圖原圖確認。5條精確覆疊：卷三P104薛己本人三年服藥自述，非婦人案及無治癒結局；卷四P107一婦經閉腹塊案，早稻田「予嘗用」並無署名但東京132R、《攝生眾妙方》明署陶節庵，不能將旁證作薛氏親診；卷五P204李驗封邦秀童僮年逾40，原印飲食「頓進」而CORE「漸進」；卷七P091盧武選封君兩次病程同一患者與段首弱人分開；癘瘍P025另有不從而死患者，外科樞要P142-1/2已獨立拆案，承應本49L「出而死」缺血字、樞要87L有血，保留差文。2具名患者候選、1自述、1歸屬修正、1跨書回接；非5新案、不重做B47 P049或B63魏戶案。三份成果固定讀回驗證。原件已B47/B63及CORE私庫驗收，本輪無重傳。主線仍B87待接收；顯式標記查漏結項，不再重跑，轉真正缺原文文獻。


## 2026-12-24 08:30自動輪｜B65：三項外圍編校本首篩，早源歸屬及年齡異文
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/24c559ce0239ae2c9549c31f8160d1e297c83b20/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B65/)。《平治會萃》三卷674正文段全量機篩、逐讀11命中（9組患者/群體、2醫論），均有丹溪系早源對應，不能計薛己親診。早稻田冊1 PDF40L原印「年三歲」，金匱鉤玄三十歲、丹溪心法二十三歲，勿擅改；冊2 PDF2L明薛校、PDF24L另起內科摘要，不能以合裝文件名混作新增案。食粽案與B04 XU-JC-043晚出段不強認同一人。《本草發揮》序及四卷994段、3命中無薛氏患者，序證薛鎧校、薛己梓。《傷寒鈐法》識典正文0–453行，題吳玄有校、假設演算非真案。三種已取得電子見證首篩結項，非全版本或逐字校訂。兩原PDF99頁、兩原HTML44,641,169 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b65-20261224-v1)、[Actions51474701922](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51474701922)獨立下載cmp、SHA成功，四檔固定回讀一致。主線仍B87待接收，未計新獨立案。接續僅對可改變主線結果的正文缺口，不重複泛搜已阻塞指定本。


## 2026-12-24 09:00自動輪｜B66：B87未決歸屬的實質原圖補證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/a603cf6999079bbc61710447068c647a24455f8c/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B66/)。B87末批7未決中6組定向原圖核查（明確另人1、原圖支持但未獨立署名5）。最關鍵WYG028-B87-W1310-A001《準繩》匿名十年夢鬥士人，四庫《赤水元珠》卷六CADAL06050683 p95–97原圖明「徐仲子士偉曰家君」，恢復十年、每五七夜、鹿角膠後五日/半月/一月完整病程，患者為徐氏父，敘者其子，醫者不確定；《醫宗必讀》《續名醫類案》縮引同案，非薛親診，原圖是四庫本而非明原刻。NAJDA §52 p34–35確認38歲妊婦另起、條件性濕毒自消非實際轉歸；WUL §66 p13薛框後另起胞衣不下、§75 p62–63六月產後一婦另起，均無重署；濟陰綱目§85 p21杜氏前案後另起、澤蘭根/梗異文；§91 p33–34產後痢三服而安、頂欄評者與案文分層。六條完整來源覆疊，非6新獨立病例。第133緩疽未有新證，暫不泛搜。4新原件350物理頁幅88,769,997 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b66-20261224-v1) [Actions51479591433](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51479591433)、[51479842453](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51479842453)成功；獨立下載cmp、SHA均一致，三交付文件固定逐字回讀一致。B86 233/351早已結項，不重複入庫或計成果。主線HEAD仍B87待接收。下一輪僅對新精確來源或實質正文缺口作業，不反覆泛搜被阻本。


## 2026-12-24 09:30自動輪｜B67：B87最後未回圖的十九歲緩疽案
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/8ad58a0e962de3e231931f6951f5dd754dc34a6a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B67/)。取得CADAL06053023四庫《證治準繩》卷109–110，163幅、4,868,276 bytes；第99幅第1欄末「或問」至第5欄「半月而愈」完整，第6欄另起「總論」，第7欄始「薛腹癰謂瘡」。確證後置薛署不是本案署名，保留匿名問答及王肯堂輯錄層、未定實際醫者；四庫「堅硬」與中醫笈成「堅塊」異文保留。B87末批7組未決至今7/7完成實圖針對性回讀，並非全部定名，非新薛案。[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b67-20261224-v1)及[Actions51483199317](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51483199317)獨立下載cmp、SHA成功，資產931608580，三交付文件固定讀回一致。主線仍B87待接收。此缺口結項，不重復查相同已核資料；確有新正文/接收反饋再接續，兩指定本無新取件線索不泛搜。


## 2026-12-24 09:40即時輪｜B68：B86兩條原圖缺口補足
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/442bb9c7db7c64e99c1a473e0ba14cfa1031e76b/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B68/)。336體厚腰冷案取得之前404未能下載的NAJDA《治法彙》卷5下原件，46L末–47R首明「予腎著湯」（晚書「與」）；張三錫纂書第一人稱連續驗案，前後另起患者，支持從薛氏親診隔離；不把晚書上一案署名向後誤掛。387墮胎後自汗案取得CADAL四庫《續名醫類案》卷32原圖78–79，完整跨葉，既在明署薛立齋與下一醫者吳橋之間，又另起一婦、未重署，與前一孕婦分開，不認定親診，精確詞檢索無可核早源。本輪只是補充晚本實圖及案界，不宣稱破了387早源。兩件90+176幅29,887,533 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b68-20261224-v1)，[Actions51484906851](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51484906851) [51485115087](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51485115087)均獨立下載cmp與SHA成功；三文件固定逐字回讀一致。主線HEAD仍B87待接收。已處理B86明确可执行的原圖缺口；387早源無新線索不重搜。兩指定本仍待合法取件條件，下一輪只找有實質增量的新正文/主線接收。


## 2026-12-24 10:00自動輪｜B69：張三錫《治法彙》明署立齋先師之中年腫脹案
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/c4d6eac438fa1bf2fa1d7e6872d904936811af84/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B69/)。HY1549九個可解析正文頁1836段定向機篩30命中，人工讀命中段，另卷二連結未回正文，非全書所有匿名案首篩。NAJDA301-0030卷三下原圖PDF33L明「立齋先師治一中年人」遍身腫脹、諸藥不應、進數服、兼補脾而愈，二神丹條；完整患者段與前後方論分開，不推定患者泄瀉。1413既有CORE快照、138既取電子HTML定向短語未見確切同案，主線仍需集中去重，未計新增獨立病例。另4條晚引對接既有CORE內科摘要ID，女子經後痓案為第一人稱段、後置薛氏曰為一般醫論，勿誤認親診。新原件71頁21567106 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b69-20261224-v1) asset931737099，[Actions51487876436](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51487876436)獨立下載cmp及SHA成功。四文件固定讀回一致。主線仍B87待接收；不重新掃描本輪30條，不重複泛搜兩指定刻本。


## 2026-12-24 10:07即時輪｜B70：《治法彙》匿名引案回接、第一人稱歸屬糾偏
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/4e848209ca61802ae5a75fdf7479387d9bf1f2c4/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B70/)。B69之外1806未署名段與1413既有CORE快照五字窗比對、逐讀15命中段16既有ID；原圖初錄8個完整患者段。張氏書保留薛氏早案「余謂」「余與」「余曰」，**第一人稱不等於張氏親診**，B68 README補明腰冷案實際醫者仍未知。八十婦早本為先母，晚本匿名，與邊華泉不是同一人；韓用之晚本真印兩舌燥裂/方痊、早本兩唇/方應；少年失明晚數劑/早一劑；足指縫晚圖與CORE一致，識典絳為誤字。新增三原PDF242頁63,599,640 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b70-20261224-v1) [Actions51489365899](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51489365899)獨立下載cmp及SHA成功。B69卷二異本716段一姓名命中為泛論；東醫寶鑑四個可解析電子頁5440長段無直接薛署/強相似CORE案，官供原文服務實際暫停，未做全書原圖，不認定無引案。四文件固定讀回一致。主線仍B87待接收。此輪不計新獨立病例，停止重掃《治法彙》已完成段及無新線索的兩指定本。


## 2026-12-24 10:30｜B62–70補包（B71）
[固定接收入口](B62_B70_READY_20261224/README.md)，固定 d7c2add583daef97112d70e653044c227a458708。P0兩項優先候選（魏戶部邦寧子CORE未析案、治法彙明署中年腫脹案）和P1 22條原圖覆疊；B68-336醫者未定，須以B70更正為準。13源檔固定回讀，並非淨新增24病例。B61的57組包仍優先接收。主線B87 HEAD未變，未見回執。


## 2026-12-24 11:00｜B72 P0候選補證
[固定接收](../LATER_CASES_20261224_B72/README.md)，固定 78374cf1bf771388fee7a276756bffe57dabc828。B69中年腫脹案兩個新增原圖見證均確認「一中年人」「二神丹」，OCR非異文，同一案。魏戶部邦寧子在B87及3個相關專項HEAD的CORE相同blob仍為方劑單元；待總控核其餘候選ID及拆案決策。B68-336醫者未知。尚未接收。


## 2026-12-24 11:30 B73 重要早源更正
[固定早晚原文回接](https://github.com/rilakkuromi/xue-ji-corpus/tree/0155c7c789ff7289aa711e7deb62c537525e7e67/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B73/)：B69 AUX-B69-ZFH-001高度可能是CORE《外科發揮》卷五・作嘔・二神丸 XJ-LZWKFH-V5-P204 李驗封邦秀童僮年逾四十案的縮引。B64已有早圖和完整案文。方、症、數服、腫漸消、兼補脾而愈均一致，晚本明署立齋先師。合為同一疑似重出組待總控決定；不將B69作未見早源的新患者。早文「飲食頓進」原圖與電子漸進分存。B72原圖及第一人稱歸屬更正仍有效。原始凍結紀錄保留。


## 2026-12-24 12:00 B74 二卷本早源更正
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/dadfc9ef5b581185fe9e1bb8a5a61b53474aeaea/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B74/)：B50-04已找到NDL85156-B02-07及四庫077 L213–216同齡同病程早源，極可能晚本節錄，首方/出血差文分存，不列新患者。B50-02二卷早本已有年將三十，B50-03早二卷12歲、四卷14歲、晚13歲且先君層。NDL85156-B02-09第22L第5欄實印「二觔」，初錄二劑為誤字，按固定覆疊更正，凍結記錄不覆寫。B51晚本四十餘歲血崩案仍無早期具體患者原文；同系重印不算突破。待主線接收。


## 2026-12-24 13:00｜B75重要歸屬反證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/5f94fdef7db6f92ed6f5bee6540abe4479f3c690/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B75/)。ZLH5-B75-06晚抄明薛立齋治石瘕，名醫類案、古今醫統大全及怪病單63L–64R實印青林，具產後子死、半年經閉及同方，應隔離薛親診，非新增薛案。餘7條完整敘事、差文保存；羅安人早源為四庫031 L599–600方後案，請核既有候選ID。主線B87待接收。


## 2026-12-24 13:30自動輪｜B76：證治理會卷五剩餘頁段首篩
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/bebe0f0b863db34c80c9cb4e0fc4001b1b59af5a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B76/)。復用B75已驗ZLH5，新增164頁（3–18、51–198）縮圖定向首篩，全卷累計196/198正文頁縮圖覆蓋，21頁放大讀取，19條完整患者段初錄（15強早本平行，4早源未定）；非逐字通讀、非19個新病例。最關鍵145–146頁許學士一案晚抄把早本許學士引案與薛附治驗復患內容合併，保留歸屬沖突；172頁紫蘇飲方後案早本036:487–488已載，晚本明薛署，待主線核既有ID。196頁死胎兩婦分開，早本第一婦為穩婆之女，非與B46死亡敘事按稱謂合併。版本差異（半夏／歸脾、滾湯／滾酒、二劑愈／數劑全愈）保存。三檔固定回讀一致，無新資產、不重新驗收舊原件，主線HEAD仍B87待接收。下一輪優先卷四實質正文，縮圖只是召回，不重掃卷五已篩段；兩指定本無新取件線索不泛搜。


## 2026-12-24 14:00自動輪｜B77 證治理會卷四定向補證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/4af7bcabcabaaa09dabdaf913d62bde2e937dcc7/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B77/)。復用已驗 216 頁 ZLH4 原件，3–216 頁縮圖定向首篩（含空頁），22頁放大閱讀，8條患者敘事初錄；6條強早源平行，2條待定（其中一條無醫者署名）。重點：181頁薛立齋治一人冒暑霍亂，早本031 L165–167為李通甫之內冬間開夏月曬衣箱，晚抄喪失性別、季節；108頁明薛署，早本032 L480–485木香散方後具名府博趙宜人，請核方後案ID。其他早源保留復患、身份及劑次差文。不作新獨立案計數，不把縮圖首篩當逐字全讀。主線B87未更新，待接收。三檔固定回讀一致，無新原件。下輪勿反覆掃已覆蓋卷四、五；優先有新證據的待定位個案、主線接收、其他高價值未覆蓋正文。


## 2026-12-24 14:30自動輪｜B78 三處晚本薛署被宋代原書實際反證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/72e8ef3983128984ce75e6c7fd88d6232f5c1e47/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B78/)。取得並逐段核對固定電子原文，8個患者敘事覆疊：B77-02趙宜人泄瀉，宋陳自明《婦人大全良方》卷八木香散方後第一人稱，《續名醫類案》卷十同案重載兩次（第二次明陳良甫）；B75-01羅安人經行腹痛，原《婦人大全良方》卷七第一人稱且有再發；B76-09紫蘇飲難產，宋許叔微《本事方》卷十及原《婦人大全良方》卷十二明署許學士。**三案晚抄明薛署卻已有宋代文獻原案，排除薛親診。** B76-03另明陳三農，B77-08強指陳三農組，不歸薛；B76-06、08、17找到晚出平行，後兩案明薛署但仍缺原始見證，保留待判。B77-03無具體新證據，停止重複搜。三檔固定讀回一致，本輪無新原圖、不冒稱回圖；主線B87仍待接收。下輪優先其他可用高價值原文或主線接收，不重掃卷四五。


## 2026-12-24 15:00自動輪｜B79 宋代案源落到XJ04實際候選ID
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/d4c07f5f118cf0c80624391223c17202d25a7e81/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B79/)。35晚抄初錄定向召回，固定宋代《婦人大全良方》28文件、《本事方》10文件；核XJ04固定RE35實際8個ID。三個晚抄誤署病例已對應XJ04-WYG31-L0599、WYG32-L0480、WYG36-L0487，均為方後來源待定，建議宋代他醫來源分類，不新增薛親診。B76-05另實取許叔微原案只到首次治愈，晚抄與校本另立L0440復發段混接；分層保持L0435、L0440、L0442。B76-18/19對接L0230/0234兩患者，勿併。七覆疊、八ID具原文及證據跨度，三檔固定回讀一致。無新增原件/獨立病例；不改XJ04或主線，主線仍B87待接收。下一輪優先有實質新正文的方向，不再反覆回查這七項。


## 2026-12-24 15:30自動輪｜B80 醫述轉引失真定向補證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/d7bf29fb1d81aec57ae7be98c3cff97edd5a12e3/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B80/)。實取八種電子正文共15745段、姓名變體召回121段，核9原段，非全書匿名患者逐段閱讀。中醫笈成《醫述》1570類中條蒸臍法源於《醫宗己任編》244括注，實際源案沈氏家母脾胃病誤治後神脫，CORE P054-1，勿將晚書章目類中當作初發或新案。王用之條件性不治非患者實際轉歸；劉允功晚省復患；腳氣三人、七歲至二十三歲同一癇患者仍保持原界，晚漏八味丸。其餘文獻以通論或重出為主，無新獨立患者、無新原圖，僅保存有用的原段、来源及下载SHA，不把全部電子頁重傳。三文件固定讀回一致，主線仍B87待接收。八文本姓名首篩已做，不反覆重查；後續有新具體原文、獨立證言或主線回執時才推進。


## 2026-12-24 16:00自動輪｜B81 《證治大還》陳治三農原書兩冊定向回圖
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/0ca1cd7f2c011e73fbc17806a8a44e177cde31ee/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B81/)。取得CADAL02055076《醫學近編》卷五、02055098《濟陰近編》卷三兩份原DJVU，166幅3,775,720 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b81-20261224-v1)、[Actions51541879724](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51541879724)獨立遠端下載、SHA256和cmp一致。卷端原印陳治三農甫，34幅陳三農云，37–38幅醫按貴婦咳嗽泄瀉明見炒松花、破故紙、八劑又八劑，確立B78-04早書陳氏來源；另一冊7–8幅妊娠五月二便不通，原印腿足及小腹，續名明署陳三農。19–20、20、43幅另外三條晚出薛署/承接見證：一明署、兩未重署，保持待判，不計正式獨立新案。五完整來源段與圖定位入庫；Commons逐頁500px實見，非整書通讀，DJVU二件原格式歸檔非衍生圖。三文件固定逐字回讀一致。主線HEAD仍B87待接收，停止本五條重查。下一輪只追實質新線索或主線接收。


## 2026-12-24 16:30自動輪｜B82 寅卯泄瀉疑案取得精確早一層見證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/5bea644e06214344337803433bda675df186c161/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B82/)。B81陳治原書新入口，定向查泄瀉門確認B77-03此前未定位案：CADAL02055080《陳氏醫學近編》卷九86–87幅同寅卯一婦完整案及前木香散案次序，原圖實見前案明薛、後案治一婦未重署，晚抄改又治。B78/79已證前案原屬宋陳自明，因此陳本與晚抄不能作獨立薛署證據，後婦醫者仍待判，與前案不同人。回圖確認睡、曉、煨芍藥（B77誤煨茱萸），陳本茴香、晚抄面裹，腎/腎肝及胃不要/胃關不要分存；2完整段覆疊非新增獨立病例。新原DJVU104幅2,297,738 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b82-20261224-v1)，[Actions51546333915](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51546333915)成功，獨立遠端SHA256/cmp一致，3文件固定逐字回讀一致。只檢視15幅定點非全書。B37六條新書系檢索無確切同文，不重複同法。主線B87未接收；B77-03來源回接已結項，親診待判，不重複本案查找。


## 2026-12-24 16:35手動接續｜B83 B37六案相鄰證據
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/daa2d0fba7540e3b529e28366df077b4c3294dc4/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B83/)。復用已驗B35晚抄和B82陳治原件；回圖晚本7頁、陳本39/51幅。兩個案件處於陳本同序相鄰文本的插入位置：B37-07合目汗出骨疼，陳本婦人盜汗後直接孫尚小兒；B37-12刑非其罪惡寒案，陳本一士人惡寒後直接大建中湯。兩案不由相鄰薛署確定親診；不推定插入來源/方向。原圖核陳本前案一劑，識典OCR二劑。B37-14前婦與四庫032 L89–90對應，本案非後續兩婦；餘三案保留跨頁/患者界限、醫者不明。六完整案文覆疊、兩文件固定回讀一致；無新資料包、無獨立新案，六案直接早源仍未解。精確章節檢索已做，不再無新線索重查。主線B87仍待接收。


## 2026-12-24 17:00自動輪｜B84 天一閣抄本父子注層新證據
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/1233ebe51f3c5d351c7fff923a341ec702ca1cf3/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B84/)。孫星衍《平津館鑒藏記書籍續編》書頁91／PDF94明載其得天一閣抄本四卷，書題薛鎧校注、無署名序；解題判薛按屬薛鎧、愚治為薛己所補。原圖核實，清人考證非明代個案親署，與B45嘉靖1551薛己自述補自身治驗互證，不能籠統定全部薛按或余曰。凍結六個來源文件逐條讀回151行，26條字面實有愚治（25在63個第一人稱候選、1多醫者），其餘38個第一人稱候選不由此特定字眼判定；151行保留舊ID、原圖位置。少參王陽湖孫另有正體科接骨，不歸薛己；史孔修子卷一具名及卷二匿名愚治案強平行，不雙計。原PDF96頁39,617,023 bytes，[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b84-20261224-v1)，asset933459639、[Actions51551737628](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51551737628)獨立復取SHA256/cmp一致。三文件固定回讀一致。無獨立新病例；主線仍B87待接收。壽世秘典32頁見概括性見聞，一二人無可單獨辨識，不重追異本。後續有新具體原文或主線回執才做有效增量，不重做已封閉首篩。


## 2026-12-24 17:30自動輪｜B85 B72–B84優先接收索引及實際下載鏈接修正
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/e612359055c82ca973167598cdd4d4da7a57adc2/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261222/B72_B84_READY_20261224)。從13批固定提交逐檔讀回15個結構化來源檔、231條來源／覆疊（非新病例），按方後未析案、早源排除、案界／文字、父子注者歸屬、晚出見證安排接收順序。B81五條資料的兩個私庫資產下載URL缺斜線，實讀正式Release資產清單確認ID及摘要，已修正並保留歷史，修正版b2ee69682e99ab63b2c855bef73a23e2643c2ffc遠端全文一致。索引和README固定回讀一致；本輪無新增原件／患者，不重傳既有資料。瘍科選粹、雜病廣要定向查詢未找到明確新患者案文，只見通論／方論，不稱全書篩畢。主線HEAD a3d682a79bab272482e6c7911f32aaa41496ac79仍B87待接收。當前已交付可執行優先缺口，後續僅在主線回執或新具體正文／合法取件入口出現時做實質新增，停止無新線索的重複檢索。


## 2026-12-25 10:49手動接續｜B86 早本與固定CORE實質勘誤回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/413ecbcbf491dad10f136fe6913d6a1b97e03320/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261225_B86/)。12條四庫固定原行對應11條既有張氏醫通引案。劉孟春原B01氣盛／氣虛歧義確立：固定CORE P006-1 L677、690實為氣虛，四庫001 3a–3b及023 7a同氣虛，晚張氏同讀，笈成氣盛不得覆寫CORE。商主客身份、相鄰儒者及都氣丸異文、背腫陰陽散調搽／香附餅灸、二十與三十餘歲不食婦分界、耳瘡及血崩病程均附固定早文行頁，非新獨立病例。四本新電子定向姓名篩查22132段62命中，無明確新獨立薛案；肯堂醫論李姓是後醫仿法，非薛親診，明醫指掌序新甫不以字號認薛。既有NCL公開入口HTTP403，早稻田503，未新增或回圖原件。三文件固定全文回讀一致，主線B87仍待接收。此四書及本批已核異文不重做，下一輪僅有實質新正文、可行原圖或主線回執才繼續。


## 2026-12-25 12:07｜早刊《外科精要》指定原图取件完成
[137页NCL05933固定交接](../NCL-05933/README.md)，0f922843582eaca7a57fe174b8f1c9f04fccd449；[私库原PDF及元数据](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-ncl05933-20261225-v1)已实际下载、哈希及远端复取逐字节一致，卷上、中、下、附录和书末薛己序均实见。附录126R–132L，正文卷下终133R，序中「補錄一卷」与现存附录是否完整对应尚未证明。卷下124R–124L群体病例的来源位置可直接引用，不计独立薛亲诊；后续先筛原图正文，不重复已完成的平行本。A05指定取件4/11。主线可直接使用这份指定早刊原图，而无需再次取件。


## 2026-12-25 12:30自动轮｜NCL05933 B01：卷中16条完整患者叙事及附录首筛
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/a05bcb629a04a0d2a3dbb4de13f13d1f59fd7062/research/expansion/xj08-aux-source-acquisition/EXTRACTION/NCL-05933/B01)。实际读52L–63L、123R–132L；52R空白、126/127派生图同blob重复，41个不同半叶正文/目录首筛；附录12个不同半叶皆一般医论，未见独辨患者。卷中16条患者叙事初录、均定位笈成平行文本，非16新增案；63R李廷儀明刻有「半載而潰用托裡等劑」而笈成漏，四库卷75同有；58R/59R局部漫漶平行补读用〔〕，不冒称原图清晰。63L陈国信跨64R尚未读，下一轮由64R继续至84R，再89L–122L。三文件固定读回一致，复用已验原件无重传。[私库放大图](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/5db380e3a254c83084a67810afe65448c93c7912/verification/NCL05933)。东北大学数字档案Anubis拒绝，公文书馆仍打不开，未冒称新取件；指定原件4/11不变。主线HEAD仍B87待接收；后续继续实质取件及正文，不重复泛搜受阻本。


## 2026-12-25 13:00自动轮｜NCL05933 B02：卷中首筛闭合
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/21a2043b787af49625fa0652157c43f734e1a6ba/research/expansion/xj08-aux-source-acquisition/EXTRACTION/NCL-05933/B02)。从63L陈国信跨64R继续，实际逐页放大读64R–84R（41个正文半叶），卷中52L–84R共64个正文半叶首筛完成。B02 22条完整患者叙事，18附治驗層、4前醫/未署方后引案；B01+B02合38条均有电子平行，非新增独立病例。67L施希祿膿出即睡（笈成腫出）、老人原气血虛極（笈成血虛極）；71L顧大有原印參芪歸术各一兩（电子漏參芪），72R傅允承母明确另案；79R申天益兄非申天益本人。区分李氏家兄、太无先生等非薛亲诊。3文件固定读回一致、复用已验原件不重传。下一轮89L–122L卷下正文，另核卷上未筛，不重做附录。指定原件4/11，主线仍B87待接收，继续取件与实质文本。


## 2026-12-25 13:30自动轮｜NCL05933 B03：卷下首筛闭合
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/3afcd454f88489dacd35e6cfd89ba3b7170fa6c8/research/expansion/xj08-aux-source-acquisition/EXTRACTION/NCL-05933/B03)。89L–122L实际放大首筛67正文半叶，11条来源叙事（4薛氏附治验/愚按层，5前医或未署名匿名治验，2群体/不定数），全部有平行电子位置，非11新增病例。96L韓宗器原刻「陽之類也」，笈成「陰之類也」，保留关键异文；金允文97R结局死亡完整保留；121R–L南湖孙母子组原书指向保嬰粹要，漫漶字括号补读。李氏三处贵人不据称号合并，方后未署治验不判薛亲诊；卷下与已筛123–132闭合，133R卷末已验。本批三文件固定读回核验，原件不重传。卷中38、本批11条来源记录。下一轮卷上12L–47R及阴阳异文定向对读；指定取件4/11。主线接收未确认，AUX仍继续实际正文及取件。


## 2026-12-25 14:00自动轮｜NCL05933 B04：卷上及三卷首筛闭合
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/bda64c71a36a9db2351f362795ab540c982bd405/research/expansion/xj08-aux-source-acquisition/EXTRACTION/NCL-05933/B04)。12L–47R之70个PDF半叶位置逐幅首筛，13R/L重复12R/L（同blob），41R有局部残损以四库药纲辅助，其他方目/图说不冒称病例。23条完整来源叙事初录（19附治驗、4前医/未署方后/引案），含史氏母引证中僧自述另患者，17L三男子明确分界，30R胡本中之内非本人，28/32页死亡不截断。15L原图陈静涵对应四库姓名末字缺码，供姓名修订。B03韩宗器原刻96L和四库076-8b同作「阳之类也」，笈成作「阴」，附固定四库对读；史南湖孙母子组的清肝/消肝及粹/撮分存。三卷首轮患者段完成共72条来源记录（非新增独立病例，另124群体事件）；四文件固定读回一致，不重传原件。主线仍B87，指定取件4/11；下一轮转向高价值缺全文及有新具体取件渠道的文献，不再重筛NCL全页。


## 2026-12-25 14:30自动轮｜《證治理會》卷一、二原抄本新增取件
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/491c38a2132ce115e649496751307d43912b47c0/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225)。实际取得Commons公领域SSID12755010/11，265+122页，50,863,804 bytes，[私库正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-zlh12-20261225-v1)及[独立复取SHA/CMP成功](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51740374544)。实图核卷1封面、总目3–5及265末、卷2第3卷端/暑證和122末。卷1总目明「全部十冊」，Commons同批实见卷1–9、卷13十文件，尚非13卷完帙证明；原件现有1–6（3–6既验不重传）。两文件固定读回一致。余7/8/9/13精确公开入口已定位，取件及卷1–2分幅首筛工作流进行中，不提前报验收或全文。指定A05取件4/11保持；本轮新增为另一后世有医案文献的两个原件，不是新增患者。主线HEAD仍B87无接收回执，后续优先实际案文筛取。

14:30轮续核：[卷一PDF2传承题记及远端凭证](https://github.com/rilakkuromi/xue-ji-corpus/blob/4b4fbd89fc34d465c007eed7931f00a0f765af47/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/PROVENANCE_NOTE.md)。实际见1956-10-18题记，称家传著作出清乾隆年间、本人抄藏四十余年，收书人为赵伯寅（医者名字有疑读）；这为前批B35/B75的晚抄来源年代提供新的直接证言，非乾隆原稿或薛亲诊证明。Asset 938997790/938997774，独立复取与387页派生定位图工作流51740660391成功。后四册获取工作流51740746536因卷13 HTTP429退出，没有形成正式归档，不把此前临时下载算成功。缓解限流前先用已获得卷1–2的全页定位图开展患者段精读；恢复时逐册保存成果并遇429暂停，不重试同一请求。两新文件固定回读一致。


## 2026-12-25 15:00–16:06 接收優先｜《證治理會》卷1–2新增全文與歸屬原圖覆疊
- B01 [18完整源段](https://github.com/rilakkuromi/xue-ji-corpus/tree/1b684bced0f3fa24e7e299f169721cab0fe71ef8/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B01)，原抄卷1–2原圖可查。B02 [5完整晚抄段+7來源覆疊](https://github.com/rilakkuromi/xue-ji-corpus/tree/a04758435efb2ea5669c8125288ef7f2afdc716b/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B02)。合23個來源段，不是23獨立薛案。
- B03 [6個上下文原圖覆疊及歸屬核據](https://github.com/rilakkuromi/xue-ji-corpus/tree/adc73f5bd769b2b0a9bbd00cc2ebb194c5a0ad3e/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B03)，B01-16晚抄立齋署名與四庫實圖案序矛盾，隔離待判。
- B04 [8個完整早源及上下文覆疊](https://github.com/rilakkuromi/xue-ji-corpus/tree/90db16924d6fbc1fc15d6ea8d7231eb5ac633a91/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B04)：B02五個患者早源皆已原圖回核，兩組原刻明署陳三農、餘承接、晚抄異署／增加予／關係、劑次及藥物刪缺。**不將這五條作薛親診候選。** 四庫卷8（非網頁分頁卷1）及卷25、陳氏卷14的完整原件及SHA已入私庫，可直接按案號取閱。三個批次全是來源案文及校核，不擅改主線醫案數。
- 仍待主線正式接收；已核原圖及來源文件可直接使用，不必重跑取件。主線截至本輪仍B87，未見新增回執。


## 2026-12-25 16:30 自动轮｜《真本外科精要》旧态本、普济方早源分层
[固定B01交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/0ccbdc8e863992d4a3669e2c42b8d0dbac65f26f/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WKEI1092/B01)。实际放大东京V11:1092第21–22幅，3正文半叶与四库薛校首篇对照，明确旧态本保存大段前医通论，薛校改写题名、压缩内容并增愚按和附治验；未见具体患者。另定位同系电子NA06331（卷上、目录、卷下），发现史母案嵌套患者性别可能不同及「遍身蛇頭」旧态本源段，待实际影像。两条NCL05933-B04-22/23已取得《普济方》卷289原图3b–4a直接证据，完整前后文归早期杨氏传述、二人分开，第二案原图实见瘰癧及即嘔，非薛亲诊。新原DJVU CADAL06042397 148幅5,061,260字节，SHA256 e554a967c02c82559a71db6bcadba6f4a0e6512f8cb06cf7ebe5c91942f8e214，[私库](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal06042397-20261225-v1)独立复取一致，Actions51756251435成功。两案完整早源及页码已交，不是新独立薛案。东京原图22/128之前已验，23起小组续取51755720708进行中，不提前计为取得。主线仍B87，指定取件组4/11。下一步东京后续实图尤其史氏、蛇头、楊氏具体文段，继续高价值缺本，不泛搜重复受阻入口。


## 2026-12-25 16:41手动接续｜东京大学V11:1092已完整取件＋早源七组正文
[固定B02交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/92162837abed06e1ddbdd795d30fa8ced1c6344c/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WKEI1092/B02)。东京《真本外科精要》128/128幅实际归档并逐组独立复取相同，57 ZIP 258,582,531字节，59附件（含官方及逐图校验清单），Actions51755720708成功；[正式原件](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-wkei1092-20261225-v1)。本轮23–44幅逐幅放大首筛，史氏序33L–34R实见壬午上元日頴昌史源署；32L早态本具名等慈寺尼知全，薛校省名改僧，史母及知全两个患者明确，范八和潘殿直非患者。东京甲戌／二七，普济方甲申／二十七等保留版本差异。另新增三份《普济方》原件卷282–283、284–285、288（458幅；16,485,256字节），私库原件逐字复取验收，定点放大原图，完成七组来源案文/覆疊（对应B04-11、21与B03-02、06–09）。均为早期材料，不能计入新增薛亲诊；保留原图坐标、文本及归属。三文件固定读回一致。东京全本取件完成，正文首筛仍进行中，45–70派生图工作流已启动，下一轮从45继续。原遗留指定取件4/11保持，东京旧态本是额外研究见证。主线HEAD仍待正式接收，本专项仍负责缺本获取及正文补齐。


## 2026-12-25 17:00 自动轮｜东京V11:1092卷上完结、卷中前段实图
[固定B03交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/ee4a99e3c3c9ce64577a96363a788f602944ba28/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WKEI1092/B03)。实际筛查45–70共26幅，连续实读21–70共50/128幅（39.1%；非全文逐字校定）；6条完整来源段：三位可识别具体患者龙游背疽、赵季修鼻衂、女子劳瘵，早态正文并非薛亲诊；两条杨氏家藏方患者与B01源段覆疊，东京本提供堅/腎及輒/即异文；一条群体亲旧经验不计人头。赵公旧疾和本次是同一患者，施治为李氏家兄通直。卷上52R实见终，55L卷中开篇。三文件固定回读一致，并补正B02原件链接。71–100派生图工作流已触发，下一轮从71继续；原件128/128已完整归档，指定取件仍4/11。主线HEAD B87，尚未见本批接收，不影响其他取件及正文工作。


## 2026-12-25 17:30 自动轮｜东京《真本外科精要》卷中完、卷下前段
[固定B04交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/63557b8f7d11d2b80eb396018054d9e47404e84d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WKEI1092/B04)。71–100幅首筛，累计21–100共80/128幅（62.5%，含封空），8条完整早源及上下文。82L–83R一贵人背疽全段及庸医事件保留完整，后者不强拆患者；96R–L两位渴疾患者明确区分，士大夫为李氏父亲转述，无背疽明证。早源与薛校缩文、普济方异文（人参/玄参、正气/止气等）直接核对，不将其认作新增薛氏亲诊。三文件固定回读一致。71–100图工作流51759796822成功，101–128已触发派生图，前20幅随后补筛。指定遗留取件4/11，主线仍B87，继续正文及缺本取件。


### 2026-12-25 18:00 B05：东京《真本外科精要》卷下末

[固定成果](https://github.com/rilakkuromi/xue-ji-corpus/tree/37a8732797b62cab0e9101dcedd3c7a327938fee/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WKEI1092/B05) 已从远端回读一致。101–128幅首筛，累计108/128（21–128）；9条患者叙述/他医自述或群体经验、1条版本跋证据。李氏嘉禾散案复接B02-05，附遗亲戚妇人、张氏经验及陈日华自述等以原图明确层次，均不计为新薛己亲诊。124L–127R跋明确陈氏旧本与薛氏补注区别。余1–20幅待筛，派生书影恢复工作流提交a06b76af7a563fefd9216ac2e276fec07811c29e。主线独立接收待确认，AUX继续取件及完整案文工作。


### 2026-12-25 18:00接续：东京全册首筛完成
[全册交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/d618e1aa143a1ae1f31de02607ccf0611fcde250/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WKEI1092/SCREENING_COMPLETE.md)：补查1–20幅，原件及首筛均128/128。前20幅为书函、序跋及目录，无应新增患者；不等同于全书逐字转录或全部薛氏文献完成。本书阶段结项，下一轮切回7组指定原件缺口及潜在独有案文；无新权限不重复泛搜两种明确受阻刻本。主线独立接收未确认，不影响AUX推进。


## 2026-12-25 18:30自动轮｜新见《松氏暇筆倭漢嬰童醫按會萃》原件及案文
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/ead0e7c8fc99b95e481d4631830b2e0843a1b1be/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249)。日本国立公文书馆195-0249：公开索引11/11份PDF、511页、158,593,253 bytes，全部实际入私库Release并独立远端复取cmp一致，完整哈希与Asset ID见EVIDENCE_MANIFEST。文件3原封签第四，文件9卷端卷十；未核全部实物卷次前不宣称12卷齐全。实读文件3 PDF26、文件9 PDF3–7，8段具体患者及1一般方论，2明署薛己/薛已、1仅署薛、5待归属。必须区分松氏自身经验，原图改正搜索摘要的嬰兒及黃柏误识，疑字保留。已触发私库卷端末叶阅读图工作流，下一轮核各册缺卷，优先全书连续筛取薛氏引用；缺卷才用京都ワ/3（官方541幅）补，不全量重复异版。A05七组遗留原件仍缺，4/11不变；东北纸本目录、奎章阁公开查看已复核，不当新原件；主线接收仍待确认，不阻碍正文及取件。


## 2026-12-25 19:00自动轮｜《倭漢嬰童醫按會萃》缺首册补足及21条源叙事
[固定B02交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/2b1aeb3cc37cebdaeab9c53967b6e3cb356075fa/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B02_README.md)。NAJ 11册实见为卷2–12，缺卷一；京都ワ/3卷一30幅原件单独完整取齐，ZIP 32,704,724 bytes、SHA256 ebe0dce7b786b1a93f887becd0d247617980f9854c8eb3b76f0992a7b1ab1964、[私库正式原件](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-matsushi-kyoto-vol1-20261225-v1)，独立远端复取cmp及sha成功（Actions51774508962）。两馆合成覆盖12卷，非同一实物。本次卷一30幅逐幅阅读，只序、凡例、总目，序有元禄丙子、丁丑、戊寅；凡例和自叙明确汇辑中国及本邦各家与本人、家传经验，匿名予不可直接归薛。卷十PDF8–47连续首筛至卷末（B01先前3–7），卷三3L–4R加2组；新增21条完整候选源叙事，5明确薛已、其中两条先君与予需分诊疗角色；1同卷重出与前段四日/四五日异文，不计两患儿；其余归属待原著回接。三文件固定回读一致。下一轮卷二文件1及卷三文件2连续筛查，派生阅读图工作流9220dc55b898fe445324f38cd2734339a680974b已触发。全书其他卷未完成，既定A05仍4/11；主线HEAD仍B87无新增接收回执（a3d682a79bab272482e6c7911f32aaa41496ac79）。


## 2026-12-25 19:24手动及19:30自动接续｜《倭漢嬰童醫按會萃》卷二、卷三前段 B03
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/aec660dcdc7bc9c23932b5480cd72d85f9e7e33b/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B03_README.md)。实读卷二PDF2–49至卷末（前轮已辨封面），卷三PDF1–2、4L–14（3L–4R前轮已处理）。28条原图候选原文：卷二25、卷三3；15条明印薛氏或薛氏参与，1条松氏患者仅引用立斋医论，另12条匿名/未明施治/近似重出待回接。史南湖孙多次病程不拆案，丹毒先后施治辨别，39R同患前症者不起与治愈儿分界，卷三9R与B02张成案可能重出，不自动计新增。下轮卷三PDF15R起至44，其他卷继续；卷一、二、十完成首筛，卷三到14，卷四仅局部。已验收原件沿用，指定取件4/11不变；主线接收另待独立确认，AUX继续正文和缺本工作。


## 2026-12-25 19:39手动接续｜《倭漢嬰童醫按會萃》卷三、四首筛至卷末 B04
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/3d2aea893e5b333393959e500ec2f7b71f6b3c63/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B04_README.md)。卷三15–44、卷四2–49首筛完成（卷四26R前轮已录，不重复计），增44条原图源段初录（11+33）；16条明确薛氏诊疗、临床意见或经验署名，1条长泽氏仅引薛氏理论，1条疑署，26条匿名待回接。卷三19L道寿按语与薛案分开；卷四23L–24R同症另一死者不并入治愈儿，29R与23L疑重；原文疑字保留。累计完成卷一、二、三、四、十首筛219/541图页（40.5%），其他7卷待处理，下一轮file4卷五。未加新独立薛案数，原件不重复下载。指定取件仍4/11，主线接收另待核实。


## 2026-12-25 20:00自动轮｜《倭漢嬰童醫按會萃》卷五 B05
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/55bafcc2d647bfc2d0a936c12f5c00b46cb9d294/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B05_README.md)。完整首筛卷五file4 PDF1–47（目录、卷端至卷终及封底），本轮45条临床来源段初录，6条明确薛氏诊疗或介入，1条他医叙事引用薛氏通论，其他署名或待判、重出各自保留。史瞻子先治与薛氏后诊分层，史玄年子5R/17L近同重出，王子錢仲陽两段结尾区别，三黄丸自行服用不归薛开的方。两文件固定读回一致。累计266/541图页（49.2%），6/12卷首筛，尚余卷6–9、11–12共275页；全部剩余阅读图工作流51781593700已成功，不重复上传原件。初录非逐字校定，小字剂量/疑字保留原图；未判新独立病例。指定取件4/11，主线HEAD仍B87未见新增正式接收。下一轮file5卷六连续首筛。


## 2026-12-25 20:30自动轮｜《倭漢嬰童醫按會萃》卷六 B06
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/08560965970f595887fbaac0d6429e5cfcdd99f2/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B06_README.md)。完整首筛file5 PDF1–53，28条实图临床来源段初录，7条明确薛已/立斋，2条疑署待校。13岁患儿婚后及30岁仍为一人；41L–42R余时正子伤食发丹和44L伤寒发斑相似但剂次及起病不同，保留两见证待回接，不算两新案；16L–17R又一人独立。原文及README固定回读一致。累计319/541图页（59.0%），7/12卷，尚余7–9、11–12共222页，下一轮file6卷七。初录非逐字校定，不复取已验资产，不做全库去重。指定取件4/11；主线HEAD仍B87，接收未确认。


## 2026-12-25 21:00自动轮｜《倭漢嬰童醫按會萃》卷七 B07
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/36d190b66339147d717a866c7c080c6c9090b581/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B07_README.md)。file6 PDF1–49完整首筛，52条定向来源段初录，14明署薛氏患者来源、2明示薛介入、1薛署泛述疑、2他医引薛通论、1他医明署、31匿名待回接、1匿名疑重出。杨永与子与B06-22重见，本卷有远志酸枣仁等异文；杜氏侄子为松氏诊疗后引薛论，非薛亲诊；赵吏部文卿子末明勿药自愈。母子患者及实际服药者、前医/复发分开。两文件固定回读一致。累计368/541图页（68.0%），8/12卷，余卷8、9、11、12共173页，下一轮file7卷八。初录非逐字校定，指定取件4/11，主线HEAD仍B87。

## 2026-12-25 21:30接续｜《倭漢嬰童醫按會萃》卷八 B08
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/f350269602c3208280cad585d6be9b950aba3eb2/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B08_README.md)。完成file7 PDF1–48首筛，38条定向源段初录，10明署薛、1同氏承前待核、2匿名承前待回接、14匿名待回接、9他医明署、1他医见闻、1他医引薛论。重点核定18R–18L痢后脱肛反复为一人，23L–24R松氏患者后引立斋医论非薛亲诊，24L–26R母子用药角色，43R十四岁女子先服镇惊与薛氏后治分离。两文件固定回读一致；累计416/541（76.9%），9/12卷。余卷9/11/12共125页，下一轮file8卷九。原件已验，初录非最终校定、不计新增独立案。指定取件4/11，主线HEAD仍B87，接收待独立确认。

## 2026-12-25 22:00接续｜《倭漢嬰童醫按會萃》卷九 B09
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/b93b94f24daf491f51b1339053b474b75b872115/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B09_README.md)。file8 PDF1–53首筛至51L卷九畢，44条定向源段初录，12明署薛、1患者家属明记薛诊治、2正文薛介入、5匿名承前、20匿名待回接、3他医明署、1匿名承前他医。6L–7L王敬臣书与立斋诊疗责任分层；28L–29R两个十五岁下疳患者一瘥一死；30R及31L乳母服药与孩儿转归分离；39L–40R钱南郭子、另一十三岁男子以及刘廷器诊疗边界分开；44R松氏两患儿一愈一死。两文件固定回读一致。累计469/541（86.7%），10/12卷，剩卷11/12共72页，下一轮file10。原件已验不重取，非最终校定或新增独立病例。指定取件4/11，主线HEAD仍B87。

## 2026-12-25 22:30接续｜《倭漢嬰童醫按會萃》卷十一 B10
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/166b9ce9ce99bc678c1b91159311d9dee81cabb6/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B10_README.md)。file10 PDF1–26首筛至25R卷十一畢，16条定向源段，6明署薛、1同氏承前薛署、3匿名承前、2匿名待回接、1他医明署、3承前他医（1正文明确松氏）。5L–6R同氏所治患儿及乳母三阶段，实际服药者和他人抱龙丸分开；14L泥土案与卷九7L相似需回接；17R–18R松氏另署及后续病例非薛；19R–L父母别用下药、薛意见及同患儿转归分层。两文件固定回读一致。累计495/541（91.5%），11/12卷，只余卷12 file11 46页。原件已验不重取，非最终校定或新增独立病例。指定取件4/11，主线HEAD仍B87。


### 2026-12-25 22:56｜松氏本定向回接
[固定回接](https://github.com/rilakkuromi/xue-ji-corpus/blob/1f8562e1e7e7dc0f6847d6a60ebaae1aba0e2f53/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B09_B10_CROSSWITNESS.md)：MATS-B09-02 对应 B43-1369-02／B43-2919-03，既有 XJ08-BYCY20-WYG059-L0168／XJ08-BYCY20-WYG063-L0626，同一患者组新增家属署名见证，不计新增患者。MATS-B09-03／MATS-B10-08 疑同案重出，保留肥兒丸／四味肥兒丸异文及署名差异。全书首筛仍495/541，卷十二待继续；非主线已接收。


## 2026-12-25 23:00接续｜松氏本卷十二及全书首筛完成 B11
[固定全书交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/4c1d0e126f75cc3fb0bb7e5c92cc6e4d402247a1/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI1950249/B11_README.md)。卷十二file11 PDF1–46完整首筛，中毒并骨鯁、怪疾；42R“大尾”，45L刊记。未发现明确署薛病例；定向6源段（匿名待回接3、他书来源2、松氏明署1），不强归薛。全书12/12卷、541/541图页（100%，两馆合成非同一实物），B01–B11共331条来源段不同ID，含他医、重出及方论，不是新增薛氏独立案数。原件已验收不重取，初录非逐字终校。两文件固定回读一致。指定取件仍4/11，下一轮继续既定7组取件及高价值旧锚点正文；主线HEAD B87，接收未确认。


23:30轮续进：[《證治理會》卷7、8、九拾原件取件](https://github.com/rilakkuromi/xue-ji-corpus/blob/3836ad89feb7782b760c973663aef35eeb87897d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/VOL7_9_RECOVERY_20261225.md)。此前限流三份现实际下载成功，591页75,789,869 bytes，三份均与已确认Commons SHA1及字节一致，实图封面/目录核卷7庚、卷8辛、九拾壬；后者原手写卷九拾非简单卷9。私库工作流重跑仍失败、Mac当前未连接，三PDF已私有Library暂存且回执字节相符（未远端独立复验），不得计正式私库验收；卷13联合SHA/大小断言失败未接受。下一轮优先解决实际三份上传/复验、复核卷13元数据，开始卷7–九拾正文筛查；不要重下载已有三件。原件指定A05仍4/11，主线HEAD仍B87。


## 2026-12-26 00:00接續｜《證治理會》B05卷七案文及第四冊實物
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/041e424d1d6b412cbd2805f5a0580d863f11b811/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B05/README.md)。卷七PDF1–60縮圖首篩、16頁放大，22個患者來源段初錄，6條明署或承前薛立齋；其餘他醫／匿名／他書引文分層。42–43跨頁及又治另人明確，首服辛熱非薛開方。疑字待校非新增獨立病例。另取得SSID-12755019原PDF188頁22,559,638字節，公示SHA1與實取一致，SHA256 b4144ebcfdcc420ccd6683d13fb1f850c0da84cdb5264dc90bb33b0b7fa104e1；**公示檔名卷13，PDF2、4實見卷之十二**，不得誤計十三卷。四件合779頁98,349,507字節已實取/源哈希驗，均Library備份但未正式私庫入庫：Actions 51744011717仍HTTP429、雲CLI及瀏覽器未登入，Mac離線；不再重試相同館源。B05兩文件固定讀回一致。A05指定4/11，主線HEAD仍B87；下一輪卷七61頁起繼續案文，並在已授權傳輸路徑恢復時完成私庫原件上傳及獨立復驗。


## 2026-12-26 00:30自动轮｜《證治理會》卷七 B06
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/a1a0bcf12c96b08ca1ae9ba404c20e1f64e443ff/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B06/README.md)。卷七61–197共137页缩图首筛、29页放大，41个来源记录（40完整初录、1待核案首），14条明署/承前薛立齋。卷七197/197图页已完成定向缩图首筛，不等同逐字全阅；此前B05共22段，本卷累计63条源记录，未判新增独立薛案。87–88耳疾五患者及重新医者署名、125眩眼前药/后治、176–177牙痛五段、190舌强二患者均保留案界；126–127交错案首隔离不强拼接。两文件固定回读一致。四册原件仍待私库正式上传，Mac离线，未重复已受阻入口。A05指定取件4/11；主线HEAD B87，确认接收待主线。本专项下一轮卷八首筛及高价值完整案文，卷七存疑必要回核。


## 2026-12-26 01:00自动轮｜《證治理會》卷八B07
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/89eaa1e0edc0cd63e8102d2ad3be3adf575acfea/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B07/README.md)。卷八PDF1–90定向縮圖首篩（90/221，40.7%），24頁放大，36個來源段初錄（17明署/承前薛、2緊接薛署待定、17他醫/匿名/他書），13–14八喉疾患者、31–32失音兩人、48兩人一案無結局、55周慎齋女子、85–86署名及先後病程均分開。兩文件固定讀回一致；非逐字終校、未判新獨立薛案。四册原件仍待授權私庫傳輸恢復，Mac離線，不重試阻塞入口。指定取件4/11；主線HEAD B87未見正式新增接收；下輪卷八91–221續。


## 2026-12-26 01:30自动轮｜《證治理會》卷八B08
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/a7e3ffaf9bbe9b80de0a32657a24356e4e44b475/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B08/README.md)。卷八91–221共131頁定向縮圖首篩、37頁放大實讀，25來源段（11明署/承前薛，14他醫/他書，含兩人組及明示疑字未全錄者）。128臍腹痛前藥益甚/後治愈，152–153跨頁腿膝痛同一人，159–160五條薛署承前獨立患者；丹溪另署不併薛。兩文件固定回讀一致。卷八221/221首篩、61來源段，共28明署/承前薛另2待定，與卷七累計418/779頁（53.7%，定向縮圖首篩非逐字全閱）。卷九173、卷十二188頁待續。四冊原件已有私有Library備份及來源哈希驗，正式私庫上傳仍未完成，Mac離線；不重試相同阻塞入口。指定取件4/11，主線HEAD仍B87未確認新增接收；下一輪卷九。非新增獨立案數。


## 2026-12-26 02:00自动轮｜《證治理會》卷端九拾B09
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/ecac202454c7ace0e3173d2fb4a22ca76eb88c72/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B09/README.md)。PDF1–173全册定向縮圖首篩，38頁放大，24來源段初錄（13明署/承前薛立齋、2薛先生署待身份回接、9他醫/他書）。23–24發黃胸痛跨頁，40–41五婦不同敘事，74滑伯仁與汪石山夾署，89–90吐血三患者，118怒便血案再次回圖恢復原文病機段，125二人共治不拆成兩個完整文本，170薛先生身份待回接。兩文件固定讀回一致。四冊首篩591/779（75.9%，非逐字全讀），餘卷十二188頁。原件四冊已實取及私有Library備份、源哈希驗，正式私庫上傳尚未完成，Mac離線。指定取件4/11，主線HEAD仍B87未確認新增接收；下輪卷十二。非新增獨立案數。


## 2026-12-26 02:30自动轮｜《證治理會》卷之十二B10
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/807beb4845934d5d73ce11a714bd92b98a1ed72a/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B10/README.md)。188頁定向縮圖首篩、44頁放大，31來源段（16明署/承前薛含1自患、3緊接薛署未重署、3匿名、9他醫）。41–42立齋自患跨頁與後婦痛風另起，79–80麻木前藥惡化與立齋後治、80產婦他醫先診，89室女不得套後置薛署；114–123分條條件治法非具名或實發個體，不計病例。兩文件固定回讀一致；新回收四冊779/779頁定向縮圖首篩100%、179來源段非獨立新增案。此前卷1–2也已首篩，卷3–6原件已取但全冊範圍須據既有記錄核對，下一輪補未篩高價值卷段。四冊原件源SHA驗及私有Library備份，正式私庫上傳尚未完成、Mac離線。指定取件4/11、主線HEAD B87未確認新增接收。不重取已取原件或泛搜受阻刻本。


## 2026-12-26 03:00自动轮｜《證治理會》卷六B11
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/5987dbd1ea705bfc8f21f588a791556092ea5a46/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B11/README.md)。复用已归档卷六原PDF，合法公开来源阅读副本SHA256与原验收一致，不重传旧原件。PDF41–113及120–203共157页缩图首筛；1–4封题/目录实读，45候选页放大，合49页实读。与既有B35的42页合203/203页初筛（非全文逐字校定）。66来源段初录：24明署/承前薛、1承前第一人称待核、36他医/书、5未署；卷六累计83来源段非新增独立病例。47–48两妇、128–131多医者交替、156两妇与165–166跨页完整病程分开。190一般方论不算患者。两文件固定回读一致，主线HEAD B87未确认接收。四册新取得原件待私库正式传输（Mac离线），未再重试阻塞入口；指定取件4/11。下一轮优先卷三未筛正文，卷四、五已初筛不重做。


## 2026-12-26 03:30自动轮｜《證治理會》卷三B12
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/e0ff5e130174bed80ad5eb0ce0a716511f8f44fd/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/B12/README.md)。复用B86已验208页原PDF，阅读副本SHA256与原验收一致；卷三1–185、191–208共203頁縮圖定向首篩、42頁放大，與既有185–190累計208/208頁首篩。49來源段初錄：2明署/承薛，38他醫/他書，9未署/未重署；含群體案不折算病例。205頁兩婦前後治分開；119–120宋人自患家庭群體與兩僕共享病程、127兩組雙人案保留；172–173未署案不套前一般論署名。兩文件固定回讀一致。**已知十冊實物現均有定向首篩覆蓋**，非十三卷完帙或逐字終校，非新增獨立薛案。四冊待私庫傳輸、Mac離線；指定取件4/11，主線HEAD B87仍未確認新接收。下一輪轉向尚欠高價值完整案文或新的精確取件線索，勿重掃同抄本、勿泛搜兩受阻刻本。


## 2026-12-26 04:00自动轮｜《醫宗撮精》卷一正文 B01
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/5d8251bd9cc5fc5ed6f03ade54e7a7c053a2196d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/YZCJ_20261226/B01/README.md)。复用B56已验私库原PDF，阅读副本140页、SHA与原验一致；140/140缩图定向首筛，90页放大实读。80来源段初录7748字符：60顶格薛书来源层（含家属信、先人、自患等需分层），20低格黄氏评注/其他/未定，非80独立新增薛案。PDF27凡例印明顶格内科摘要及明医杂著，低一字为辑者管见；p55–57黄氏父母未实际服假设药，p57/103从弟履中同名不强拆；p127–129沈大雅家母署信、p133–134朱佐自述、p136薛自患卢丹谷施治。原图初录疑字保留，两文件固定回读一致。卷一仅定向首筛，卷二至四此前各3–7页局部，下一轮优先卷二连续补录。不重扫《證治理會》十册缩图首筛，四册待私库传输；指定取件4/11。主线B87未见正式接收，继续AUX。


## 2026-12-26 04:30自动轮｜《醫宗撮精》卷二正文 B02
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/3c95eed991c1357c71685162a0828b7f8ca1796e/research/expansion/xj08-aux-source-acquisition/EXTRACTION/YZCJ_20261226/B02/README.md)。复用B56已验118页原PDF，公版阅读副本SHA与原验一致。118页缩图初筛，7–118共112页放大阅读，与B56的3–7合正文3–118首筛（非逐字终校）。新增92来源段初录9582字符：80顶格薛书来源层、12低格/黃氏或待核含群組與泛經驗隔離，卷二连既有4段共96来源段，非新增独立病例。p23–25陸佑母具名家书区分朱存默意见和薛诊；p25–26两妇分案；p45–46『紹』自述求附案末；p71–72先母安及石閣老太夫人不起，p110两相似儒者其中一人具名范允迪，p113–114陈道复之子非本人、末不起。卷一二258/494（52.2%定向首筛），下轮卷三108页，不重录B56已有页段，后续卷四128页。两文件固定回读一致。四册证治理会未完成私库传输，Mac离线；指定取件4/11，主线HEAD仍B87。


## 2026-12-26 05:00自动轮｜《醫宗撮精》卷三 B03
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/a55e228b165ff6d9fc817bccb2c5bfaf4b9ce086/research/expansion/xj08-aux-source-acquisition/EXTRACTION/YZCJ_20261226/B03/README.md)。复用B56已验108页公版原PDF，阅读副本SHA一致；108/108页放大定向首筛，p3–7七段既有B56不重录。本轮新增93来源段、7229字符，85顶格薛书来源层、8低格评辑/转引层，卷三累计100条来源记录非独立病例。p9两人前事与顾桐石后病、p35–38沈大方妻赵氏署信恢复全病程、p43匿名男子愈徐民则死、p64九人共尾简串、p74–75顶格薛氏自患、p76–77贺岳与另医及草泽医人区分、p84–87低格黄氏自患张莲水治，p90–93两凌姓分别保留。两文件固定回读一致。卷一至三366/494页（74.1%定向首筛非逐字终校），余卷四128页。四册证治理会待私库上传、Mac离线；指定取件4/11，主线HEAD B87未见新增接收。下轮卷四，不重扫已筛册。


## 2026-12-26 05:30自动轮｜《醫宗撮精》卷四 B04
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/93be315ab9e3704fe0fbf5cdb010639c6d36ac84/research/expansion/xj08-aux-source-acquisition/EXTRACTION/YZCJ_20261226/B04/README.md)。复用B56已验128页私库原PDF，阅读副本SHA一致；128/128页放大定向首筛，p3–7 B56十段复用、不重录；新增20来源段1893字，17顶格薛书来源层、3低格评者层。p9–11先大夫及评者、p11–12评者32岁自患、p18–19评者弱冠病史不归薛；p15–16星士张东谷及其子拜师分清；p27–29不同患者分案。p38–128附方逐图筛查未见明确个体患者，p38南都大疫为群体记录；纠偏B56-12至14实际p4、B56-15实际p5（原定位反置）。四卷494/494页首筛闭合，B01–04共285来源段，连B56共306来源记录，非新增独立薛案。两文件固定回读一致。四册证治理会尚待正式私库传输，Mac离线；指定取件4/11；主线HEAD B87未确认新接收。下一轮转尚欠高价值完整案文、可操作原件或实质归属补证；不重扫本书、不泛搜两受阻刻本。


## 2026-12-27 09:00自动轮｜續名醫類案卷十及壽世保元卷三：兩例歸屬防錯
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/dec5f433851fd50294b18189835ffbfb9c1aa2de/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GONG_ATTRIBUTION_20261227/B01/README.md)。新原件CADAL06064056 164幅及SSID12498581 131頁合53,669,913 bytes，兩個公領域文件[私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-huang-attribution-20261227-v1)、asset949558458/949558457、[Action52035599754](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/52035599754)實際獨立重下載cmp/SHA相同。**許州黃太守泄瀉，現代PDF抽取文字薛診之錯，四庫原圖128明龔診之，龔廷賢原書52–53明召余診之及加澤瀉；非薛案。府博趙宜人短案四庫126–127未重署，153–154同章完整重見明陳良甫；宋婦人大全良方DOM1719自述及薛校良方2149方後短引確證，勿由相鄰薛署錯歸，非兩獨立患者。** 8完整機讀來源段（4婦科、沈大尹、趙宜人、2龔案），原图與早文、醫者及案界分存，非新增獨立病例。另3書定向姓名機篩無新患者證據，不追無收益異版。4文件固定回讀完全相同。主線HEAD仍B87，接收待確認；此非全卷逐字終校，下一輪轉真正缺文／新高價值原件，勿重查此兩案及受阻指定本。


## 2026-12-27 09:30自动轮｜《證治理會》四冊正式私庫原件全部閉合
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/8f952031d540444eb092ed2574a91557eaeff9e7/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZLH12_20261225/ZLH_FOUR_REMOTE_ACCEPTANCE_20261227.md)。**更正此前「四冊待上傳」狀態：此次遍查正式非草稿Release實際發現四件均已於12月26日歸檔。** SSID12755016/17/18/19 分別Asset943029161/943030631/943032357/943033201，共779頁98,349,507 bytes；[Action52039141167](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/52039141167) 逐份從Private正式Release獨立復取、字節數及SHA256與12月25日原件和本次獨立Library復取完全相同。四份均復用，無重複附件上傳。卷七另驗36個原始分段blob及合成原件SHA1/SHA256、再與同SHA既有Release實際cmp，備用合法傳輸路徑已可用（Action52039003849）。此前失敗記錄保留但不得再列四冊未歸檔；本輪不是新增患者/原件，11種外圍電子姓名定向篩查沒有明確新獨立病例，勿反覆追一般方論。主線HEAD仍B87未確認接收。下一輪從正式接收狀態及真正缺文/新具體可得原件接續，無須再次取這四件或兩受阻指定本。

- 2026-12-27 10:00： [張德宏实名异文、既有案事件边界和明醫小史版本定向资料](../IDENTITY_20261227/README.md)，新增实质身份覆叠1组，非新独立案，未获主线确认接收。

- 2026-12-27 10:30： [HCH QA19原圖殘疑覆疊](../HCH_POST_QA19_20261227/README.md)，3個症狀/方藥相關原文差異及其他疑讀，以原ID機讀覆疊留舊文；非新獨立案，待主線接收。


## 2026-12-27 11:00自动轮｜《校注妇人良方》独立同行基准及实际案界纠偏
[固定交接](../XJ04_BENCHMARK_20261227/README.md)：独立2019研究据曹炳章校勘本报告569（559组＋9组拆分加10；含重出、采集），另7宋代旧案；直接PDF/HTML获取受阻，实际读官方元资料与索引正文。固定XJ04 RE35重算611/611唯一ID、554编校层；逐门差15非漏案15，求嗣7正对应原卷33七条跨卷摘要（2既有回接、5候选不能强合）。固定卷27同一「一婦人眼見鬼物」L1140/L1142重叠，旧陈自明原文确有僕投；卷28 L0132明确许叔微旧案，不误署薛。论文六个具名/特征索引与既有全文位置对应；15组原文和证据跨度提交，非15新独立病例。瘍科選粹可读三卷未见明确薛氏新患者，余页未取得、不泛搜。主线HEAD仍B87未确认接收。下一轮继续真正缺文或具体新原件；不越权改XJ04/main及主线。


## 2026-12-27 11:30自动轮｜《證治準繩》異稱回查及張錦身份補證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/0c1d0944bb0cceaaa179fef016e2f283cf8871b4/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZZZS_ALIAS_20261227/README.md)：120卷《證治準繩》與77卷薛氏早文本，稱謂機篩39行，非全案人工首篩。嘉靖國圖05232卷4 WKXF-3.pdf 6L–7R實圖明「百戸張錦」，與後世《醫貫》匿名就診立齋及《證治準繩》署薛新甫的耳痛案相符；先君為另一患者，施治者未明；汪機卷7電子同案待回圖。另七十九歲顧大有父與下一61歲顧仁成父子分案、卷22「此丸」補具體方名，卷12共享轉歸回接既有B14。4組來源段非4新患者；既有原件復用。主線仍B87未確認接收；下一輪轉真缺文或有實質新原件，兩受阻指定刻本不泛搜。


## 2026-12-27 12:00自动轮｜《證治準繩》三匿名病例復名及歸屬補證
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/44d7f496dafe703169a90144ba8340bf4721cd0d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/ZZZS_ALIAS_20261227/B02/README.md)。利用11:30異稱索引，卷55、104、105、106連續案文與77卷早本作定向對讀；**國圖05232嘉靖原PDF WKXF-1第22–23頁實際回圖，卷104匿名三案復為劉貴、金臺王時亨、顧浩室（妻），非顧浩本人；且早刻明餘毒外攻、晚本內攻**。三案原圖完整初錄，汪機晚匿名/機按以電子平行分層。卷55兩婦/三婦分案，滿月/兩月與後出階段差別；卷105前汪氏死亡孕婦與薛署五例分界；卷106蘇子遇妻已有B34，另盛原慱/博及儒者復發不混。7來源組含完整早晚案文與定位，不當7新增醫案；既有私庫原件復用，無新上傳。主線HEAD仍B87未確認接收。下一輪優先高價值新正文或具體取件，已完成《治法彙》不重掃、指定受阻本無新線索不泛搜。


## 2026-12-27 12:30自动轮｜四生丸兩案前代醫者來源及性別異文
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/a8229ae53532ee97e877ce3a17dcfbc638be4276/research/expansion/xj08-aux-source-acquisition/EXTRACTION/FOUR_SHENG_20261227/README.md)。宋陳自明《婦人大全良方》卷七四庫影本CADAL06045119物理26（13a）及1636薛校本WUL01087-3物理69R/L實圖，與王肯堂卷61對讀。XJ04-WYG31-L0481/L0482 兩案從歸屬未定轉為有前代原文證據的編校轉引；B87 XJ08-ZZZS-WYG061-B87-W0887-A001 十九歲女子亦匹配前代來源。早本第二患者男子，薛校異文女子，不增造病例。陳日華侍者另案及薛評分開；花蘂石散仍待歸屬。兩實際原件314頁46,222,397 bytes已進私庫正式Release且獨立再下載SHA/字節/cmp一致（Action52057705340）。10種可取得電子正文定向姓名篩查無明確新患者；非全文首篩，勿反覆追異版。主線仍B87未確認接收；不修改主線/XJ04，下一輪優先具體缺文或新來源。


## 2026-12-27 13:00自动轮｜《外科大成》疣門縮寫、誤判及集體轉歸
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/7fee345a31ef640db0583aa0d9e716c14f375816/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WKDC_WARTS_20261227/README.md)。新增公領域SSID-12755338原PDF104頁88,717,061字節，物理103–104目讀全部疣門，末實見「外科大成卷之三終」（勿依網頁卷四目錄錯記）。Private release Asset950431027，Action52060730444實際獨立復取得SHA/cmp一致。此段之前姓名機篩未召回；以固定CORE P133–141九個已有ID全案及準繩卷117對讀，晚段5處強平行、1泛稱婦人有2早源可能、2早例未獨立出現。晚本把「或以為血鼈」改作「凝為血鱉」，又「久之悉愈」乃總述，不能覆蓋早本另一婦人死亡或把多人合一；兩鬢/兩腮、姓名異文保留。兩個B87候選精確掛接（非新患者）；本輪不重做B09景岳。前輪四生丸FS-02對應B87 W0887-A002，12月22已電子追源，本輪補精確對接而非重計新發現。17外圍電子書定向姓名搜索本輪無明確新病例，不繼續低收益追異版。主線HEAD仍B87未確認接收。下一輪轉實質案文缺口/高價值新原件，不泛搜兩受阻指定本。


## 2026-12-27 13:30自动轮｜黄承昊1642年三卷附方一卷明刊足本的确切藏所与新影印
[固定查档记录](https://github.com/rilakkuromi/xue-ji-corpus/blob/be6088dbcaf977cc46d26c5637b55ad90fcddfd0/research/expansion/xj08-aux-source-acquisition/EXTRACTION/SOURCE_LEADS/HCH_1642_PALACE_20261227.md)。实取《中國古籍善本書目》子部2 PDF65条3346、子部7 PDF120索引及PDF6代码表，三层原图显示三卷附方一卷崇禎刻本历史藏所0181=北京故宫博物院图书馆（非臺北）。查到国家图书馆出版社2026年《中华医藏·第三编·内科卷》ISBN9787501388646，新影印1642年刻本第12册卷上中、第13册卷下附方；官方11月26日发布会确认出版。故宫公开古籍展示与藏品总目实检无该明刊条，见清刻二十四种书00039193-1/48至48/48（不可替代）。现行馆号、是否同一底本、原件与附方正文仍未取得；2026新影印可精确借阅，不建议购全套。东东北大学狩9/22099/7与杏6119后印本关系有机构论文实物证据，但非本轮取得古籍且大阪既有附方已首筛，不泛追。仅记录目录事实、链接、实际PDF哈希，不再分发现代著作。本轮新增原件0、病例0，主线HEAD仍B87。下一轮利用已掌握的联合书目单位索引，仅在找到十竹斋确切题名条号时核实实存藏所；优先可实际获得1642本附方或其新影印提要，遇阻转实质案文。


## 2026-12-27 14:30自动轮｜《產鑑》1706重梓本三冊與20個患者來源區塊
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/32574cb15f08d975de6baea408057e92e821ec06/research/expansion/xj08-aux-source-acquisition/EXTRACTION/CHANJIAN_20261227/README.md)。首次取得《產鑑》上中下三冊原PDF共256頁111,909,131 bytes，作者萬曆戊午序及康熙丙戌馬志光重梓實見，Commons PD-scan，中冊館藏水印保留，僅私庫；[Action52069610167](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/52069610167) Private、三件獨立復取cmp/字節/SHA一致（Asset950743385/950743387/950743386）。完整電子正文632個DOM段定向機篩，20個患者來源區塊分層（13薛早本強平行、7他醫/匿名隔離），17原圖初錄及3淡墨段電子全文與原圖定位，非新獨立患者。原圖9身疼產婦一服又二服和早薛校本四劑不同；19關元非電子關無、元後疑字留存；53盜汗清楚；66順氣行血與早電子破氣不同、兩婦分界；24–25史萬湖家人婦與後置宋《夷堅志》杜壬、政和間余妻的兩事分開；第16許學士舊案；93–94兩墜胎患者明附丹溪曰，賈氏婦可回《格致餘論》，薛校卷37轉引不能當親診。四檔固定遠端逐字回讀一致。主線HEAD仍B87未確認接收。下一輪不重搜此書或既受阻兩指定刻本；優先真正缺文、明確新患者或歸屬實質改正。


## 2026-12-27 15:00自动轮｜1773《鄭氏薛醫產科》與薛校《脾胃論》四卷新原件、前代案隔離
[鄭氏薛醫產科固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/502150d765910ee058c2582ae96878ad62a06eaa/research/expansion/xj08-aux-source-acquisition/EXTRACTION/NCL06111_20261227/README.md)：臺北國圖06111二卷四冊91頁15,261,772字節，原圖自序證實姚慶豐1772年借書抄謄、1773年作序；其中「王表弟者為子病劇延予診治」是姚氏時代得書緣由，不是薛親診。全91頁定向縮圖首篩＋低可靠OCR，放大卷首及具患者詞首與方歌代表頁，不見足以確認薛氏個體診療的完整有署名敘事，書名薛醫不能確定薛己，暫閉合首篩不追異版。私庫[固定原件](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/8bdc69a8032abe655c87e2fdc92930f43cf62f63/NCL-06111)30有序原字節分段獨立逐件遠端復取全一致，整檔SHA 41d58f16b3b2711be05244dd49b925668f8838a9c6e870a3bf4b5d1859c18ec8。
[薛校脾胃論固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/0fc94702399621f7ab8bac5ef659f121f94c0671/research/expansion/xj08-aux-source-acquisition/EXTRACTION/PIWEILUN_20261227/README.md)：早稻田ヤ09 00133新板東垣十書三冊，45+61+35=141頁79,554,877 bytes，卷一二三四卷端原圖皆李杲撰、吳郡立齋薛己新甫校；後序末至元丙子門生羅天益。私庫[固定原件](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/ed0d4908ace848a4c5862718a69aff9ea1e61e16/PIWEILUN/manifest.json)123個有序原字節分段逐件遠端復取一致，兩源共232頁94,816,649 bytes，無重壓縮，Release工作流尚無運行記錄，不誤報Release完成。完整普通電子底本433 DOM段＋印本270半葉OCR，卷三PDF51L–57R回圖4完整案文：李杲自病、白文舉62、范天駷［疑字］之內、貧士夏冬同一患者，均元代原著層，不因卷端校者而計薛己案。新增具體查漏對象：官藏同系列《蘭室秘藏》六卷明薛校，實取普通電子992段有兩東垣舊案線索；下一輪優先精確定位薛校原圖，篩查是否真有薛氏增補患者，原著層隔離。不要重掃本批和此前已閉合書籍，不重複泛搜受阻兩指定刻本。主線HEAD B87仍未確認接收。


## 2026-12-27 15:30自动轮｜薛校《蘭室秘藏》六卷及十个前代患者叙事
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/e02832c38c0f59673cb5d6e1563d44053e8ae0a6/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LANSHI_20261227/README.md)。早稻田ヤ09 00133冊13–16四件原PDF234頁125,993,354 bytes，[私庫固定清單](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/6797a6f64310ac5bdbfc873bb18e72fc03881ab0/LANSHI/manifest.json)194/194原字節分段獨立回讀一致，非Release。六卷卷端李杲撰薛己校。992電子DOM段定向篩查＋452半葉機器定位，10個具體前代患者回圖初核案界，5方論或疑個體隔離；保留完整電子段及圖位，未逐字終校。LS03與PWL04同一貧者；原印15冊23–24頁接麻黃桂枝湯，冬季「只一服而愈更不再作」，電子段418與426–427被別方隔斷；LS02范妻一服而愈，LS04役人小翟非曹，LS07白樞判家老僕非白本人，LS08尹老幼小疝為病史。0新增可確認薛己親診病例。主線仍B87未明示接收。下一輪不重複兩本東垣著作；若無具體高價值可取得缺文或可修正案界、歸屬的線索，停止低收益自動查漏，保留精確取件阻塞。


## 2026-12-27 16:00自动轮｜《醫籍考》原件确认一卷《薛氏醫案》及《外科精要補》独列
[全书定向题名及一卷本固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/15dcb5a049305a7760e838d1207b5e3feb5dad49/research/expansion/xj08-aux-source-acquisition/EXTRACTION/SOURCE_LEADS/YIJIKAO_ONE_VOLUME_20261227.md)｜[补录精确取件记录](https://github.com/rilakkuromi/xue-ji-corpus/blob/a3852ac5b0a49d92aba650174795d4f60feebf61/research/expansion/xj08-aux-source-acquisition/EXTRACTION/SOURCE_LEADS/WKEI_SUPPLEMENT_20261227.md)。實取早稻田ヤ09 00002《醫籍考》冊29、35兩原PDF共104頁42,862,148 bytes，Commons PD，私庫固定原件67/67原字节分段獨立讀回一致。冊29物理39R/L「薛氏醫案 一卷 存」之後另列七十八卷；冊35物理22L「外科精要補 一卷 存」之前薛己序，兩條均原圖親見非OCR誤分。這是兩份歷史書目原件，不是兩種目標正文。盧復節校本一卷（前輪170來源段已交）可能是前者，未得同一性證據；同名薛雪排除；NDL OpenSearch題名4次503，不作無館藏證據。补录精确查档：中国中医科学院1548明刊国家名录01816、南京中医药大学1547明刊省名录0578、2024图录41页；龙谷明记缺补录，臺北05933附录已首筛且可能即补录，不强认新增文献。全文5503 DOM段薛氏题名定向筛查21命中含他薛、上下文，過秦新錄是保嬰金鏡錄异名，非新增。花蘂石散FS04无新来源。当前0目标原件/0新病例，主线HEAD仍B87未明示接收。下一轮仅针对一卷本新精确线索完成联合编目及实际取件可行性，不重复泛搜，之后如无真正有价值可执行事项停止自动接续，保留待办与恢复条件。未改main及主线。


## 2026-12-27 16:30自动轮｜一卷本联合编目核查、附录回图及本阶段收敛
[固定接续/待取清单](https://github.com/rilakkuromi/xue-ji-corpus/blob/526b9640edeb6f2cec293c437a3acde0611841ef/research/expansion/xj08-aux-source-acquisition/EXTRACTION/SOURCE_LEADS/STOP_POINT_20261227/README.md)。CiNii Books七次实际API查询，三个薛氏题名各同21条，两个薛立斋题名各1条民国全集，外科精要15条、外科精要補0条；BB1910459X为外科心法七卷母目而非独立一卷。发现中之岛1628序《醫書十六種》正式书号（BB22658272），实际影像另森田文库300091799共3309幅：实读/定位63幅，前序8R崇祯元、尾3308R及2189R承应三年刊，明确1654日本和刻，非1628明原刊。2183R–2189R附录全段实际回图，与已验NCL05933 126R/132L首尾和标题一致，同属常见通论附于卷下；旧目所列独立补录同一性仍不能断定，不新增病例。研医会100318611仅manifest，100248245万历本1–6原机序/目录；不重复泛收版本。受限图仅留来源哈希、页位；本轮无目标新原件，無新增獨立薛案。善本书目子部2旧p8新疑词回图实为內科摘要/女科撮要，非瘍科摘要。主线仍B87待接收；目前已交可核正文队列完成本阶段处理，待馆方合法复制/主线反馈/具体新实物条件，不以反复30分钟空转维持进度。按自动任务约定暂停高频接续，保留未取得/未定清单，不宣称所有存世文献已齐；用户主动要求或新确切线索时恢复。未改main/主线。


## 2027-01-02｜松氏完整冻结记录接收增量
[固定接收包](https://github.com/rilakkuromi/xue-ji-corpus/blob/e7269e9cd3aa5a5e3abd395bb9ae8767193d4e47/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MATSUSHI_UNIFIED_INTAKE_20270102/README.md)。331/331冻结来源键、398个后续固定证据行、25个非冻结主键源行、55个优先人工审阅控制（43 P0/12 P1）。11份冻结原稿、29份对读证据、24份主线候选共64固定原始文件Git blob逐字节验证全过。只读适配器实际在隔离Git fixture导出331/398/25/55；主线可直接用记录及各自原文，不再手动跨文件拼接。7个仅旧别名回接，不当本轮回图；54个松氏ID证据里明确提到有效冻结1523 ID，112个有起行候选，不能自动认作同一病例。万历六段与B41既有来源回接，避免复计。主线尚未正式接收，不改main/主线或原文、译文，0确认新增独立病例。此前12-27暂停高频接续记录仅属历史，用户12-31已明确仍须30分钟执行，自动任务持续启用；下一轮转真实缺文或明确未解决归属，不重复本索引。
