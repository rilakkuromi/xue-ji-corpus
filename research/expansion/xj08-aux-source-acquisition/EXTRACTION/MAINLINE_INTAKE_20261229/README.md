# XJ-08-AUX｜第二次独立审计后主线可消费接收桥（2026-12-29）
本包实际冻结并读取主线 a3d682a79bab272482e6c7911f32aaa41496ac79、AUX fc8b1a09dc1ef33bdb8df57afb19428902caa619、VR 811db105a1d13adf5e037a142a3d5ca26ada876c；不擅自更新正式案号、主线、原文或译文。B87 仍未明示正式接收，所有新增入口均待接收。

## 先接收真正改变结果的九条来源记录
[PRIORITY_INTAKE.jsonl](PRIORITY_INTAKE.jsonl)：张宽1513、其子1528两独立就诊候选、张碧崖1536旧案外证；温景葵1557同期自述（馆方图位可查，原始图像字节未得）；已补疳字修订（不重新制造版本）；附子五分/五钱、清膈散/清脾散剂次、钱春林明署、卷四双患儿漏索引。九条不是九个独立新患者。原完整记录作为 source_record 保存，固定上游路径、行号也保留。优先做患者别名/病程、他医隔离及译文风险标记。

## 已有正文、白话、书影的可逆挂接
实际读取14个主线候选文件，共1153独立候选ID（B10/11、B18–29），1153/1153在14个VR批次找到同ID、原文字段一致且简体/译文非空；非全库案数。AUX实际首录/覆叠1057条有文本，41条仅图位没有原印转录，3条主线已有四库书影（保留原始引用）；52条本包暂未挂图（卷四剩余，不等于无图）。1101个来源位置有图位记录但不代表完整逐字核验，旧见证直接复用。比较可得的AUX底文与主线均相同；早印差异独立保留。211条为对既有备注词汇机器标记的风险复审队列，不是211处确证错误。

- [BRIDGE_1.jsonl](BRIDGE_1.jsonl)：B10/11、18/19（238条）。
- [BRIDGE_2.jsonl](BRIDGE_2.jsonl)：B20–22（295条）。
- [BRIDGE_3.jsonl](BRIDGE_3.jsonl)：B23–25（305条）。
- [BRIDGE_4.jsonl](BRIDGE_4.jsonl)：B26–29（315条）。
- [RISK_HINTS.jsonl](RISK_HINTS.jsonl)：目标回图优先项，按患者、医者、方剂剂量、否定、死生危重及边界判定；不是新病例。
- [MANIFEST.json](MANIFEST.json)：实际所读文件固定SHA、blob与数量。

### 导入说明
每行 candidate_id 为候选连接键而非患者ID。先用 MANIFEST.mainline_root + batch{batch}/candidates.jsonl 的 mainline_line 取 JSONL 原文，再按 VR root + VRE-B{vr_batch三位}.jsonl 的 vr_line 取简白稿，校验两者 candidate_id 与 original_text 完全一致。witness_ref/path/line 指向不变的AUX独立记录；prior_mainline_scan 的 witness_path 为仓库根相对JSON，按既有candidate_id读取；仅图位不冒称完整转录。source_image中保留asset_id/私库路径或原书图位；旧图只按权限直接打开，不上传公开库。任何早印与电子本不同都不能静默改写原文或把既有白话当成早印译文。展示时保留两版、疑读和施治身份；风险字段仅作提醒而非认定现代用药方案。

目前仍需总控接收后确认患者簇、译文修订、图位实际打开及自由输入检索。其他12-22以后文献增量已有[首批及后续交接流水](../MAINLINE_INTAKE_20261222/README.md)，后续按实质病程/身份/引案优先归并，勿重复复制所有原件。此包仅儿科冻结队列和九条高价值事件补证，不声明整周所有增量已接收。

## 第二批：直接接收归属、案界及补全文本（12:30）
在九条优先记录及1153个候选连接之外，将最近一周本已实读、已有来源定位但分散在原批次的97条来源记录整理为五个机器可读队列。**这是消化既有成果的交接，不是本轮新增97案或重新回图。**

