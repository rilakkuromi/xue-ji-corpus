# 2026-12-11 专项归档收尾

本专项已知资产的归档与独立恢复全部通过：PDF、DjVu、固定证据包及数据，NAJ后册4帧远端ZIP与逐图哈希亦已通过 [run 47975390498](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975390498)。SCAN 最新固定提交 e061995c747f23e7fae285e04ca03a69a5cc6c19。早期图像缺历史哈希；不能证明旧字节身份。未穷尽的原设备历史资产清查与接收账号访问测试，由归档方及项目总控统一完成；此两项不冒称已通过。接续以 [V21_ACCEPTANCE.json](V21_ACCEPTANCE.json) 为准；不需历史交流。以下旧批次状态由本节覆盖。

---

# V2.1 最新证据归档补充

日本国立公文书馆302-0001后册（578183）第133–136帧已从同一官方画布恢复，4张3000×1935 JPEG均解码成功并发布 [Release](https://github.com/rilakkuromi/xue-ji-corpus/releases/tag/xj05-naj-backmatter-20261208-v1)；远端重新下载ZIP与逐图哈希复验仍未返回。[实际作业](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975390498)。旧图无可比历史SHA256，因此不能宣称历史图像逐字节一致。来源与权限逐项见Release manifest。

SCAN 最新固定交接 a07ee62ca2646705d006c573107bea58fcd42934。正式验收状态以 [V21_ACCEPTANCE.json](V21_ACCEPTANCE.json) 为准。

---

# XJ-05｜接收方唯一启动入口（2026-12-07）
本交接目标是脱离原设备、原账号和原有历史交流。只需获准访问主控仓库 rilakkuromi/xue-ji-corpus。本轮不新增临床候选，不要求接收方先访问旧设备。历史研究点 bb585973684949e23b06fb0941e1d9d9f7494abb；此目录最终发布提交由总控登记。

## 直接取得
- 主线：research/xj05-mingyi-zazhu。本目录 HANDOFF.md、checkpoint.json、task_status.json、asset_inventory.json、migration_log.json、NEXT_AGENT.md 保存全部已知主线研究状态；143候选，18整案图读、3局部、122待核，专家0。
- 六卷完整电子底本已全部直接保存于 source/KR3e0070_020.txt 至 _025.txt，逐个与原固定Git blob和完整文本匹配。见 source/frozen_source_manifest.json（固定 c8bdcef77f5328a95837a795932b3834f490747d）。无需再访问Kanripo或旧机器取得它们。
- SCAN：research/xj05-scan-witnesses 固定 3132155f245652ec0b03b8d4ea45196c2cf35405。直接读取 research/expansion/xj05-scan-witnesses/ 下 HANDOFF.md、asset_inventory.json、rights_register.json、originals/（4件CADAL DjVu）、priority_png.zip、kanripo_page_mapping.jsonl、render_scan_witnesses.py、parallel/。优先图、证据、版系判断及页位索引均在主控仓库。可将SCAN分支检出到任意新目录，不使用旧设备绝对路径。
- 校验：research/xj05-mingyi-zazhu-validation 固定 4194353df87cdc67d60c02d3c69278afb9e250e2。历史验证范围按对应报告，不是接手前置条件。
- 主线 scan_delivery_queue_v01_v02.jsonl 旧 local_render_path 只作历史证据，不作为文件依赖。按 source_id、djvu_page_1 或 collection_volume、leaf，使用SCAN render_scan_witnesses.py 从仓库内DjVu重新渲染；原优先图若已存在则直接取固定版本。新压缩环境可能产生不同PNG哈希，不冒称与旧图字节相同。
- 三份完整平行见证PDF已通过归档作业上传至 [GitHub Release](https://github.com/rilakkuromi/xue-ji-corpus/releases/tag/xj05-originals-20261207-v1)（归档提交 90e762c6f4546593e0b7d4af050b420a707589c9；归档作业47809604663成功）。`external_originals.json` 保存每份下载入口、大小、SHA256和原始来源。独立远端重新下载核验作业47973266338已通过；完整独立恢复作业 [47975100052](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975100052) 已通过。接收方直接下载Release，不再依赖原设备；原馆藏源仅作为溯源与备用。

## 尚未解决的交付缺口（归档方责任）
1. 三份PDF归档及独立下载、哈希和页数复验均通过；GitHub授权是唯一资产访问前提，不依赖原账号存储。
2. 本次容器 /mnt/data 无可用旧成果，无法访问原桌面 Downloads、旧工作树、未push/未commit及已失效历史交流。已知远端成果不等于对全部历史孤立资产的穷尽；归档方应负责追缴，接手方不应被要求返回原设备。
3. 已知远端资产可用于接续研究；无法访问的原工作环境仍属于归档方清查范围，不是接收方研究前置条件。

4. NAJ后册末四帧历史字节未确认；同馆藏画布恢复作业 [47975390498](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47975390498) 已启动。接收方账号实际授权尚未测试。验收详见 [V21_ACCEPTANCE.json](V21_ACCEPTANCE.json)。

## 接收方开始工作
读本入口及各固定交接文件，在已知研究基线继续尚未完成的研究；只需要新环境的GitHub访问权限及必要公开资料访问。卷四从 source/KR3e0070_023.txt 开始。继续研究的任务清单是知识交接内容，不是本轮要求完成的工作。不更改main，公共基线和分支汇总由项目总控负责。
