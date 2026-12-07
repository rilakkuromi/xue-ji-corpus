# XJ-VR｜薛己八书白话译解：研发资产交接（2026-12-07）

XJ-VR 为本次采用的专项编号，尚待总控统一编号。主控仓库 `rilakkuromi/xue-ji-corpus`，专项分支 `research/vernacular-pilot-24`，目录 `research/vernacular_reading/`。历史上游 caic99/xue-ji-corpus 只作来源及历史参考。

## 1. 目标与范围
对固定160案（八书各20案）建立可追溯白话译解。逐案核对漏误译、人物与发言归属、否定、病程、转归、方名和数量。含混读法保留并列待核；保留固定简体稿、书影列文、原文字符跨度及对齐证据。不得将历史案转化为现代诊断、处方或剂量，不改原文、书影、标注及检索准入。模型复审不等于专家审定。范围不等于全库1532案。

## 2. 已完成及来源
| 成果 | 实际固定版本 | 状态 |
|---|---|---|
| 首批至153案初稿 | `921cf2922a5ebe668c4bf03b823c18818cb3efc8` | 保留历史 |
| 153案复审与新增H3 P012、P023（155案） | [7bf2d34fcafc6655a095ae1439af2fb98f9d546c](https://github.com/rilakkuromi/xue-ji-corpus/blob/7bf2d34fcafc6655a095ae1439af2fb98f9d546c/research/vernacular_reading/README.md) | 12案实质修订、141案未改、2案新增；CI成功 |
| 最后5案与160案入库 | [0b6208d000c0ef2823456a970f60b14782183dfa](https://github.com/rilakkuromi/xue-ji-corpus/blob/0b6208d000c0ef2823456a970f60b14782183dfa/research/vernacular_reading/README.md) | 历史上游 main 已合入；本次原样快进承接到主控研究分支 |
| 历史 PR #5 | [PR #5](https://github.com/caic99/xue-ji-corpus/pull/5) | 2026-12-02 已合并，保留原链接与历史 |
| 主控 main | `3266f7ba3bbf01806b44e01f7cfe415b03f8da2a` | 未收录白话目录；不得自行同步或合并 |

历史160案提交的两个父提交为 `4ec7c92b2f0f199022bb1903572d816409546298`（正式简体基线）和 `7bf2d34fcafc6655a095ae1439af2fb98f9d546c`（既有155案白话）。主控仓库已可按SHA直接读取整个提交，本次仅以非强制快进更新专项分支，未复制相同文件、未覆盖 main、未新建或修改历史PR。承接提交包含原有共享证据基线，作为分支历史而非对主控main的全量同步。最后五案是 KCLY H2 P012、H5 P011、H6 P013、H6 P015、H6 P018；H3 P023“小柴胡汤”已还原“小柴胡”。不重做。

本轮实际从主控固定提交回读15批 JSONL：160条、160个唯一案号、固定名册无遗漏和越界；八书各20案；160个 source_blob 与该提交树一致，直接登记的书影/对齐/次见证路径均存在。141案 no_change、12案 revised、7案 new_translation。全部 model_draft_pending_expert、clinical_use_eligible=false；3案 NKZY V1 P020/P021/P023 仍默认隔离。19件译解文件以 UTF-8 字节计算 SHA-256，另登记原 Git blob 与大小。见 assets.json、case_sources.json、validation.json。

## 3. 资产、证据及访问
- 15批译解、README、两份复审报告、书影追溯说明共19件历史文本资产；[assets.json](assets.json) 登记哈希、路径、来源、许可访问方式。
- [case_sources.json](case_sources.json) 为160案的来源、批次、简体稿blob、已登记直接证据路径及状态索引；未直接列证据字段的案以简体稿自身的书影链接及 scan_traceability_153_v1.md 追溯。7案BYCY共享CADAL DjVu复核JSON，LYJY P094另有IIIF见证。原始书影存取通过固定 [scan_images/manifest.jsonl](https://github.com/rilakkuromi/xue-ji-corpus/blob/0b6208d000c0ef2823456a970f60b14782183dfa/research/scan_images/manifest.jsonl)，原始材料的馆方条款、实际PDF/DjVu字节、原件哈希和受控存储由书影专项负责，本轮未逐个下载或重新验证原始二进制。沿用 LICENSE-CODE、LICENSE-DATA、NOTICE，不因科研用途自行推定传播授权。
- 专家HTML由 [XJ-ER HANDOFF](https://github.com/rilakkuromi/xue-ji-corpus/blob/a52b94bbc1aa9678e1a96e735a6efb3423faa017/research/expert-review/HANDOFF.md) 承接：其登记20/24案技术交付，4案未发布；固定白话版本921cf292，简体668cdc7e，书影7fa20ae6，真实专家反馈未核实。本专项不覆盖已发版或重复迁移受控HTML。
- 本对话还做过首轮只读检索验证（独立于白话），固定0fa5255b6dd00c8305a449b56b598fdf5495f98c；已将本地原始ZIP逐字节迁入主控独立检索分支固定提交 3116f6185bba741c0a7ff7f7a5d7041731370d23，远端回读Git blob与本地一致。见 [检索专项HANDOFF](https://github.com/rilakkuromi/xue-ji-corpus/blob/3116f6185bba741c0a7ff7f7a5d7041731370d23/research/retrieval_smoke_v1/HANDOFF.md) 和 [原ZIP](https://github.com/rilakkuromi/xue-ji-corpus/blob/3116f6185bba741c0a7ff7f7a5d7041731370d23/research/retrieval_smoke_v1/xueji_retrieval_v1.zip)，完整四文件SHA-256和复跑结果见其assets.json、validation.json；不把旧冒烟测试误称临床检索或混入160案译解。
- 当前容器可访问 /mnt/data，未发现本专项独立本地Git工作树；GitHub DNS 失败。无法读取个人电脑、其他Work/Codex临时目录及完整历史对话，未知未push提交与未归档文件明确列为无法核实。新发现资产先按SHA-256、来源、权限去重。

## 4. 待办
见 [tasks.json](tasks.json)。白话固定范围已160/160，不再补译；专家人工审定0案可核实，待反馈。保留逐案 translation_uncertainties、source_pending，优先处理影响人物、时序、否定、病程、方名、数量的疑点。历史 README 的4ec7c92基线文字与链接指向 eaacf3b 不一致，作为历史文档瑕疵登记，真实固定承接以本交接和逐案blob为准；未修改历史数据。旧 review_153_v1.md 与最后批复读说明按原样保存。总控负责主控main与历史基线差异及后续PR；不得自行把共享源码覆盖。历史CI（155案与160案）已确认 success；本次交接提交的CI另行读取，不能以历史成功代替。

## 5. 研究决策
保留原始源稿commit而非仅引用移动main；源稿变更重新逐案核对。原29案fork来源已完成blob一致性确认。不得把尚未执行建议写为实治、把患者自述写为医家判断、把安/渐愈/稍愈等统一为痊愈、把历史方名和计量擅自现代化；疑点不强解。对“善饮”等保守译法待专家核定，不视为最终词义。检索闸门独立于白话或专家审阅，未获准时不得输出临床相关案。

## 6. 新 Agent 接续 Prompt
接续 XJ-VR｜薛己八书白话译解（本次交接编号，非全项目原有统一编号）。唯一主控仓库 rilakkuromi/xue-ji-corpus；分支 research/vernacular-pilot-24。先读取该分支最新可核实提交的 research/vernacular_reading/HANDOFF.md、assets.json、case_sources.json、tasks.json、migration.json、validation.json、verify_handoff.py，再读取 README.md、review_153_v1.md、review_final_5_v1.md、scan_traceability_153_v1.md。以固定历史160案承接提交 0b6208d000c0ef2823456a970f60b14782183dfa 为译解与证据基线，保留此前155案 7bf2d34fcafc6655a095ae1439af2fb98f9d546c 的历史；勿把历史 caic99 作为默认写入目标。先实际运行 python3 research/vernacular_reading/verify_handoff.py（需要包含固定提交的本地 Git），核对15批160案、160唯一案号、固定名册集合、逐案源稿blob、19件文件哈希、直接证据路径、3案隔离、所有 clinical_use_eligible=false；检查最新CI。不要重译已有160案，不改原文、书影、标注、检索准入，不自行合并/同步/覆盖main。先由总控核实主控main与固定基线的差异，然后决定白话PR与源稿承接。待专家反馈时按案号、批次、源稿和译文版本核对反馈、留存原始意见，新增修订记录，不覆盖已发HTML或擅自宣称专家通过。协同 XJ-ER 的固定交接 a52b94bbc1aa9678e1a96e735a6efb3423faa017；另见本对话首轮检索资产的独立登记。明确历史剂量和古籍理论非现代临床建议。下一步只处理尚未核实的源证据、专家待核项、反馈及总控基线确认；不得盲目扩充范围。每轮记录实际验证、未执行检查、阻塞及四行交接（完成/保存/验证/下一步）。

## 7. 验证及边界
`python3 research/vernacular_reading/verify_handoff.py` 用固定 Git 对象进行文件SHA-256、blob、集合、状态检查。当前容器无本地Git仓库，未执行该脚本对完整仓库的检查；本轮已由GitHub连接器实际回读进行上述结构校验，记录在 validation.json。主控分支提交后再核对头与变更范围。不得将未执行的本地检查或原始影像校勘冒称通过。