- [A1](ATTRIBUTION_A_1.jsonl)、[A2](ATTRIBUTION_A_2.jsonl)：36条身份、案界、医者归属；黄太守为龚廷贤、府博赵宜人为陈自明、景岳四条“新按”不是“薛按”、四生丸两案为宋医旧验、郭氏金华君与胎水死胎早引、薛东明案不得归薛己；另补刘贵、王时亨、顾浩妻、张锦、顾氏父子实名及张德宏／碧崖同人异事件关系。两组混案保留各自完整原文证据。
- [B](ATTRIBUTION_B_1.jsonl)：19条完整来源记录，其中9条是已有B87锚点的案文补全；其余8条《名医类案》原图定位、2条《证治大还》实图案文。B87胎水条旧阶段记录仍保留，但最新《医方类聚》书影及宋源证据明确建议隔离，不能从旧B87待定状态直接分入薛己亲诊。产后浮肿承接及不同署名有冲突；吴茭山前案不能传递给相邻患者。
- [C1](ATTRIBUTION_C_1.jsonl)、[C2](ATTRIBUTION_C_2.jsonl)：42条具体证据（黄承昊本13条疑字覆叠、外科大成9条既有CORE对应、产鉴20条完整来源叙事）。保留“久之悉愈”不能覆盖早案死亡、医生归属和病程差异，以及早晚版本药名/剂量异文；禁止机械替换所有版本或将晚本新增为独立患者。
- [固定原始文件清单](ATTRIBUTION_MANIFEST.json)：所有 source_record 原字段保留，source_ref/path/line 指向冻结原文件（JSON非JSONL时用 source_record_index）；已存在案号/锚点以 target_ids 保存，其他来源用其精确位置，不虚构正式案号。action 为接收建议，非主线已执行；不剥离原信源许可。HCH个案疑字、晚书无署名及冲突明确保留。全数仍待正式接收，不影响既有主线数据。

## 第三批：把此前未挂图的儿科候选接回实际同版书影，并优先交付四处漏案（13:00）
**不是重新抄写354个病例。** 从公开古籍镜像实际复取原始CADAL06040583/84/85共19,985,658字节、603幅，SHA256逐件与项目固定资产索引相同，复用原已归档的三个文件。用DjVu解码器打开、读取卷端、正文中段和卷尾。发现第二卷逐册卷间有另一个题署图：卷57、59、61的正文起页分别110、78、102（不是109、77、101），这三个偏移不能忽略。

实际逐条重放354个主线候选的四库源行字符跨度，354/354完全一致；354/354的VR原文相同且简白稿非空。其中302条为此前未纳入连接桥的B12–17，52条为首批B11尚未挂图候选。三条已有XJ03原图读校直接保留，其余以同版卷页序抽验建立页级定位，不等于354条逐字影文校讹。补齐了两批合计1455个候选的正文/白话连接以及可追索书影页级定位（其中351条为新增抽样页序推算，需单案图审；其他批次既有证据层不变）。

- [1](WYG_BRIDGE_1.jsonl) / [2](WYG_BRIDGE_2.jsonl) / [3](WYG_BRIDGE_3.jsonl) / [4](WYG_BRIDGE_4.jsonl) / [5](WYG_BRIDGE_5.jsonl)，每条包含同版原件、SHA、物理幅、原叶和VR行号。以candidate_id为连接键；对旧BRIDGE中52条缺图记录仅补书影层，不重复计数。
- [原件与计算清单](WYG_BRIDGE_MANIFEST.json)。实际原件Hash与历史PROJECT_ASSETS固定索引相合，未重传。用户可打开既有原档；三个旧资产在原主控Release，不声称本批重新迁移到私库。原版仍按项目权限管理。
- **[真正缺全文及修正优先单](MISSING_TEXT_INTAKE.jsonl)**：早稻田《立齋外科發揮》已有四个印本见证、在固定CORE未见完整案首的候选（疔瘡三则、臀癰一则），另一个既有臀癰案尾错接下一人而需修正，五条均有真实原图和完整案文字段。第六条为FS-04后来已取得《是齋百一選方》具体宋著作平行图证，不再把它当作完全无早期平行，但不能证实同一患者。此包只集中交付，不把旧工作重算为新增，也不将四候选直接确认为四独立新增患者。

