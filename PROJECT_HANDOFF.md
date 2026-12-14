# 薛己医案项目｜GitHub 独立接管入口

2026-12-14 · **CORE 全量资产已独立恢复；项目尚待剩余历史核查与最终签收**。唯一开发仓库 `rilakkuromi/xue-ji-corpus`；受控资产 `rilakkuromi/xue-ji-corpus-assets`；caic99/xue-ji-corpus 仅为历史引用。未合并专项分支；不得使用旧 main 作为最新研发数据。研究层不用于临床建议。

## 1. 从干净工作区接续

```sh
git clone https://github.com/rilakkuromi/xue-ji-corpus.git
cd xue-ji-corpus
git fetch origin --tags
# PR 尚未合并时，入口在独立交接分支：
git show origin/handoff/github-independent-acceptance-20261211:PROJECT_HANDOFF.md
git switch --detach ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3
git switch -c dev/my-task
python3 work/validate_complete_corpus.py
python3 work/audit_corpus.py
python3 work/check_retrieval_inheritance.py
python3 research/run_research_checks.py
python3 research/scan_images/check_archive.py
python3 -m pip install --no-deps opencc==1.4.2
python3 -m unittest discover -s research -p test_simplified_reading.py
```

当前 main 固定 `3266f7ba3bbf01806b44e01f7cfe415b03f8da2a`，CORE-160 相对其 ahead 108 / behind 0（GitHub compare 实读）。共享基线的正式升级候选已提交 [草稿 PR #2](https://github.com/rilakkuromi/xue-ji-corpus/pull/2)，尚未合并。详见 [基线评审与冲突清单](PROJECT_BASELINE_REVIEW.json)；本 PR 仅交接索引，不合并任何研究分支。专题开发从下表相应 SHA 建分支，PR 基线由总控确认，勿将整个专题历史自动合并。可使用 `git worktree add --detach ../specialty <SHA>` 隔离验证。

## 2. 专项与资产

[机器可读专项索引](PROJECT_SPECIALTIES.json) 包含当前 HEAD、辅助验证分支、命令、资产与剩余事项；[资产索引](PROJECT_ASSETS.json) 区分正式 Release、旧草稿别名、已恢复证据和待核共享原件。当前 HEAD 不等于已通过最终 CI；已验收固定快照、CI 通过 SHA、实际接收者权限分别登记。各固定入口优先于历史台账；接收者身份与权限均未验证。

| 专项 | 开发分支和当前固定入口 | 恢复证据 |
| --- | --- | --- |
| CORE-160 | [research/core-160-handoff-v2 @ ccfee0a6](https://github.com/rilakkuromi/xue-ji-corpus/blob/ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3/research/handoffs/core-160/HANDOFF.md) | Public source and data pinned; CI 47771187319 success; 10/10 historical raw sources; 1,169/1,169 vault objects, 12/12 original packages and 93-member checkpoint independently restored in 49303929070 |
| XJ-CTRL | [research/xj-coordination-handoff-v2 @ 71e15587](https://github.com/rilakkuromi/xue-ji-corpus/blob/71e155870776772ad272135edd2b966b5e57c489/research/expansion/xj-coordination-handoff/HANDOFF.md) | Coordination entry read |
| XJ-01 | [research/xj01-bibliography @ 96b6851d](https://github.com/rilakkuromi/xue-ji-corpus/blob/96b6851debd156dab6cb266c7281b78a0c067574/research/expansion/xj01-bibliography/HANDOFF.md) | Six packages plus process restore 48708294729; D/E exact formal release hash and nested scan 48785618309; unchanged publication checker PASS 48785244279; latest full CI 48809080534 and asset workflow 48809080635 success |
| XJ-02 | [research/xj02-pediatrics-minor @ c281bf68](https://github.com/rilakkuromi/xue-ji-corpus/blob/c281bf68f35d33b758424c758595ffe8fbb6db27/research/expansion/xj02-pediatrics-minor/HANDOFF.md) | Entry read; exact receiver access not tested |
| XJ-02-SCAN | [research/xj02-scan-witnesses @ 08cec298](https://github.com/rilakkuromi/xue-ji-corpus/blob/08cec29857f147bcff8aa2c1758b99314b9aeeae/research/expansion/xj02-scan-witnesses/HANDOFF.md) | Original specialty receipt plus XJ-01 E restore; no fresh receiver test |
| XJ-03 | [research/xj03-baoying-cuoyao @ 4a7f6072](https://github.com/rilakkuromi/xue-ji-corpus/blob/4a7f6072ec4acd5bae2021164eba470a141219d5/research/expansion/xj03-baoying-cuoyao/HANDOFF.md) | 16 originals recorded; release readback receipts |
| XJ-04 | [research/xj04-furen-liangfang @ 2a43d4c0](https://github.com/rilakkuromi/xue-ji-corpus/blob/2a43d4c0e6d3f0a9763737eca510461a3acd8ea2/research/expansion/xj04-furen-liangfang/HANDOFF.md) | 5/5 237028989 bytes; private run 48780160058 PASS; full CI 48782047978 success; no draft dependency |
| XJ-05 | [research/xj05-mingyi-zazhu @ f9ac6130](https://github.com/rilakkuromi/xue-ji-corpus/blob/f9ac61301a1fcc388b41a05571cf7c3d32a4dee6/research/expansion/xj05-mingyi-zazhu/HANDOFF.md) | Independent restore 47975100052 and 47975390498; latest SCAN index below |
| XJ-05-SCAN | [research/xj05-scan-witnesses @ 7ba65fb6](https://github.com/rilakkuromi/xue-ji-corpus/blob/7ba65fb63ad40ba3daa079ae5a1bff8bc924b5c5/research/expansion/xj05-scan-witnesses/HANDOFF.md) | 28/28 185049470 bytes independently downloaded, receipt 8675f016; 27 formal Release + 1 fixed Git ZIP; latest CI success |
| XJ-06 | [research/xj06-ophthalmology-diagnostics @ c9ecd665](https://github.com/rilakkuromi/xue-ji-corpus/blob/c9ecd665b62e59da6c8b1f7111671ec8eb3bb290/research/expansion/xj06-ophthalmology-diagnostics/HANDOFF.md) | Independent restore 47975108064; bounded Mac audit receipt |
| XJ-07 | [research/xj07-surgery-expansion @ 26b2cde3](https://github.com/rilakkuromi/xue-ji-corpus/blob/26b2cde3fc455ea38361068d98b44c9aa1fba802/research/expansion/xj07-surgery-expansion/HANDOFF.md) | Seven NAJ assets independent run 48701860255; 11 assets recoverable including one reproducible ZIP |
| XJ-07-AUX | [research/xj07-aux-source-infrastructure @ 243d8530](https://github.com/rilakkuromi/xue-ji-corpus/blob/243d85303b29e379a07dbca5b87e67a465e4a310/research/expansion/xj07-aux-source-infrastructure/HANDOFF.md) | Three public PDF readback and seven NAJ restore receipts |
| KE-CTRL | [research/ke-control-handoff-v2 @ 6d5019d0](https://github.com/rilakkuromi/xue-ji-corpus/blob/6d5019d0ecac65931891ac760107646873e953a0/knowledge_engineering/ke_control/HANDOFF.md) | Coordination entry read |
| KE-01 | [research/ke01-handoff-v2 @ 2ac52353](https://github.com/rilakkuromi/xue-ji-corpus/blob/2ac523534f67c0af0bdc34529017fa8c2f10191e/knowledge_engineering/ke01_symptom_semantics/HANDOFF.md) | 146/146 accepted at 5a6f6783; latest development CI 48699482860 success; older acceptance-branch publication failure is not the latest development CI. |
| KE-02 | [research/ke02-formula-knowledge @ 44028a88](https://github.com/rilakkuromi/xue-ji-corpus/blob/44028a88a155e072485df7bfe69a109d97e1e621/knowledge_engineering/ke02_formula_knowledge/HANDOFF.md) | Latest development CI 48704506230 success; acceptance manifest separately pinned |
| KE-03 | [research/ke03-materia-medica @ a3ec62a1](https://github.com/rilakkuromi/xue-ji-corpus/blob/a3ec62a1e1b896c2c4b6347fcdd4578b3eb3bbb8/knowledge_engineering/ke03_materia_medica/HANDOFF.md) | 4 PDFs preserved; v044 independent run 47315721591 PASS; new full CI 48783236674 success; scoped original-device audit |
| RETRIEVAL | [research/case-retrieval-v1 @ 3116f618](https://github.com/rilakkuromi/xue-ji-corpus/blob/3116f6185bba741c0a7ff7f7a5d7041731370d23/research/retrieval_smoke_v1/HANDOFF.md) | Original ZIP and four members SHA-256 checked; real repository historical smoke PASS, run 48784095605 |
| EXPERT | [research/expert-review-handoff @ a52b94bb](https://github.com/rilakkuromi/xue-ji-corpus/blob/a52b94bbc1aa9678e1a96e735a6efb3423faa017/research/expert-review/HANDOFF.md) | Both formal HTML files rebuilt with exact historical SHA-256 in 48808702756; external reviewer returns not verified |
| VERNACULAR | [research/vernacular-pilot-24 @ fbc559ed](https://github.com/rilakkuromi/xue-ji-corpus/blob/fbc559edb7e7879c520d9f160af63823fe0655d9/research/vernacular_reading/HANDOFF.md) | 19 fixed assets and 160 cases verified in 48808702756; full CI 48808240900 success |

XJ-08/09/10 未见对应开发分支，按 XJ-CTRL 待办登记，不将未开展研究作为既有资产缺失。所有其他历史分支保留，详见机器索引。

## 3. 核心风险与资产复用

- XJ-04 五份资产和 XJ-05-SCAN 28 个 ZIP 使用已通过独立恢复的正式入口；不重传、不使用草稿作必需恢复依赖。XJ-05-SCAN 27 件在正式私有 Release，一件在固定 Git 提交。两项收据见资产索引。
- KE-01 CADAL06040559 复用 XJ-01 E 包。另两份共享 PDF 以资产索引内 SHA-256 为唯一识别；已实际核查 80 个独立 Release 下载、232 个 Git 候选对象、2,070 个嵌套成员；后续四包精确哈希及 536 个嵌套成员复核成功（有重叠，不相加为唯一成员数）。当时两个目标 PDF 均无哈希命中，曾列为项目级缺口。CADAL06040559 在正式 E 包的 full 与 priority 两个内层 ZIP 中均命中同一 SHA-256，指定 full 为正式入口、priority 为别名，不重传。固定证据：[首轮收据](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/1dacf71f995f14f4f2904cbdf2d0e9536938f6a9/audit/PROJECT_SHARED_PDF_SEARCH_20261211.json) · [复核收据](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/5df903dbf627f065f7da1db6936de9a6b66bfc12/audit/PROJECT_SHARED_PDF_CHUNK_SEARCH_20261211.json)。两份 PDF 已由资产所有者重新提供，实际字节数及 SHA-256 与历史记录完全一致（[找回校验记录](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/55bfd80f719790bf31f2f48838022191962ad322/audit/PROJECT_SHARED_PDF_RECOVERED_20261211.json)）；此后两份原件均已进入[正式私有 Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/project-shared-pdfs-20261211-v1)，归档缺口已关闭。独立 [GitHub Actions](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48805898003) 用只读权限重新下载两份 PDF，逐份核对资产 ID、字节数、SHA-256、页数并实际渲染首页（1123 页和 74 页）；见[固定复验凭证](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/9d543c5b357a0d12c44c93ca5370a6e5f0c4c569/audit/PROJECT_SHARED_PDF_RELEASE_ACCEPTANCE_20261211.json)。真实接收者的取用授权和账号实测仍是独立签收项。
- CORE-160 旧受控资料库和历史 Git bundle 已通过全量恢复；原专家审核回传如有仍需核查；RETRIEVAL 已有固定原始 10 条测试 ZIP，EXPERT 有独立入口，不能据此宣称所有外部回传均已归档。
- XJ-04 原设备限定清查尚未完成；已核过的 XJ-05-SCAN、XJ-06、KE-03 等范围不重复。首轮正式附件 126 条（含草稿共 135 条、132 个顶层摘要组），真实顶层重复 3 组，草稿独有 6 组；历史分块及内层同哈希成员按正式入口复用。未访问的设备、离线备份、已删除材料不宣称已核。
- 受限资产只由获授权接收者从私有库取用；不公布原件、凭证或加密密钥。按 SHA-256 复用，历史包保留。

## 4. 工程验收

[实际干净 GitHub runner：48784095605](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48784095605)，两项 job 均 success，Git 2.56.1 / Python 3.11.18，工作流固定提交 5815e1813261d4c0bd5626e9938e6705ca566e70。

| 检查 | 真实输出与证据 |
| --- | --- |
| CORE 固定 ccfee0a6 | [job 149979802399](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48784095605/job/149979802399)：validate_complete_corpus.py，8 works、5361 records、0 errors、0 duplicate、8 warnings；audit_corpus.py 1532 cases；check_retrieval_inheritance.py PASS |
| 160 案书影 | 同一 job：check_archive.py，193 rows、160 complete cases、143 full-page images、5 crops |
| 历史检索 | [job 149979801888](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48784095605/job/149979801888)：固定 3116f618，原 ZIP 及四成员 SHA-256/CRC、py_compile、默认模式、历史模式、历史输出 cmp、真实仓库 --repo 历史模式均 PASS。原始 ZIP SHA-256 6d47febd9e0ab2985017bb6e96944501ba8ea722ad208872b8ecf37d649d4f92；真实仓库结果 SHA-256 2d50b731f983a54f4ac2bfd904f2d281cfce254b6ed5c300e31649b01f9bcfac |

[可复跑命令与固定 checkout](.github/workflows/project-clean-acceptance.yml)。本地当前容器 git ls-remote 因 DNS 无法解析 GitHub，未虚报本机成功；上列真实 runner 为全新工作区，但不是接收者本人账号。

XJ-01、KE-03 原失败分别是 48708439544、47970759887 的 publication metadata；修订仅涉及公开元数据，不更改研究数据或检查器。新全库 CI：[XJ-01 48783241768](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48783241768)、[KE-03 48783236674](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48783236674)、[XJ-04 48782047978](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48782047978)。本次读取：XJ-01、KE-03 与 XJ-04 三项最新全库 CI 均 success。三者均在独立 [48785244279](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48785244279) 运行未修改的 publication checker 并 success。各状态以固定 SHA、专项索引与实际日志为准，未完成不标通过。XJ-01 独立 asset verification 48783241986 曾在 pdfinfo 预检失败；已安装 Poppler 前置依赖，最新 [48809080635](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48809080635) 与全库 [48809080534](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48809080534) 均 success。其他专项全库 CI 及独立恢复 pin 分别列在专项索引。

## 5. 接收者签收（由实际接收者本人完成）

1. 接受两个仓库授权，使用自己的账号在新电脑克隆主控；按本页固定 CORE 和专项分支运行检查及 RETRIEVAL 原 ZIP 的 `--repo` 历史模式。
2. 使用自己的 gh 登录（gh auth status），下载下面两件，按实际字节 SHA-256 验证：

   ```sh
   gh release download xj04-exact-support-20261211-v1 --repo rilakkuromi/xue-ji-corpus-assets --pattern xj04-cadal-originals.zip
   gh release download xj05-scan-exact-derivatives-20261211-v1 --repo rilakkuromi/xue-ji-corpus-assets --pattern cadal-exact-derivatives-01.zip
   shasum -a 256 xj04-cadal-originals.zip cadal-exact-derivatives-01.zip
   ```

   预期分别为 b8f410a026d330fab94d8b51638a002b7cc31fa42bc1bfdbc94f2776f311bf60、0e9e868aa59a1d847ed1a1e636763e28bb43699fc2ea0c2052f4088e804cebe8。Linux 可用 sha256sum。
3. 从正确开发基线新建个人验证分支，在主控仓库试提非合并 PR，提交 SHA、命令和日志作为签收；不得借用发送方账号。总控待真实接收者权限与实测、缺口处理、基线确认后更新本页为最终签收。


原设备余项以 PROJECT_ASSETS.json 的 historical_asset_followup 最新验收为准：CORE 8个历史缺口均关闭，原受控库全部1,169个对象已恢复；仅历史Git提交线索、XJ-04限定清查和真实专家回传（如有）仍需核查。两份共享 PDF 归档已关闭，仅余接收方取用授权与实测。不得以历史哈希记录代替文件字节。

**当前判定：核心开发可在固定 CORE 基线和真实 GitHub runner 复现；不等于全量资产或接收者账号签收。** 本 PR 仅根入口、索引、只读检查工作流和 README，不改变 main，也不合并研究分支。原始设备与权限缺口按项目级处理，不要求专项重复上传已验收文件。

## 6. 2026-12-11 总控补验及剩余边界

- [历史资产首轮字节审计](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48808385783) 针对28项历史SHA-256，实际93个Release下载、249个Git候选对象、2070个嵌套成员；四个分块例外在 [48814446187](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48814446187) 中按整包哈希复核成功，补扫536个嵌套成员，无额外命中。审计限定于正式Release、分支及tag尖端候选对象，不代表全历史或原设备已清查。
- 上一轮CORE原始底本10份中，三份由KE-02固定Git原件复用；两份从已登记来源精确恢复、归档至 [私有正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/core-160-exact-sources-20261211-v1)，共21,061,724字节，独立只读 [48814593886](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48814593886) 下载验收通过。当时三份已登记来源HTTP 429，另两份未确认远端原字节；以下新补验已关闭其中四份；全部逐项状态和固定证据在 PROJECT_ASSETS.json。旧受控库仍须源端逐项比对，而非重复归档全部缓存或以重建替代独有原件。
- [独立复验48808702756](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48808702756)：两批正式专家审核HTML精确重建、19件白话历史文本及160案、19个专项固定提交可读，三项job均success。真实专家意见、回收记录和历史辅助原件不因HTML重建而自动通过。剩余4案尚未交付属于未来研究，不在本轮补做。
- 白话完整CI [48808240900](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48808240900) success，164项研究测试及3项简体测试通过；946个文本公开元数据检查零命中。只修改交接文档，不改原文、译文及检查器。
- [基线干跑48814666589](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48814666589) 针对CORE与18个专项及根交接分支分别进行merge-tree检查（非累积合并）；RETRIEVAL有21个公共路径冲突，其余检查无冲突。历史检索保持固定版本；仅考虑专属目录的路径级迁移。草稿 [PR #2](https://github.com/rilakkuromi/xue-ji-corpus/pull/2) 提议CORE作为共享基线，PR #1仍为交接索引。正式主分支升级及逐项集成需审核批准，不得自动合并。
- 接收者使用自己的授权身份，还须下载两份已验收共享PDF并校验 PROJECT_ASSETS.json 中的 SHA-256；实际账号授权和签收不能由发送方代替。

补验最终追加：

- [专家历史交接原件](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/1341e679d968855986c11942f67eadc5bd90b255/EXPERT/legacy/lizhai_expert_review_10_handoff.md) 7,231字节，原始SHA-256及Git blob均匹配，固定提交回读通过。[来源恢复凭证](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/08076052c0b2c24ce637f9ca4f68eecdc13932b6/audit/PROJECT_EXPERT_LEGACY_RECOVERY_20261211.json) 同时登记当时六份辅助原件无授权原字节读取路径（后续五份已按精确SHA-256恢复），不推断已删除；历史原件不等于真实专家回传。两份正式HTML仍按固定输入精确重建，不重复上传。
- [检索专属目录集成干跑](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48815666554) success：在一次性CORE检出区仅暂存 research/retrieval_smoke_v1/ 的6件文件，未改任何共享路径；原始ZIP校验、历史输出cmp、实际CORE仓库历史检索输出摘要 2d50b731f983a54f4ac2bfd904f2d281cfce254b6ed5c300e31649b01f9bcfac 均通过。另实际核验历史专家pilot JSONL精确SHA-256。21个公共路径冲突已有可复现的路径级解决方案，但未实际合并，原始专项历史保留。
- 源端余项以 PROJECT_ASSETS.json 的 historical_asset_followup 逐项验收：上一轮28个已知目标中10项已证实远端精确字节或可精确复建；最新补验见下。受控库1,169个唯一对象/1,293条登记的完整逐对象恢复仍未验收，不把28目标的检查结果外推至整库。XJ-04 原设备限定清查及真实专家回传如有亦待源端核实。无已确认收到的专家意见文件，不虚构回传缺失。接收者只负责自己的账号验收，不承担源端归档。

## 7. 最新源端归档补验（优先于此前中间状态）

- 上一轮总交接固定提交 924137ae3c29faef5277d5be589cfd5e4b15192b 的 [CI 48816022816](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48816022816) 已完成并成功。
- CORE 四份历史原件（疠疡机要国图、外科枢要国图、正体类要国图、正体类要早稻田）合计109,568,726字节，正式[私有Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/core-160-exact-sources-followup-20261211-v1) 与[独立下载验收](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48816550238)均通过。原始字节数、SHA-256与历史清单完全一致；CORE历史底本9/10已证实，只剩wyg-0763.djvu，原件来源仍无可靠记录。
- 专家审核五份历史HTML/脚本从获授权可读源文本按原始SHA-256精确恢复，已保存私有Git固定版本并重新读取校验。见[归档凭证](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/f49d70f8cfde34b6afaee6fdb15264534ad16895/audit/PROJECT_EXPERT_AUX_EXACT_RECOVERY_20261211.json)。2026-12-14 补存[历史装配ZIP原件](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/197720f9c47f9cdfc350a3c79cdc60bb7e7dc2b3/EXPERT/legacy/lizhai_expert_review_24_assembly_handoff.zip)至私有Git，远端重新下载后核对34,334字节、原始SHA-256及包内5项CRC均通过，见[固定复验凭证](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/44391705b44ae00d8c26bb2ef1ce277cf0575c3c/audit/PROJECT_EXPERT_ASSEMBLY_ACCEPTANCE_20261214.json)。原登记专家历史资产11/11已验（其中两份正式HTML为精确复建）；装配包不是专家回传，真实回传仍待源端确认。
- [全可达Git历史审计48817139083](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/48817139083) 与[固定凭证](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/efd8d41fd3a8388e6236cc08613a6975139ef3d9/audit/PROJECT_REMAINING_HISTORICAL_GIT_SEARCH_20261211.json)：对主控和私有仓库共3,520个可达blob的大小或目标文件名进行筛选、4个候选计算SHA-256，剩余9个目标无命中；结合之前正式Release与内层档案审计，缩小源端待找回范围，不能外推为原设备确已遗失或所有历史对象均已排除。
- 已定位历史70案书影检查点xueji_scan_archive_checkpoint.zip（137,458,240字节）的受控文件记录；当前未取得原ZIP字节及整包SHA-256。最终160案书影已经独立验收，不重做；历史检查点中独有构建和恢复记录仍待源端成员级比对。
- 截至2026-12-14，28项历史哈希目标20项通过、8项未确认。其余为一份DjVu、三个旧ZIP、Git bundle、受控库manifest及两份盘点清单。受控库1,169个唯一对象的全量去重仍须取得原清单。XJ-04原设备限定清查、真实专家回传如有、基线PR #2审核及接收者本人权限/签收仍开放。不要求接收者补做源端清查。

## 8. 2026-12-14 源端去重及恢复准备

- 前次交接固定提交 3a3c9c9665f7af03ec5553285b089c587bbdf2cd 的两个validate-corpus运行 [48817548832](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48817548832) 和 [48817536300](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/48817536300) 均success。19个专项固定分支未变，历史上游无额外Release。
- 私有库已固化 [原设备清查和受控库验收入口](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/1583c5a830c8c06eb2c0b4a1bfa15d8474694196/tools/core_handoff/SOURCE_SIDE_HANDOFF.md)，包括8项已知目标哈希、原manifest严格验收、指定项目目录扫描、远端哈希去重、独立恢复程序和XJ-04/专家回传清查边界。旧70案检查点目录线索仅存私有入口，不等于已找到CORE资料库。当前未取得原设备实际清查权限/文件；不推断原件遗失。
- [去重工具测试49233875360](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/49233875360) 和 [恢复工具测试49234209839](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/49234209839) 均success，验证合成数据的精确复用、独有对象、损坏文件、错误manifest拒绝、嵌套ZIP/TAR/GZIP恢复和错误定位拒绝；不是实际1169对象恢复验收。
- [全远端内容索引49233691488](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/49233691488) 已提交执行，范围扩展到正式Release及受支持内层成员、所有可达Git blob的内容摘要与可恢复定位。已完成两项job并从私有固定提交回读验收：[索引](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/d1e3e26a3fd6a85131290191f7641fe6a2ef4c31/audit/core-remote-inventory-20261214/remote_objects.jsonl) · [收据](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/d1e3e26a3fd6a85131290191f7641fe6a2ef4c31/audit/core-remote-inventory-20261214/remote_inventory_receipt.json)。5,434个唯一SHA-256，136个正式Release附件、2,161个可读内层成员、3,539个Git blob。五个历史分块首片无法单独解压，首片本体哈希已登记；保留正式重组归档的已有验收凭证，不宣称全部历史分块可独立展开。
- 本轮并行归档成果已独立核查：专家装配ZIP精确原字节已入私有Git；28项历史目标20项通过、8项未确认，原受控库manifest及原设备清查仍是关键依赖。受控库1,169个唯一对象不能按历史登记数字视为全部缺失。不得要求接收者替发送方找回原件。PR #1、PR #2保持草稿，不改main。

[真实远端恢复49234646560](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/49234646560) success，[固定凭证](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/6a477dded4bc2ef60c071a487fc1da9287c8e754/audit/PROJECT_CORE_REMOTE_INDEX_REAL_RESTORE_20261214.json)：在全新只读GitHub runner中，从公开Git blob、私有Git blob、私有正式Release及公开正式Release内两层ZIP分别恢复实际原件4/4，55,883,435字节，全部SHA-256与长度匹配；剩余8个历史目标在5,434摘要索引中无命中。此为实际样本恢复，不等于原1169对象全量验收。上一轮根交接中间固定提交94d28206c71bdf9414b6e3f8a778d15e5a24aec2的validate-corpus两次运行49234734551、49234727420均success。下一步为源端实际清查及取得原manifest，而非继续重复远端查重。

## 9. 2026-12-14 CORE-160 全量历史资产独立恢复终验（优先于第6–8节历史状态）

- 原设备找回原始 manifest、受控库全部对象和此前8项历史缺口；接收及上传校验见[部分归档历史收据](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/f34f0b049d958040f906ab30ebe73323f4219559/CORE-160/CHAT_REMOTE_PARTIAL_ACCEPTANCE_20261214.json)。剩余11个原始 ZIP 经 Dot 上传至[正式私有 Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/core-160-mac-recovery-remainder-20261214-v1)，合计928,977,387字节；GitHub 实际11项资产名称、ID、大小、SHA-256均匹配。
- [全量独立只读恢复49303929070](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/49303929070) success，job 151703213748；[固定终验凭证](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/8c6ad31470ea29c4fe733ab61ed985031a698687/CORE-160/final-acceptance/FINAL_RESTORE.json)：历史manifest原SHA-256、1,293条记录，1,169个唯一对象、1,240,965,604字节，515个复用、654个新增，集合无交叉无缺项，全部对象重新计算SHA-256匹配。12个原始ZIP分别下载、整包SHA-256及成员CRC均通过。历史8项目标及137,458,240字节70案历史检查点（93成员逐项哈希）全部通过。28/28历史目标关闭、CORE历史底本10/10、专家历史资产11/11（其中两份精确复建）。
- [原始清单](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/f34f0b049d958040f906ab30ebe73323f4219559/CORE-160/manifest.jsonl)、[新增对象逐项定位](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/8c6ad31470ea29c4fe733ab61ed985031a698687/CORE-160/final-acceptance/object_recovery.jsonl)、[复用对象逐项定位](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/8c6ad31470ea29c4fe733ab61ed985031a698687/CORE-160/final-acceptance/reused_restore.json)；私有固定提交 8c6ad31470ea29c4fe733ab61ed985031a698687。接收方不需要原Mac、历史对话或上传附件即可取得全部已登记CORE对象。仅获授权账号可读取私有资产；不得公开受限文件。
- 源端清查为限定范围：[私有实际记录](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/f34f0b049d958040f906ab30ebe73323f4219559/CORE-160/mac-audit-scope.json)，扫描计数合计146,772（非去重数）、70个访问/范围错误、4个工作树；不能外推所有设备资料。两个WKSY本地提交cfde3eb、1ad67f4及KCLY历史提交93f0b2e仍需按内容等价或原bundle核验，XJ-04残留及真实专家反馈如有仍未明确关闭。不得把历史Git SHA缺失等同研究内容缺失。上述不影响已验收CORE对象集合。
- PR #1/#2仍草稿，main未改。正式基线审批、真实接收者授权及实际签收尚开放。前次项目固定提交 87b11f11e94fd737b33cff5bc623963ad6d46850 的CI 49234915831及49234908040均success。新固定提交另查CI，不以旧CI冒充。
