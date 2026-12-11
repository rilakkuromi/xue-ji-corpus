# XJ-04｜《妇人良方》与妇科医案——研发资产及工程交接 V2.0

## 2026-12-11 最新：GitHub 侧五份资产正式归档与独立恢复已通过（优先于以下历史记录）

- 三份旧草稿 ZIP 已实际迁入项目私有正式 [支持资产 Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj04-exact-support-20261211-v1)，合计17,135,149字节。源仓库 [加密导出 48781375903](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48781375903) 与私有库 [解密归档 48781493539](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48781493539) 均成功，实际逐包哈希及再次下载 cmp 完全一致。仅加密临时制品经过源公共仓库，未公开原始受限文件；临时密钥在私有库短期制品中，保留期1天。保留旧草稿作为备份，不再作为必需恢复入口。
- 全五包237,028,989字节从正式非草稿 Release 重新下载，原 verify_transfer.py 全部通过。另在私有仓库独立只读 runner 实际复验 [run 48780160058](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48780160058)，job 149971265242，contents:read，实际输出 FULL_READ_ONLY_RECOVERY_PASS。4 CADAL原件、3解码包、108原始证据图、其中100 CADAL图及73历史审计文件均通过，source_draft_dependency=false。[完整机器可读终验收据](handoff/FULL_GITHUB_ONLY_RESTORE_20261211.json)、[资产收据](handoff/GITHUB_ASSET_RECEIPT_20261208.json)。接收方恢复只依赖GitHub授权访问，不需要原账号、旧草稿、Space、Library或原设备。取得实际接收方身份授权仍由总控验收。
- 原Mac及未访问历史环境的残留清查暂缓，按发送方要求本轮不访问原Mac；不宣称历史盲区已消除。研究状态107/182不变。最终交接CI须从实际最终提交查询；原设备清查、实际接收方权限和最终CI尚未关闭时整体仍 NOT_FINAL。下方关于缺失第五包、旧草稿访问阻塞、迁移待执行的内容均为历史记录，不再代表当前状态。

## 2026-12-11 接续：三包私有迁移及全量恢复程序（最新执行入口）

- [migrate_private_support_and_verify.py](handoff/migrate_private_support_and_verify.py) 已入库，固定提交 `784e4da8d13643b9133444836372706ddc56c2d0`。发送方在已登录 gh CLI、具备源草稿读取及私有资产库写权限的合法环境运行 `python3 handoff/migrate_private_support_and_verify.py --mode migrate-and-verify --receipt /path/to/xj04-full-receipt.json`（从专项目录执行）。只取三份登记原ZIP，逐包精确哈希，创建/复用私有正式 Release `xj04-exact-support-20261211-v1`，不覆盖或删除同名文件；然后新临时目录从 GitHub 取回五包并运行原 verify_transfer.py。接收方只需读取权限，以 --mode verify-only 执行同一程序。程序完成不代表已经迁移；必须实际读取PASS收据。原草稿保留，不公开、不删除。此处命令供授权执行Agent使用，不要求发送方手工上传。
- 新私有验证分支 `archive/xj04-full-restore` 固定提交 `498232962a55aba9633f8ea57d7a8c6f40f37090`，[只读验证 run 48780160058](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48780160058) 已触发，观察时 in_progress；正式支持包存在时全五包恢复，否则明确 NOT_FINAL 并只验证现有私有历史书影和共享PDF。不得把部分成功当全量通过。
- 当前 Chat 容器无 gh CLI，github.com DNS 未解析，连接器没有 Release 二进制迁移/上传接口，未获得可跨仓库读取草稿及写私有库的 CLI 身份。三份草稿尚未证实迁移；不通过公共日志、公共Git或临时外部存储绕开访问控制。发送方授权 Work/原Mac环境负责实际运行上述程序及原设备清查（Downloads、Desktop、Documents、项目目录、可访问的历史Work/Codex目录、Git工作树、未提交/未推送/stash；按原件与成员哈希去重，仅补传确认遗漏；记录范围和盲区）。把执行凭据及清查结果写回本专项分支，再更新总控；接收方不承担发送方遗留归档。
- 纠偏前 CI run 48778940541、总控 run 48778985542、程序提交 run 48779951128 在本次查询时均 in_progress，不能报告通过。研究107/182不变，main未改，整体 NOT_FINAL。

