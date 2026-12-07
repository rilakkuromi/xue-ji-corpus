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
原件与历史图包已受控保存。现在采用 GitHub-first 交接，以 ASSET_ACCESS.md 和 public_witness_sources.json 为入口：六份PDF可按公开原件 URL 与固定 SHA256 自动恢复；干净原件ZIP已实际生成，去除 macOS 附属文件并保留PDF字节。历史39图精确清单 historical_render_manifest.json 已入库。实际Release二进制发布仍须远端验证；不能把计划链接或本地文件称为已上传。Kanripo固定底本见asset_manifest，CC BY-SA版本待核；外部电子SHA256未本轮重新计算，旧MANIFEST值注明来源。
## 4. 待办及缺口
task_status.jsonl 18条。优先P0接收方获取两ZIP、独立脚本实际执行、本地/其他执行环境残留清查；P1 26+2按语、卷9洗心散、金镜录正面见证；P2 10眼科治验、第二本31图及36全文对校；P3 后半29组未充分溯源、八书全量排重；P4权利、专家及最终验收。NCL-06248-0016缺失、149798未收到。当前可见挂载目录无.git，Mac Downloads/其他临时环境不可读，无法证明不存在未push/未commit或历史执行环境额外资产。Git ls-remote DNS失败，专项Python和JS未运行；七批CI真实通过，但不是书影或专项脚本验证。接收方权限未确认。此次仅交接，不扩大研究范围。
## 5. 知识继承
稳定ID、零基半开Unicode原文跨度，PDF页1-based、左右显示；责任者异署、重复候选、版本异文单列。未匹配≠原创，题署≠逐段作者，舌图≠患者，他医治验≠亲诊；不将古籍内容作为现代治疗。分项进度，不虚构总分母。不改main、不删分支、不强推、不关闭旧PR。
## 6. 接续指令与交接完整度
先读本文件、task_status.jsonl、asset_manifest.jsonl、migration_log.jsonl、handoff_verification.json、checkpoint.json、AGENT_PROMPT.md。完整独立指令在 AGENT_PROMPT.md。交接10个门槛：双库清查、固定历史、27文件哈希、六PDF校验、原ZIP持久化、图ZIP持久化、台账、独立Prompt已完成8项；接收方实际可取档案、未知本地与独立脚本验收两项待补（80%，不代表研究完成率）。最终交接提交的SHA通过远端记录确定。

## 7. GitHub-first 资产交接补充
优先查阅 ASSET_ACCESS.md、public_witness_sources.json、historical_render_manifest.json 和 restore_assets.py。新 Agent 指令仍在 AGENT_PROMPT.md；不需要独立转发文字。旧研究冻结点保持。上一轮CI失败于出版元数据边界，非语料结构；本轮修复专项文本，不修改公共校验器。二进制实际上传、重新下载校验及接收者验收仍待完成。

独立原件归档执行分支 `research/xj06-github-asset-archive`，固定提交 72b62d3506a961c7b129206bcc52f74331c970f7；实际运行 https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47811287701，最近观察为 queued。此任务只涵盖六PDF的干净ZIP及校验清单，不包括历史图包实际字节。接续者优先检查实际运行与Release状态；成功才标记原件已发布。
