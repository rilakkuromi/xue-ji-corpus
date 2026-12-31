# B87 主线可直接读取的审阅队列（2026-12-31）
本轮不是新增病例或重新逐图鉴定。此前索引需要接收方跨46个源文件解引用，独立试跑发现现有专家端没有接入接口。本轮将证据、历史原始候选、具体出处及审阅路由物化为可机读的数据包，保留全部原始记录与固定指针，避免主线重复检索或解析旧文件。不得用此包自动生成正式薛己案号。

## 立即可读的交付
- [priority_01.jsonl](priority_01.jsonl)（15个审阅锚点）
- [priority_02.jsonl](priority_02.jsonl)（15个审阅锚点）
- [priority_03.jsonl](priority_03.jsonl)（15个审阅锚点）
- [priority_04.jsonl](priority_04.jsonl)（15个审阅锚点）
- [priority_05.jsonl](priority_05.jsonl)（15个审阅锚点）
- [priority_06.jsonl](priority_06.jsonl)（15个审阅锚点）
- [priority_07.jsonl](priority_07.jsonl)（11个审阅锚点）
这101个锚点分别是73待隔离、25需归属或来源复核、3既有CORE回接；不是101独立患者，不能进入确认薛氏亲诊池。每行包含冻结主线原始锚点、机器候选（如存在）、全部所引原记录及固定文件/行/blob。来源记录可能含原案、残段、评语、他医等；不把机器片段统一标成完整医案。

## 全量导出
在已有Git本地仓库（包含固定AUX和主线提交）执行 Node 18+，从仓库根目录运行 `node research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/export_review_envelopes.mjs . /tmp/b87-review-export-new`，目标目录必须未有同名输出。脚本只读 `git show` 固定提交，不写主线；实际生成562个审阅包、101优先审阅包、14补充记录及汇总。验证文件blob和行数，核对主线锚点/机器候选坐标，不重写原字或裁决医生。已在托管JS执行同一核心转换函数、用真实46个固定源文件和主线数组测试；7个优先文件由该函数实际产出，均从远端逐字回读。Node 本地 Git I/O 包装未在Mac执行；未声称专家UI或MVP接入通过。

## 实际测试结果
```json
{
  "same_source_record": true,
  "other_doctor_held_out": true,
  "existing_core": true,
  "none_auto_admitted": true,
  "full_anchor_count": 562,
  "provisional_count": 212,
  "evidence_references": 878,
  "routes": {
    "hold_out_of_confirmed_xue_pending_review": 73,
    "source_match_or_recall_only": 461,
    "attribution_or_source_review_required": 25,
    "existing_core_parallel_not_new": 3
  }
}
```
固定输出文件及脚本全部回读一致：
```json
[
  {
    "path": "research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/REVIEW_EXPORT_20261231/priority_01.jsonl",
    "blob": "72d880a71255cf7a794e0257d61bb0ce0a34999d",
    "exact": true
  },
  {
    "path": "research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/REVIEW_EXPORT_20261231/priority_02.jsonl",
    "blob": "4da02312ee57d262937c85d976c996f47377723c",
    "exact": true
  },
  {
    "path": "research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/REVIEW_EXPORT_20261231/priority_03.jsonl",
    "blob": "45fcff238294d658d536c26b91618d8bb1220360",
    "exact": true
  },
  {
    "path": "research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/REVIEW_EXPORT_20261231/priority_04.jsonl",
    "blob": "1a8cc3af513aa3dc7c558e18045760859fb642b1",
    "exact": true
  },
  {
    "path": "research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/REVIEW_EXPORT_20261231/priority_05.jsonl",
    "blob": "fb001edec788b1e5789fe3d0e405dd04277d1094",
    "exact": true
  },
  {
    "path": "research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/REVIEW_EXPORT_20261231/priority_06.jsonl",
    "blob": "1c5dbc8657424e2912475ee69487771878b235d5",
    "exact": true
  },
  {
    "path": "research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/REVIEW_EXPORT_20261231/priority_07.jsonl",
    "blob": "539c433733085e603de8bd42581d66935e241215",
    "exact": true
  },
  {
    "path": "research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230/export_review_envelopes.mjs",
    "blob": "2311ce0e26dc54c780ee1f1a9c39b9c9c9270f02",
    "exact": true
  }
]
```
既有CORE链接非新增；僧人为同一孩童案第三方，须继续隔离，宋《济生方》来源亦排除薛亲诊。待主线作正式接收与专家页绑定。原料、案界和风险记录不变。
