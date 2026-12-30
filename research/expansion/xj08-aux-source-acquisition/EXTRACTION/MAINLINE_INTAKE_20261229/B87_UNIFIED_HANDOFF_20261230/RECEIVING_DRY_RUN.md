# B87 接收端独立只读试跑（2026-12-30 北京时间 10:59）

独立审阅：此前用户委托的第二轮 Work 审计的接续验证。仅临时内存副本，不修改接收分支、不代替主线正式接收。

- 固定输入：[AUX 71b0169b](https://github.com/rilakkuromi/xue-ji-corpus/tree/71b0169b923aeb209644678cf51a2c3197a914c0/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230)，四表562行、878引用指针，212机器段仍为原候选口径。
- 实际接收分支 HEAD：[a3d682a79](https://github.com/rilakkuromi/xue-ji-corpus/commit/a3d682a79bab272482e6c7911f32aaa41496ac79)，未有正式接收记录。临时解析4锚点准确回接B87原数组位置，F38、F39、F43、F44 blob与清单一致。不是逐图终校。

| 控制 | 证据层实际结果 | 现有专家端 |
|---|---|---|
| W0386-A003/A004 | 通过；F39第6行同一来源段、159–160页，吕沧洲诊十二岁患儿，僧人为第三方，均隔离 | 未接入 |
| W0461-A001 | 通过；F43第13行，医方类聚46R有严氏济生方题署、52L–53R为案文；F44另有全文，排除薛氏亲诊 | 未接入 |
| W0015-A001 | 通过；F38第1行，晚本119–120页有迎薛至診、早本30R–30L；所附旧案原文与CORE XJ-WKSY-C-V1-P066-1固定记录完全一致 | 未接入 |
| F46 L0361补充 | 证据核对通过；原文有先改善、后痊、次年死亡的连续病程，不可呈现为持续痊愈；F46独立于B87锚点 | 转归展示无法验证 |

[检索程序](https://github.com/rilakkuromi/xue-ji-corpus/tree/3116f6185bba741c0a7ff7f7a5d7041731370d23/research/retrieval_smoke_v1) 实际复跑10题，输出与旧归档一致，但内嵌资料和输出未含指定控制ID。[专家审核工程](https://github.com/rilakkuromi/xue-ji-corpus/tree/a52b94bbc1aa9678e1a96e735a6efb3423faa017/research/expert-review) 两批各10案的选择表无指定ID，现有机制仅校验审核意见所属案号和版本，不能直接消费AUX索引；并未运行新增浏览器端展示。

**结论：证据层三组通过，新增语料的实际接收、检索和专家页面呈现未通过端到端验证。** 下一实质依赖是接收及展示接口：主线先在临时接收副本按该索引分别处理隔离、既有案回接与转归，保留来源指针，并由主线作正式验收；不能把562锚点导入为562个新病例。AUX不修改main或接收分支，不再重复统计这一批。
