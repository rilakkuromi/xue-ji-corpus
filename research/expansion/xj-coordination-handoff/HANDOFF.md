# XJ 总控｜书目查漏与任务分工：V2.0交接
日期 2026-12-07。此为协调专项，不代替各XJ或KE Agent，也不是主控main迁移的授权。
唯一主控 https://github.com/rilakkuromi/xue-ji-corpus 。历史上游 caic99 只读。独立分支 research/xj-coordination-handoff-v2；目录 research/expansion/xj-coordination-handoff/；起点为已存在于主控的历史调查提交 0b6208d000c0ef2823456a970f60b14782183dfa。新主控main观察为3266f7ba3bbf01806b44e01f7cfe415b03f8da2a，尚未同步，禁止擅自合并/重置/强推。未创建PR。
## 阅读顺序
1. RESEARCH_BASELINE.md：原调查、八书数据和书影统计、四库卷次、版本争议、可定位候选案例、重出及缺口。历史馆藏线索尚需独立复核。研究仅历史文献，不是已临床验证系统。
2. AGENT_PROTOCOL.md：统一规范、10个专项独立接续范围、SCAN/AUX接口、依赖和分阶段验收；V2.0仓库规则覆盖旧Prompt。
3. ASSETS.json：历史基线、13个XJ远端分支固定SHA、目录与HANDOFF入口；文件树存在不证明资产验收，专项二进制权利/大小/hash须查所属台账。
4. TASKS.json：任务范围、状态、依赖、下一步；XJ-08/09/10未见对应分支，不等于未启动。XJ-08独立审计；XJ-09先71对及转引，再增量；XJ-10轻量接口先行、首批成果后验收。
5. MIGRATION.json：双仓库差异、历史PR及新主控同SHA承接情况、阻碍。查新分支实际HEAD及本目录回读验证报告；提交SHA以GitHub实际返回为准。
## 已完成与未完成
初始调查只读书目查漏，实际读取旧仓库基线及Kanripo样本；初始调查未下载或保存独立二进制、建立分支或PR。此轮重建并固化研究结论及任务Prompt，保留原证据线索，不擅自提升置信级别。远端检查了历史仓库1分支11PR、新主控57分支0PR、13条XJ分支的实际文件树（观察时点）。历史PR7–11为Draft，其head同SHA已在主控对应研究分支；历史PR1–6已合并在旧main，旧main SHA已存在主控研究分支。未逐个核验PR历史审阅内容，后续所属专项处理。
未解决：本地工作区、未提交/未推送文件、失效临时资产无法访问；原报告内部网络引用无法完整恢复，原始影像/目录需XJ-01复核；无法根据分支文件数确认研究进度；新主控main基线需项目总控核验；无新书目检索、无本地全库Python或专家验收。禁止将本轮索引视作专项资产全量迁移完成。若另有前期记录或本地文件，按实际SHA/文件登记，不推定不存在。
## 新Agent接续研发Prompt（独立可用）
你接续XJ总控｜书目查漏与任务分工。以rilakkuromi/xue-ji-corpus为唯一主控，先读取research/xj-coordination-handoff-v2分支最新有效SHA下research/expansion/xj-coordination-handoff/HANDOFF.md及同目录RESEARCH_BASELINE.md、AGENT_PROTOCOL.md、ASSETS.json、TASKS.json、MIGRATION.json和验证记录。对固定SHA回读文件，核验分支与PR状态、已交付专项的HANDOFF及资产哈希，先查找是否已有XJ-08/09/10承接分支，不重做已交付材料。优先协调主控基线问题给项目总控，督促未核实专项启动/交接，核对01–07及辅助线的待办与来源权限，更新本协调目录台账。不要代做其他专项全文，不修改main、不强推、不关历史PR、未确认基线不新建PR；新增研究只写本独立分支。每轮实际验证、固定提交回读，记录无法执行项，收尾四行完成/保存/验证/下一步。移交验收后按既有研究待办继续，不由接收方补做原设备归档。

## 2026-12-07 移交验收补记
唯一接管入口由项目总控的PROJECT_HANDOFF.md及专项注册表索引本文件。所有接续规则与研究待办已在同目录持久化，无须额外人工转发。初始调查成果系研究摘要、源文定位、版本线索、分工和规范，无独立下载件记录；当前执行环境 /mnt/data 空，无可见Git工作区，原设备不可访问。原设备的全局清点由现有项目总控及对应执行方处理，不视作已完成。未取得的原书影像及历史目录核验为后续研究缺口，不要求当前继续研究。ASSETS.json记录本轮最新专项分支观察；其研究资产的逐件验收仍由所属专项负责。历史CI run 47771716357 的Publication metadata boundary失败，已定位为本专项新增文本中的非研究元数据，前六项实质检查通过；不修改检查器。最新验收证据见TRANSFER_ACCEPTANCE.json（若已生成），原VALIDATION.json是历史固定版验证，不覆盖其历史事实。

## 专项注册与验收入口
SPECIALIST_ENTRY_REGISTER.json：本轮实际读取13条主研究/验证/辅助分支的固定HANDOFF入口，另外登记XJ-05及XJ-07两条原件归档分支的实际文件树。此前ASSETS.json内13条索引为历史观察，不应当替代本登记表；归档原件的权限、字节、哈希及完整性由所属专项实际验证。接管总控应从项目级注册表进入本目录并读取此登记表、TASKS.json及TRANSFER_ACCEPTANCE.json；所有研究接续指令在AGENT_PROTOCOL.md内。当前阶段不执行登记的未完成学术研究。
