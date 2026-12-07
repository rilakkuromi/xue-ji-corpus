# XJ-07-AUX｜外科医籍书影、底本与工程交接

更新日期 2026-12-07。当前目录所在提交为本轮接续起点。迁移前辅助分支固定在 `16995fd76d2c1a631d8077626b756e68658c6114`，主研究固定在 `5c58700aeb9204473bf344d1079eacf4eba6a9ac`。

## 研究范围与验收

为 XJ-07 主研究提供《外科心法》七卷、《外科精要》薛氏校注本三卷和《外科经验方》一卷的可追溯证据。交付应能从证据索引定位独立馆藏、版本、PDF 实体页、右左半叶和从右数列，按 SHA-256 验证可取得字节，并区分目录、电子转录、原始书影、派生图像和待裁定读文。候选案归属、案段切分、临床字段和正式语料收录由主研究裁定。《外科精义》只作传承对照。

## 已完成与接续文件

| 批次 | 实际证据 | 文件 |
| --- | --- | --- |
| B01 | 承应三年本 NCL-06248-0004，124 页源 PDF、13 张整页派生图、22 条候选半叶定位；固定电子底本 7 份，Kanripo 3 件与中医笈成 4 件 | [源索引](source_manifest.jsonl) · [书影](scan_manifest.jsonl) · [22 案坐标](case_page_mapping.jsonl) · [权限](rights_register.csv) · [原交接](https://github.com/rilakkuromi/xue-ji-corpus/blob/16995fd76d2c1a631d8077626b756e68658c6114/research/expansion/xj07-aux-source-infrastructure/HANDOFF.md) |
| B02/B03 | 替代馆藏与 IIIF 路线分级，留存未取得整本和入口限制 | [B02](HANDOFF_B02.md) · [B03](REPORT_B03_IIIF.md) |
| NAJ 578379 | 《外科经验方》27 页及两张卷端图。主研究已收到。PDF 26 页的「余治」和连续叙事由主线独立判定叙述者和案界 | [交接](HANDOFF_NAJ_578379.md) · [页索引](naj_578379_page_index.json) |
| NAJ 578375/578376/578377 | 《外科心法》七卷，578375 为 94 页、578376 为 101 页；七段原始容器和两份合并 PDF；578377 仅 96–109 页。主研究已收到两份七卷 PDF | [交接](HANDOFF_NAJ_578375_578376.md) · [页索引](naj_578375_578376_578377_page_index.json) |
| 嘉靖馆藏 | LOC/WDL 两个 PDF 12、37 页，页端重合，48 张不同扫描；卷上固定候选中 12 案首尾初定位、2 案仅有止点、8 案待定位 | [书影说明](JIAJING_05933.md) · [22 案新定位](jiajing_candidate_alignment.jsonl) |
| 工程盘点 | 逐路径 Git 对象、二进制字节与存放位置、任务状态、来源和历史 CI | [资产](ASSET_REGISTER.json) · [任务](TASK_STATUS.json) · [迁移](MIGRATION_LOG.json) · [历史复现](validation_results.json) |

历史 [PR #10](https://github.com/caic99/xue-ji-corpus/pull/10) 为主研究，[PR #11](https://github.com/caic99/xue-ji-corpus/pull/11) 为辅助，均为未合并 Draft，头提交已原样存在于主控仓库各自分支。两份专项目录在本轮采样的主控 main `3266f7ba3bbf01806b44e01f7cfe415b03f8da2a` 上尚未进入；与 main 的比较包含共享历史，本轮没有挪动这部分。原 PR、原版本及审核历史保留。

## 验证与恢复

- 对照 [资产台账](ASSET_REGISTER.json) 的固定提交和 Git blob SHA，拉取历史可公开文件。对原始 PDF 和归档包以 SHA-256 校验；数字影像权限独立，完整馆藏 PDF 未加入公开 Git。受控文件的链接能否由新接手账号打开，需要项目总控安排授权。优先用台账的馆藏直链自行取件校验。
- 运行 `python3 research/expansion/xj07-aux-source-infrastructure/check_handoff.py --raw-dir /path/to/raw`。省略 `--raw-dir` 只核 JSON/JSONL 和 Git 归档；历史发生版本更新时用台账指定的固定提交恢复。
- 主研究验证复现：在主研究目录按固定版本运行 `python3 validate.py /path/to/KR3e0070_074.txt` 和 `python3 validate_readings_b02a.py /path/to/KR3e0070_074.txt`。本轮在旧本地快照运行这两个程序通过，覆盖 22 案。旧 `3fce0e9` publication 失败见历史记录，更新后的历史 [PR #10 CI](https://github.com/caic99/xue-ji-corpus/actions/runs/47296768650) 和 [PR #11 CI](https://github.com/caic99/xue-ji-corpus/actions/runs/47297373215) 均成功。本次迁移提交的远端运行单独核验。
- `reproduction/` 记录旧批次脚本及图像工具。旧生成器只在临时副本使用，避免覆盖已修订交接、权利和验证记录。编译缓存、整本临时渲染和空 OCR 结果可从源文件与工具重建。

## 研究决策、剩余任务与依赖

- 嘉靖本与承应本、四库录文各用独立书影坐标。电子底本的标点、今字与图版不一致时，用原图记录；异文与病例归属待主线确认。嘉靖旧标号 008376、现代善本号 05933、LOC/WDL 标识分别保留。
- 接续优先级为嘉靖 001、011 开头，继而 015–022 双端和跨半叶复核；再核 LOC 扫描的完整卷界，对照中医笈成嘉靖转录。未完成馆藏的七卷/三卷/一卷补充见证与数字使用权继续按任务表推进。已有定位与 PDF 不重复采集。
- 全量历史会话及其他设备执行缓存的可用清单无法从本环境核实，已记录在任务台账。任何独有未推送成果都需要用 Git 对象或原件佐证。总控确认主控基线和共享变更后再安排本仓 PR。
- [独立接续指令](RESUME_PROMPT.md) 可直接复制。

## 本轮验收口径

交接完整度以 13 项等权检查为分母。专项分支/版本、历史 PR 对应、可见本地盘点、脚本固化、证据来源索引、标准化交接、三项机器台账、实跑本地校验、新提交逐文件回读共九项；全部原始件受控归档、独立接手账号访问、新提交正式 CI 和完整旧对话恢复各单独计分。候选案仍在定位的进度另列。本机 Git 直连复测仍无法解析 GitHub 域名，采用 GitHub 接口完成分支写入和回读。
