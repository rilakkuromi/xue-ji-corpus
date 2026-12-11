# 薛己医案项目｜GitHub 独立接管入口

2026-12-11 · **阶段交付，非最终签收**。唯一开发仓库 `rilakkuromi/xue-ji-corpus`；受控资产 `rilakkuromi/xue-ji-corpus-assets`；caic99/xue-ji-corpus 仅为历史引用。未合并专项分支；不得使用旧 main 作为最新研发数据。研究层不用于临床建议。

## 1. 从干净工作区接续

```sh
git clone https://github.com/rilakkuromi/xue-ji-corpus.git
cd xue-ji-corpus
git fetch origin --tags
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

当前 main 固定 `3266f7ba3bbf01806b44e01f7cfe415b03f8da2a`，CORE-160 相对其 ahead 108 / behind 0（GitHub compare 实读）。共享基线的正式升级、共享 README/NOTICE、语料、schema、研究检查器和冲突由总控另行审核；本 PR 仅交接索引，不合并任何研究分支。专题开发从下表相应 SHA 建分支，PR 基线由总控确认，勿将整个专题历史自动合并。可使用 `git worktree add --detach ../specialty <SHA>` 隔离验证。

## 2. 专项与资产

[机器可读专项索引](PROJECT_SPECIALTIES.json) 包含当前 HEAD、辅助验证分支、命令、资产与剩余事项；[资产索引](PROJECT_ASSETS.json) 区分正式 Release、旧草稿别名、已恢复证据和待核共享原件。当前 HEAD 不等于已通过最终 CI。各固定入口优先于历史台账；接收者身份与权限均未验证。

| 专项 | 开发分支和当前固定入口 | 恢复证据 |
| --- | --- | --- |
| CORE-160 | [research/core-160-handoff-v2 @ ccfee0a6](https://github.com/rilakkuromi/xue-ji-corpus/blob/ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3/research/handoffs/core-160/HANDOFF.md) | Public source and data pinned; CI 47771187319 success; controlled vault and historical materials not fully confirmed |
| XJ-CTRL | [research/xj-coordination-handoff-v2 @ 71e15587](https://github.com/rilakkuromi/xue-ji-corpus/blob/71e155870776772ad272135edd2b966b5e57c489/research/expansion/xj-coordination-handoff/HANDOFF.md) | Coordination entry read |
| XJ-01 | [research/xj01-bibliography @ 41b3860b](https://github.com/rilakkuromi/xue-ji-corpus/blob/41b3860b93e56c3b09c9619fad9ccb334447abcf/research/expansion/xj01-bibliography/HANDOFF.md) | Six packages plus process bundle independent restore run 48708294729; metadata repair new CI pending |
| XJ-02 | [research/xj02-pediatrics-minor @ c281bf68](https://github.com/rilakkuromi/xue-ji-corpus/blob/c281bf68f35d33b758424c758595ffe8fbb6db27/research/expansion/xj02-pediatrics-minor/HANDOFF.md) | Entry read; exact receiver access not tested |
| XJ-02-SCAN | [research/xj02-scan-witnesses @ 08cec298](https://github.com/rilakkuromi/xue-ji-corpus/blob/08cec29857f147bcff8aa2c1758b99314b9aeeae/research/expansion/xj02-scan-witnesses/HANDOFF.md) | Original specialty receipt plus XJ-01 E restore; no fresh receiver test |
| XJ-03 | [research/xj03-baoying-cuoyao @ 4a7f6072](https://github.com/rilakkuromi/xue-ji-corpus/blob/4a7f6072ec4acd5bae2021164eba470a141219d5/research/expansion/xj03-baoying-cuoyao/HANDOFF.md) | 16 originals recorded; release readback receipts |
| XJ-04 | [research/xj04-furen-liangfang @ 2a43d4c0](https://github.com/rilakkuromi/xue-ji-corpus/blob/2a43d4c0e6d3f0a9763737eca510461a3acd8ea2/research/expansion/xj04-furen-liangfang/HANDOFF.md) | 5/5 237028989 bytes restored; private run 48780160058 success; final CI 48782047978 pending at observation |
| XJ-05 | [research/xj05-mingyi-zazhu @ f9ac6130](https://github.com/rilakkuromi/xue-ji-corpus/blob/f9ac61301a1fcc388b41a05571cf7c3d32a4dee6/research/expansion/xj05-mingyi-zazhu/HANDOFF.md) | Independent restore 47975100052 and 47975390498; latest SCAN index below |
| XJ-05-SCAN | [research/xj05-scan-witnesses @ 7ba65fb6](https://github.com/rilakkuromi/xue-ji-corpus/blob/7ba65fb63ad40ba3daa079ae5a1bff8bc924b5c5/research/expansion/xj05-scan-witnesses/HANDOFF.md) | 28/28 independent downloads accepted in receipt; prior original PDF and LZP readback passed |
| XJ-06 | [research/xj06-ophthalmology-diagnostics @ c9ecd665](https://github.com/rilakkuromi/xue-ji-corpus/blob/c9ecd665b62e59da6c8b1f7111671ec8eb3bb290/research/expansion/xj06-ophthalmology-diagnostics/HANDOFF.md) | Independent restore 47975108064; bounded Mac audit receipt |
| XJ-07 | [research/xj07-surgery-expansion @ 26b2cde3](https://github.com/rilakkuromi/xue-ji-corpus/blob/26b2cde3fc455ea38361068d98b44c9aa1fba802/research/expansion/xj07-surgery-expansion/HANDOFF.md) | Seven NAJ assets independent run 48701860255; 11 assets recoverable including one reproducible ZIP |
| XJ-07-AUX | [research/xj07-aux-source-infrastructure @ 243d8530](https://github.com/rilakkuromi/xue-ji-corpus/blob/243d85303b29e379a07dbca5b87e67a465e4a310/research/expansion/xj07-aux-source-infrastructure/HANDOFF.md) | Three public PDF readback and seven NAJ restore receipts |
| KE-CTRL | [research/ke-control-handoff-v2 @ 6d5019d0](https://github.com/rilakkuromi/xue-ji-corpus/blob/6d5019d0ecac65931891ac760107646873e953a0/knowledge_engineering/ke_control/HANDOFF.md) | Coordination entry read |
| KE-01 | [research/ke01-handoff-v2 @ 2ac52353](https://github.com/rilakkuromi/xue-ji-corpus/blob/2ac523534f67c0af0bdc34529017fa8c2f10191e/knowledge_engineering/ke01_symptom_semantics/HANDOFF.md) | 146/146 direct/text/image entries; separate run 47811062300 success at acceptance ref; full CI at acceptance ref failed metadata |
| KE-02 | [research/ke02-formula-knowledge @ 44028a88](https://github.com/rilakkuromi/xue-ji-corpus/blob/44028a88a155e072485df7bfe69a109d97e1e621/knowledge_engineering/ke02_formula_knowledge/HANDOFF.md) | Latest development CI 48704506230 success; acceptance manifest separately pinned |
| KE-03 | [research/ke03-materia-medica @ a3ec62a1](https://github.com/rilakkuromi/xue-ji-corpus/blob/a3ec62a1e1b896c2c4b6347fcdd4578b3eb3bbb8/knowledge_engineering/ke03_materia_medica/HANDOFF.md) | 4 PDFs preserved; prior dedicated v044 run 47315721591 success; bounded original-device audit; new full CI pending |
| RETRIEVAL | [research/case-retrieval-v1 @ 3116f618](https://github.com/rilakkuromi/xue-ji-corpus/blob/3116f6185bba741c0a7ff7f7a5d7041731370d23/research/retrieval_smoke_v1/HANDOFF.md) | Exact ZIP fixed, earlier local rerun; new clean clone test pending |
| EXPERT | [research/expert-review-handoff @ a52b94bb](https://github.com/rilakkuromi/xue-ji-corpus/blob/a52b94bbc1aa9678e1a96e735a6efb3423faa017/research/expert-review/HANDOFF.md) | Entry readable; do not infer all external reviewer returns recovered |
| VERNACULAR | [research/vernacular-pilot-24 @ 17eac35c](https://github.com/rilakkuromi/xue-ji-corpus/blob/17eac35c462f816a1b9a5f0c51cdb26477428a16/research/vernacular_reading/HANDOFF.md) | Entry path checked; no new full recovery assertion |

XJ-08/09/10 未见对应开发分支，按 XJ-CTRL 待办登记，不将未开展研究作为既有资产缺失。所有其他历史分支保留，详见机器索引。

## 3. 核心风险与资产复用

- XJ-04 五份资产和 XJ-05-SCAN 28 个 ZIP 使用已通过独立恢复的正式入口；不重传、不使用草稿作必需恢复依赖。XJ-05-SCAN 27 件在正式私有 Release，一件在固定 Git 提交。两项收据见资产索引。
- KE-01 CADAL06040559 复用 XJ-01 E 包。另两份共享 PDF 以资产索引内 SHA-256 为唯一识别；正式 Release 顶层元数据检查不等于包内真实字节检查，尚未确认可下载位置。
- CORE-160 旧受控资料库、原专家审核回传及历史 Git bundle 需逐项与其他专项归档核对；RETRIEVAL 已有固定原始 10 条测试 ZIP，EXPERT 有独立入口，不能据此宣称所有外部回传均已归档。
- XJ-04 原设备限定清查尚未完成；已核过的 XJ-05-SCAN、XJ-06、KE-03 等范围不重复。未访问的设备、离线备份、已删除材料不宣称已核。
- 受限资产只由获授权接收者从私有库取用；不公布原件、凭证或加密密钥。按 SHA-256 复用，历史包保留。

## 4. 工程验收

历史 CI 与新实测分别记录。CORE-160 run 47771187319 成功；历史检索交接 run 47773553548 成功，但此前未执行带真实 Git 仓库的冒烟测试。当前执行环境 git ls-remote 失败（DNS）；Git 2.47.3、Python 3.13.5。本轮已修 XJ-01/KE-03 公开元数据命中行，未调整检查器或研究数据；新 CI 未确认成功。XJ-04 run 48782047978 在读取时运行中。本分支已提交 [干净 runner 工作流](.github/workflows/project-clean-acceptance.yml)，只读检出 CORE 与 RETRIEVAL 固定版本并执行上述基础、书影及真实仓库冒烟检查。另在私有资产库 audit/project-shared-pdf-20261211 分支提交只读跨两库 PDF 字节审计工作流；执行结果待实际回读。无实测结果不得标记通过。

## 5. 接收者签收（由实际接收者本人完成）

1. 接受两个仓库授权，使用自己的账号在新电脑克隆主控；按本页固定 CORE 和专项分支运行检查及 RETRIEVAL 原 ZIP 的 `--repo` 历史模式。
2. 从私有正式 Release 各下载一件 XJ-04 和 XJ-05-SCAN，按收据运行 `sha256sum <file>`（macOS 可用 `shasum -a 256 <file>`），记录实际结果。
3. 从正确开发基线新建个人验证分支，在主控仓库试提非合并 PR，提交 SHA、命令和日志作为签收；不得借用发送方账号。总控待真实接收者权限与实测、缺口处理、基线确认后更新本页为最终签收。