## 2026-12-11 私有资产归档纠偏（最新状态，优先于以下全部历史记录）

- 专用资产库 `rilakkuromi/xue-ji-corpus-assets` 已实际创建并通过连接器确认 private、pull/push/admin 可用。私有分支 `archive/xj04-exact-evidence` 固定提交 `625c442feb96e157fe68d9a2f7484e450520c318`，[归档运行 48777543634](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48777543634) completed/success，job 149957212039 日志实际确认 23 分块重组、47,860,790 字节、ZIP CRC 与108/108图像哈希通过；[私有正式 Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj04-exact-evidence-20261211-v1) 发布后实际再下载，SHA-256 `46b807742a37095daa62f9813aace925089b9870a679238a54bdc0d3ab2f7b08` OK。未重新渲染，不重复上传。
- 五份完整资产合计237,028,989字节，现均有 GitHub 持久化位置，分别有远端回读证据。更新 [GitHub资产收据](handoff/GITHUB_ASSET_RECEIPT_20261208.json) 与 [验收记录](handoff/TRANSFER_ACCEPTANCE_20261208.json)。其余三份原草稿 Release 包仍需迁往私有正式 Release 或实际证明接收方具备草稿下载权限；共享 NCL PDF 继续复用。未完成一次新环境五包全量独立恢复及内部校验；不能用分开运行的成功冒充全量验收。原Mac及不可访问历史环境清查未获证据，接收方身份权限未实测，整体 NOT_FINAL。旧文所述“私有库不存在”“第五包未上传”均已失效。
- 纠偏前主控专项固定提交 `6d40f231f498e7efce8058c5d83e98328c17d969` 的 [validate-corpus 48699571409](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48699571409) 已实际核实成功。纠偏后以最新 HEAD 的实际 CI 为准；研究状态107/182不变，未改main。接收方不得依赖 Space、Library、原账号或原设备。

## 2026-12-11 V2.1 接续复验（本节优先于全部较早状态）

- 发送方已明确授权创建项目专用私有资产仓库及继续归档。当前GitHub连接实际权限设置为允许所有操作，但工具未提供创建仓库或Release二进制上传操作；`rilakkuromi/xue-ji-corpus-assets`实际查询404，所列可访问的该账号仓库中没有此仓库。现有主控仓库为public。不使用无关私有仓库、不改变主控可见性、不公开未确认传播权限的图像。容器实际 `git ls-remote` 仍因 github.com DNS解析失败而不能执行。授权与执行能力不同，需具备创建仓库及上传文件能力的环境完成发送方迁移。
- 本轮实际重新从五份暂存文件重组缺失ZIP，5组SHA-256均匹配，23块得到47,860,790字节，整包SHA-256 `46b807742a37095daa62f9813aace925089b9870a679238a54bdc0d3ab2f7b08`，ZIP CRC PASS，manifest 108/108成员字节数及SHA-256 PASS。远端仍4/5包，未新增二进制归档；上一轮提交 `770d0a60c495a90b48cb4d9d2d2ed5d4c3cfa08b` 的正式 `validate-corpus` [run 47977637531](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47977637531) 已实际确认 completed/success。该CI不代替缺失资产及接收方权限验收。原设备残留仍未清查；整体NOT_FINAL；研究状态107/182不变，不改main。

## 2026-12-08 V2.1 接续复验（历史记录）

