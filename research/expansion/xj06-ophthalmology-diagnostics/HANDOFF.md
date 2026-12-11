# XJ-06｜《原机启微》与诊法文献｜V2.0 资产交接（2026-12-07）
## 1. 背景、范围、规范
主控 rilakkuromi/xue-ji-corpus；历史上游 caic99/xue-ji-corpus；分支 research/xj06-ophthalmology-diagnostics；目录 research/expansion/xj06-ophthalmology-diagnostics/；研究基线 0b6208d000c0ef2823456a970f60b14782183dfa；冻结点 932d51b45a50c0e664d6e7519c29151079b4c66d。研究古籍版本、作者责任、文献引录、原始书影、治验边界与舌图，建立研究层。最终验收为真实整段/整案影像、精确原文和版本索引、排重、专家审核、权利审查及工程验证。独立专项，不改原八书或全局schema。XJ01书目、XJ05明医杂著、KE02方剂、XJ总控协作。共享基线规范 README、NOTICE、research/CORPUS_SCOPE.md、source snapshots、验证器。
## 2. 已完成成果与验证
七批研究已在主控分支，未merge。27个旧文件完整回读、字节数及Git blob匹配、SHA256已登记。基线到冻结点7提交、27路径仅本专项。两库 main: 上游 0b6208d000c0ef2823456a970f60b14782183dfa、主控 3266f7ba3bbf01806b44e01f7cfe415b03f8da2a，主控未完成基线同步；主控main到冻结点 ahead113/behind0（比较文件列表上限300），总控处理。上游仅main，11个可见PR均非XJ06；主控无PR；两个main完整树均无XJ06路径。没有上游独有专项成果被发现，不证明不可达历史不存在。CI七批均成功：6341cb4d30c9/46887683264；94a9c094fde6/46918028186；70bb26bcfb9d/46918842588；7d65d180b443/46920189817；65f29595378a/46930018340；c39e66cbb6ca/46931470371；932d51b45a50/47073535326。
- B01 四库卷7–9共533行（36/171/326），216卷叶；34按语、11治验候选。倪氏原二卷与薛氏附录责任分开。
- B02 34处与玉机微义对应，卷29 33、卷9 1，最低92.31%规范化相似。11治验复审10外部平行、1内部；妻侄女案海藏/婁全善异署；六十余岁男子案有医学纲目对应。全部排除默认薛原创/亲诊。
- B03 326行筛查，120高、10中、14弱、41短、141未定位；12224规范化字符、5933位于高相似行，不是字符逐字覆盖。90%工程阈值，不是学术裁定。
- B04 后段134行49组：11前代、3跨书、2其他、13仅引书、14未决、6标题。九味芦荟丸/保婴粹要大芦荟丸与内科、外科、疠疡另组同名方组成不同；地黄丸及四味肥儿丸跨书关系，未合并；待KE02共享。金镜录259行、42卷叶；郑汝东妹婿曾禧诊、姜梦辉吴仁斋诊，非薛亲诊。
- B05 6PDF1499页，4/5优先文件加2额外，缺149798非主要阻碍；原机启微附录p68左，玉机微义卷29 p26左非p25。
- B06 1559本36图位置、国图嘉靖5/36；10/11图次序疑互换；两明刊对应过渡处无四库导言/两案，不能推为整书缺载，可能同系；需正面薛校系统见证。首按语腑臟/臟腑。
- B07 8/34按语定位、6整段规范化阅读、2漫漶、26待定位；魏邦彦夫人案（YJQW p75R / YM p31L）早刊本证据，1/11整段。YM重复半页32L/33L、33R/34R，列范围近似。0新增确认亲诊、0专家。
## 3. 资产与访问
REPORT*.md保留历史；line_index/folio_index、shjl_line_index/shjl_folio_index/shjl_roles定位与分层；notes/note_prior_parallels/note_scan_comparisons/cases/shjl_cases/shjl_diagram_positions证据；appendix_alignment/appendix_later_groups/alignment_summary比对；sources/scan_intake/scan_observations来源；validate.py/align_batch03.js校验复现；checkpoint状态。旧HANDOFF固定于旧HEAD。asset_manifest.jsonl记录27旧文件及SHA256、外部固定底本、原件/ZIP、缺项。新交接文件自身以此次提交固定，不递归自哈希。
六份PDF原始字节、39张历史书影实际归档至主控仓库两个公开Release；均经独立GitHub runner下载回读、CRC及成员SHA256验证。直接访问 ASSET_ACCESS.md；历史图ZIP另有26个Git分块恢复备份。旧包装的非研发附属元数据不迁移，PDF字节无损。固定电子底本详见资产表。
## 4. 待办及缺口
task_status.jsonl 18条。P0独立脚本复现与可访问历史资产核查均通过；两ZIP已公开归档；P1 26+2按语、卷9洗心散、金镜录正面见证；P2 10眼科治验、第二本31图及36全文对校；P3 后半29组未充分溯源、八书全量排重；P4权利、专家及最终验收。NCL-06248-0016缺失、149798未收到。原生Python/Node独立验收通过，见 replay_receipt.json。可访问历史目录53文件全量哈希核查，全部为已归档资产的副本，未见.git；原设备未挂载范围仍无法核实，见 LOCAL_ASSET_AUDIT_RECEIPT.json。已通过公开Release及独立runner回读确认无需原账号权限。此次仅交接，不扩大研究范围。
## 5. 知识继承
稳定ID、零基半开Unicode原文跨度，PDF页1-based、左右显示；责任者异署、重复候选、版本异文单列。未匹配≠原创，题署≠逐段作者，舌图≠患者，他医治验≠亲诊；不将古籍内容作为现代治疗。分项进度，不虚构总分母。不改main、不删分支、不强推、不关闭旧PR。
## 6. 接续指令与交接完整度
先读本文件、task_status.jsonl、asset_manifest.jsonl、migration_log.jsonl、handoff_verification.json、checkpoint.json、AGENT_PROMPT.md。完整独立指令在 AGENT_PROMPT.md。原10项门槛9项完整通过，第10项部分通过：独立原生脚本及可访问历史资产核查通过；仅原设备未挂载范围无法核实。已知有效资产无缺口，可独立接续；不得将不可访问范围表述为已清查。已知有效资产已完整公开归档；未取得的未来研究见证及未完成研究不计交接缺口。最终交接提交由远端记录确定。

