# XJ-08-AUX｜第二次独立审计后主线可消费接收桥（2026-12-29）
本包实际冻结并读取主线 a3d682a79bab272482e6c7911f32aaa41496ac79、AUX fc8b1a09dc1ef33bdb8df57afb19428902caa619、VR 811db105a1d13adf5e037a142a3d5ca26ada876c；不擅自更新正式案号、主线、原文或译文。B87 仍未明示正式接收，所有新增入口均待接收。

## 先接收真正改变结果的九条来源记录
[PRIORITY_INTAKE.jsonl](PRIORITY_INTAKE.jsonl)：张宽1513、其子1528两独立就诊候选、张碧崖1536旧案外证；温景葵1557同期自述（馆方图位可查，原始图像字节未得）；已补疳字修订（不重新制造版本）；附子五分/五钱、清膈散/清脾散剂次、钱春林明署、卷四双患儿漏索引。九条不是九个独立新患者。原完整记录作为 source_record 保存，固定上游路径、行号也保留。优先做患者别名/病程、他医隔离及译文风险标记。

## 已有正文、白话、书影的可逆挂接
实际读取14个主线候选文件，共1153独立候选ID（B10/11、B18–29），1153/1153在14个VR批次找到同ID、原文字段一致且简体/译文非空；非全库案数。AUX实际首录/覆叠1057条有文本，41条仅图位没有原印转录，3条主线已有四库书影（保留原始引用）；52条本包暂未挂图（卷四剩余，不等于无图）。1101个来源位置有图位记录但不代表完整逐字核验，旧见证直接复用。比较可得的AUX底文与主线均相同；早印差异独立保留。211条为对既有备注词汇机器标记的风险复审队列，不是211处确证错误。

- [BRIDGE_1.jsonl](BRIDGE_1.jsonl)：B10/11、18/19（238条）。
- [BRIDGE_2.jsonl](BRIDGE_2.jsonl)：B20–22（295条）。
- [BRIDGE_3.jsonl](BRIDGE_3.jsonl)：B23–25（305条）。
- [BRIDGE_4.jsonl](BRIDGE_4.jsonl)：B26–29（315条）。
- [RISK_HINTS.jsonl](RISK_HINTS.jsonl)：目标回图优先项，按患者、医者、方剂剂量、否定、死生危重及边界判定；不是新病例。
- [MANIFEST.json](MANIFEST.json)：实际所读文件固定SHA、blob与数量。

### 导入说明
每行 candidate_id 为候选连接键而非患者ID。先用 MANIFEST.mainline_root + batch{batch}/candidates.jsonl 的 mainline_line 取 JSONL 原文，再按 VR root + VRE-B{vr_batch三位}.jsonl 的 vr_line 取简白稿，校验两者 candidate_id 与 original_text 完全一致。witness_ref/path/line 指向不变的AUX独立记录；prior_mainline_scan 的 witness_path 为仓库根相对JSON，按既有candidate_id读取；仅图位不冒称完整转录。source_image中保留asset_id/私库路径或原书图位；旧图只按权限直接打开，不上传公开库。任何早印与电子本不同都不能静默改写原文或把既有白话当成早印译文。展示时保留两版、疑读和施治身份；风险字段仅作提醒而非认定现代用药方案。

目前仍需总控接收后确认患者簇、译文修订、图位实际打开及自由输入检索。其他12-22以后文献增量已有[首批及后续交接流水](../MAINLINE_INTAKE_20261222/README.md)，后续按实质病程/身份/引案优先归并，勿重复复制所有原件。此包仅儿科冻结队列和九条高价值事件补证，不声明整周所有增量已接收。
