# XJ-07｜外科医籍扩充：主控迁移与研发交接 V2.0
日期 2026-12-07。主控 rilakkuromi/xue-ji-corpus；研究分支 research/xj07-surgery-expansion。原研究固定提交 5c58700aeb9204473bf344d1079eacf4eba6a9ac，本目录当前交接提交由Git读取。历史B03a HANDOFF保留于原固定提交，不覆盖研究检查点。

## 范围与验收
外科心法七卷、外科精要薛氏校注本三卷、外科经验方一卷；外科精义仅传承对照。建立可核查的古籍原文、候选边界、叙述责任、版本异文、跨书重出、简体及白话研究数据；独立专家审定后方可纳入核心。AUX负责底本取得、书影定位、原件与工程验证；主线负责逐字校勘、归属和病例裁定。所有新增候选仍待审核。不得修改main、降低校验标准或强制合并；历史PR保留。

## 已完成成果
- B01：三书书目、卷74 22候选（19+3），122行级证据，1532核心医案/5361来源，33704组比较，12组模型复核、10组强候选。读 REPORT.md、REPORT_B01_R.md、case_candidates.jsonl、case_line_spans.jsonl、repeat_search_b01r.json、repeat_pair_review_b01r.jsonl。非独立亲诊计数。
- B02a：22释读草稿、10电子异文、8责任子单元；见 REPORT_B02a.md、readings_b02a.jsonl、role_subunits_b02a.jsonl、electronic_variants_b02a.jsonl。正规化字符等价不代表书影或专家审定。
- B02b：承应本22案半叶定位、13图；见 scan_collation_b02b.jsonl、aux_source_receipt_b02b.jsonl。B02c前10案独立逐列转录（51列，47差异，第二读者0）；见 ncl_column_transcriptions_b02c.jsonl、ncl_wyg_character_diff_b02c.jsonl；余011–022。
- B03a：NAJ 578379《外科经验方》27页，52半叶段落级索引，16候选（第26页15，第24页1）。1明确第一人称，13连续省略主语，1旧验，1方士/第三方。多人共结局、家族病史不重复计数；固定笈成电子HTML blob 5edbaa8817841c99be226e4325f4e1de403d9148。见 REPORT_B03a_NAJ.md 与 naj_wkjyf_*_b03a.*。未完成16候选逐字及重出、全卷字符级筛查。
- B04a：先前两份外科心法合并PDF已收到，94+101页，字节数相符，主线无法独立复算；馆方卷一至三 2左–30右、30左–55左、56左–92左；卷四至七 2左–23右、23左–46左、47左–65左、66左–100右。卷七前六卷附方，古籍原叶连续性未核。AUX已登记七段原件三包，未验证新接手账号的读取。原始书影入口与哈希见资产台账。
- AUX最新 ca21e9c2b73003b60fb5ec86285ccb994c26b62a，嘉靖05933 LOC/WDL两PDF 12+37页，共48不同扫描（1重合）；22候选12首尾初定位、2仅止点、8待定位。NAJ578377仅96–109页。详见 [AUX交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/ca21e9c2b73003b60fb5ec86285ccb994c26b62a/research/expansion/xj07-aux-source-infrastructure/HANDOFF.md) / [资产](https://github.com/rilakkuromi/xue-ji-corpus/blob/ca21e9c2b73003b60fb5ec86285ccb994c26b62a/research/expansion/xj07-aux-source-infrastructure/ASSET_REGISTER.json) / [任务](https://github.com/rilakkuromi/xue-ji-corpus/blob/ca21e9c2b73003b60fb5ec86285ccb994c26b62a/research/expansion/xj07-aux-source-infrastructure/TASK_STATUS.json) / [迁移](https://github.com/rilakkuromi/xue-ji-corpus/blob/ca21e9c2b73003b60fb5ec86285ccb994c26b62a/research/expansion/xj07-aux-source-infrastructure/MIGRATION_LOG.json)。本轮仅交叉登记，不重复复制或声称接收全部原字节。

## 仓库与校验
历史 caic99 PR [#10](https://github.com/caic99/xue-ji-corpus/pull/10) 主线、[#11](https://github.com/caic99/xue-ji-corpus/pull/11) AUX，均开放Draft未合并；头已在主控独立分支。两main无本专项目录；主控main 3266f7ba3bbf01806b44e01f7cfe415b03f8da2a，与原历史main 0b6208d000c0ef2823456a970f60b14782183dfa 基线涉及共享历史，比较结果截断300条，交总控，不改共享路径。主线旧版本相对历史main仅32专项文件、7提交；见 ASSET_REGISTER.json逐路径大小和Git blob，部分历史SHA-256由AUX记录。当前实读并JSONL解析五份：22候选、10转录记录、47异文、16候选、52半叶。历史主线CI run 47296768650 对 5c58700aeb9204473bf344d1079eacf4eba6a9ac 成功；AUX新头CI run 47770874558 查询时运行中。新提交正式CI需回读；本轮未运行Python全量/专项程序、未复算原件SHA。旧验证命令见 checkpoint.json 与 AUX交接（固定KR3e0070_074.txt）。原电子底本集合权利登记见 RIGHTS_B01_R.md；具体例外与书影权限分别核验，不公开复制受限原件。

## 未完成、重要决策与依赖
先恢复NAJ 24–27页实际图像可读及SHA，再B03b、B02d、B04b，嘉靖定位并行由AUX负责。候选不等于独立亲诊；作者、引述、附方、旧验与群案结局独立标识，电子底本不能代替原图。所有新增候选专家0。此前原件读取权限失败、图像不可用、Work未接续、旧DNS与校验问题应在接手端实测。未能访问其他设备旧工作树、全量历史对话及过期工件；不得推断没有未提交成果。完整状态见 TASK_STATUS.json。原件索引交接不等于新账号可取件，总控需协调访问；独立执行验证后更新台账。

## 新 Agent 接续
[独立接续指令](RESUME_PROMPT.md)。按 ASSET_REGISTER.json 和 MIGRATION_LOG.json 恢复旧版本并核对最新head。先验证再推进，不重复已交付批次。当前四行：完成主线研究检查点及AUX固定交接登记；保存于本专项分支；五份JSONL解析与历史CI核对；下一轮恢复24–27页实际书影并复核旧工作树及新提交CI。
