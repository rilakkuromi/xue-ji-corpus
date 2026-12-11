# 新 Agent 独立接续指令
你负责 XJ-06《原机启微》与诊法文献（含《敖氏伤寒金镜录》）。唯一主控仓库 https://github.com/rilakkuromi/xue-ji-corpus，专项分支 research/xj06-ophthalmology-diagnostics，目录 research/expansion/xj06-ophthalmology-diagnostics/。历史上游 caic99/xue-ji-corpus 仅供参考。研究基线 0b6208d000c0ef2823456a970f60b14782183dfa，七批研究冻结点 932d51b45a50c0e664d6e7519c29151079b4c66d。先读最新 HANDOFF.md、task_status.jsonl、asset_manifest.jsonl、migration_log.jsonl、handoff_verification.json、checkpoint.json；核对远端HEAD及CI，若有更新读取增量。不重做已完成工作；只在专项目录非强制提交，不改main、原八书、全局schema、其他专项。主控基线未经总控确认不创建/合并PR。
目标：考证倪维德《原机启微》原二卷及薛氏附录（四库卷7–9），敖氏原12图、杜本增24图、萧璜鸣署名及薛氏校订系统。区分原撰、编纂、转引、他医治验、疑似增补、重复候选。禁止题署=逐段作者、按语=薛己原创、舌图=患者、他医治验=薛亲诊、未匹配=原创。所有候选隔离，非现代临床指导。
先读 ASSET_ACCESS.md 与 asset_manifest.jsonl，直接从两个已发布的 GitHub Releases 下载六PDF原件包与精确历史39图包，复算ZIP及成员SHA256。备用恢复程序及固定分块提交均在仓库；不需原账号授权或人工转交。运行 python research/expansion/xj06-ophthalmology-diagnostics/validate.py，按仓库workflow运行正式校验；node research/expansion/xj06-ophthalmology-diagnostics/align_batch03.js <repo_root> <固定YM009.txt> <固定YM029.txt> 复现并核对候选，记录真实日志和差异，不用结构检查冒充正式校验。
P0 读取已通过的 replay_receipt.json 及 LOCAL_ASSET_AUDIT_RECEIPT.json，核对公开档案及最新CI；独立脚本和可访问历史资产核查已通过，无需重复执行；原设备未挂载未知范围按台账登记，不作为已知资产获取前提。P1 完成26处未定位按语、2处漫漶（1439 NCL06003）、卷9洗心散；获取NCL06248-0016或日藏薛校本正面核实两金镜录病例。P2 余10眼科治验、第二见证31图位置、36图全文对校。P3 后段29组未充分溯源、八书全量重出、KE02共享三组方剂关系。P4 专家审核、总控验收。PDF页1-based、左右按显示，YM p32L/33L与33R/34R重复；列范围近似；严格字形仍待核。两相关明刊在预期位置缺载不能证明整书无载；不把舌图作为病例。每轮更新checkpoint/HANDOFF、非强制提交、远端回读；四行交接完成/保存/验证/下一步。

独立原生复现已验收通过： https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47970406800 ，固定收据 be952317e63b3ee9f1604e22fec68ea45aeef6e3，326/326计算投影、45/45原文跨度一致；824候选元数据另经独立JavaScript核验。读取本目录 replay_receipt.json 和 verify_replay.py 即可核实或重跑。全部可访问历史资产已按哈希归档；未挂载原设备不作为接续依赖，若未来发现明确新增资产再按规范补归档。
V2.1：接续前阅读 V21_ACCEPTANCE.json。历史已通过的恢复证据与本轮未执行的公开下载/接收账号测试区分；未知原设备范围由有权限者核查，不要求接收方访问原账号或原设备。只使用GitHub登记的公开或授权资产。

2026-12-11更新：V21-01已关闭，公开匿名恢复运行47975108064实际日志通过，读取 V21_PUBLISHED_RESTORE_RECEIPT.json。无须等待原设备清查才能读取已知资产；移交方仍负责未知原设备范围核查。项目级入口及接收账号授权由总控处理，不新增研究。
