# XJ-05｜接收方唯一启动入口（2026-12-07）
本交接目标是脱离原设备、原账号和全部历史聊天。只需获准访问主控仓库 rilakkuromi/xue-ji-corpus。本轮不新增临床候选，不要求接收方先访问旧设备。历史研究点 bb585973684949e23b06fb0941e1d9d9f7494abb；此目录最终发布提交由总控登记。

## 直接取得
- 主线：research/xj05-mingyi-zazhu。本目录 HANDOFF.md、checkpoint.json、task_status.json、asset_inventory.json、migration_log.json、NEXT_AGENT.md 保存全部已知主线研究状态；143候选，18整案图读、3局部、122待核，专家0。
- 六卷完整电子底本已全部直接保存于 source/KR3e0070_020.txt 至 _025.txt，逐个与原固定Git blob和完整文本匹配。见 source/frozen_source_manifest.json（固定 c8bdcef77f5328a95837a795932b3834f490747d）。无需再访问Kanripo或旧机器取得它们。
- SCAN：research/xj05-scan-witnesses 固定 7bb6a16930c8861aebf59d52b29a86a95e18b4b6。直接读取 research/expansion/xj05-scan-witnesses/ 下 HANDOFF.md、asset_inventory.json、rights_register.json、originals/（4件CADAL DjVu）、priority_png.zip、kanripo_page_mapping.jsonl、render_scan_witnesses.py、parallel/。优先图、证据、版系判断及页位索引均在主控仓库。可将SCAN分支检出到任意新目录，不使用旧设备绝对路径。
- 校验：research/xj05-mingyi-zazhu-validation 固定 4194353df87cdc67d60c02d3c69278afb9e250e2。历史验证范围按对应报告，不是接手前置条件。
- 主线 scan_delivery_queue_v01_v02.jsonl 旧 local_render_path 只作历史证据，不作为文件依赖。按 source_id、djvu_page_1 或 collection_volume、leaf，使用SCAN render_scan_witnesses.py 从仓库内DjVu重新渲染；原优先图若已存在则直接取固定版本。新压缩环境可能产生不同PNG哈希，不冒称与旧图字节相同。
- 三份完整平行见证PDF：external_originals.json 持久保存公共原始URL、大小、SHA256、权利入口；已提交的对应证据页可直接使用。若许可允许且需要完整PDF，可在新环境运行 python restore_external_originals.py --output 任意新目录。脚本按原件字节与SHA256验收。当前未实际联网下载测试，不宣称三个完整PDF已复制进GitHub或受控副本已交接；公开URL长期可用性不保证。

## 尚未解决的交付缺口（归档方责任）
1. 三份完整PDF实际字节未证实已进入接手方可读的持久存储；不能将公开URL视作独立备份。原设备可访问时应按权限及容量进行受控归档，或以确实可访问的公共原件作为经总控认可的交付路径。
2. 本次容器 /mnt/data 无可用旧成果，无法访问原桌面 Downloads、旧工作树、未push/未commit及已失效对话。已知远端成果不等于对全部历史孤立资产的穷尽；归档方应负责追缴，接手方不应被要求返回原设备。
3. 新Agent可在现有GitHub材料上接续研究，但严格的全量物理资产交接仍未验收。不要用未来研究进度、旧CI或重复校验替代资产归档。

## 接收方开始工作
读本入口及各固定交接文件，在已知研究基线继续尚未完成的研究；只需要新环境的GitHub访问权限及必要公开资料访问。卷四从 source/KR3e0070_023.txt 开始。继续研究的任务清单是知识交接内容，不是本轮要求完成的工作。不更改main，公共基线和分支汇总由项目总控负责。