## 7. 已完成资产发布验收（2026-12-08）
Both releases are published, actual draft download byte comparison and member checks succeeded, and current GitHub API digest matches.

- Original PDF ZIP: https://github.com/rilakkuromi/xue-ji-corpus/releases/download/xj06-witnesses-v1/xj06-original-pdfs-v1.zip
  Bytes 257599844; SHA256 d09cb6a4328bc62d64eb9fe819efef105d0567a7e1ab20f241e0f5361e84be83; six original PDFs, 1499 pages. Clean wrapper excludes non-research macOS metadata; the original PDF bytes are unchanged. Release also contains PROVENANCE.json and SHA256SUMS.
- Exact historical render ZIP: https://github.com/rilakkuromi/xue-ji-corpus/releases/download/xj06-rendered-witnesses-v1/rendered_witnesses.zip
  Bytes 27039585; SHA256 fd267307c36e3887de31a1856cee0e213d3467ff6a29ffdc585372c10859cced; 39 historical image members, original ZIP byte-identical. Release contains historical_render_manifest.json and SHA256SUMS.
- Original archive verified by https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47811287701; render archive verified by https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47817100118.
- Render fallback: fixed commit 3975886f1435b527ec4f45c266595e4547a892ba, research/expansion/xj06-ophthalmology-diagnostics/archive/rendered-witnesses-v1/; 26 binary chunks and restore_rendered_witnesses.py. Restore command: python restore_rendered_witnesses.py --out rendered_witnesses.zip. Original fallback: restore_assets.py --out ./xj06-assets uses public source records and exact member hashes. Neither needs private assets.
- Rights: source-specific Commons PD-scan/PD-old, preserve institution credit and watermarks, no blanket assumption for other witnesses. See public_witness_sources.json.
- Recipient checks both downloads against the listed SHA256 and the member manifests. No private account, prior execution environment or manual asset transfer is required for these known assets.

项目级协调入口 research/xj-coordination-handoff-v2 的 SPECIALIST_ENTRY_REGISTER.json 已存在XJ06条目但仍固定于旧03e05cd；总控需将条目更新至本轮最终有效HEAD。专项不越权修改总控分支或main。

