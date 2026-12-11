## 原设备补验（2026-12-11）

[Mac 补验记录](mac_archive_audit_20261211.json) 核到 1,162 项与前次台账哈希相符，另两项为 Python 缓存。三份下载原件和已归档原件 SHA-256 一致。独立 Kanripo 元数据快照补存于 [mac_kanripo_metadata.json](mac_kanripo_metadata.json)。另有 1,057 张可重建的渲染页或预览图，其本机精确编码已打包，远端 ZIP 尚未核实。接收方权限仍由总控实际验收。

## 2026-12-11 最新归档验收（替代此前未完成状态）

已知已取得的 XJ-05-SCAN 资产归档与独立恢复验证通过。新增《留真谱》两套78帧、目标图、清单已在 [私有资产仓库固定版](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/567c5e872495f8d9cbde3dc4e92e33947bd88eaa/XJ-05-SCAN) 保存；[归档及独立回读作业48704741503](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48704741503) 实际通过。三份已归档PDF、四件DjVu、优先图及历史后册四帧沿用已验证固定版，不重复搬运。见 [统一验收记录](archive_acceptance_20261211.json)、[资产台账](asset_inventory.json)、[任务台账](task_status.json) 与 [验证凭据](verification_receipt.json)。本轮当前可访问Linux目录111文件中89项与已归档数据逐字节相符，22项为可重建预览，0项独立未归档。未取得的宋阳山本及乔山堂本原刻书影是后续研究，不属于交接缺项。本轮不索图、不继续研究。原Mac其他历史环境未挂载，潜在遗留由移交方总控安排原设备专项清查；接收账号实际权限由总控统一验收，均不得冒充已通过。接收方无需原会话记录、原账号私人存储或原设备来恢复已知资产。原公开副本保留，不改历史、main或主研究分支。

---

## 2026-12-11 交接范围纠偏（优先适用）

归档范围：本轮仅归档已取得资产，未取得的第二部宋阳山本和乔山堂本原刻书影属于后续研究任务；不申请馆方索图，不以未取得文献作为现有资产归档验收门槛。原有已归档资产继续保留。受限或权利未明材料集中存放私有仓库 `rilakkuromi/xue-ji-corpus-assets`；本轮已取得的《留真谱》两套78帧及目标图、清单和SHA-256亦启动私有副本归档，专项分支 `research/xj05-scan-witnesses`，作业 [48704741503](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48704741503)；须以实际完成和回读结果为准。私有副本不改变原公开副本的可见性或馆方利用条件。交接不要求新增学术研究，接收方访问权限由总控统一验收。

---

## 2026-12-11 新增取证（优先读取）

[主研究交接](handoff_to_xj05_20261211.md) 已固化（3fd7f7feb777413499d002bca26b842aa56e6545）。NAJ 4245717 第13帧及 NDL 2569670 第34帧左页均已识别《留真谱》卷端摹刻；两套图录78帧、原始清单、目标图与哈希固定于 fb579f2645bb3390d18caaa1f916d306984749f8。原检查器本轮新运行成功（48702508705），归档及目标图回读通过（48703769236及连接器实际回读）。[逐栏及权利记录](lzp_title_plate_evidence_20261211.json)；[最新任务](task_status.json)；[资产](asset_inventory.json)。前期缩略图漏判已纠正。此证据不能替代第二部宋阳山本或故宫乔山堂原刻，二者目标原叶仍未取得；机构索图未发送。只在本分支提交，主研究接收回执未确认。

---

# 2026-12-11 归档收尾

NAJ 后册四帧已完成独立远端下载、ZIP完整性、逐图大小和SHA-256核验，2026-12-08 11:11 UTC+8；[run 47975390498](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975390498)。旧图哈希不可得，不能断言与早期图像逐字节一致。已知资产归档门已关闭；原设备未知遗留须由归档方统一实查，接收账号访问由总控验收。以下为历史记录。

---

# 后册历史证据恢复补充

