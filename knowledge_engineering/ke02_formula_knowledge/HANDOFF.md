# KE-02 方剂知识库 — V2.0 研发资产交接（2026-12-07）
## 1. 研究目标和边界
服务薛己医学思想与医案的可追溯研究、方剂检索及未来其他医家共享知识层。建立保留原始出处、历史版本、异名、相对组成、炮制和剂量原文、医案用方角色、药物关联及争议状态的知识库。研究层不等于临床建议或成方身份确认；专家审批之前 default_retrieval=false，loader 必须显式 research-only；不构建主治/症状到方剂临床规则、不换算或补足剂量、不自动合并同名组、不把相似组成当同一方。原医案与原始组/案/source ID 和 Unicode 码点左闭右开跨度不改。依赖 KE-01 症状语义（未来独立关联）、KE-03 中药概念/炮制及身份候选、XJ 各古籍及书影专项（版本扩展需另立证据快照）。最终验收须完整原始证据链、逐项可回查、实际校验通过、争议明确及人工审定；现在仅研究试点。
## 2. 主控仓库及固定基线
- 唯一主控 rilakkuromi/xue-ji-corpus；工作分支 research/ke02-formula-knowledge。原研究固定快照 [31e4ed9b](https://github.com/rilakkuromi/xue-ji-corpus/commit/31e4ed9be5ab46b39bafabcd4ac815c4e87631d5)，后续 V2 文件为新增交接层。
- 历史 [caic99 PR #8](https://github.com/caic99/xue-ji-corpus/pull/8) Open Draft 未合并，head 已经在主控 fork；87 路径全属于专项，不重复复制。保留原 PR 与审查历史，不关闭。两 main 观测：主控 3266f7ba3bbf01806b44e01f7cfe415b03f8da2a；历史 0b6208d000c0ef2823456a970f60b14782183dfa。主控比较显示研究头 ahead 154/behind 0，但包含共享基线差异且文件输出有上限；不得据此自动合并，等待总控确认。
- 固定源 commit 0b6208d000c0ef2823456a970f60b14782183dfa（在 fork 可取），outputs/薛己核心医案_结构化样本.md Git blob e8459e27e93711c44357fafcf7d106f97ecaca26。KE-03 旧交叉链接固定 a2669b01d5b1bebaa62aa3b96e63f6e792b19b3f，已观察最新 b463a4dd3764ea633b6cf225e2b58385cc1a2580；不可覆盖旧关联。
## 3. 已完成数据和路径
| 模块 | 文件/目录 | 已完成与口径 |
| --- | --- | --- |
| B01 | inventory/, inventory_summary.json, priority.json | 5361 源记录、1532 案、1242 旧组（1241 方候选、1 图说）；632 方名候选标签，197 多组标签，1915 精确完整方名命中，不是方剂身份数或全部用方 |
| B01–B03 | formula_*.jsonl, schema/, round2/, unified/ | 前10方名122组审查；58 暂定概念/版本、48 同名候选关系、57 引用候选、41 组成词元；统一 1242 组研究视图，保留旧记录 |
| B04a–f | round4a/…round4f/ | 58/58 文本辖域候选；327 KE03 候选跨度关联（257 精确跨度、70 无精确匹配），非药物身份确认 |
| B04-W1 | round4w/witness_readings_w1.json | Q001 各五錢；Q002 各三兩；Q006 各錢五分原刊缺数字不可补；Q007 右各另為末仅目标句。4 张核读，8 项待专家裁定 |
| B05a–c | usage/, round5a/…round5c/ | 807 冻结候选；11 原选定 + 24 + 26 + 20 = 81 已做 AI 语境复核，726 待核；NKZY 59/59，NKCZ 下一批从前20未决条目之后继续（余69），完整个案边界 |
| 校验 | validate.py, round2/validate_round2.py, unified/loader.py, round4b-f/validate.py, round5a-c/validate.py | 正式 Python/Schema 证据见 CHECKPOINT.md、migration.json；state.json 是 B04f 历史快照，不可作为最新进度 |
历史里程碑：3ef22241f53557d33f21f0276732f9440abd7e56 首批；e07acaa6d5cf262a0d9b121edd3bb533b0d36756 第二批；37c17629fdd2e5eced9ab85b07a50909d9154aa0 B03；50695df952d08122fcc84024b365459098887246 B04f；b727b50bd8131711702b3c8ddac3443091bb66d3 B05c 数据；71453c57f206c766685f6d92ec9b8c036d06885f B05c 校验；31e4ed9b 为 V2 前最后交接。详细逐轮决策及 SHA 见 CHECKPOINT.md。
## 4. 资产与使用条件
assets.json 逐项列 87 研究路径、6 归档文件、3 原 PDF 证据、外部文献链接、依赖和缺失项。研究派生数据 CC BY-SA 4.0、代码 MIT、原转录及影像按 NOTICE/馆方条款；官方目录与附件仅链接，2026征求意见稿不是正式版。不得将非商业用途视为任意传播授权。
四张整页 PNG 及两份索引在同一主控仓库独立归档分支 research/ke02-b04w-acquisition 的 [60d1fa6f 固定目录](https://github.com/rilakkuromi/xue-ji-corpus/tree/60d1fa6f9f63d8b4b40700ace416d2a5fbe4d23f/knowledge_engineering/ke02_formula_knowledge/round4w/archive/w1)。来源 PDF 哈希、页号、图像 SHA-256、大小、许可见 acquisition.json；原页渲染图并非完整 PDF。临时 ZIP Artifact 15831455118 的四个图像和 acquisition.json 已转存，ZIP 容器未另存；原三份 PDF 在采集 runner 渲染后删除，需按哈希重新获取或从其他专项受控原件库核实。Q003/Q004/Q005/Q008 尚未取得准确目标书影；不可将近似册页当同一证据。
## 5. 验证与缺口
实际历史运行：B03 46920661429、B04ab 46924361899、B04c 47075491260、B04d 47291897567、B04e 47294306814、B04f 47296495868、B05a 47312716775、B05b 47313128187、B05c 47315940970 均已记录成功；历史元数据边界失败 47075491240 通过中性元数据修复后 47291520883 success，不放宽规则。V2 前固定头 31e4ed9b 的 fork 47333374857 / legacy PR 47333387123 全库成功（本轮重新查询）；归档 47333225042/job 145041938978 成功。不要将历史成功外推到新提交。独立验收分支与 CI run/job 固定值见 migration.json。
本轮交接新增文件及逐字节盘点由独立 V2 校验记录补充；未运行的检查不得标记成功。过去容器 Git DNS 失败，使用 GitHub 接口和隔离 CI。当前桌面、历史 Work 工作区、未 push commit、未提交文件、下载目录、完整历史对话未能直接遍历；已检索可恢复摘要和固定 CHECKPOINT.md，但不得据此宣称不存在其他资产。恢复时运行 git status --short、git log --branches --not --remotes，核查各 worktree 与下载目录，按内容 SHA-256 登记，不提交无关材料或凭证。当前没有已确认的仅 caic99 资产；只核对过 KE02 命名分支、已知 PR 和 main state.json 路径（两者均404），不能排除其他命名历史分支。有关新 PR 与基线由总控处理。
## 6. 未完成与决策继承
task_status.json 是 V2 时点最新任务口径；优先恢复四项书影（NCL Q003 不明页、UTOKYO Q004/Q005 对应卷叶、早稻田 ya09-00584-0037 图0050），原 Q006 数值未决；核查后续文本疑点（黄连/黄芩、生地黃、八味歸脾湯缺味、跨行剂量及并列基方），保持原文。六味丸 needs_review 不提升；四物湯/加味逍遙散版量差不得统一；加減八味丸相对操作至少两种，不合并；溃疡门引用 XJ-LZWKFH-F-V3-P012 未定。B05d 继续 726 条剩余，区分拟用/已用/引述/否定/患者或他医，叙述上下文不等于明确薛己本人。随后以新 KE03 快照增加独立交叉映射，拓展 priority.json 余方名、全组分类、别名、简称、无名方、历史原典和正式现代官方信息。专家审定前不开放检索。不要重复 B01–B05c 或修改冻结记录。
## 7. 新 Agent 直接接续指令
读取本 HANDOFF、task_status.json、assets.json、migration.json、CHECKPOINT.md、README、unified/HANDOFF.md 和其后 V2 验收补记。唯一写入目标 rilakkuromi/xue-ji-corpus，research/ke02-formula-knowledge；先读取最新分支 head 和本文件固定快照，核对仅增量，不改 main 或旧 PR。固定 corpus 与 KE03 commit 如上；验证原始 blob。检查独立 CI 记录；从仓库根按已存 workflow 实际运行 python3 knowledge_engineering/ke02_formula_knowledge/validate.py、round2/validate_round2.py、unified/loader.py --research-only --validate，以及 round4b-f、round5a-c 对应 validate.py，传入固定 corpus/KE03 参数（以各脚本和 CI 为准），检查负向用例、JSONL 和哈希。若无法本地 Git，使用独立验收分支/Actions，不冒充成功。先核 V2 清单和遗漏的本地材料，按总控决定新 PR；再完成 Q003/Q004/Q005/Q008 书影获取及 B05d，处理 KE03 增量和优先队列。每轮实际提交、远端回读、记录 Python/CI 和证据边界，四行交接：完成/保存/验证/下一步。禁止无证补字、合并身份、默认临床检索、自动合并、改 main 或删除历史。

## 8. V2 独立验收索引（2026-12-07）
交接基础文件提交 71296d4964090ffd84bf4a41fa4559c4034bca47；四个新增文件均已远端回读，三份 JSON 解析通过。新增独立验收分支 research/ke02-v2-handoff-acceptance，工作流固定提交 45b8f5bba4df8bd2d943a1dc1b385a3944d35bee，run [47771741802](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47771741802)，观察为 queued。该 workflow 只在验收分支写入 handoff_byte_manifest.json：对 87 个研究文件、6 个归档文件、4 个交接文件和固定语料比较提交字节，计算 SHA-256/大小/Git blob、解析 JSON/JSONL、验证四图旧哈希，运行旧 Python 校验器。须查询实际 run 结论与远端 manifest 后才能标记通过；若失败按日志修正验收脚本，不改研究原文或放宽约束。交接基础提交的 fork validate-corpus runs 47771660355/47771637043 观察为 queued；不外推历史成功。当前执行容器 /mnt/data 未见挂载文件，当前目录非 Git 工作树，getent hosts github.com/api.github.com 无结果；此检查不覆盖用户桌面或旧执行环境。无已核实的额外本地资产，不代表不存在。
交接覆盖率定义为 10 个核查领域：两仓专项 refs/PR、主研究成果、独立验收分支、书影归档、固定语料与 KE03 依赖、任务/研究决策、正式交接与三台账、逐文件字节验收、本地未提交/未推送/下载资产、不可访问历史全文与辅助交付。前7项已完成可见范围核查，后三项未完全核实；按领域等权为 7/10，非研究进度或所有实际资产比例。