剩余扩展VR底稿中的其他源案待连接；同版页级定位并非专家质量确认。主线HEAD仍B87，未确认接收，任何案号/译文修订须由主线及VR专项负责。

## 第四批：冻结的1523条VRE草稿全部完成来源连接及交叉校验（13:30）
**现有扩展白话草稿20批全部可逐案返回原文、简体、白话和书影页级位置。** 这是冻结范围的任务闭合，不等于全项目或1523位独立患者，更不是经过专家确认的诊疗模型。

- [最后68条挂接](WYG_BRIDGE_FINAL.jsonl)：B07–09 54条、B30 14条。逐条重放原电子行跨度，并实际读取VRE同ID原文，68/68逐字一致。14条既有XJ03书影核验复用，27条本轮实际读目标原图，另27条以同版、抽验页序定位。实取CADAL06040582同SHA原件，复用原档无须重复归档。卷54电子叶15b/16b跳号：实图p32/p34是虎口指纹图版，不是漏掉患者案文；卷55起页实际p87，没有上一批卷间另题签的偏移。
- [27条定点原图修订、归属及案界](FIRST_VOLUMES_TARGETED_REVIEW.jsonl)：卷55 p121短案“唇口、胃經虛而安”原图就是短文，p124有长平行“唇動、胃經虛熱耳”及完整治程；保留不同源位置，不补造。p152抱龍九实为抱龍丸、缺码大&KR0037;实际大棗。先君诊治、湯氏治鄭都承子分别保留他医归属。卷55/56两组相似病程存在天麻散/天南星散、略服/恪服异文，不能简单合并。
- **[全量验证及导入次序](VRE_FULL_INTAKE_VALIDATION.json)**：实际重新读取B07–30共24个主线候选文件、全部20个VRE草稿文件及10个连接分片；对1523个唯一ID用主线原文字段、VRE原文字段和行号完全重放，0不一致、0缺失、0未预期重复。52个旧缺图项仅覆盖图位不新增ID。全部书影位置分层：1057有既有原印首录，20复用前次实际书影，27本轮定点实际读图，41已有单纯定位，378同版抽验页级位置（尚未逐案看图）。合计1104条有实际图读或旧原印记录，419条是可用图位、未达到个案全文对读标准。

建议主线用上述冻结校验清单一次接收，不再逐案人工拼接20批译稿，也不以此前所有原件获得作为专家试用前置；源文、白话、原图照各自固定版本展示。所有主线候选仍需归属/案界/去重裁定，所有译稿仍是草稿，不能直接用于诊疗。主线B87未明示接收，不修改其他分支。下一轮停止为这1523条再制造同义连接表，转向尚未落入主线的高价值正文与现存核心资料的实际可回图缺口。


## 2026-12-29 14:00｜核心《內科摘要》未掛圖病例連接
[固定接收入口](https://github.com/rilakkuromi/xue-ji-corpus/blob/e8185e890e051038381d694681d6dce6f82c3e80/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_NKZY/README.md)：凍結CORE 216案中196無書影欄，以既有盧復1620序節本170條原圖首錄連接126案（28全案去標點精確匹配、2部分節錄、96高相似異文平行候選），餘70未連接；7檔遠端固定提交回讀一致。原件49頁本已私庫驗收，未重新下載或上傳。本次非新患者、非逐字新校。王竹西初治姓名、韓用之方應/方愈、顧榮甫不治/後果歿及陰中/陰囊等保留版本；實讀CORE確認四項舊電子疑點已修，不重複報漏文。主線仍B87，未接收。不改他分支。接續較完整承應/嘉靖本補70未連接及真正不同的案文。

## 2026-12-29 14:30：內科摘要剩餘70案承應本定位
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/2f46714ae8a11f88cc6008869613d99915be2231/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_NKZY/NCL_06248_0008/README.md)。70 個 CORE 既有案號均實際看圖定位，補齊此前無強匹配的剩餘項。216案目前20舊登記＋126盧復節本（96相近、28原文相同、2摘錄）＋70承應本實見錨點，非新增病例、非全量逐字校定。原件復用既有NCL-06248-0008固定檔。主線接收待確認。下一步優先《女科撮要》及其他已有書影未回接CORE案號。

