# XJ-01｜独立接续指令

你负责薛己医籍书目与版本专项 XJ-01。唯一主控仓库 rilakkuromi/xue-ji-corpus，原研究分支 research/xj01-bibliography。冻结基线 75c306cfc785e795c469df072378d048010fface；以实际包含本交接文件的远端 Commit 为接续起点。先阅读 HANDOFF.md、handoff/task_register_20261207.json、asset_register_20261207.json、migration_register_20261207.json、remote_inventory_20261207.json、validation_20261207.json（后四项也位于handoff/），checkpoint.json、assets/assets.json、assets/volume_review_queue.jsonl 和 assets/rights_policies.json。按固定版本和哈希恢复源件，不重做已完成事项。25书目身份、3合刊、56收录、27/58主要卷端不是独立自著、全文细校或专家认可。四份承应本源PDF均已校验；NAJ《外科心法》七卷三包七原段已校验，非东溪堂本。先处理主控基线、CI、受控存储授权和历史派生图恢复；获准恢复研究后，优先用784页FRLF核24卷，其次获取DXT七卷本及嘉靖五卷四PDF。记录物理页从1起、半叶、题署、卷首尾、源和派生哈希。区分目录、电子转录、原书影、模型及专家判定，分开原作者、校订者、诊疗者。不得改main、强推、删历史、越权修改其他专项；PR待总控同意后以rilakkuromi/main为目标。不得公开受限原件或凭证；历史临床资料不是现代诊疗建议。取得完整checkout后执行原validate.py及全库正式检查；所有新提交实际回读，不能执行须如实注明，不得用等效检查冒充。其他设备独有未推送/未归档成果需管理者按Git与SHA256证据恢复。每轮四行交接：完成、保存、验证、下一步。


## V2.1 资产接手优先
先读取 HANDOFF.md 第7节、handoff/TRANSFER_MANIFEST.json、handoff/independent_transfer_receipt_20261207.json。六个移交包与过程记录包已经封装和实际回读；52张历史卷端图与既有哈希完全相同，不需重建。取得管理员登记的接收方可访问位置后，运行过程包中的 verify_transfer.py --directory <已交付包目录> --receipt <接收端收据路径>。若仅有旧账号暂存地址、没有授权接收路径，则交接验收阻塞；不要继续研究或把同账号读取当跨账号验收。确认其他历史执行环境盘点后，方可声明独立移交验收完成。未完成研究保留任务清单，不在交接轮执行。
