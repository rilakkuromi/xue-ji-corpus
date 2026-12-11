## 2026-12-11 最新归档验收（替代此前未完成状态）

已知已取得的 XJ-05-SCAN 资产归档与独立恢复验证通过。新增《留真谱》两套78帧、目标图、清单已在 [私有资产仓库固定版](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/567c5e872495f8d9cbde3dc4e92e33947bd88eaa/XJ-05-SCAN) 保存；[归档及独立回读作业48704741503](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48704741503) 实际通过。三份已归档PDF、四件DjVu、优先图及历史后册四帧沿用已验证固定版，不重复搬运。见 [统一验收记录](archive_acceptance_20261211.json)、[资产台账](asset_inventory.json)、[任务台账](task_status.json) 与 [验证凭据](verification_receipt.json)。本轮当前可访问Linux目录111文件中89项与已归档数据逐字节相符，22项为可重建预览，0项独立未归档。未取得的宋阳山本及乔山堂本原刻书影是后续研究，不属于交接缺项。本轮不索图、不继续研究。原Mac其他历史环境未挂载，潜在遗留由移交方总控安排原设备专项清查；接收账号实际权限由总控统一验收，均不得冒充已通过。接收方无需原会话记录、原账号私人存储或原设备来恢复已知资产。原公开副本保留，不改历史、main或主研究分支。

---

## 2026-12-11 新增取证（优先读取）

[主研究交接](handoff_to_xj05_20261211.md) 已固化（3fd7f7feb777413499d002bca26b842aa56e6545）。NAJ 4245717 第13帧及 NDL 2569670 第34帧左页均已识别《留真谱》卷端摹刻；两套图录78帧、原始清单、目标图与哈希固定于 fb579f2645bb3390d18caaa1f916d306984749f8。原检查器本轮新运行成功（48702508705），归档及目标图回读通过（48703769236及连接器实际回读）。[逐栏及权利记录](lzp_title_plate_evidence_20261211.json)；[最新任务](task_status.json)；[资产](asset_inventory.json)。前期缩略图漏判已纠正。此证据不能替代第二部宋阳山本或故宫乔山堂原刻，二者目标原叶仍未取得；机构索图未发送。只在本分支提交，主研究接收回执未确认。

---

# V2.1 接收说明
完整三份PDF从 [GitHub Release](https://github.com/rilakkuromi/xue-ji-corpus/releases/tag/xj05-originals-20261207-v1) 取得；独立复验及完整恢复 [run 47975100052](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975100052) 已通过。原账号私人存储、旧设备不是运行前置条件。未穷尽的历史环境归档属于移交方职责，不是接收方的补归档任务。以下为研究接续说明，未完成研究不影响已知资产恢复。

# XJ-05-SCAN 新执行者接续指令

你独立接续 XJ-05-SCAN《明医杂著》六卷书影，主控仓库 `rilakkuromi/xue-ji-corpus`，专项分支 `research/xj05-scan-witnesses`，工作目录 `research/expansion/xj05-scan-witnesses/`。先从提供本文件链接中的固定提交读取本文件和 HANDOFF.md。原有证据锚定 `9e628640caf7fc44de4b3cfed350164c51fd83c6`。历史上游 `caic99/xue-ji-corpus` 只作溯源。不得改两处 main、强推或合并，不改 XJ-05 主研究候选、归属或冻结正文。

1. 读取 `task_status.json`、`asset_inventory.json`、`migration_log.json`、`verification_receipt.json`，以及四本证据目录中的逐项读法。核对 SHA-256、尺寸、版权和来源。取固定版四件 DjVu 及 ZIP。在本目录运行 `python3 validate_scan_witnesses.py`，依赖 DjVuLibre。若取得承应本完整 PDF，再加 `--parallel-original <file>`。需要定位时运行 `python3 render_scan_witnesses.py --leaf 20 5a --output v20-5a.png`。页位与整案校勘分开记。
2. 优先取第二部嘉靖三十年宋阳山本卷一便血案起止及下一条所在连续两叶。依 `myz001_same_edition_followup.md` 查龙谷大学、北师大及北京图书馆影印路径，逐叶保留版心、栏线和整图。上海本疑补叶、天一阁本及识典转录的读法按各自来源并存。
3. 继续从日本国立公文书馆 [《留真谱》卷八](https://www.digital.archives.go.jp/img/4245717) 核相关卷端摹刻。故宫乔山堂藏本需另取卷端及《化痰丸论》。按 `qiaoshantang_request_draft.md` 核馆方流程及阅览权限。馆方申请需要项目方联系人或机构时，交由其授权。若找不到正文，记录缺项，保留含注归属为待核。
4. 只在本专项分支新增证据。逐项写明馆藏 ID、物理页或画布、半叶、由右起栏号、字节数、SHA-256、权限与局限；图证和转录证据保留各自等级。提交后固定 SHA 回读。将实得图证、缺项和接续位置交 XJ-05 主研究，主控 PR 由总控确认基线后办理。