## 2026-12-29 15:00｜核心《女科撮要》185案书影连通
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/138eaa9b8de78d38ddfe759d68c894f997f79f49/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_NKCZ/README.md)，冻结185案中20旧关联，161新实读同版图位，4确实指向《妇人良方》的跨书平行案实读另版574R/585R；全部185有原图定位，分清来源，不等同逐字校定。两份既有原件均复取SHA与固定资产相符，未重传。14条版本差异进入接收复核队列，特别是P031腹作痛/腹不脹痛，P084二十日/三日不食，孕月、实际剂次和备用剂数。旧演示唇裂相关4案各自案界定位可用。主线仍B87无接收回执，不改主线或其他分支。下一步优先外科枢要等既有图位未连接案号。

## 15:30《外科樞要》全部277案书影回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/2ebe6dfb160e078433889c964ae9ae5fed7d1e91/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_WKSY/README.md)，257新增实读锚点、20原manifest案号，共277/277，卷1/2/3分别39/118/120。13条案界、原印疑异文及检索反证记录，特别P117两足趾患者混在同ID、P031两人共有案尾、P157部位上齶/上膊待复核。原件既有私库资产复用，7文件固定提交逐字节等价回读（尾换行除外）。非新增患者，非逐字校勘或主线接收。

## 2026-12-29 16:00｜《口齒類要》《正體類要》165案原圖回接
[口齒固定入口](https://github.com/rilakkuromi/xue-ji-corpus/blob/ab229c4800e3914dee41b47aa61ae7bb5b8617e3/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_KCLY/README.md)、[正體固定入口](https://github.com/rilakkuromi/xue-ji-corpus/blob/ab229c4800e3914dee41b47aa61ae7bb5b8617e3/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_ZTLY/README.md)。81+84案，全数有圖位；各20舊案復用，61+64=125新增實讀原圖首尾定位。兩個原PDF（48/67頁，11,427,465/16,189,110字節）復取鏡像SHA與固定資產一致；KCLY歷史分片已驗原件、ZTLY私庫Release866037015，未重傳。KCLY實讀p3–27相關治驗、ZTLY p11–41上卷治驗；10文件固定提交回讀一致。15條圖讀差異/身份/案界提示，劉尚寶初傷臂/電子臀、女子凍趾未落/末落、陳克明子體臂如常/體如常，史羊生與郁貌署名分離醫患、死生與通論不可混淆。CORE已連接843/1532案（五部，仍含內科96近似平行候選非逐字校定），不是新增患者、不擅改原文譯文。主線B87仍無接收回執。下一輪優先《癘瘍機要》《保嬰粹要》及《立齋外科發揮》；不泛搜兩受阻指定本。

## 16:10 本輪續進｜《癘瘍機要》125案原圖回接
[固定接收入口](https://github.com/rilakkuromi/xue-ji-corpus/blob/4c403d7d7d91745c481df07c92f38f912cb0195c/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_LYJY/README.md)。105新增實讀原圖首尾、20舊案復用，上54中71；同哈希私庫既有原件NCL-06248-0010（101頁，24,917,861字節）p24–66相關治驗實讀，中卷p65終、p66下卷方藥。6文件回讀一致。15條醫案案界、身份、高風險異文與近重見提示：V2 P025兩人一愈一死、P049兩婦並殁，P037/P062/P065上中卷重見並有續後病程，P065原印中卷六味而上卷加減八味，P110/P063年齡正字訓點疑讀；P107唇腫皺裂及月水過期屬愈後，未載善怒，重要檢索反證。累計六部CORE 968/1532有原圖定位/平行候選（不等於逐字校訂，96內科近似待核）。主線B87未正式接收。續進《保嬰粹要》及《立齋外科發揮》缺圖，勿重抄或重傳已有原件。

## 2026-12-29 16:20｜《保嬰粹要》119案原圖回接
[固定接收入口](https://github.com/rilakkuromi/xue-ji-corpus/blob/ed7d755612648f58fd104b857e0146463394f8d1/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_BYCY/README.md)。卷五99新實讀原圖首尾錨點＋20舊案，119/119。復取已歸檔NCL-06248-0013（72頁17,041,014字節）SHA一致；p4–39治驗，6檔遠端回讀一致。15項案界／異文／平行關係，尤其6、2、3、4位小兒的共有案尾不能在各短案中遺失，共同轉歸必須連回；表姪方位兩段診療、陳克明子跨書平行；不擅改原文或譯稿、不計新患者。累計七部CORE 1087/1532有來源定位或近似平行候選（含內科96近似待核），剩《立齋外科發揮》445個凍結ID（20有舊圖）。主線B87仍未正式接收。下一輪優先外科發揮未掛圖案號。

## 16:23 續進《立齋外科發揮》卷一
[固定接收](https://github.com/rilakkuromi/xue-ji-corpus/blob/96146bc3b5bdca64b8308a7b047491f1b06c17d7/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_LZWKFH/README.md)：全40案，38新實讀早稻田WUL ya09 00584 0031第一冊（5–15頁治驗，17L起卷二），2舊東京大圖位。復取B47已驗三冊PDF共153頁64,615,868字節，三件SHA相符，不重傳。6項案界/異文例：P063三男子（一死、先愈後歿、肌肉頓生）及案首誤切，P058後患濕氣非初發、P003木悶/愈悶待高分辨核。五檔固定回讀一致。八書CORE已連接1127/1532（含96內科近似平行候選），餘卷二至八405案，其中18已有舊圖位；後續先卷二（52案49待掛），已備原件及按卷整理的425個非舊案凍結原文。不重抄主線或改譯文。主線B87未確認接收。


## 2026-12-29 16:40｜《立齋外科發揮》卷二至五連續回接
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/181f434023aa8dd0e202885d9b7bff1617df63c0/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_LZWKFH)。卷二52、卷三76、卷四35、卷五78，共241個既有ID（229新圖位、12舊）。卷一至五累計281/445；全部新案實讀開始/結束原圖，舊圖位按固定manifest復用；未重傳原件、未逐字校定。32項案界、歸屬及異文提示（7+9+5+11），P102復發後方名不同、P120腫痛亦退/亦甚方向相反、P158《外科精要》引述非可直接署薛己；兩條方論患者敘事分辨陶節庵／方士施治，保留來源不中斷主線去重。CORE累計1368/1532（89.3%）有原圖定位或近似平行候選，內科96僅近似需對讀。餘卷六至八164案（158新定位待完、6舊），下一輪從第三冊p2L起。主線B87未明確接收；不改main或其他專項。


## 2026-12-29 16:44｜《立齋外科發揮》卷六57案
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/eaca82099531bf6c0f8763d93c50d9b30dbfae26/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_LZWKFH)。56實讀新圖位（第三冊p2L–11L）、1舊圖位。7項風險與案界：P017原印『氣已絕』電子『色已絕』並有另外兩名列舉者；P024-2/3一字跨案錯接；P099發寒熱/發熱；P059兩小兒、P063/64一愈一死分清。4檔固定提交回讀一致。全八書CORE累計1425/1532（93.0%，含96內科僅近似候選），餘卷七56、卷八51共107條（5已有舊圖位），卷七第三冊p14L起。主線B87尚未明示接收。下一輪續進原圖，不改原文白話或主線。

## 2026-12-29 17:00｜《立齋外科發揮》卷七、八完成
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/tree/a087e9f5862821908609515cb48adefdb3916549/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_LZWKFH/)。卷七56、卷八51，共107既有ID；102本輪實讀第三冊p14L–45R相關治驗，5舊圖引用。全八卷445/445（425新圖位、20舊）。9檔固定提交回讀一致。14項實質案界、異文或檢索注意：卷八P004原印『一弱人』電子『一婦人』，不能直接確定女性；卷七P090『膿已成』／『腫已成』、P111劑數；卷八P021–024四位患者一愈三歿。另標三個原文內嵌敘事（魏戶部邦寧子、盧武選封君、高宗歷史引案），已有電子正文，無新增獨立病例定論。八書1532/1532均有圖位或可回圖片段候選；仍96內科僅近似、2節錄、4女科異書平行，非全案逐字核定。下一步整合單一索引，優先釐清96近似及2節錄，勿再做普通同文重寫。主線接收仍未明示。

## 2026-12-29 17:10｜CORE 1532統一接收索引
[單一索引與操作說明](https://github.com/rilakkuromi/xue-ji-corpus/blob/1d13f8fd7237198e7e52ee3161a8acd5a5f2a85c/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/CORE_SOURCE_INDEX.md)。凍結1532案逐ID比對1512個覆疊＋20條無新覆疊的舊manifest，1532唯一、零漏零溢；雙檔固定回讀一致。1242同書實讀首尾、160復用舊圖位、28節本完整包含、96近似、2節錄、4互見異書。明確分級；源圖定位100%不等於全文校定、全存世案完成或MVP已集成。原文簡白引用按凍結coverage，不重抄既有正文。下輪優先用同存承應本回圖96+2，提升證據級別；主線仍未明確接收，不改其他分支。


## 2026-12-29 17:40｜CORE全量來源连接的当前入口（覆盖上文旧进度）
[单一索引与操作说明](CORE_SOURCE_INDEX.md)，[JSONL](CORE_SOURCE_INDEX.jsonl)，[86份译文文件实际核验](CORE_VR_SIMPLIFIED_SCHEMA_AUDIT.json)。本轮98条内科近似/节录实读完整承应本首尾，4条女科跨书定位已回接已核的R.3458同书关键句图位；1532唯一ID，1340同书实图、160旧图位、28卢复本完整包含、4同书既有关键句（非商业许可）。这些均非新增独立患者。1372案白话齐备但确无独立简体原文文本字段；不要将白话或自动转换稿冒称简体校订稿。CORE字段与VRE扩展字段不可混淆，扩展1523固定VRE的简白字段已另核。后续主线应接收此索引而非逐案人工拼接；主线分支HEAD在本轮回查仍为a3d682a79bab272482e6c7911f32aaa41496ac79，尚无正式接收回执。下一轮转漏案完整正文而非重复建连接表。


## 2026-12-29 18:10｜B87十三組合併機器片段實際拆界及署名復原
[固定覆疊](https://github.com/rilakkuromi/xue-ji-corpus/blob/24d9979564831ccea45ae2c50eb185a8fdccdbd1/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_INTERNAL_BOUNDARY_SOURCE_OVERLAY.jsonl)。主線固定 B87 兩件 provisional narrative spans 共212項，其中13項標示 targeted_internal_boundary_split 而實際保留合併全文。此次實取 kanripo/KR3e0078 固定同版七個卷檔且blob與B87逐件吻合；13組原文字段全部精確重放，拆成34個來源段（31個患者敘事來源段含1前案續文＋3醫論/附語），逐段保留原文、原始行列及版面標識。非31個新增患者；不全庫去重、不把並案歸屬硬定。
- 066卷L833明署「丹治一婦人」；舊截首「一女蓐中」其實原文「產一女蓐中」，補回前段並切除後面薛氏瘈瘲通論，不能把新生女兒當作發癎患者。
- 105卷L441—459分虞恒徳、儒醫李生與「薛已治通府張廷用」三個施治段；原合併記錄不得將三人一併歸他醫或薛氏。
- 111卷L608—624補回「婁嘗治」，並在「薛庶吉士劉華甫」、州守姜節甫之處獨立拆分，保留醫者切換。
- 107卷L739—753原印電子文本「沒」後另接「總論」再起候選姚海山愈案，不可使死亡病例變為痊愈或把總論當診療；另5個具名/匿名片段保留署名不明。
此輪僅固定電子本文字層、未新回圖，不冒稱逐字校定；按candidate_id與segments覆疊接入，三醫論不得索引為患者，續文不可另計；原早本平行及主線正式歸屬待後續。主線HEAD仍B87未明示接收。用戶插入會議表任務期間暫停，已完成後回到AUX；未改main或其他專項。下一輪只核可實質補全文/早源歸屬的候選，不全量重做或泛搜受阻刻本。


## 2026-12-29 18:34｜B87隐式主症指代及漏拆案补正
[固定接收覆叠](https://github.com/rilakkuromi/xue-ji-corpus/blob/8a8dfb5721282459c9e378f46afab337a5a24fc6/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_REFERENCE_CONTEXT_AND_MISSED_BOUNDARY.jsonl)。实际读取B87两个固定分片212项与其37个四库卷电子底本，全部源卷blob一致。对上轮未处理的199个机器候选定向查案界、显式前证及上下文，**22条**原文字段完全重放，保留章节字串、行列、邻近原文证据，给检索提供「患前證／患此／同前」的主题回接；不把邻患特有症状或通论当患者实况。例：WYG080-685近门为腿癰（L667），非卷首瘡疥；WYG111-624下疳瘡（L576）非更早陰瘡；WYG075-869天釣（L785、841），不移植乳母病程；WYG060-645腰脚疼痛患者喜冷，与前患者极热饮食温暖腹部相反。WYG068-611产后心痛患者实际安，非上方「朝發夕死」泛论；WYG113-431患者自分必死实愈。另WYG114 L306–312在未被标注的机器跨度中找到两独立患者（匿名儒者、上舍王廷璋），原文分开；WYG107 L468–470补「嘗見」及漏入212跨度的第二个他医见闻，二人皆 死，均位于「薛痄腮」总论前；保留24记录（22指代、2案界组），非新增独立病例数、不全库去重或冒称回原图。主线HEAD B87仍未明示接收，不修改main或其他分支。续进优先实质新案文或早源归属；不继续机械重复同文、已受阻指定本泛搜。


## 19:00—20:30 高价值源案与版本风险补充（共4个文件，逐ID接收）
- [补一完整脑疽案及锦衣叶夫人姓名](https://github.com/rilakkuromi/xue-ji-corpus/blob/9d0bc2c15aef5262c15bb66d8b25d3764602ee54/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/MYLA1591_BRAIN_CASE_SOURCE_OVERLAY.jsonl)
- [河南武职源案及三条多骨疽异文](https://github.com/rilakkuromi/xue-ji-corpus/blob/1141befe46a5f20f1f6b6db0ff1276ba3085f0cc/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/MYLA1591_592_594_SOURCE_OVERLAY.jsonl)
- [胡廷器与两臀／两臂](https://github.com/rilakkuromi/xue-ji-corpus/blob/6ea6937c6a09631023ad62ead7ef61168e23a21b/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/MYLA1591_HU_AND_BUTTOCK_ARM_VARIANTS.jsonl)


## 2026-12-29 20:30 自动轮｜四处原图可证的临床语义异文及接收入口汇总
[固定四条覆叠](https://github.com/rilakkuromi/xue-ji-corpus/blob/2dbad20a91eb70b8f5175aec8c70c900e465e6bd/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/MYLA1591_LUNG_STOMACH_CASE_VARIANTS.jsonl)。复用已验1591《名醫類案》PDF603–610、另一版SSID12152257 p78–80和同书NCL-06248-0005 p68R、70L、71R实际阅读。P072两《名醫類案》明确八珍補肺湯，原《外科樞要》人參補肺湯；P073两《名醫類案》吐膿血、飲食少思，同书咳吐痰膿且没有食欲记载；P082早本薛立齋署名、膏梁之人、五日后吐脓血、甘桔汤二三剂；P084两《名醫類案》老婦、同书仅婦人，吐膿已愈后小便淋瀝，末句为泛论而非实际用方。均为既有CORE ID的版本见证，不计新增患者、不替换冻本、不重传已验原件。主线HEAD a3d682a79bab272482e6c7911f32aaa41496ac79 未明示接收。下一轮停止连续1591普通对读，优先有具体新增案文或新取件指向的文献，若无则查看接收、阻塞及独立审计。两指定受阻本不泛搜，不改其他分支。


## 2026-12-30 01:00｜固定1523儿科案索引源跨度缺漏：优先接收5组共有结语的患儿（此前4＋本轮8）
[固定B34接收入口](https://github.com/rilakkuromi/xue-ji-corpus/blob/48024c32ea2eb0a3ce2a1c7df8b63892d10fa8a3/research/expansion/xj08-aux-source-acquisition/EXTRACTION/BAOYING_NCL_20261226/B34_MULTI_PATIENT_INDEX_GAPS/README.md)，新增[三个完整源段及周氏子残段](https://github.com/rilakkuromi/xue-ji-corpus/blob/48024c32ea2eb0a3ce2a1c7df8b63892d10fa8a3/research/expansion/xj08-aux-source-acquisition/EXTRACTION/BAOYING_NCL_20261226/B34_MULTI_PATIENT_INDEX_GAPS/INDEX_GAPS.jsonl)。24份固定候选、20卷源文件、1523条原文字段全部精确重放；82个明确治驗标题下的剩余行及全20卷未覆盖患者词/署名查找。此次新增原图证实3组8名患儿（卷三2、卷八2、卷九4），以及周應昌子残段（原印、四库均为患者开头接通论，不能当完整诊疗；五味／六味异功散异文分存）。此前[B32两名](../BAOYING_NCL_20261226/B32_VOL4_FIRST_FOUR/INDEX_GAP.jsonl)与[B33两名](../BAOYING_NCL_20261226/B33_VOL4_REMAINING/INDEX_GAP.jsonl)同算法复现，仅汇总不重复计数。固定1523候选不含这些位置；全库是否有他书平行由主线裁定。B33剩余52条已补同书嘉靖图位，[76项完整覆盖](../BAOYING_NCL_20261226/B33_VOL4_REMAINING/B11_SCAN_COVERAGE.jsonl)作为冻结桥图位层追加，并未新增52个ID。当前仍无正式主线接收回执。CORE索引采用[最新版](CORE_SOURCE_INDEX.md)，非旧进度；不改主线或白话。


## 2026-12-30 01:30｜B87六处平行锚点及三处晚本省略
[固定交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/a4de90e70ea6d2d387bdfae3fdce82a530c7834d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_CROSS_SOURCE_VARIANTS_20261230/README.md)。B87 562锚点与212完整机器候选相减，350不等于新案；实际筛查冻结CORE可读原文、1523儿科候选、XJ04 611来源，只选六个关键位置完整回接。1654《妇人良方》实图40、265、301–302、516页及嘉靖《保嬰撮要》第二册118–120页确认：又二/又一剂，清肺/止嗽，一年余/二年余，调中/补中益气，旬日/旬月/旬余等异文；嘉靖L0352实见肉桂半钱，准绳电子作桂附半钱，必须保留独立版本，不可拼方。另准绳卷86相应位置省去三条已录早本患者，其中两条原案明有后续不起/卒。细分归属、案界；不新增患者计数，不进行全库最终去重，也未称实读准绳原图。4新文件固定逐字回读。主线HEAD B87仍未确认接收。

- 2026-12-30 02:00：[《證治準繩》卷104–105新原件与三则已有外科案的跨本证据](https://github.com/rilakkuromi/xue-ji-corpus/blob/9431338c5bc8874b7df93e4b2dd2e65ba1dac1c6/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/ZZZS_CADAL06053020_20261230/README.md)，明确P066「迎薛至診」、P085原患者身份及十年后转归、P099同案互证；非新增患者。

- 2026-12-30 02:30：[准绳卷101新原件与七锚点归属/案界覆叠](https://github.com/rilakkuromi/xue-ji-corpus/blob/41380d3f61210edc9b1aa6899486239eca3bf692/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/ZZZS_ATTRIBUTION_20261230_0230/README.md)。2既有CORE回接、3明确他医、1未署名妇人隔离；僧人非患者。6个完整来源段，非新增病例。

## 2026-12-30 03:00｜B87统一接收（优先入口）
[562锚点、212机器段的唯一ID接收索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/8d07f8ff98ed73a4c277e079b06b48935cec2ed5/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/README.md)。46个源文件的878个指针逐行校验，保留旧桥、人工、完整案文、原图及归属覆叠；不计新增病例。总控用该入口一次接收B87，不需重做本562个锚点。其他非锚点独立来源仍通过既有接收文件。