## 8. 独立脚本复现及历史资产验收（2026-12-08）
GitHub Actions 47970406800 实际成功，Python 3.11.18 和 Node 22.23.5 原生运行退出码均0，326/326历史对齐计算投影、45/45精确原文跨度一致；三份固定输入Git blob及SHA256已核实；另有824/824候选来源位置元数据独立核验。固定收据提交 be952317e63b3ee9f1604e22fec68ea45aeef6e3，验收收据和验收程序已承接至本专项。历史可访问资产53文件全部匹配既有归档，48图副本、39唯一图、5压缩包副本，原件6/6字节一致；无新增待上传文件。原设备未挂载，不声称穷尽不可见文件。详见 LOCAL_ASSET_AUDIT_RECEIPT.json。既有研究成果无需重复；无新增文献研究。

## 9. V2.1 独立接管复验（2026-12-08）
本次复核固定于 3c9e5dd3725a3108ef1ace66242bd648c72096a3；详见 V21_ACCEPTANCE.json。实际从远端回读：冻结点27/27 Git blob一致，主控分支继承的3份底本及外部固定6份电子底本内容可取回、blob一致。两公开非草稿Release的6个资产状态uploaded，大小及摘要与既有收据一致。重新读取三个历史Actions任务实际日志（47811287701、47817100118、47970406800），确认原件ZIP及6成员回读、26分块及39历史图、原生程序326投影及45跨度均通过。此前个人存储的旧包装不再是接管必需资产，6份原件逐件无损保存。
本轮环境DNS无法解析github.com，未重新下载公开ZIP、未重算成员哈希或PDF页数；历史runner验收不能冒称本轮新下载或指定接收方测试。原设备未挂载的范围仍未清查。已知有效资产可独立恢复，但V2.1无条件终验仍待上述两项及接收账号授权后的访问核验。外部Kanripo固定电子底本6份可回读；未确定具体再分发许可版本，不新增公开复制。未收到的149798、NCL-06248-0016仍是研究待办而非已下载资产缺口。项目总控须采用本轮新入口；不得修改main或将研究待办当作交接遗漏。

新增独立只读验收分支 research/xj06-v21-independent-restore，固定 631ce1963a84a4cb51b6487bdfaf70e4c2547069；运行 https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975108064。首次观察状态 queued，未验收。脚本直接匿名下载已发布资产、检查ZIP大小/哈希/CRC、6份PDF逐件哈希与pdfinfo页数、39张书影逐件哈希；不发布资产、不依赖个人存储。总控据实际日志更新状态，不将排队作为通过。

## 10. V2.1 匿名恢复终验补记（2026-12-11）
上轮排队记录为历史状态。现已实际回读运行47975108064/job147170482110日志：无认证curl下载两个正式发布ZIP，大小、SHA256、CRC均通过；六份PDF逐件原始哈希及pdfinfo页数合计1499，39张历史图逐件哈希全部通过。原生复现及此前26分块验证证据继续有效。完整逐项成功日志摘录及固定程序身份保存在 V21_PUBLISHED_RESTORE_RECEIPT.json，不依赖临时Actions Artifacts。此前专项CI 47972086537、47974891376、47975184520 均成功。V21-01关闭；已知有效资产GitHub独立恢复通过。此次仅回读已经实际执行的独立工作流，不声称当前会话再次下载，也不声称全部PDF页面已渲染。
当前Linux容器无原设备挂载；V21-02仍待实际原设备清查，无已知遗漏。V21-03仅余项目级PROJECT_HANDOFF整合和接收账号权限确认；专项注册表已登记并将同步至本次最新入口。原设备清查由移交方处理，接收方无需访问旧账号或旧设备。未完成学术研究不计为移交资产遗漏。

## 原 Mac 清查（2026-12-11）
已检查 Downloads、Desktop、Documents 下的项目和历史 Codex 工作目录，以及可访问的专项相关临时目录。逐项哈希命中及实际 Git 核对见 `MAC_LOCAL_ASSET_AUDIT_RECEIPT.json` 和 `MAC_LOCAL_ASSET_INVENTORY.jsonl`。在已核范围内未发现确认遗漏的 XJ-06 资产或未发布变更。T16 已完成可访问范围核查，V21-02 保留未访问范围。已归档资产可按既有 GitHub 恢复验收独立接管。
