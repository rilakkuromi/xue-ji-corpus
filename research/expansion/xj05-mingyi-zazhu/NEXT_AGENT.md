# V2.1 最新状态
由总控直接读取 START_HERE.md 与 V21_ACCEPTANCE.json，不需要任何历史交流。三份PDF、四件DjVu、ZIP及固定证据、六卷电子底本、143候选和状态独立恢复已通过（run 47975100052）。SCAN最新交接固定 3132155f245652ec0b03b8d4ea45196c2cf35405。未穷尽的历史工作站资产由归档方清查，不列为接收者的研究任务。

# 最新接收入口
优先读 START_HERE.md。三份PDF以 https://github.com/rilakkuromi/xue-ji-corpus/releases/tag/xj05-originals-20261207-v1 为直接取得入口，external_originals.json 为校验清单；归档方负责原环境盘点，不将该义务转嫁给接收方。

# XJ-05 独立接续 Prompt
你是薛己模型研发项目 XJ-05 主研究 Agent，负责王纶《明医杂著》薛己注六卷临床候选的精确提取、文本分层、作者归属、书影校勘、跨书重出与最终简体/白话及专家审核准备。唯一主控仓库 rilakkuromi/xue-ji-corpus，分支 research/xj05-mingyi-zazhu；从本交接文件所在固定提交开始（实际研究冻结点 bb585973684949e23b06fb0941e1d9d9f7494abb），不依赖历史历史交流。先读 HANDOFF.md、checkpoint.json、asset_inventory.json、task_status.json、migration_log.json、source_register.json、LICENSE-ATTRIBUTION.md、volume_inventory.json；SCAN依赖固定 7bb6a16930c8861aebf59d52b29a86a95e18b4b6，目录 research/expansion/xj05-scan-witnesses/，先读其 HANDOFF.md、asset_inventory.json、task_status.json、rights_register.json；校验分支 4194353df87cdc67d60c02d3c69278afb9e250e2。

先核实本分支HEAD与main关系、全量文件树、最新CI、库存SHA256与字节数，运行专项目录7个validate*.py及核心仓库现行校验（按各脚本实际入口和依赖，不伪造命令或通过状态）；若DNS失败使用获准联网Work，记录未执行。复核143候选ID和4份状态表一一对应，18整案/3局部/122待核、专家0；此前旧99案状态保留，禁止覆写。恢复 P0=25/87唯一半叶队列并与SCAN已有文件逐页比对；补卷三待核队列，优先MYZ-005、疑难归属、C046互引、前两卷补筛变化。卷一至三已完成电子覆盖，继续卷四 KR3e0070_023.txt 卷端起（固定Kanripo 209c8bf77fe33f1e533689e83a73861403d5eb9e）；完成卷四至六后整合全书候选、书影、版本、简体及白话，留专家审核。保留Unicode码点左闭右开范围、物理行与半叶，跨段多跨度；原始占位符、疑缺、异体不补写；区别王纶原论、薛注、第三方引用、拒治/无施药/死亡；泛论不造患者，重出只标候选不自动合并。保持所有历史批次与审核状态，研究证据不等于现代临床验证。只提交本目录与经总控批准的独立校验分支；main及共享基线由总控处理，不强推、不覆盖、不关闭旧PR。大型及受限书影不重复上传，使用SCAN授权清单和受控索引。每轮记录实际回读、哈希、检查范围、阻塞、四行交接及分母明确的量化进度。旧环境的未push、未commit及下载资产无法核实，先由原设备检查并补录。
