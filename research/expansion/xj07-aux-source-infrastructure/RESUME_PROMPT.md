# XJ-07-AUX 接续指令

接手薛己模型外科医籍辅助专项。唯一主控仓库为 `rilakkuromi/xue-ji-corpus`，使用 `research/xj07-aux-source-infrastructure`。从本文件所在固定提交开始，旧辅助证据基线 `16995fd76d2c1a631d8077626b756e68658c6114`，主研究接口基线 `5c58700aeb9204473bf344d1079eacf4eba6a9ac`。先读同目录 HANDOFF.md、ASSET_REGISTER.json、TASK_STATUS.json、MIGRATION_LOG.json、JIAJING_05933.md 和两个 NAJ 交接文件。按 HANDOFF.md 的独立环境取件顺序，从固定 Git 对象、馆藏直链或授权的受控留存取回文件。馆方再生成件须留存自身哈希、页序与版本，精确历史原件须按台账原哈希核对。执行 `python3 research/expansion/xj07-aux-source-infrastructure/check_handoff.py --raw-dir /path/to/raw`，保留缺件、哈希和 CI 的实测结果。原始件不可访问时，记录资产 ID、已尝试的获取路径和最后位置。

先用已验哈希的 LOC/WDL 18718-002，补嘉靖本候选 001、011 的起点以及 015–022 的双端与跨半叶位置。从 PDF 实体页起算，R/L 表示右左半叶，各自从右数列。按 `jiajing_candidate_alignment.jsonl` 追加证据，保持嘉靖、承应及四库坐标独立；复核嘉靖卷界，异文和模糊字另记。原始馆藏图像按来源权限处理，复用已保存字节。作者、叙述者、案界争议与正式语料收录交 XJ-07 主线确认。保留历史 PR #10/#11，维护辅助分支的交接和机器台账，提交后逐文件回读；由总控确认基线后安排主控 PR，任何 main 均由总控管理。
