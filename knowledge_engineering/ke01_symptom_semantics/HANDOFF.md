# KE-01｜古今症状语义映射 — 研发资产固化及独立交接 V2.0

日期：2026-12-07。状态：研究草稿、待专家审核；本轮只固化资产与交接，不扩大映射范围。主控仓库 rilakkuromi/xue-ji-corpus；历史上游 caic99/xue-ji-corpus 仅作为历史来源和参考。

## 1. 背景、范围与验收

本项目建设以历代医家独立医学思想和临床经验为核心的中医历史医案辅助检索与决策研究系统。KE-01 负责将现代自然语言症状描述与古代症状、体征表达建立带证据、带适用范围的可审计映射。首期固定薛己直接著作八书 1532 案、5361 来源记录；扩展到其他医家时保留时代、版本、主体及语义差异。初始阶段目标 300 条以上映射，不是最终词表数量或临床验收指标。

不负责医案正文重校、证候判定、病机推理、治法方药推荐或现代疾病诊断。与 XJ 系列共享不可变 source_id、case_id、原文字符跨度、简体正文及书影定位；与 KE-02/KE-03 保持各自实体与推理边独立，由总控统一设计接口。允许描述性术语共用，不允许通用辨证逻辑污染薛己专属研究。最终验收须有来源及版本、原文与简体逐项对齐、语境限制、独立书影复核、独立评测及专家审批；临床使用另行验证。

本轮未修改任何 main、未合并或关闭历史 PR、未复制已有实质数据、未新增公开原始书影。历史执行记录仅恢复摘要及远端记录，不能证明全部原始执行记录已完整继承。

## 2. 固定版本、分支、历史及验证