- 实际读取授权重试 [run 47975409836](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975409836) / job 147171458638 日志，固定验证提交 `6ca5ee7ad21cedb49c86f416a73b7f8d0c04c2cb`：四份已入GitHub的完整文件从新runner下载，整包SHA-256、内部CADAL/解码包/审计成员校验通过；使用 `--allow-partial`，明确输出 NOT_FINAL（缺第五份历史书影ZIP）。此前只读runner草稿访问失败仍有效，授权runner通过不代表接收方账号访问通过。
- 本次实际重新取回5份传输暂存文本组，5/5组SHA-256匹配，23块重组原始 `xj04-visual-evidence-20261207.zip`，47,860,790 bytes，SHA-256 `46b807742a37095daa62f9813aace925089b9870a679238a54bdc0d3ab2f7b08`，ZIP CRC及108/108图像字节数和SHA-256通过。不是重新渲染；源字节可恢复，但未上传第五份，不能宣告完成。暂存不是最终接收路径。
- 专用私有资产仓库 `rilakkuromi/xue-ji-corpus-assets` 查询返回404（不存在或当前连接不可访问）；当前连接无创建仓库或Release二进制上传入口，原Mac无法清查。发送方需创建/授权受控私有仓库并实际上传缺失ZIP，最好一并迁移三个草稿Release包到私有正式Release，更新收据并执行全量GitHub-only恢复和接收方权限测试。不可要求接收方重找历史图或依赖私人存储。
- 已更新机器可读收据、严格验收记录；研究状态仍107/182，未改main。整体 NOT_FINAL。旧文中授权重试排队等状态以本节为准。

## 2026-12-08 V2.1 GitHub独立接管纠偏（历史记录）

**最终交付不得依赖私人Library、Space、原设备、原有研究记录或任何临时执行环境。** 接收方使用自己的GitHub身份获取主控仓库及项目私有资产仓库的权限。旧受控空间和个人Library均降为发送方冗余备份；不要求接收方获得其访问权限。

