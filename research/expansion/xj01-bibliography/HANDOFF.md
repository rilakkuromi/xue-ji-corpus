# XJ-01｜薛己医籍书目与版本——研发资产及工程交接 V2.0

2026-12-07。现行入口；旧批次报告与旧HANDOFF在固定研究提交保留。交接轮冻结学术研究，不新增医案。冻结研究基线 75c306cfc785e795c469df072378d048010fface，交接版本以实际包含本文件的远端Commit为准。

## 1. 研究范围、目标、验收

建立薛氏医籍书目身份、合刊版本、异名、馆藏、卷端题署及原始见证，厘清原作者、编校者、引用者、诊疗者。为XJ02儿科、XJ03保婴撮要、XJ04妇科、XJ05明医杂著、XJ06眼科诊法、XJ07外科提供书目和书影基础设施，供KE系列关联；核心八书、160案及专家审核由对应专项负责。验收要求真实目录、可追溯版本、授权原件、逐卷核查、正式工程检验和学术确认。不能把目录著录当实物、合刊总著者当独立作者、卷端当全文校勘、模型判读当专家审核；不得作现代诊疗建议。

## 2. 仓库及历史

唯一主控 rilakkuromi/xue-ji-corpus，原分支 research/xj01-bibliography；历史上游 caic99/xue-ji-corpus 基线 0b6208d000c0ef2823456a970f60b14782183dfa。主控main观察 3266f7ba3bbf01806b44e01f7cfe415b03f8da2a。冻结分支相对历史main领先8/落后0，32条变更（30专项文件、2工作流），相对主控main领先114/落后0，106个共享提交差由总控处理。两仓库main对应目录均404，检查可访问的分支及PR未发现独立XJ01旧PR或上游独有专项分支。8个原始提交全部已在主控分支，保留原Git历史、作者、路径与证据，不重复迁移。不改任何main，不强推，不删历史、不创建PR；总控确认基线后才提交以主控main为目标的Draft PR。详情见迁移台账。XJ07历史PR10/11是依赖专项，保持原状态。

## 3. 已完成研究及数据口径

- works.jsonl 25暂定书目身份，editions.jsonl 3合刊，edition_contents.csv 56收录关系，witnesses.jsonl 23见证，title_aliases.jsonl 12别名，rights_register.csv及supplementary_witnesses_002.jsonl 记录许可及待考。四库16种77卷；承应16种78卷；东溪堂24种80册8帙、107卷为目录含附卷加总。三者共有15种，东溪堂增9种，未列保婴粹要，不推定并入保婴撮要。妇人良方23/24卷差需以XJ04独立对读；原机启微、钱氏小儿直诀、保婴金镜录、明医杂著、敖氏伤寒金镜录责任冲突保持待考。
- baseline_audit_002.json及runner_audit_003.json：29历史快照（7HTML、1Kanripo、19Wikisource卷、1toc、1manifest），193条书影索引（160案、11见证、191 archived/2 rights_unresolved，非193张独立图）；18项NAJ重点子书定位。四库v1–19结构化，v20–77待补。既有源文件及四PDF原始哈希由真实runner 46919622451验证，原有SHA256保留。
- assets/volume_review_queue.jsonl 58主要卷界+5嘉靖五卷异本；27/58模型首尾通过（保婴撮要20、明医杂著6、保婴金镜录1），剩FRLF24与DXT7；另5卷待核。保婴撮要薛铠原编与薛己治验分层；明医杂著王节斋集、薛己注；保婴金镜录第3页题署、第53页卷终、第54页刊记。无新增核心病例、无专家终审。
- validate.py、audit_sources.py、assets/fetch_assets.py、两个专用工作流均保留；REPORT、checkpoint、reports存历史批次。缓存需Python3.9+及Poppler pdfinfo，依assets/assets.json指定名称和校验值保存于授权目录，用fetch_assets.py --verify-only核验。临时缓存不等于永久保存。

## 4. 机器台账、原件与授权恢复

[任务台账](handoff/task_register_20261207.json)、[资产台账](handoff/asset_register_20261207.json)、[迁移台账](handoff/migration_register_20261207.json)、[冻结32文件清单](handoff/remote_inventory_20261207.json)、[验证收据](handoff/validation_20261207.json)。清单保存全部32份旧文件固定路径、Git blob、字节数、SHA256。旧文件更新后用冻结版本恢复，不拿新HANDOFF与旧哈希比较。29份共享历史快照本轮核对Git对象和大小，SHA256为旧runner的实测值，不宣称本轮重新取回全部原件。

