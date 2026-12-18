# ChatGPT / Dot 任务发布
只向 rilakkuromi/xue-ji-corpus-assets 的私有 Issues 发单。核对馆藏版本、授权、既有 manifest、原件哈希及校订状态，可靠同版已覆盖则引用旧成果。Issue 正文仅为 job.schema.json 对应的 JSON，标签 ocr:queued。第一版只接受仓主账号创建的任务，勿使用协作者账号代发。样例为占位数据。
```json
{"schema_version":1,"job_id":"example-001","source_id":"example","title":"题名","edition":"版本及卷次","holding_institution":"馆藏机构","catalog_url":"https://example.org/catalog","source_type":"github_release","source_locator":"123456","expected_sha256":null,"page_scope":[1,10],"rights_status":"restricted","priority":5,"task_profile":"paddle-v1"}
```
- 新任务用新的 job_id。优先级数值大者优先，running 先恢复。同一 Issue 运行时勿改正文。取消用 ocr:cancelled。不可仅关闭后继续引用部分结果。
- github_release 填私库数字附件 ID，优先填官方 digest 小写 SHA-256。direct_url 只收无需重定向的公开 HTTPS 文件。iiif 只收 Presentation 2/3 单一画布图像序列，哈希指生成的 PDF，未知可空。local_file 只填已入 inbox 文件名，电子文本用 UTF-8 .txt。不得放凭证、签名 URL 或私人路径。
- 页码为物理页，1 起算，两端包含或 all。original_start 指文件第 1 页对应的原书影编号。优先 paddle-v1。verified-layer 只用于已核同版且确认文字层可靠的 PDF。vertical-v1 仅用于繁体竖排对照。
- 状态 queued → running → ready / blocked / failed。网络失败保留 running，定时重试。ready 仅代表文件回读一致。不得据此判定原文可靠。

对明确为双叶并排、装订线位于正中的书影，可选 paddle-spread-v1。固定在渲染图宽度一半处分割，右半先读，左半后读，附分区 xyxy 与原文。装订偏移、单页、跨版图或横排不适合此配置。原书影保持不变。