实际GitHub归档：四份完整资产共189,168,199字节，已真实保存并通过上传端或独立远端回读：
- 三份完整包 xj04-cadal-originals.zip、xj04-debian-trixie-decoder.zip、xj04-handoff-remote-inventory.zip 位于[受控Release草稿](https://github.com/rilakkuromi/xue-ji-corpus/releases/tag/untagged-aabc0b635a2698086e83)，run 47970191771 实际上传及再次下载逐字节相同，另保存四份CADAL独立DjVu。匿名查询404。只读新runner在47974927885查询草稿失败（release not found），授权重试47975409836尚排队，不能声称普通读取者可访问；最终优先项目私有仓库正式Release。
- XJ04的 NCL-06248-0001.pdf 与XJ01原件完全同一SHA256 33d9b02a16cea623c377eb7a584d4d1deaa3b19eb0bfb5ee6c56b73176e5e83c、172033050字节、784页。直接复用[已发布的共享原件](https://github.com/rilakkuromi/xue-ji-corpus/releases/download/xj01-exact-originals-20261208-v1/NCL-06248-0001.pdf)；XJ01 run 47967681341 实际原件回读通过，47969048432在另一runner重新下载包含同哈希PDF的A包通过。XJ04原Commons下载404不影响此已归档原件。不要重复上传或重新寻找。
- 剩余唯一未入GitHub的整包 xj04-visual-evidence-20261207.zip（47,860,790字节、108张历史实际证据图、整包SHA256 46b807742a37095daa62f9813aace925089b9870a679238a54bdc0d3ab2f7b08）。原字节完好，实际CRC、108/108图像哈希通过；本地分成23个2MiB以内分块，重组逐字节一致。已用文件读取接口实际恢复首块2097152字节并验证SHA256 985ea88fa4c97f5844e4e2fed4716bc2fc89777166bf20cc0c96903d3ce395ee；五个传输文本组临时保存，最终不能依赖此暂存。当前专用私有仓库 rilakkuromi/xue-ji-corpus-assets 尚未创建；不向公开Git历史写入未确认公开再分发许可的衍生图，不将base64误作加密。由发送方在总控协调私有仓库创建和授权后完成实际上传、回读及验收。不得要求接收方重新收集或生成原图。

必读入口：[实际GitHub资产收据](handoff/GITHUB_ASSET_RECEIPT_20261208.json)（含真实Release URL、API资产ID、大小、SHA256和验证运行）；[精确分块清单](handoff/GITHUB_BINARY_CHUNKS.json)；[GitHub恢复程序](handoff/recover_github_assets.py)；[私有Release上传程序](handoff/upload_private_asset.py)；[验收记录](handoff/TRANSFER_ACCEPTANCE_20261208.json)。恢复程序不需要原账号资料；现阶段仅可用 --allow-partial 审计四份已归档文件，未齐五份时正常模式明确拒绝最终通过。全量完成后运行 verify_transfer.py 校验五包及其内部文件。主控登记真实接入位置并以实际接收方身份检验授权访问。

已知可访问历史文件31/31与现存归档匹配，原设备和其他不可访问环境仍待发送方最终清查。专项研究状态仍107/182（58.8%），无新增学术研究。本轮不改main、不合并PR。严格移交尚未通过；此状态优先于旧Space迁移、旧百分比或旧任务台账文字。


## 2026-12-08 最新移交验收（优先于下方历史状态）

- 已知全部5份实际资产（237,028,989字节，含100张CADAL、2张NCL及6张辅助历史图像）已分为26个实际字节分块，上传到专用受控共享空间。26/26目标端大小、SHA-256匹配，26/26入口回读。空间：[受控资产页](https://chatgpt.com/space/page_eede8136058c819181dbc2ea3cae3f3e)。个人Library仅为备份，不作为接管入口。
- [机器可读资产分块清单](handoff/CONTROLLED_ASSET_TRANSFER_20261208.json)、[恢复程序](handoff/restore_controlled_assets.py)、[验收记录](handoff/TRANSFER_ACCEPTANCE_20261208.json)、[原始校验程序](handoff/verify_transfer.py)。清单有整包及分块SHA-256、字节数、实际附件引用；恢复程序按内容哈希识别分块，即使下载文件名被加后缀。命令：python3 handoff/restore_controlled_assets.py --input-dir <authorized-download-directory> --output-dir <asset-directory>；之后 python3 handoff/verify_transfer.py <asset-directory>。本轮实际本地重组5/5整包完全一致；四个ZIP CRC通过、108/108图像哈希通过、3/3解码包成员哈希通过、NCL 784页。
- 访问验收尚未关闭：共享空间未观察到接收方授权，当前执行环境无法独立materialize该空间二进制附件。目标存储哈希匹配与本地重组不能冒充跨账户下载。需给接收方一次性空间级读取授权，再实际取回并校验5个完整资产；不得让接收方重新找古籍。公开仓库仍禁止未确认传播权限的原图明文发布。
- GitHub Release备选：隔离分支 research/xj04-transfer-release-20261208，固定739f37b6385f317b203b44dad99dbff6f71d98e6，run 47970191771 尚在排队；仅允许受控草稿，不声称已归档成功。前一工作流配置失败已纠正。既有公开发布元数据检查失败已修正，实际CI run 47812672440 success；最新移交提交CI仍需读取实际结果。
- 当前可访问的专项历史文件实际扫描31/31与归档字节相符，0未匹配；原设备及不可访问其他环境尚未清查。原设备清查由原执行方负责，而非交接接收方。
- 研究进度未改变107/182；未复核75条、专家审核及责任者确认均为后续研发任务，不属于移交验收。整体严格验收状态仍NOT_FINAL；不得用主观百分比代替实际接管。专项固定提交及上述验收文件已准备注册总控，不改main。


更新日期：2026-12-07。此文件为当前专项状态入口；此前各批报告、checkpoint、QA01_STATUS、旧HANDOFF为历史记录，不能覆盖本文件及日期化收据的最新状态。旧HANDOFF完整保留于固定研究提交 [a4c3f83d](https://github.com/rilakkuromi/xue-ji-corpus/blob/a4c3f83de6063fe7316b90e343504cf0a34945cc/research/expansion/xj04-furen-liangfang/HANDOFF.md)，没有删除历史提交。交接轮未开展新增医案复核。

## 1. 研发目标、边界与依赖

专项 XJ-04 研究薛己校注《妇人良方》及新增治验；目标是建立可靠版本谱系、原始证据、角色及病例边界、逐案可追溯结构、跨书平行关系，经文献与专家复核后方可纳入薛己独立医家研究语料。全书研究范围为四库《薛氏医案》卷26–48（23卷）及独立24卷本；不是把全书陈自明原文、其他医家引文或未定责任者直接作为薛己亲诊。临床描述是历史研究证据，不构成现代诊疗指导。禁止用现代诊断、剂量换算、处方建议替换原书。

依赖：XJ-01 书目、原始影像资产与权利核查（已复用 NCL-06248-0001）；既有核心八书固定1532条、其中《女科撮要》185条，作为跨书筛查基线，不改变其原文；KE-01 古今症状语义（痛風等不可直接现代疾病映射）、KE-02 方剂身份（同名/异名）、KE-03 药物异文；总控统一处理跨专项关系、公共基线和专家审核，未经批准不修改其他专项。原本任务书和所有已不可访问旧研究记录不能保证逐字重建；本文件据实际远端文件及现存证据固化可恢复的研究事实。

验收：逐卷版本及原文单位覆盖、候选起止与责任者确认、完整原始书影对读及精确校勘、平行医案裁决、隔离与证据链、正式工程校验、专家审核。当前 QA-01 门禁未通过，禁止先扩大卷31–32及以后研究，禁止直接进入主库/训练/临床检索。

## 2. 主控仓库与固定版本

唯一主控：[rilakkuromi/xue-ji-corpus](https://github.com/rilakkuromi/xue-ji-corpus)。独立研究分支 `research/xj04-furen-liangfang`，验证分支 `research/xj04-furen-liangfang-validation`（仅CI，不合并其工作流）。历史仓库 caic99/xue-ji-corpus 仅作来源/历史基线。
- 历史 main：0b6208d000c0ef2823456a970f60b14782183dfa；主控 main 本轮观察：3266f7ba3bbf01806b44e01f7cfe415b03f8da2a；冻结研究数据：2ea2c772f9d496dc6a20309dbafbd973eba5f3db；交接前最新研究版本：a4c3f83de6063fe7316b90e343504cf0a34945cc。交接完成版本以实际包含本HANDOFF的固定提交及远端 HEAD 为准，不能在文件内自引用自身SHA。
- 实际比较历史 main → 交接前研究版本：ahead 29 / behind 0，共73个文件，全部在本专项路径。对主控当前 main 比较：ahead 135 / behind 0；接口仅返回300条变更路径，其中73条属专项、227条在外（返回上限，不等于外部路径总数）。不允许直接合并。两仓库已用 xj04、furen 分支名及 xj04、婦人良方、head 过滤搜索；未发现历史上游独有专项分支/PR，两个main上的本HANDOFF均返回404。查询不能排除任意命名或无权访问成果，故不声称绝对不存在。
- 73份成果已经在主控研究分支，保留原有Git历史及作者，无需再搬运。历史PR未发现，不关闭其他PR。本轮新增交接文件均仅在本分支，待总控审查。总控完成基线同步与冲突核验后，才允许建立以 rilakkuromi/main 为目标的 Draft PR。禁止重置、强推、覆盖/删除 main、历史分支及证据。

## 3. 已完成工作与证据

| 工作 | 状态 | 固定路径 |
|---|---|---|
| 23卷索引、23/24卷初考 | 23/23索引，非全文逐卷校勘 | volume_inventory.json, version_mapping_24.json, volume24_evidence.md, batch02/version_alignment_1_4.json |
| 电子原文及角色初分 | 卷26–30五卷、68篇、478半叶；182文献记录=166编校层候选+16隔离（非182个独立患者/亲诊） | sources/; volume26_lines.jsonl; batch02/volume27–28_lines.jsonl; batch03/volume29–30_lines.jsonl; checkpoint.json |
| 候选名册 | 首批46、第二批77、第三批59（含卷27追补1） | candidate_cases.jsonl, batch02/candidate_cases.jsonl, batch03/candidate_cases.jsonl |
| 核心跨书匹配 | 固定1532案、女科185；182/182排名复现的既有JS记录；34条强筛查线索，不等于确认去重 | parallel_candidates.jsonl, batch02/parallel_candidates.jsonl, batch03/parallel_candidates_all_batches.jsonl, qa01/priority_parallel_review.json, qa01/ranking_replay_result.json |
| 冻结工程核验 | 182/182电子证据跨度PASS；名册及队列完整 | qa01/candidate_evidence_audit.jsonl, qa01/scan_leaf_work_queue.json |
| 原始资料 | 4份CADAL、1份国图独立校注本已保存；历史604页全部解码 | handoff/asset_register_20261207.json, qa01/scan_acquisition_receipt_20261204.json, qa01/decoder_and_visual_review_20261204.json |
| 模型全跨度书影对读 | 107/182（58.8%），92/152半叶（60.5%）；100张去重CADAL实际图像（92目标+8上下文） | qa01/decoder_and_visual_review_20261204.json, qa01/visual_review_batch02–09_20261204.json |
| 归属/终审 | 最终归属0/182，专家0/182；所有候选仍needs_review | 各批收据、task register |

逐卷：26：46/46、27：47/47、28：14/31、29：0/22、30：0/36。卷27名册分为第二批46及第三批隔离陈自明旧案 L1142 1条。卷26/27完成冻结名册覆盖并非该卷所有病例查漏结束。当前剩75条，卷28剩17；全书剩18卷未逐行初分，总体病例分母未知；全专项不能用58.8%代表最终研究完成率。

## 4. 机器可读台账与资产恢复

先读以下四份文件（相对本目录）：
- [任务台账](handoff/task_register_20261207.json)（15项、分项状态、待办、依赖）。
- [资产台账](handoff/asset_register_20261207.json)（原件、包、来源URL、SHA256、大小、使用权、存放及恢复路径）。
- [迁移台账](handoff/migration_register_20261207.json)（73个路径、分支历史、两仓库比较、限制）。
- [73文件实际Python审计](handoff/remote_inventory_20261207.json)（每份原文件大小、SHA256、Git blob、50份JSON/JSONL检查及校验结论）。该清单针对交接前固定版本 a4c3f83d；本HANDOFF及新增台账不在历史73份中，勿用更新后的HANDOFF与旧摘要比较。

四个必需配套包实际在同账户私人Library，并已于2026-12-07重新读取及复算完整SHA256。详见资产台账：
1. xj04-cadal-originals.zip（16,162,447字节，四份CADAL 06040570–73，108/140/141/215页）。
2. NCL-06248-0001.pdf（172,033,050字节，784页，臺灣國家圖書館承應三年1654独立24卷校注本，非四库分页等同）。
3. xj04-debian-trixie-decoder.zip（966,447字节，DjVuLibre 3.5.28-2.2 amd64、Debian官方包及SHA256SUMS）。
4. xj04-visual-evidence-20261207.zip（47,860,790字节，100张CADAL实际旧PNG、2张NCL图、6份辅助图、manifest.json；不是重制图）。ZIP内每一图保存原字节，CRC、108/108图像SHA256与回读通过；100张CADAL逐图的排序哈希集合与远端9批收据完全一致。路径形如 06040570/p011.png。所有图像仍只限研究用途，不公传。

前三份历史资产已持久化，本轮新固化第四份，上传后再次materialize并校验。原始用户上传的“归档 2.zip”已核CRC、原五份实际payload均与归档一致，仅原件文件名规范化，不必重复保存大包。历史低分辨率解码测试TIFF及早期封面题签截图未逐个保留，原件及渲染方法可复现，不宣称原临时截图字节全部找回。历史其他未完成馆藏获取（早稻田、奈良女子大、东大、NCL明富春堂、陈自明元勤有堂等）目录/链接登记为候选，不能视为已下载。五份Kanripo原转录保留于sources，固定051f31b57f1d75235813ede19ab715293d124598；组织页CC BY-SA 4.0，单书独立许可仍待核，保留出处和继承许可。受限古籍、原图、未确认许可材料禁止公开再分发；不将账号、令牌、签名URL写入GitHub。

**新Agent跨账户访问前置：** GitHub登记的Library路径不等于权限授予。由资产管理员经合法授权导出四份完全相同的包，移入可供新Agent访问的受控研究存储；按台账复算SHA256，核对包内清单。不能访问时停在资产授权步骤，不能用电子底本代替影校。已验证所有四份包在当前账户可读取，但尚未验证另一账户访问。无需旧研究记录才能阅读研究状态；仍需要可访问的受控资产。

恢复解码：Debian trixie amd64 环境解压工具ZIP并运行 sha256sum -c SHA256SUMS；用 dpkg-deb -x 各deb至decoder/root，设置 LD_LIBRARY_PATH=<root>/usr/lib/x86_64-linux-gnu；用 <root>/usr/bin/djvused ORIGINAL -e n 核页数；<root>/usr/bin/ddjvu -format=ppm -page=N -size=1500x1500 ORIGINAL OUTPUT.ppm，再用Pillow打开并保存PNG。Mac/其他平台使用同版本兼容解码器，不声称重新渲染跨版本字节必相同，实际旧PNG可直接从证据ZIP取。图像列号均从右起算，物理页码1-based；不外推偏移。

## 5. 实际校验及未决阻碍

本轮隔离审计验证分支提交 1408230f411c6403b517a7b86a38ca1b4f32c1ba，[实际CI 47733376133](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47733376133) success，checkout交接前固定版本，Python 3.11.18 三个原始脚本（validate_batch01.py、batch02/validate_batch02.py、batch03/validate_batch03.py）重新运行3/3 PASS，73文件合计2,725,304字节逐一SHA256，50 JSON/JSONL语法PASS，182名册/审核队列、107对读、92目标半叶、100图像哈希集合一致性通过。原审计artifact已实际下载，原JSON SHA256 5b01d586cb53a8b982bce3018c08c18020d66ff0eb332071e4970a8bc6095230，内容固化到 handoff/remote_inventory_20261207.json。最近研究基线CI 47333475499 success；独立旧网络下载检查47733376135 failure，早期429及DNS原因已由持久化资产绕过，不更改其结果；原主库验证没有被放宽。新交接提交CI以实际运行结果为准。当前本地git ls-remote仍报 Could not resolve host github.com；当前/mnt/data未找到git工作树，不能核实用户Mac未commit/未push材料或不可访问旧研究记录/其他Agent私人空间。历史独立Node命令尚未实际执行，既有JS排名复现不能冒充。不能用等效验证替代全库正式校验。主控基线未切换，不声称main已合并。

## 6. 关键学术决策及未完成工作

- 四库卷26–48 23卷，与独立24卷本的卷1/2重组有力线索；独立卷24为疮疡门薛氏补遗，四库卷48的14连续篇目支持补遗未整体遗失，不证明逐字相同或完整一一对应。原无缩进正文不当然等于陈自明原著。逐篇对勘与卷29第四篇缺号待核；569条既有2019研究仅外部比较线索，不能替换固定分母。
- 必须分清薛己编校层候选、第一人称叙事、陈自明旧文、引文、方注、一般治法、患者话语、转归及非病例。第一人称并非作者确认；L0161（卷26）、L0501（卷26）标签与「余作/余先以」证据待复核。L0375他医方注、卷27 L0810/L0816本事方注、L1007丹溪引文边界、L1142愚按前旧文、L1197-B集体报告、L1239方注、卷28 L0132许学士引文、L0140/L0141方注均保持隔离/待核，不擅自转为亲诊。L0848先太宜人亲属称谓需独立作者证据；L1190实际患者为僕，非杨永兴本人。L1192谵语不当作客观事实。
- 历史疗效、误治、建议与实际用药、假设及一般按语分开；「當急用」非已实施，「緩不及治」非明确死亡，「即甦」「驗」「一劑頓止」不扩大为整体痊愈；明确「卒」保留。复发、多年干支病程不拆为不同患者。原文剂量、模糊字词保留；不做现代诊断。
- 三组缺字符号候选释读：&KR0377; 瀝、&KR0659; 癧、&KR1047; 藶；同版明字、电子参校已登记，独立NCL刊本尚未逐字复核，禁止全库替换。炙/灸草、痠/痿麻、秦芁、青燥等保留未决；方剂寧志/定志、神仙解語湯/丹不自动合并，交KE-02/03联合核验。
- 不能凭阈值去重；卷26 L0645/卷27 L0639双侧模型图证已比对，后者续两次复发及不同症状，同组卷29 L0240、内科摘要 XJ-NKCZ-C-V1-P056-1 仍待实际图证。卷26 L0716備見女科提要等跨书参照；卷28 L0201案后一般治法与卷24血風門参照分开。旧候选全部保留；卷27 P139嶺外有婦仅查漏线索未计数。
- 下一轮按QA-01冻结队列完成卷28剩余17条、卷29 22条、卷30 36条；卷29合载本卷端须独立定位；随后独立国图/陈自明原本及他医原著参校、逐字校勘、责任者/平行案裁决，必要时提交专家。此前五卷电子整理、原件获取、604页解码、107案对读均不重做，仅补核已标问题。未过门禁不得扩卷。未形成该专项正式简体/白话/专家HTML，后续由总控安排。
- 需要总控：主控main基线同步、共享冲突/跨专项接口、权利政策及受控共享存储、正式PR和专家流程。需要人工：授权转移四份受控包给目标Agent并实际测试其访问；在原Mac和其他Agent环境核查未提交/未Push及遗漏历史附件。其余可由后续Agent执行。

## 7. 新Agent独立接续 Prompt

> 你负责 XJ-04｜《妇人良方》与妇科医案专项。唯一主控仓库 https://github.com/rilakkuromi/xue-ji-corpus；历史上游 caic99/xue-ji-corpus 仅供对照。只在 research/xj04-furen-liangfang 研究分支工作，验证分支 research/xj04-furen-liangfang-validation 只用于CI。不得直接修改/合并/重置/强推main，也不得删除历史分支、PR、证据或自行同步公共基线。先读取此 HANDOFF.md 与 handoff/task_register_20261207.json、asset_register_20261207.json、migration_register_20261207.json、remote_inventory_20261207.json。以包含此HANDOFF的固定交接提交及远端实际HEAD为起点；数据冻结基线2ea2c772f9d496dc6a20309dbafbd973eba5f3db，交接前研究提交a4c3f83de6063fe7316b90e343504cf0a34945cc。核对73文件清单所指固定版本、3份候选JSONL、qa01/candidate_evidence_audit.jsonl、scan_leaf_work_queue.json、decoder_and_visual_review_20261204.json及visual_review_batch02–09。读取最新CI和隔离审计47733376133，必要时在固定版本实际执行三个专项Python校验器；不要把旧失败或未执行检查冒充成功。按资产台账取得四份受控配套包，复核SHA256、ZIP清单、原件页数及证据图像；另一账户无权限则请资产管理员授予访问，不能以目录或电子文替代原件。当前已完成107/182完整跨度模型图读、92/152目标半叶，卷26和27冻结名册覆盖已完成，专家/责任者终审0。继续 batch02/candidate_cases.jsonl 的 XJ04-WYG28-L0252（14b），使用CADAL06040572实际原图完成卷28余17条，卷29独立定位卷端并复核22条，再卷30 36条。逐案记录物理页、从右起列号、原图SHA256、起止锚点、完整跨度、异文、归属与跨书关系。保持原文、候选、图读、精确校勘、专家终审等状态分离；不得仅靠「余曰」确认薛己、按相似度自动去重、将引文或方注混入亲诊、将建议混同实际用药、将阶段改善改为最终痊愈。独立NCL和陈自明原本参校、缺字及卷29缺号、查漏仍待办；QA门禁未过，暂停卷31–32及以后扩充。仅提交本专项路径，实际回读新增文件、查CI；默认PR目标rilakkuromi/main但等待总控基线确认，勿自动合并。每轮更新HANDOFF和任务状态，报告完成事项、固定提交、验证方法、下一接续点及当前冻结名册对读百分比；注明无法执行的检查和人工依赖。请勿重做已完成任务。

## 8. 交接完整度（与研究完成度独立）

已知且可验证范围：交接前73/73专项文件实际Python审计；4/4必要配套包实际回读；100/100登记CADAL图像哈希与九批收据匹配；15/15已识别任务均有状态。以十项交接验收门槛计：仓库与分支核查、历史固定版本与路径、未合并状态、已知资产字节归档、实际图证、任务台账、学术决策和独立Prompt、实际工程校验这8项完成；新Agent跨账户资产授权/读取测试、不可访问原Mac/旧研究记录/其他Agent遗留文件核查两项未完成（8/10=80%，各项等权的交接检查表口径，并非所有资产数量估计）。已知资产可恢复范围完整，但不能宣称全部未知遗留资产为零或新账户已能独立执行。研究进度仍107/182=58.8%。

完成：固化原有成果及资产、真实图证、完整台账与独立接续说明。
保存：本研究分支；实际交接HEAD及固定链接以最后远端回读为准。
验证：73文件Python审计、四包实际回读及图像成员哈希、最新CI。
下一轮：跨账户资产授权验收后从L0252接续，不扩展范围。