- 固定原始语料：`0b6208d000c0ef2823456a970f60b14782183dfa`；主控仓库可解析该提交。冻结原始语料 Git blob：`e8459e27e93711c44357fafcf7d106f97ecaca26`，路径 outputs/薛己核心医案_结构化样本.md。
- 原研究分支：research/ke01-symptom-semantics；本轮前 HEAD `cf0c1ed6228e3a01df8538cecdb51fd4e01a2790`。相对固定基线领先 75 commits、落后 0，35 个新增文件全在 KE-01 目录。原分支未修改。
- 历史上游 PR [#7](https://github.com/caic99/xue-ji-corpus/pull/7)：实际 head 来自 rilakkuromi 的上述研究分支，open/draft、未合并，观察时 mergeable；75 commits、35 files；未发现已提交 review。保留原 PR 和历史。上游 main 与固定基线一致；KE01 分支、提交关键词检索未发现上游独有成果，不等同于对所有隐藏或未索引历史引用穷尽证明。
- **接续分支：research/ke01-handoff-v2**。从上述完整研究 HEAD 创建，继承所有提交、原作者历史和路径；本轮新提交仅交接元数据。不用重新 cherry-pick 这 35 个文件。以本文件交付时的固定 commit 或该分支已核验 HEAD 为接续点；原研究分支作为历史冻结点保留。
- 主控 main 核查时为 `3266f7ba3bbf01806b44e01f7cfe415b03f8da2a`；原研究 HEAD 相对它领先 181、落后 0，其中含 106 个共享基线提交。compare 返回的 300 个文件条目中 265 个为非 KE-01 文件（响应有上限，非全部）。暂不建立向主控 main 的 PR；总控先核对共享基线，再决定专项独立 Draft PR，绝不直接整体合并。
- 独立 CI 分支 research/ke01-validation-v03；固定 workflow `3c0f16aa5af9656b64bb0223aa332aaf4e384940`，检验精确数据提交 `6a73ed3a77ba1fad818021e65887f97ef3a01bd8`。Actions [47732836898](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47732836898) 实际回读 completed/success，job 146345931144 所有记录步骤成功：精确 checkout、原仓库三项校验、KE-01 v0.1–v0.3、实际 Draft 2020-12 JSON Schema、全部已完成 context/no-hit/normalization 批次。该固定数据点至 cf0c1ed 仅 4 个提交，改动 CHECKPOINT.md、state.json；未改数据和代码。原研究 HEAD push validate-corpus [47732978936](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47732978936) completed/success。历史 CI 失败 47309733286（KeyError frozen_term）已修复并由 47309998998 成功验证；详见 CHECKPOINT.md。不要把历史 queued 状态误认为仍失败，也不能将旧 CI 当成新交接文件独立 Python 验证。
- 本轮容器实测 git ls-remote 控制仓库失败：Could not resolve host: github.com。当前 /mnt/data 为空，旧工作区、用户设备和旧临时会话不可访问。通过 GitHub 接口读取和写入，不称本地 Git/DNS 已修复。完整 checkout、重新运行全量 Python/Schema/CI及独立恢复测试仍需联网环境。

## 3. 已完成成果和唯一权威数据

以下路径均相对于 knowledge_engineering/ke01_symptom_semantics/；完整 35 项路径、固定引用、字节数、Git blob 和 SHA-256 见 asset_manifest_v2.json。CHECKPOINT.md 保留 Round 01–03 和 Continuation 01–09 的历史过程，state.json 记录状态；早期 README 中历史的待验证声明不能覆盖后续已验证状态。

| 成果 | 路径 | 规模与限制 |
| --- | --- | --- |
| 当前权威映射 | consolidated_v0_3.json + schema_v0_3.json | 109条唯一 mapping ID，104个概念ID，109古词、109合成现代变体；29贡献案文；34/160简体样本已读。历史 pilot、raw_evidence 保留供审计，不重复加载为活动映射。零专家审定、零准入。 |
| 全案字段盘点 | inventory_case_quotes_v0_2.jsonl | 1532案+1 header，1284有非空症状引文、244缺失、4为空；不代表全案症状词汇已标注。 |
| 缺失字段字面扫描 | missing_field_literal_candidates_v0_3.jsonl | 244案+1 header，565处原始字面候选、74种词形、190命中案、54未命中案；未知语境、不可准入。 |
| 字面语境复核 | context_review_batch01–04_v0_3.json | 12+12+16+12案，31+44+64+41=180处原始候选；其中首批2案为未命中；保留否定、改善、嵌套、结局等类别。 |
| 无命中案复核 | nohit_review_batch01–03_v0_3.json | 15+15+22案，加首批2案，54/54；选取描述，不是全案穷尽标注。 |
| 归一化草案 | normalization_proposals_batch01–02_v0_3.json | 30+12=42条不同原始表达已有提案；全体选取不同表达225条（历批累计记录及CI验证），剩183；词形数不是概念数，分母随新抽取增长。无新增活动映射。 |
| 录文差异 | registered_witness_check_v0_3.json, witness_variant_review_v0_3.json | 109项对已登记书影录文，98字面一致、11差异；六个录文文件和栏坐标。没有重新独立阅原图。 |
| 实验解析与测试 | context_parser_v0_2.cjs, context_smoke_v0_2.json, pilot_v0_1.json | 22/22合成上下文 smoke 曾通过；早期12开发/4留出、9合成试验；不是独立盲测或全库检索评测，不用于生产。 |
| 校验程序 | validate*.py | 11个专项 Python 脚本；独立 CI 精确执行，详见固定 workflow。 |

本轮重新读取全部 35 个专项文件及 1 个独立 workflow 的 base64 原字节，计算 36 个 SHA-256 和字节大小，总计 2,674,102 bytes；21 个 JSON/JSONL 均实际逐文件或逐行解析成功。权威映射重新解析复算 109条、104概念、109唯一ID、0任何准入；两份 JSONL 读取 1533/245行（各含 header）。从各批实际远端摘要与行数核对104/244案、180/565处、54/54未命中案和42/225归一化提案。机械语法校验不等同于专家质量审核。

## 4. 资产和许可

asset_manifest_v2.json 为统一机器清单；handoff_assets_01.json 至 handoff_assets_04.json 是分批持久化回读证据。36/36 直接资产有文件路径、固定 commit、Git blob SHA、SHA-256、大小、用途、许可证和存放位置。清单列出29份简体案文及6份登记录文依赖（固定 ref/预期 Git blob；已由历史 CI/比较记录支持，本轮未逐份重新计算依赖 SHA-256），冻结原始语料及书影索引。共享底本不重复复制进本专项。

固定版本 NOTICE.md、LICENSE-CODE 和 LICENSE-DATA 已实际读取：代码 MIT、研究数据及注释 CC BY-SA 4.0；七书电子录文来自中医笈成 CC0，保婴粹要 Kanripo KR3e0070 标为 CC BY-SA 但版本未指明，Wikisource 衍生遵守 CC BY-SA 4.0。原始古籍为公版不代表馆藏扫描无限制；按 research/scan_images/manifest.jsonl 和馆藏条款逐图登记。NOTICE 明示未包含全部原始 PDF/DjVu、未确认再分发权的内科摘要馆藏输入；本轮没有新取得或上传原始图片。请 XJ/总控提供合法的持久化存储与哈希索引。

外部 WHO、国标、HPO、TCMSymptomNorm 等在 README 仅作资源登记，不能认为已经获许可或批量导入。先确认版本、授权、来源与使用范围，再引入描述性术语；不导入疾病—证候推理关系。现代变体为合成，不是真实患者数据。

没有发现可核实的 KE-01 独有未归档 PDF、DjVu、ZIP、HTML 或本地数据路径，也不能断定不存在。旧执行记录全文、旧本地 clone、未 push commits、未 commit 文件、临时下载与辅助 Agent 未登记材料统一记为无法核实，不虚构为已归档。恢复时在原设备检查 git status --short、git branch -avv、git reflog --all、git log --branches --not --remotes、Downloads/原工作区；比对文件内容与 Git blob/SHA-256，再登记唯一合法资产，禁止提交凭据。

## 5. 关键研究决策（不得重做）

1. 不改冻结原文、原 source_id/case_id 或映射 ID；位置按 Unicode 码点左闭右开，跨来源记录保留顺序和逐段引文。词级跨度与整案跨度区分。
2. 当前 consolidated_v0_3.json 为唯一活动表示；v0.1/v0.2 是审计历史。原47条整案跨度四处修订已保留证据，不能恢复旧值。新增候选先放 overlay，不能把词形清单等同于映射。
3. 现代概念到古词的关系方向与 normalization proposals 中“历史表达相对于已有概念的范围”方向不同。exact 必须证明双向等义；near/contextual 必须附限制；partial/related/uncertain/not_equivalent 不自动扩展。合并须显式 alias/deprecation，不重用 ID，不做跨边传递。保留复合描述，不由单症状反推联合症状。
4. 显式区分主体、时间、断言及叙述类型；否定、改善、已愈、假设、理论、其他主体、正常观察、历史汇总、未解决指代不是初诊阳性表现；不从字面命中推出症状真实存在，不从无命中推出无症状。保留嵌套与重复引用，不能重复计数。
5. 皮热/发热、足热/全身热不等义，内热不自动推断实测体温或证候，小便赤涩不自动等于血尿；历史精神、脉象及疾病名称不直接变为现代疾病诊断。书影异体、增字、次序差异分别记录，独立阅图与专家核决前不更改源层。
6. 所有 default_retrieval、research_candidate、clinical_use_eligible 维持 false。模型校订和机械 CI 不是专家审定。专家审核需身份、日期、逐项理由、版本。临床准入由独立评估及授权决定。
7. 近重复案和同一患者不能跨训练/留出；独立专家盲标，固定全库、报告精准率/召回率/误扩展率/证据命中率并按书目、否定、时间、主体分层。合成测试仅 smoke，不将其视为真实世界准确率。

## 6. 剩余任务、依赖与优先级

详见 task_state_v2.json；迁移见 migration_log_v2.json。

P0：总控先核主控 main 与公共基线；联网环境执行独立恢复、全量 Python 和 SHA-256 核验；查原设备/旧工作区的未知资产。没有必要等待总控完成合并才继续独立研究分支。

P1：从 XJ-LYJY-C-V1-P113 接着复核命中队列，104/244案、180/565处已经处理，剩140案、385处；54/54无命中案不重做。每批从冻结文本读完整上下文，校验 span、唯一 case/mention、主体时间断言、嵌套和结局。另建立统一证据索引，归一化183/225尚无提案的不同表达；42条既有提案保留，不扩大到正式映射前先独立简体及书影复核。11处异文优先取得原图与独立读法。

P2：独立语境及检索盲测、词表外表达和许可核验，建立跨书覆盖口径；在证据和评测足够后扩展至初始300+条，保留既有109条模型映射及版本历史。P3：专家审定与明确准入审批。当前研究进度不应以100%描述。

## 7. 新 Agent 独立接续 Prompt（可直接复制）

你负责 KE-01 古今症状语义映射；唯一主控 rilakkuromi/xue-ji-corpus，历史上游 caic99/xue-ji-corpus 仅供引用。使用 research/ke01-handoff-v2 的固定交付提交（从本交付链接或核实分支 HEAD 获得，不猜 SHA）。先读取 knowledge_engineering/ke01_symptom_semantics/HANDOFF.md、asset_manifest_v2.json、task_state_v2.json、migration_log_v2.json、CHECKPOINT.md、state.json，再读取 README、consolidated_v0_3.json 和 schema_v0_3.json、各 review/normalization overlay、validate*.py；读取根 NOTICE.md、docs/DATA_DICTIONARY.md、docs/HANDOFF.md 和冻结基线。原研究冻结点 cf0c1ed6228e3a01df8538cecdb51fd4e01a2790；原语料基线 0b6208d000c0ef2823456a970f60b14782183dfa；独立 CI 固定数据点 6a73ed3a77ba1fad818021e65887f97ef3a01bd8、workflow 3c0f16aa5af9656b64bb0223aa332aaf4e384940。历史 PR #7 保留不关闭、不合并；主控 main 待总控核验，不直接开混有公共基线的 PR。

在具备网络的干净目录 clone 主控交接分支，记录实际 HEAD；不要复写既有工作区或 main。获取独立 CI 分支。先执行下面的哈希检查；再执行原仓库和专项 Python 验证。若网络不通，用远端接口回读并明确未运行正式 Python，绝不把替代验证冒充正式通过。发现数据差异先停止改写、查明来源，禁止 force push。只在专项研究分支提交新增 overlay、校验、CHECKPOINT/state 记录，保留原始数据和所有历史映射ID。后续每轮四行交接：完成、保存、验证、下一步。所有新增资产先核传播权限，禁止个人/账号凭据入库。

从 XJ-LYJY-C-V1-P113 继续剩余140案/385处候选，优先统一证据索引和剩183条归一化表达，先证据后正式映射。54未命中案已完成，不重做。109条既有模型映射、104概念和225条不同新描述，42已有提案，不得把提案或词形当专家确认映射。独立书影复核、简体证据、独立评测及专家审批尚未完成；保持全体三种准入 false。遵循本文件全部边界和剩余任务，不越界进行诊断/辨证/病机/方药推理。

### 独立恢复与校验命令

```sh
git clone --branch research/ke01-handoff-v2 https://github.com/rilakkuromi/xue-ji-corpus.git ke01-handoff
cd ke01-handoff
git rev-parse HEAD
git fetch origin research/ke01-validation-v03
```

使用已核实的固定交付 commit 在干净 clone 中检出。以下检查为提供给下一 Agent 的可执行恢复方法，本轮本地未运行（DNS 阻塞）；本轮已通过远端接口完成字节读取、SHA-256、JSON/JSONL 语法解析和清单路径集合核对。

```python
# Run from repository root using python3; no external dependencies.
import hashlib, json, subprocess
from pathlib import Path
p = Path("knowledge_engineering/ke01_symptom_semantics")
m = json.loads((p / "asset_manifest_v2.json").read_text(encoding="utf-8"))
assert len(m["files"]) == 36
assert len({x["path"] for x in m["files"]}) == 36
for x in m["files"]:
    raw = subprocess.check_output(["git", "show", x["ref"] + ":" + x["path"]])
    assert len(raw) == x["bytes"], x["path"]
    assert hashlib.sha256(raw).hexdigest() == x["sha256"], x["path"]
    git_blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\x00" + raw).hexdigest()
    assert git_blob == x["git_blob_sha"], x["path"]
    if x["path"].startswith(str(p) + "/"):
        assert Path(x["path"]).read_bytes() == raw, x["path"]
    if x["path"].endswith(".json"):
        json.loads(raw)
    elif x["path"].endswith(".jsonl"):
        for line in raw.splitlines():
            json.loads(line)
print("36 pinned assets verified")
```

```sh
# Use a dedicated virtual environment for dependencies.
python3 -m pip install jsonschema==4.23.0
python3 work/validate_complete_corpus.py
python3 work/audit_corpus.py
python3 work/check_retrieval_inheritance.py
K=knowledge_engineering/ke01_symptom_semantics
python3 "$K/validate.py" --check-upstream
for f in validate_v0_2.py validate_v0_3.py validate_continuation02.py validate_context_batch02.py validate_nohit_batch01.py validate_nohit02_normalization01.py validate_normalization02.py validate_nohit_batch03.py validate_context_batch03.py validate_context_batch04.py; do
  python3 "$K/$f" || exit 1
done
```

## 8. 本轮验收、未闭环项及评分口径

已知直接远端资产覆盖36/36（100%），非全项目资产覆盖。10个等权交接维度：远端历史与PR、直接文件哈希、历史承接、直接资产许可、实际固定CI、任务与决策、交接文件与独立Prompt持久化回读为7项；旧执行记录全文、旧本地与临时资产、共享原始书影与独立联网恢复为3项未闭环。最终需在固定提交实际回读所有交接文件、确认增量路径和原历史后才能报告7/10（70%）；不代表三成数据已遗失，也不是研究完成率。若发现新资产或异常，更新台账与评分。

本轮下一步：由总控登记该专项交接分支及最终固定 commit；有网络的独立新 Agent 完成恢复演练；无需重新复制36个现有资产。用户设备若确有 KE-01 未入库文件，提供具体路径或压缩包供比对。当前没有要求人工重新下载所有共享古籍。


## V2.1 独立移交补充（2026-12-07，优先于旧交接评分和续研提示）

交付目标仅为研发记忆及既有资产持久化，不再扩大研究。旧执行记录全文并非交接必备；旧环境中实际形成但未归档的有效成果才属于遗漏。已回溯 KE-01 原始及续接历史：固定 ZIP/直接 Git 下载因 DNS 未成功，未见具体已下载仅存本地的独立 PDF/DjVu/PNG/ZIP、未提交数据或未推送 commit；既有成果经 GitHub 接口直接保存，Actions 曾实际 checkout。检索无法覆盖不可访问工作区，因此不能宣称绝对不存在；不将其他专项曾下载的 PDF 或书影误归为 KE-01。本轮不要求接收方搜索原账号/原设备，也不将未知资产查找作为接续步骤。若原持有人另发现实际有效材料，须由移交方在交接前补归档，而非转嫁接收方。

新增 `dependency_manifest_v2.json`：从109条映射的全部证据链接抽取主控仓库可访问的固定文本/录文/对齐依赖、29个证据案的共享书影映射。共享书影索引固定在 `7fa20ae6ba4607045548ca291dbe21d65fe6104f`，`research/scan_images/manifest.jsonl`；29/29案均有35条已归档书影记录，31张不同整页及1张裁图，共32个不同图像路径。按原有逐图许可、SHA-256、页栏坐标引用，不重复复制。原历史 GitHub 链接保留作来源，恢复时以依赖表中的 rilakkuromi 固定地址解析；8个外部 PDF 页链接已有对应归档案图，不要求接收方重新寻找已归档书影。完整原始古籍卷册并非 KE-01 曾取得的独立资产，项目级全量原书由总控与原始文献专项统一处理；尚未取得的新证据仅记作未来研究依赖。

新增 `verify_repository_only_restore.py`：从主控仓库干净 checkout 通过 git show 读取36项直接资产、78项固定文本依赖及32项图像资产，计算 SHA-256、核对已有哈希和 Git blob、检查 JSON/JSONL，并拒绝 LFS 指针；脚本只读，不改研究数据。独立验收结论以专用 GitHub Actions 实际运行及固定验收记录为准，不能以索引或历史学术 CI 代替当前恢复测试。

供项目级注册表使用的 `SPECIALTY_REGISTRATION.json` 登记固定入口、资产清单、决策、任务及恢复程序。新接收方只需依项目级 PROJECT_HANDOFF.md 与专项注册表读取本文件，无需手动接收各专项 Prompt；本文件内原接续指令为仓库内研发规范，不是需额外分发的材料。原70%等权评分停止作为验收指标；改用独立恢复结果、已知资产缺口、项目级入口登记是否闭环来评价。未完成的学术任务全部仅登记，不在本轮执行。


### V2.1 既有资产实际恢复核验结论

已从主控仓库直接取回并计算146项固定资产的实际字节与SHA-256：36项直接研究资产、78项文本依赖、32项已归档整页/裁图，累计55,103,123字节（按引用项计，非去重仓库容量）。78项文本全部读取成功，其中46项已有预期Git blob全部一致；32项图像全部与历史归档SHA-256一致；29/29个权威映射证据案均有可访问的归档图像。零已知清单内资产回读失败。详细逐项实际哈希和固定来源见 [repository_only_acceptance_v2.json](https://github.com/rilakkuromi/xue-ji-corpus/blob/8c25cae8246643226aab240e174066cebbcb3065/knowledge_engineering/ke01_symptom_semantics/repository_only_acceptance_v2.json)，此前分批回读记录也在本分支。未改变研究数据、未新增研究结论、未修改main。GitHub接口字节恢复已完成；独立干净checkout的专项验收 [47811062300](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47811062300) 最后查询仍queued，不冒称通过。项目级入口尚待总控汇入；接收方必须拥有主控仓库读取权限，但不需要原ChatGPT账号、历史执行记录或原设备。此前完整度百分比不再作为验收判据。


### V2.2 独立恢复验收闭环（2026-12-07，优先于此前 queued 状态）

GitHub Actions [47811062300](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47811062300) 已回读为 completed/success，job 146601256314。固定 workflow commit `5a6f67839aedb6038ec2665be3d9a75359198dd2`、实际测试 payload `805dbceef24334ea7fb3da8709d77c1545bf5ea0`；干净 checkout、从主控仓库取共享书影及验证 refs、执行 `verify_repository_only_restore.py` 三个必要步骤均 completed/success。此前146项字节及哈希的逐项记录仍见 `repository_only_acceptance_v2.json`（固定 ref `8c25cae8246643226aab240e174066cebbcb3065`）。当前已知已登记资产可独立恢复，未修改研究成果或 main；本次验收不代表专家审定、全项目验证、未知旧设备资产不存在或实际接收方权限已核验。项目总控负责纳入统一 PROJECT_HANDOFF.md 及正式专项注册表；接收方不需另外接收专项 prompt。旧设备未登记资产若实际发现由移交方补归档，不能转嫁接收方。原设备未能在本轮访问，因此不得宣称所有潜在本地资产无损移交已经证实。未完成研究仍仅登记，不继续开展。



## V2.3 原设备专项排查补充（2026-12-08，优先于旧版“原设备完全未查”状态）

已实际排查本机 Downloads、历史工作目录、可访问 Work/临时目录及本地 Git status、未推送候选、分支、reflog 和不可达对象。可访问范围内未发现独有、有效且未归档的 KE-01 研发资产；新增研究资产为0，已知146项和既有 CI #47811062300 结果不变。

完整实际范围、方法、逐仓库证据、SHA-256、共享材料处置和不可访问项见 [原设备排查记录](LEGACY_LOCAL_AUDIT_20261208.md)、[机器清单](legacy_local_audit_20261208.json)、[Git 证据](legacy_git_audit_20261208.json)、[共享发现](legacy_shared_discoveries_20261208.json)，其哈希已登记 asset_manifest_v2.json。92个含 KE-01 目录的不可达提交均归入既有交接/验证历史；无新增独有 KE 本地内容。

本项排查执行在登记的可访问范围内完成，不声称所有历史环境无遗漏。旧远程容器未挂载、19个旧 Git 指针失效、系统拒绝目录及部分克隆缺失 blob 等均保留限制。7种共享下载内容尚未由本轮确认接收方可访问合法持久副本，另有非 KE 的共享历史提交登记给总控；不将它们冒称新 KE 资产或归档成功。项目级统一入口、共享受控存储与接收账号权限仍由项目总控处理，不需用户分发专项 Prompt。原始 f194752 固定交付、研究状态与所有学术决策保持可追溯。


## V2.1 严格独立接管复验（2026-12-08，覆盖旧完成判定）

专项146项已知资产的固定 Git 字节恢复及历史独立干净 checkout 成功，非项目整体接管验收。新审计实际读取资产、依赖、恢复清单并核对文本和书影 ref/path 集合，查询19个 Releases 及原始 Git 文件目录。详见 `V21_INDEPENDENT_TAKEOVER_AUDIT_20261208.json`（固定 ref `7f9ad23c7b57c166b560882120979863faead2a4`），以及更新的 `task_state_v2.json`。未重新运行全部字节恢复、未重新下载大型 Release、未解压/重组/核页数，不把元数据匹配冒充本轮原字节验收。146项无压缩包或完整原始卷册，无必要个人 Library、Space、Actions Artifacts 存储依赖；共享原始材料另行验收。CADAL06040566–69 已确认真实 Git 文件及既往逐项回读；天一阁 PDF 已发布 Release 且元数据匹配；CADAL06040570–73 已上传但 Release 473165886 仍为 draft，接收方读取未核实；CADAL06040559 和两个 PDF 仍无已确认合法持久副本。原有共享 06040559 Library 线索不作为合格最终存储。共享材料和其他专项本地提交由总控协调；不得擅自发布受限资料。项目级入口在 main 读取404，接收方身份未提供；不得判定全部移交通过。独立专项恢复 run 47811062300 成功；同一 workflow commit 触发的另一 validate-corpus run 47811062114 在 Publication metadata boundary 失败，需总控区分并核查，非专项恢复失败。Work 排查范围和限制仍有效，19个失效指针及旧远程环境未证实无遗漏。接收方无需人工专项 Prompt 或旧历史。未修改 main 或研究成果。


### V2.1 复验续办（2026-12-08）

详见 `V21_FOLLOWUP_20261208.json`（固定 ref `2b02d9845e1236e9ab63962928b4c5af833208ec`）。XJ04 run 47975409836/job 147171458638 实际完成四份 DjVu 及相关 ZIP 成员 SHA-256 验证；该 workflow 使用 contents:write 的授权身份，Draft Release 473165886 的接收方读取仍待核验；历史 visual ZIP 缺失，不等同于 XJ04 全验收。XJ02 固定 ref 08cec298 的 ASSETS 证实 CADAL06040559 的原字节在账号限定 Library 归档包中，公开候选未发布，须由总控迁移合法受控副本。其余两份 PDF 无直接 Release digest 匹配，尚不能排除其他仓库或 ZIP 成员。四个其他专项提交在主控 commit 接口均返回422，未影响已知 KE01 146项；由归属专项继续查证。

全库 run 47811062114 的164项单元测试通过，最后发布元数据检查失败；当前工作树三份交接文档仅做中性工程表述规范化，不改研究数据、历史版本或检查规则。在修正固定 ref `7afa4509dcf68edc46d19a6a03d2eb7ccdae58b3` 逐项远端读取并用等价正则检查相对原研究头的33个新增或变更路径，无匹配。全量原 Python 校验尚未获新运行成功结果（run 47977893055 初查 queued）。本轮不认定全库 CI 已通过；项目级共享资产、接收身份及统一入口仍待验收。


### V2.1 收尾复验（2026-12-11，覆盖此前 CI pending 状态）

固定测试提交 `1b1aafbc5e60fe767e1016bbb715c193be3913b3` 的全库 [run 47978130049](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47978130049) 已回读 completed/success，job 147180540382 全14步成功。日志确认164项单元测试通过、1008个受跟踪文本文件发布元数据零匹配、简体复现3项测试通过，关闭此前 KE-01 发布元数据问题。此成功仅属于明确测试提交，后续登记文件不是该次测试对象。原146项独立恢复结论不变。本轮证据及共享资产复核见 `V21_CLOSEOUT_20261211.json`（固定 ref `968ed0fbdb60c3ca31a94ee0265976ca1aad11d5`）。主控仓库为公开；XJ02原件仍为账号限定归档，XJ04四份原件已通过授权工作流完整性测试但仍在Draft，另有47,860,790字节旧图包未实现GitHub移交；两份共享PDF无直接Release摘要匹配。配套私有仓库查询404（未证实存在或有权访问），main统一入口查询404，接收身份未实测。不得公开受限材料或将索引、旧环境、Space作为最终唯一来源。总控及归属专项处理这些剩余问题。本轮未新增研究、未迁移二进制、未修改main；不宣布整体V2.1验收通过。
