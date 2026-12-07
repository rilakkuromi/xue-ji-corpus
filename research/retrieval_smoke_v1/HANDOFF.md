# XJ-RT-smoke-v1｜首轮只读检索验证资产交接

本编号为本轮接续标签，不替代总控正式编号。独立于白话专项 XJ-VR；使用主控仓库 rilakkuromi/xue-ji-corpus 的既有分支 research/case-retrieval-v1，不修改 main、既有检索语料或门槛。

## 原始目标及固定输入

原任务：固定历史上游 `0fa5255b6dd00c8305a449b56b598fdf5495f98c`，选择已校订简体且来源允许研究检索的样本，10条虚构现代接诊描述（至少3条易错配反例），每条最多3个相关历史案，给出匹配、关键不匹配及原文链接；不足则拒绝，不做诊断、处方、剂量、前端或临床准入。原任务只读，没有提交。此次只迁移既有文件。

固定提交已可从主控仓库按SHA读取；历史上游仍作为原始引用。现有检索分支 ca619fd4bb24c5819c159ee4ae9d2f2bbaa9a5f1 为前置历史工程，不代表本次冒烟包已存在。原包固定含 run.py、tests.json、results.md、analysis.md；见 assets.json。未添加真实接诊资料。

## 实际结果及局限

固定名册160案，来源研究准入157，3隔离；90案校订进度，87来源与进度交集，60案另无待核词；目的性选16案（覆盖八书）。160/160初诊导出禁用、788/788观察不可用于初诊。默认10/10拒绝；显式历史研究模式命中数 [2,3,1,1,2,2,1,0,0,0]，7个正向描述总计12候选，三个反例空。测试设计看过语料，非盲测；人工编码否定、阶段与同义词，非自动自然语言理解；无专家金标准，不能称准确率。T06可能漏召回，T07复合证据计双特征，T02共现/年龄部位限制不足。保留原输出，不追加临床解释。

## 恢复
下载/检出本目录的 xueji_retrieval_v1.zip。先用 Python hashlib 或 sha256sum 校验压缩包哈希及解压的四个文件（assets.json）。
```sh
python3 -m zipfile -e xueji_retrieval_v1.zip .
cd xueji_retrieval_v1
python3 -m py_compile run.py
python3 run.py
python3 run.py --historical-research > results_rerun.md
cmp results.md results_rerun.md
# 具备包含固定SHA的本地仓库时：
python3 run.py --repo /path/to/xue-ji-corpus --historical-research > results_verified.md
```
本轮在可访问原文件上已实际执行 py_compile、默认模式、历史模式，cmp 一致。原始ZIP Git blob 与本地计算精确匹配。当前本地 GitHub DNS失败，无完整本地仓库，--repo 未执行。新Agent必须保持固定版本；不要直接改用当前 main 或提升准入。

## 任务与接续 Prompt
接续 XJ-RT-smoke-v1。从 rilakkuromi/xue-ji-corpus 的 research/case-retrieval-v1 最新已核实交接提交读取本 HANDOFF、assets.json、tasks.json、migration.json，取得原ZIP并逐个哈希校验和复跑。基线固定 0fa5255b6dd00c8305a449b56b598fdf5495f98c；先执行 --repo 独立检查（需要实际Git仓库）。保留原有研究检索门槛；若专家未来确认时序、角色与准入，再设计独立盲测、全量准入候选及金标准，明确否定、年龄、性别、部位、共现、阶段和复合特征去重；不做诊断处方。不得把定向历史字面匹配冒称临床能力。经总控确认新主控main基线后才决定PR。每轮真实回读、验证与四行交接。