日本国立公文书馆302-0001后册（578183）第133–136帧已从同一官方画布恢复，4张3000×1935 JPEG均解码成功并发布 [Release](https://github.com/rilakkuromi/xue-ji-corpus/releases/tag/xj05-naj-backmatter-20261208-v1)；远端重新下载ZIP与逐图哈希复验仍未返回。[实际作业](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975390498)。旧图无可比历史SHA256，因此不能宣称历史图像逐字节一致。来源与权限逐项见Release manifest。

---

# V2.1 独立恢复实测结果

[run 47975100052](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975100052) 已成功：从主控仓库固定版本独立检出主线及SCAN、重新下载Release，实测3份PDF/828页及SHA256，4件DjVu/628页，617映射，ZIP完整解压及44图、11张承应本证据图、31张其他平行见证图、六卷电子底本、143条候选及状态ID、全部专项JSON/JSONL解析通过。未验证原设备未知遗留、接收方独立账号实际授权。NAJ后册133–136帧历史原图未确认，已启动同一馆藏画布恢复作业 [47975390498](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975390498)，没有原始历史哈希，不能宣称旧图逐字节恢复。此项不属于新的学术研究。

---

# XJ-05-SCAN V2.1 资产交接纠偏（2026-12-08）

三份完整PDF已由 [GitHub Release](https://github.com/rilakkuromi/xue-ji-corpus/releases/tag/xj05-originals-20261207-v1) 实际持久保存；独立远端重新下载后大小与SHA-256三份全部匹配（[run 47973266338](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47973266338)，2026-12-08 10:48 UTC+8）。当前 [asset_inventory.json](asset_inventory.json)、[task_status.json](task_status.json)、[verification_receipt.json](verification_receipt.json) 取代旧归档状态；原账号私人备份不是恢复依赖。四件CADAL DjVu、固定ZIP及四种见证已提交证据页从Git分支读取。独立全量恢复作业 [47975100052](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975100052) 另记实际运行结论；原接收账号权限未测试。旧设备未穷尽清查、NAJ后册末四帧历史原图未固化；纯渲染缓存可重建但不保证旧派生字节相同。已知未取得宋阳山同刊、乔山堂等为后续研究任务，不是已下载资产。下方为历史记录，旧状态保留仅供溯源。

---

# XJ-05-SCAN｜《明医杂著》六卷书影交接

更新日期为 2026-12-07。主控仓库为 `rilakkuromi/xue-ji-corpus`，独立分支为 `research/xj05-scan-witnesses`。历史上游 `caic99/xue-ji-corpus` 的研究基线为 `0b6208d000c0ef2823456a970f60b14782183dfa`。既有实物与书影证据从 `9e628640caf7fc44de4b3cfed350164c51fd83c6` 接续。本次交接文件所在的固定提交以发布回执为准。

## 任务与验收

为 XJ-05 主研究提供可溯源的六卷书影、冻结页位映射、疑点整页及版本对读。每条证据可从馆藏 ID 回到原件、物理页或画布、半叶和栏位，并凭字节数和 SHA-256 复核。逐案文本、归属、简体与白话、跨书去重及研究入库由 XJ-05 主研究负责。研究分支固定参照 `bb585973684949e23b06fb0941e1d9d9f7494abb`，独立验证分支固定参照 `4194353df87cdc67d60c02d3c69278afb9e250e2`。主控基线、共享规范及待审 PR 由总控协调。

## 已完成的证据和工程资产

| 证据 | 规模及用途 | 路径或固定版本 |
|---|---|---|
| CADAL 四库影印见证 | 4 件 DjVu，628 个物理页；617 条已核 Kanripo 页位，11 个无独立页标 | [原件](originals/)，[原件清单](download_manifest.jsonl)，[物理页表](page_manifest.jsonl)，[映射](kanripo_page_mapping.jsonl)，[页位审计](cadal_mapping_audit.json)；原件固定于 `be92c21f2f77a8c1c626187e2f90749727de80ea` |
| CADAL 优先图 | 40 张整页 PNG，4 张裁剪，40 个优先叶条目 | [ZIP](priority_png.zip)，[页栏及裁剪索引](priority_scan_evidence.jsonl) |
| 台湾国图承应三年本 | 原件 317 页，11 张固定整页图；四项读法 | [来源](parallel/ncl-06248-0003/source.json)，[页栏](parallel/ncl-06248-0003/parallel_readings.jsonl)；证据固定于 `76f72a49dbc1e72290a86d078e7f484da05e6e1f` |
| 日本国立公文书馆 302-0001 | 前册 142、后册 136 画布；首册保存 14 张馆发 JPEG | [馆藏与版本](parallel/naj-302-0001-0006/README.md)，[图证](parallel/naj-302-0001-0006/evidence_pages.jsonl)，[读法](parallel/naj-302-0001-0006/parallel_readings.jsonl) |
| 上海图书馆宋阳山本 | 原件 304 页，10 张整页，四项异文及疑补叶 | [来源](parallel/shanghai-gj2300660/source.json)，[对读](parallel/shanghai-gj2300660/parallel_readings.jsonl)，[回读](parallel/shanghai-gj2300660/fixed_commit_readback.json)；固定版 `c7377fe01db25ed59848fd88b25e88eb4fad44c6` |
| 天一阁卜兼三校本 | 原件 207 页，7 张整页覆盖卷端与四项疑点，末批新增 5 张 | [来源](parallel/tianyige-0004701/source.json)，[对读](parallel/tianyige-0004701/parallel_readings.jsonl)；固定版 `4575af012c912d09fb3dcea12d44f64e5814d0c6` |
| 工程与校验 | Python 校验和逐页渲染程序；登记权限和回读凭据 | [校验程序](validate_scan_witnesses.py)，[渲染程序](render_scan_witnesses.py)，[来源登记](source_register.json)，[授权登记](rights_register.json)，[本轮验证](verification_receipt.json) |

三份完整 PDF 的公开原件地址、字节数、SHA-256 与受控副本状态见[资产台账](asset_inventory.json)。图库取回时按来源标注机构、书名及藏号；馆方影像复制和公众再发布分别核查。临时页图、预览和 OCR 按可重建缓存管理。独立验证 [run 46919575126](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/46919575126) 曾通过指定的卷二十及卷二十一首篇 Python 检查，范围限其固定快照。本轮另复验四件 DjVu、本机全量页图、优先包、承应本原件及优先页，三份 PDF 均做全文件解码。仓库级 CI 的状态见[验证记录](verification_receipt.json)。

## 学术与工程决策

- 卷二十至二十五为《薛氏医案》总集卷号，分别对应本书卷一至六。四库本卷端题「明薛己訂」。页号从 1 计，另留 DjVu 零基页号；同一半叶内从右往左数栏。保留冻结版本与 Kanripo 页标，来源见 `source_register.json`。
- MYZ-001 的四库与天一阁本同见「火之降降微」接方；上海本及公文书馆见证有案尾，承应本末字有异。上海疑补写须另求同刊两叶。识典锚点只用于找图。
- MYZ-002 在天一阁本「吐咯」后尚存论述，其后再见「若此等老痰」；各本的段落顺序与文字分别记录。MYZ-003 四库两处「闕」，上海与公文书馆本见「受／有」，承应及天一阁本见「復／有」。MYZ-004 上海及承应本文前有另起的「一男子」，四库与天一阁本呈相近接续，天一阁本子形字的读法及句读仍待核。
- 302-0001 可见「新都吳玄有校」，尚缺独立刊年证据。公开书目和图录可定位来源，版系及底件以实物证据核定。历史电子锚点、拒绝的替代路径与求图范围见 [取证复查](myz001_same_edition_followup.md)、[早刊线索](early_edition_followup.md)及[外部访问路线](early_witness_access_routes.md)。

## 未完成与接续

1. **P1 第二部宋阳山本**。获取卷一便血案尾及其后条目的连续两叶，优先查龙谷大学与北京师范大学。龙谷旧预览失效；机构索图需馆际渠道。 
2. **P1 乔山堂本**。先从[《留真谱》卷八](https://www.digital.archives.go.jp/img/4245717)定位摹刻卷端。此前触发下载后连接中断，当前下载目录未检出可辨认文件。故宫藏本正文和是否收薛注仍需馆方影像。[馆方咨询草稿](qiaoshantang_request_draft.md)待发送。
3. **P2 302-0001 与 CADAL 身份补证**。找公文书馆藏本刊记或等效馆藏证据，固定后册书末帧；继续核四库底件、影印批次与实体馆藏号。
4. **工程交接**。按[迁移记录](migration_log.json)保留既有分支和固定版本。已检索两库专项分支与 PR，未发现仅在历史上游待迁的专项成果；检查范围与盲区均已登记。任何下一批获准影像和新校验只加到专项分支。总控核对主控基线后决定 PR；既往研究分支、历史审核记录及两处 main 保持原状。

[任务状态](task_status.json) · [机器资产台账](asset_inventory.json) · [独立接续指令](NEXT_AGENT.md)

交接完整度按十项等权计，预期 8/10，以发布回读为准。两项未通过为三份大型 PDF 的受控副本及接手权限、以及不可访问历史环境的全量盘点。原件已登记可恢复入口，目录里未取得的书影详见任务状态。