四份台湾国图承应本原件全部持久化且实际回读，477513478字节、历史2087页：0001妇人良方784页、0002保婴撮要932页（xj03-research-scans-retry-b02.zip 内TW06248-0002.pdf）、0003明医杂著317页、0015保婴金镜录54页。0001本轮复用[XJ04资产登记](https://github.com/rilakkuromi/xue-ji-corpus/blob/fa2aa92b406d5183182f2da9523cecd4b41e825c/research/expansion/xj04-furen-liangfang/handoff/asset_register_20261207.json)，原SHA256一致；尚未新增24卷目视。四份原件重新计算SHA256均匹配。六张BYJL旧派生图原字节新归档 xj01-byjl-boundary-evidence-20261207.zip，重新取回、CRC、逐图哈希匹配；p3/p53为直接卷端证据。此前26对旧卷端图现已按原渲染参数逐张恢复，52/52与原登记SHA256完全一致，已纳入无损移交包C；接触表等其他无固定哈希的历史临时派生件仍无法确认。完整XJ02交接包及优先包、旧原件归档包CRC已核，其他专项资料由责任专项接续，不重复复制。

辅助接收[XJ07-AUX七卷交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/ca21e9c2b73003b60fb5ec86285ccb994c26b62a/research/expansion/xj07-aux-source-infrastructure/HANDOFF_NAJ_578375_578376.md)及[资产登记](https://github.com/rilakkuromi/xue-ji-corpus/blob/ca21e9c2b73003b60fb5ec86285ccb994c26b62a/research/expansion/xj07-aux-source-infrastructure/ASSET_REGISTER.json)：NAJ 302-0001之578375/578376共195幅，3个原始分段ZIP及7个原PDF成员本轮实际读回、CRC与SHA256全匹配。94/101页合并件为辅助已登记，未在本轮独立重算。七卷卷端坐标继承为辅助见证，未由XJ01重新目视，不能把NAJ当东溪堂本或更改原队列状态。四册中国国图嘉靖五卷本仍仅目录、SHA1登记，原字节未取回。

受控目录：中医大模型/原始影像资产库_研究用途。NAJ另见XJ07资产登记。当前同账户原件可实际读取，不代表独立账号访问。由管理员依法授权导出同一原件并重算SHA256；若不能取得则停在权限步骤。禁止公开镜像受限PDF/派生图、未经确认的商业传播。公版原著与馆藏数字件许可分离。保留出处、权利说明，不入库凭证、私有环境标识和无关信息。

## 5. 阻塞及下一步

P0：主控基线、授权存储迁移、最新CI；FRLF已取得原件，研究恢复后优先依XJ04映射核24卷；另取DXT七卷原件。P1：嘉靖五卷4PDF、5卷核查；馆藏授权。历史26对图已恢复，不再重做。P2：四库v20–77及东溪堂80册全套、天启/崇祯等刊本、家居医录和过庭新录等待考身份，先核来源、责任、版本，不升级未经核实线索。禁止重复三版目录、29快照、27卷既有工作。原件获取不等于完整逐叶校勘。

最新冻结提交两项CI失败：run47072955758 的164单测OK，Publication metadata boundary命中rights_policies.json第5行；公开馆方URL路径段home疑似与本地路径检测冲突。保留真实出处，由总控协调修复公共规则，不规避。run47072955762在以command -v pdfinfo开头的命令组退出1，可能缺Poppler，未确定，需诊断后复跑。旧成功run仅适用旧提交。本轮原件哈希、CRC为实际Python运行；冻结32文件回读、SHA256和JSONL/目录断言通过，当前原validate.py和全库正式Python未实际运行（无本地checkout，DNS仍失败）。

历史其他设备未提交、未推送、本地资料、全部早期记录无法全量核实；可见环境无独立Git工作树。已保存能找到的原始及中间文件，管理员须补各旧环境git status、未推送log与哈希清单；未查见不代表不存在。不要重建已交付数据。

## 6. 接续与完整度

[RESUME_PROMPT.md](RESUME_PROMPT.md)为独立指令。14项等权：仓库身份、历史提交/PR、冻结清单、研究决策、任务台账、资产台账、迁移台账、独立指令、现存受控原件/派生件校验、交接提交回读，共10项；其后全部历史环境恢复、全部目标原件/历史派生件、独立账号访问、最新正式CI四项未满足。提交前9/14；交接提交实际回读后10/14（71.4%）。不是学术研究完成度。详细验证按收据，后续Git回读单列。

## 7. V2.1 独立移交优先指令（覆盖此前接续顺序）

用户明确：本轮只做无损研发移交，不开展未完成研究。唯一验收标准是新 Agent 无需旧设备、旧账号、旧对话即可从 GitHub 和已登记可访问资产独立恢复。此前71.4%等权计分仅为历史记录，不再用作本轮验收。

[无损移交包清单](handoff/TRANSFER_MANIFEST.json)固定六包、63直接成员、1,230,568,431字节及每项SHA256；[独立恢复测试收据](handoff/independent_transfer_receipt_20261207.json)登记实际同账号重新取回后在新目录的字节恢复验证。52张原历史卷端PNG按原参数恢复，全部与旧队列哈希吻合；六张BYJL原派生图、四份承应本原件、NAJ七原始段、XJ02完整/优先交接包及此前用户原始归档ZIP均在包中。过程程序、清单、实际测试收据另存过程ZIP。无需重找这些已保存字节。

当前六包及过程包已持久化到原账号受控暂存目录，并实际回读；但GitHub为公开仓库，不公开上传受限馆藏原件。接收方可访问的受控存储尚未获得授权及固定定位，不能将原账号暂存或本次字节恢复测试称为跨账号成功。管理员需一次性提供受控共享目录或授权接收路径，交付原包并由独立账号运行verify_transfer.py（从过程包取得，标准库Python 3.11+），仅在接收端实际哈希一致后标记验收。其他旧设备独有文件及无固定哈希的接触表等仍需源端盘点；未发现不等于不存在。未取得的目标版本和待核卷只登记，不能要求接手方重新寻找已下载材料，也不把未开展研究作为交接完成的替代指标。

## 8. GitHub-only transfer acceptance

[Specialist registry entry](handoff/SPECIALIST_ENTRY.json) is the single machine-readable XJ-01 entry for the project controller. The personal staging directory is not a final delivery endpoint. The six original archives, process archive and manifest must be uploaded unchanged to a recipient-accessible GitHub asset release and independently verified. The control repository is a public fork; ordinary Git files have a 100 MiB limit. A proposed independent private GitHub asset repository is rilakkuromi/xue-ji-corpus-assets (not yet created). Do not publish mixed controlled files in the public fork. Review each source's terms and authorize the intended research recipients.

[upload_to_github.py](handoff/upload_to_github.py) checks all eight local items, uploads to a private release without overwrite, re-downloads and verifies SHA256, and writes GITHUB_ASSET_RELEASE_RECEIPT.json to the specialist branch. Actual local preflight passed; upload remains blocked: current GitHub interface lacks binary release upload, direct network DNS fails, GitHub CLI unavailable. No remote release or asset URL is claimed. Project controller must treat missing receipt as transfer failure; independent recipient still must download and verify, and other inaccessible execution environments remain unverified. The controller integrates the specialist entry into project-level registry; no individual agent prompts needed. No new academic research.

## 9. 2026-12-11 GitHub 归档现行入口（取代第7–8节的旧存储状态）

[GitHub 实际归档收据](handoff/GITHUB_ASSET_RELEASE_RECEIPT.json)登记 A–F 六个完整原包、过程包的真实 Release、asset ID、大小、SHA-256 与实际回读工作流。6/6原包共1,230,568,431字节，均已正式发布且各自远端回读通过。A–E位于公开主控仓库；F含历史封装元数据，仅保存在私有 rilakkuromi/xue-ji-corpus-assets，禁止公开转存其受控结构。旧 Library 暂存地址不再作为接手依赖。完整恢复只需读取本文件、[SPECIALIST_ENTRY.json](handoff/SPECIALIST_ENTRY.json)、收据、固定清单和校验程序。已归档内容不重新下载馆藏或研究。

六包统一独立恢复工作流：https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48708294729 。截至本提交，运行状态见收据；独立接收账号需获私有仓库只读权限并实测访问。其他原设备遗留未提交文件及未推送提交的清查仍无法由现环境替代。未获取过的文献及待开展研究不是归档缺口。项目总控应以本专项最新固定提交及收据更新专项注册表，不必分发单独接续指令；不修改main，不开展学术研究。
