# CORE 八书全量白话译解 V1（XJ-VR 扩充）
 
截至 2026-12-16，批次 VFC-B069：固定 1532 案，沿用 160 案，累计新增模型译解 1372 案，待译 0 案；固定 CORE 记录覆盖率 100%。隔离 7 案均已有白话，但仍保持默认检索排除。此覆盖率仅针对冻结 CORE 的 1532 条记录，不代表薛己存世文本已全部发现。隔离 7 案均已有白话，缺译 0 案。白话不改变原检索准入，未获得专家审定，不作现代临床诊断或治疗建议。

## 固定来源与分支
- CORE：`ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3`，`outputs/薛己核心医案_结构化样本.md`，Git blob `e8459e27e93711c44357fafcf7d106f97ecaca26`。
- 历史白话：`fbc559edb7e7879c520d9f160af63823fe0655d9`。本分支由该提交建立，因为其 CORE 文件 blob 与冻结 CORE 完全相同，且已有白话、简体证据均在分支历史中；无需复制或修改历史成品。
- 独立目录仅为 `research/vernacular_full_core_v1/`。

## 交付及调用
- [coverage.jsonl](coverage.jsonl)：1532 个唯一 case_id；逐案登记出处、白话定位、隔离状态、简体稿及书影清单位置。已有译文和新增草稿分开标识，不意味着专家审定。
- [pending.jsonl](pending.jsonl)：17 个缺译案；顺序承袭冻结语料的案号排列，隔离待核案单独标识。后续可对常见检索主题作优先排序，不删不漏。
- [VFC-B001.jsonl](batches/VFC-B001.jsonl)：八书各两案的实译（16案），固定提交 `363aa28ab3f2fda58e82dc4f6fe8d29cda9b9170`，blob `72268a51f51862b2f2b8b4ffba45cb7529eab3ae`。
- [validation-B001.json](validation-B001.json)：实际程序检查结果。覆盖表、待办表与本批全部远端回读；覆盖 1532 条、待办 1356 条、本批 16 条，交叉检查零错误。另实际读取全部旧15批，160条的 source_blob、source_path、批次归属和隔离标记逐一与 case_sources.json 一致，无空译文、无重复、无越界；旧15批 Git blob 均与既有 assets.json 相符。此项并非重新逐个下载160个简体文件或再次审定译意。
 
演示程序加载 coverage.jsonl，按 case_id 查找：
1. 默认检索先遵循 source_default_retrieval_excluded；true 则不返回给普通演示检索，即使有译文。
2. translation_ref 为 null 时显示尚无白话；否则读取指定 commit/path 的 JSONL，并依 case_id 匹配唯一记录（新批 line 是从1起算的定位辅助）；展示 translation、translation_uncertainties、source_pending、translation_status。勿将 null 或缺失条目当作译文。
3. source_location 对应 CORE；新批 source_span 和 frozen_case_text 精确引用固定结构化案文；旧批 source_commit/path/blob 仍为历史简体稿来源，不修改历史字段含义。
4. simplified_reading_ref 为 null 表示不在固定简体进度索引；否则按固定 commit/path 读取。scan_manifest_lines 为固定 CORE 的 research/scan_images/manifest.jsonl 的1起算行号，逐行可取得 image_path、source_page、column_location、image_status、witness_id 等。图像可用性按 manifest 状态和实际文件访问判断，不将缺图阻断可用译解。
5. 既有白话、简体稿、书影索引来自固定版；不依赖 main 或旧 ChatGPT 账户。

## 字段契约
旧白话 JSONL 原样保留。新批使用既有 case_id、work_id、source_repo、source_commit、source_path、source_blob、source_url、translation、translation_uncertainties、source_pending、translation_status、clinical_use_eligible、source_default_retrieval_excluded、model_review_* 等字段。新字段：
- source_location：固定案出处；source_span：固定来源段落/行及左闭右开偏移和续段；frozen_case_text：冻结结构化案文完整文本。source_blob 指全 CORE 文件 Git blob，结合案号及跨度可确定单案，不冒称逐案 SHA-256。
- source_retrieval_status：直接继承冻结案元数据；simplified_reading_ref、simplified_reading_status：简体索引状态；scan_refs、scan_status：书影索引状态；batch_id：可恢复批次编号。
- coverage_state：existing_aligned（旧译案号/核心版本已对齐，不代表专家审核）、new_draft（新增模型译文）、missing（缺译）。隔离是与覆盖状态独立的维度；如后续发现案界或源版本不匹配，改为 existing_needs_review 并注明问题，不覆盖旧稿。
- translation_ref：固定 commit/path/blob 及 case_id 或行号；scan_manifest_lines：固定清单行号；pending.priority：book_order 或 isolated_manual_review。
 
## 后续核验
固定 CORE 的 1532 案白话初稿现已全部覆盖，pending.jsonl 为空。下一阶段转入全量质量复核：旧 160 案与固定案号对齐检查、译文与冻结原文逐案对照、书影复核、疑难句校勘、专家审定及 CI 结果核查。7 个隔离案虽已有白话，仍保持默认检索排除。此处 100% 仅表示固定 CORE 的 1532 条记录均有对应白话，不表示薛己存世医籍与医案已穷尽；XJ-04、XJ-08 后续发现的新文本，应先建立新的冻结案号，再增量登记与翻译。
 
首批新16案均无固定简体/书影条目，直接据冻结案文译解，明确未逐案校勘。模型回读不等于独立专家审核；书影二进制未重验。CI另行确认，不将程序检查冒称全库CI成功。

## VFC-B002 续接记录
- [VFC-B002.jsonl](batches/VFC-B002.jsonl)：《内科摘要》卷上首篇连续缺译10案（P004、P005、P006、P007、P009、P010、P011、P012、P013-1、P013-2），固定提交 `a4b612250c8fb27f1ba44feeb7321a00e3941233`，blob `7cf851597f41d5f83f69d3563a818d8004dc17db`。
- [validation-B002.json](validation-B002.json)：远端回读验证，10案原文、定位、偏移、译解状态及隔离标记符合冻结语料；176个旧引用未修改。待办1346案，隔离缺译4案。未做书影校勘或专家审定。
- 下一批 `VFC-B003`，首个待办 `XJ-NKZY-C-V1-P014-1`。继续依原字段契约工作。

## VFC-B003 续接记录
- [VFC-B003.jsonl](batches/VFC-B003.jsonl)：《内科摘要》卷上首篇连续缺译20案，含 P022-1、P024-1 两个隔离案，固定提交 `2d0cda6ebdffa8ef4e6794823f25acdbf921e10c`，blob `17f892ec396bf1e2bb3c28a118c79560f83164f9`。
- [validation-B003.json](validation-B003.json)：远端回读校验，20案原文、定位、偏移、译解状态及隔离标记符合冻结语料；186个旧引用未修改。待办1326案，隔离缺译2案。未做书影校勘或专家审定。
- VFC-B002 的固定提交 `f4db58d645b913b13a3157d52690ae62943350c4` 的 push validate-corpus 已通过；B003 最终检查点 6926097ade3bb91e1ef85591dd7d8cb8ae4bfe3d 的 push CI 已确认成功（run 49462315178）。
- 下一批 `VFC-B004`，首个待办 `XJ-NKZY-C-V1-P040-1`。继续依原字段契约工作。

## VFC-B004 续接记录
- [VFC-B004.jsonl](batches/VFC-B004.jsonl)：《内科摘要》卷上连续缺译20案（P040-1 至 P064-1，按待办顺序跳过已有译解）；固定提交 `28f940c41f2b8014f892910048dffa06036a0bda`，blob `09d6596b31965a01289aa8ed05320c1f36b924d4`。
- [validation-B004.json](validation-B004.json)：20案冻结文本及字符跨度核对、批次回读、覆盖及待办集合校验；206个既有译解引用不改。累计226案，待办1306案，隔离缺译2案。P040跨段末尾原为逗号，未补写；P058-2干支疑字保留。未重验书影或专家审定。
- 下一批 VFC-B005，首个待办 `XJ-NKZY-C-V1-P065-1`。CI 待查询。

## VFC-B005 续接记录
- [VFC-B005.jsonl](batches/VFC-B005.jsonl)：《内科摘要》卷上连续缺译20案（P065-1 至 P085-1，按待办顺序）；固定提交 `0e53848b0701cbf5f1b8ced4a02bed2e26384a13`，blob `6adfcc7dee5e3d43c46813d3d8469aab9491b23f`。
- [validation-B005.json](validation-B005.json)：20案冻结文本、字符跨度、覆盖及待办集合校验；226个既有译解引用未改。累计246案，待办1286案，隔离缺译1案。P071 仍隔离，保留尺/足脉异文与未用药观察叙事；P069 书信及医者发言分开。无新增书影或专家审定。
- 下一批 VFC-B006，首个待办 `XJ-NKZY-C-V1-P086-1`。CI 待查询。

## VFC-B006 续接记录
- [VFC-B006.jsonl](batches/VFC-B006.jsonl)：《内科摘要》卷上连续缺译20案（P086-1 至 P110-1，按待办顺序）；固定提交 `97a437fc69dffbdfd10b4825d9985e7b97c995cc`，blob `e914235a85dd1acb49c643dc136b78484bf00d7e`。
- [validation-B006.json](validation-B006.json)：冻结文本、字符跨度、覆盖及待办集合校验；246个既有译解引用未改。累计266案，待办1266案，隔离缺译1案。P089两案分列；P098-2注明所参照前案；P099不将拟议治法作为实际施治。无新增书影或专家审定。
- 下一批 VFC-B007，首个待办 `XJ-NKZY-C-V1-P111-1`。CI 待查询。

## VFC-B007 续接记录
- [VFC-B007.jsonl](batches/VFC-B007.jsonl)：《内科摘要》卷上连续缺译20案（P111-1 至 P136-1，按待办顺序）；固定提交 `a27252da40cd796de3ed827e81c273450b9d592d`，blob `0748de95bd66a36ce0dd7ae329ec8f781711b36b`。
- [validation-B007.json](validation-B007.json)：冻结文本、字符跨度、覆盖及待办集合校验；266个既有译解引用未改。累计286案，待办1246案，隔离缺译1案。P125不将拟议治法作为实际施治；P131句读及P132疑字明确待核。无新增书影或专家审定。
- 下一批 VFC-B008，首个待办 `XJ-NKZY-C-V2-P001-1`。CI 待查询。

## VFC-B008 续接记录
- [VFC-B008.jsonl](batches/VFC-B008.jsonl)：《内科摘要》卷下首批缺译20案（P001-1 至 P021-1，按待办顺序）；固定提交 `17e2b7f8ca00f9c1529e0dcf564621d6d5880e27`，blob `1302d40aab2c06c8172723829952ac9f3b0121d1`。
- [validation-B008.json](validation-B008.json)：冻结文本、字符跨度、覆盖及待办集合校验；286个既有译解引用未改。累计306案，待办1226案，隔离缺译1案。P012两案分别译个体跨度，并在说明中单列共享治法及转归单元，不将共享文字混入个体冻结文本；P006疑字及P021不明确转归保留。无新增书影或专家审定。
- 下一批 VFC-B009，首个待办 `XJ-NKZY-C-V2-P022-1`。CI 待查询。

## VFC-B009 续接记录
- [VFC-B009.jsonl](batches/VFC-B009.jsonl)：《内科摘要》卷下缺译20案（P022-1 至 P043-1，按待办顺序）；固定提交 `7584f47efe4b47775f95d5d219ba25e4363b4498`，blob `a8699c27269aa41b071d229d7951abf4847cc170`。
- [validation-B009.json](validation-B009.json)：冻结文本、字符跨度、覆盖及待办集合校验；306个既有译解引用未改。累计326案，待办1206案，隔离缺译1案。P022署名与病案正文分开；P030两案分列；P038/P041前案指称注明；P040保留冻结方药并标注异文状态。无新增书影或专家审定。
- 复审发现前批 P014-1 “小便如故”主译文宜改为“小便仍如先前一样（尚未改善）”，已在本批 validation 的 prior_review_followup 登记修订建议，未覆盖旧稿或修改其引用。后续模型复审时优先处理。
- CI：B004–B006 已查询成功（runs 49466618544、49467010493、49467390405）；B007/B008 尚待终验。
- 下一批 VFC-B010，首个待办 `XJ-NKZY-C-V2-P045-1`。CI 待查询。

## VFC-B010 续接记录
- [VFC-B010.jsonl](batches/VFC-B010.jsonl)：《内科摘要》卷下缺译20案（P045-1 至 P067-1，按待办顺序）；固定提交 `02b4dc5190c1e2d19d51e78043986a106d8507bc`，blob `6a5ad9064ed331ad4af934b3e646233126f38c6e`。
- [VFC-B010-R01.jsonl](revisions/VFC-B010-R01.jsonl)：P014-1 版本化修订，“小便如故”改译“小便仍如先前一样，尚未改善”，旧稿及旧引用原样保留；coverage 指向修订版，不重复增加案数。固定提交 `02b4dc5190c1e2d19d51e78043986a106d8507bc`，blob `a290eb8836e7268b0a89b1bbca5491726159f4eb`。
- [validation-B010.json](validation-B010.json)：20个新增及1个修订引用校验；325个其他既有译解引用未改。累计346案，待办1186案，隔离缺译1案。P045/P066保留近似病案的不同加味，P054为薛己自述，P061未记实际施治，P063/P064注明亲属关系。无新增书影或专家审定。
- CI：B007、B008 已查询成功（runs 49467822209、49468734897）；B009 尚待终验。
- 下一批 VFC-B011，首个待办 `XJ-NKZY-C-V2-P068-1`。

## VFC-B011 续接记录
- [VFC-B011.jsonl](batches/VFC-B011.jsonl)：《内科摘要》卷下最后24个缺译案（P068-1 至 P091-1，按待办顺序）；固定提交 `dbcb579c6b1b101f9638f01e1b3c0356410c6109`，blob `8b0d714d344d0e626ff117c99b83c7c1713463c2`。
- [validation-B011.json](validation-B011.json)：24个新增引用校验；346个既有译解引用未改，包含 B010-R01 修订引用。累计370案，待办1162案。内科摘要216/216，卷上卷下缺译均为0；7个隔离案已有白话但保持原排除状态。P073三案分别译个体跨度，另引共享治法转归；P083保留正文“府庠”和元数据“府癢”不一致疑点。无新增书影或专家审定。
- 本轮为了整书收尾采用24案，不再机械拆分最后4案。下一批 VFC-B012 转《女科撮要》，首个待办 `XJ-NKCZ-C-V1-P006-1`。CI 待查询。

## 内科摘要整书验收（B011）
- [book-audit-NKZY.json](book-audit-NKZY.json)：从固定 CORE 独立抽取216案号，逐一回读15个固定提交/路径引用，216/216 可读，196份新增译稿冻结案文逐字一致，20份历史译稿引用可读，零错误。覆盖100%不等于专家审定，7个隔离案继续排除。此验收不改变任何译文、覆盖或待办记录。
- 后续整书收尾沿用同一验收方法；发现译意问题按 B010-R01 的版本化修订流程处理，保留原始稿及引用。

## VFC-B012 续接记录
- [VFC-B012.jsonl](batches/VFC-B012.jsonl)：《女科撮要》卷上首批20个缺译案（P006-1 至 P034-1，按待办顺序）；固定提交 `5395c951e63cf37dbab1e17d04a5032828b35fb1`，blob `216ac685980f2757580c9bd7c70b86524b63fd2d`。
- [validation-B012.json](validation-B012.json)：20个新增引用校验；370个既有译解引用未改。累计390案，待办1142案；女科撮要42/185，内科摘要216/216，7个隔离案保持排除。P008倏热往来不补寒字，P014东垣引文独立，P015未传寒中疑字待核，P021受孕叙事不推为现代因果，P028区分拟议和实际用药。无新增书影或专家审定。
- 下一批 VFC-B013，首个待办 `XJ-NKCZ-C-V1-P035-1`。CI：B009已查成功（49470344403），B010、B011及整书验收提交待终验。

## VFC-B013 续接记录
- [VFC-B013.jsonl](batches/VFC-B013.jsonl)：《女科撮要》卷上20个缺译案（P035-1 至 P060-1，按待办顺序）；固定提交 `3fc47cf9d25557dfd31771e8190167da3653bcb4`，blob `a6a11466625512a0af05d09ca62778c9c81ca807`。
- [validation-B013.json](validation-B013.json)：20个新增引用校验；390个既有译解引用未改。累计410案，待办1122案；女科撮要62/185，内科摘要216/216，7个隔离案保持排除。P041/P042分别保留方乾、归大化自署叙述视角，署名单元不混入冻结案文；P042胎成受伤仅属他人判断；P049各百余剂按原文；P058验不扩为痊愈；P059若有一核不确认为实体肿物。无新增书影或专家审定。
- 下一批 VFC-B014，首个待办 `XJ-NKCZ-C-V1-P061-1`。CI：前批运行状态需继续查验。

## VFC-B014 续接记录
- [VFC-B014.jsonl](batches/VFC-B014.jsonl)：《女科撮要》卷上20个缺译案（P061-1 至 P091-1，按待办顺序）；固定提交 `e00cbd02ba87ba5445c1f73ee5698a0e03ef4a61`，blob `ad67cd4b7fc64ca5a459cb22389e9a00f533a386`。
- [validation-B014.json](validation-B014.json)：20个新增引用校验；410个既有译解引用未改。累计430案，待办1102案；女科撮要82/185，内科摘要216/216，7个隔离案保持排除。P065/P066血分水分区别于其他语境；P079冻结跨度逗号结束；P082仅观察，无实际施药；P083区分拟议治法及他人实际用药；P090保留附子八物；P091痛风保留历史病名。无新增书影或专家审定。
- 下一批 VFC-B015，首个待办 `XJ-NKCZ-C-V1-P092-1`。CI：B010、B011、内科摘要整书验收及B012已核验成功；B013待终验。

## VFC-B015 续接记录
- [VFC-B015.jsonl](batches/VFC-B015.jsonl)：《女科撮要》卷上20个缺译案（P092-1 至 P123-1，按待办顺序）；固定提交 `0e44189fddb1ae3024e469686599e9e93c9d5279`，blob `7283a052f120d8cefabe79a797308cea1fefb90d`。
- [validation-B015.json](validation-B015.json)：20个新增引用校验；430个既有译解引用未改。累计450案，待办1082案；女科撮要102/185，内科摘要216/216，7个隔离案保持排除。P095保留历史计量贴，P099两案分列，P100未记实际施治，P104三阶段转归，P115结核不等于现代结核病，P118/P121针排脓与初拒绝分开，P123乳岩不等于现代确诊乳腺癌。无新增书影或专家审定。
- 下一批 VFC-B016，首个待办 `XJ-NKCZ-C-V1-P124-1`。CI：B013、B014待终验。

## VFC-B016 续接记录
- [VFC-B016.jsonl](batches/VFC-B016.jsonl)：《女科撮要》卷上20个缺译案（P124-1 至 P153-1，按待办顺序）；固定提交 `0b5ab094de83e54ae36ef0c008992e75efeb714a`，blob `849e5deccc879d8e4de8608116394c001efcc94c`。
- [validation-B016.json](validation-B016.json)：20个新增引用校验；450个既有译解引用未改。累计470案，待办1062案；女科撮要122/185，内科摘要216/216，7个隔离案保持排除。P124核对尤至英署名并区分家属疗效评价；P133不擅定初潮；P139保留入朝疑义；P140下血来源不明；P148不将挺出物确诊为现代脱垂；P149保留残余内热；P153不推断具体交接情形。无新增书影或专家审定。
- 下一批 VFC-B017，首个待办 `XJ-NKCZ-C-V1-P154-1`。CI：B013已核验成功（49474083611），B014、B015待终验。

## VFC-B017 续接记录
- [VFC-B017.jsonl](batches/VFC-B017.jsonl)：《女科撮要》卷上最后2个缺译案（P154-1、P156-1）及卷下18案（P003-1至P026-1，按待办顺序）；固定提交 `382ebb35c78da7cba6036bf091b27406482f1d34`，blob `0f47389e19b40ec26cb3341a40091999aa124e2e`。
- [validation-B017.json](validation-B017.json)：20个新增引用校验；470个既有译解引用未改。累计490案，待办1042案；女科撮要142/185，卷上123/123，卷下19/62；内科摘要216/216；7个隔离案保持排除。卷下P008句读待核，P020核对陈逊署名及薛己诊治者，P023分别保留薛己家属病案与稳婆转述，古代产科处置及因果解释不作为现代医学指导。无新增书影或专家审定。
- 下一批 VFC-B018，首个待办 `XJ-NKCZ-C-V2-P027-1`。CI：B014–B016查询仍在运行。

## VFC-B018 续接记录
- [VFC-B018.jsonl](batches/VFC-B018.jsonl)：《女科撮要》卷下20个缺译案（P027-1至P055-1，按待办顺序）；固定提交 `07832ecd3d46a988caa27c03caae8db5b60dde89`，blob `4975673acaca31a7b2014d1e80055aed4fb1c99e`。
- [validation-B018.json](validation-B018.json)：20案冻结文本、字符跨度、覆盖与待办集合核对；490个既有引用未改。累计510案，待办1022案；女科撮要162/185（卷上123/123，卷下39/62），内科摘要216/216。P034保留稚女与年龄疑义，P041不推定脱落组织性质，P044保留冻结读法及剂量歧义，P046保留个案界限，P050不补写产后。7个隔离案保持排除。未新增书影校勘或专家审定。
- 下一批 VFC-B019，首个待办 `XJ-NKCZ-C-V2-P056-1`。CI待查询。

## VFC-B019 续接记录
- [VFC-B019.jsonl](batches/VFC-B019.jsonl)：《女科撮要》卷下最后23个缺译案（P056-1至P095-1，按待办顺序）；固定提交 `0e8306a3e62f4838941dff7f0aa6bfff79c82a30`，blob `6c60d712a17ba63b8a7a035948accaf7604a3110`。
- [validation-B019.json](validation-B019.json)：23案冻结文本、跨度、覆盖与待办集合核对；510个既有引用未改。累计533案，待办999案；女科撮要185/185（卷上123/123，卷下62/62），内科摘要216/216。P061区分旁人报死与苏醒，P067便血与血崩分开，P071无明确痊愈，P075区分拟议和实治及病情加重，P080两案独立，P095疑句与冻结方名保留。7个隔离案保持排除。未新增书影校勘或专家审定。
- 下一批 VFC-B020 转《外科枢要》，首个待办 `XJ-WKSY-C-V1-P037-1`。整书独立引用验收另记；CI待查询。

## 女科撮要整书验收（B019）
- [book-audit-NKCZ.json](book-audit-NKCZ.json)：固定 CORE 独立抽取185案号，逐一回读11个固定提交/路径引用；185/185可读，165份新增译稿冻结案文及字符跨度逐一一致，20份历史译稿引用可读，零错误。卷上123/123，卷下62/62；未新增书影校勘或专家审定。验收记录固定提交 `5607614e2fb81af49bc1fa4cb149e0d3b84acf1c`。
- B018 CI 49478958852 正在运行；B019 CI 49480311977 和整书验收 CI 49480400790 排队中（本次查询）。
- 下一批 VFC-B020，《外科枢要》卷一 `XJ-WKSY-C-V1-P037-1`，按现有顺序处理，保留具名人物与历史疮疡术语。

## VFC-B020 续接记录
- [VFC-B020.jsonl](batches/VFC-B020.jsonl)：《外科枢要》卷一连续缺译20案（P037-1至P075-1，按待办顺序）；固定提交 `1e7aa4fbc7fb88dae401f2c98a3b0d7297393d78`，blob `323625dcdec28771256126c7f97eae66547006e8`。
- [validation-B020.json](validation-B020.json)：20案冻结文本、跨度及覆盖/待办远端回读；533个既有译解引用未修改。累计553案，待办979案；外科枢要42/277。P058精虛氣節疑读、P060拟议与实治、P066家属叙述及引书区分、P071多次转归；高风险历史大剂量原文保留，白话不重列可操作计量。7个隔离案保持排除。未新增书影校勘或专家审定。
- 下一批 VFC-B021，首个待办 `XJ-WKSY-C-V1-P076-1`。CI待查询。

## VFC-B021 续接记录
- [VFC-B021.jsonl](batches/VFC-B021.jsonl)：《外科枢要》卷一最后10个缺译案（P076-1至P100-1）、卷二前10个缺译案（P003-1至P015-1，按待办顺序）；固定提交 `9a11e8e7814485e2388d8123c5ac52797b8959c2`，blob `706f1cc64cf74aa01ddab6f87e1097e9ea15b9fa`。
- [validation-B021.json](validation-B021.json)：20案冻结文本、跨度及覆盖/待办远端回读；553个既有译解引用未修改。累计573案，待办959案；外科枢要62/277，卷一39/39。P076苏不等于痊愈、P077/P088便义不强定、P090曬疑字、P096髮躁疑字、P099/P100真实死亡、卷二P004两次病程分开；高风险历史处置原文保留。7个隔离案保持排除。未新增书影校勘或专家审定。
- B020 CI：[{"id":49482699750,"status":"in_progress","conclusion":null}]；B021 CI待查询。下一批 VFC-B022，首个待办 `XJ-WKSY-C-V2-P016-1`。

## VFC-B022 续接记录
- [VFC-B022.jsonl](batches/VFC-B022.jsonl)：《外科枢要》卷二20个缺译案（P016-1至P044-1，按待办顺序）；固定提交 `eb18c82974dde15d9f9763876c1b940054bf3b43`，blob `e3e3d5fc605255a0cf7144b5dd78f7a0ee32931a`。
- [validation-B022.json](validation-B022.json)：20案冻结文本、跨度及覆盖/待办远端回读；573个既有译解引用未修改。累计593案，待办939案；外科枢要82/277，卷二35/118。P031两个独立案界及共享单元另标；P016拟议与实治、P017发言归属及反事实、P032不起疑义、P038死亡、P044分阶段转归保留。7个隔离案保持排除。未新增书影校勘或专家审定。
- B020/B021 CI：[{"batch":"B020","commit":"71190f3997ca502752ccf85759c52c4572a14b7e","runs":[{"id":49482699750,"status":"completed","conclusion":"success"}]},{"batch":"B021","commit":"af4e06b3ac7e2f71fff656ef22fa0a002425a5f3","runs":[{"id":49483715487,"status":"in_progress","conclusion":null}]}]；B022 CI待查询。下一批 VFC-B023，首个待办 `XJ-WKSY-C-V2-P048-1`。

## VFC-B023 续接记录
- [VFC-B023.jsonl](batches/VFC-B023.jsonl)：《外科枢要》卷二20个缺译案（P048-1至P075-1，按待办顺序）；固定提交 `096c88bde4ac7c3e828e90b77bc8221e734064f4`，blob `2d547ff95ac221aa8cbfe9026cb44cb19b6a4aa5`。
- [validation-B023.json](validation-B023.json)：20案冻结文本、跨度及覆盖/待办远端回读；593个既有译解引用未修改。累计613案，待办919案；外科枢要102/277，卷二55/118。P054预测与真实死亡分开、P055患处不起与患者转归区分、P056左右尺脉差异保留、P060五味疑义、P066他人针刺及反事实、P067拟议与实际处置、P071/P062复发、P072善饮、P075安不扩为痊愈。7个隔离案保持排除。未新增书影校勘或专家审定。
- B021/B022 CI：[{"batch":"B021","commit":"af4e06b3ac7e2f71fff656ef22fa0a002425a5f3","runs":[{"id":49483715487,"status":"in_progress","conclusion":null}]},{"batch":"B022","commit":"d86c8dacd821867a0f2436f2aad4d8caa794982d","runs":[{"id":49485125888,"status":"in_progress","conclusion":null}]}]；B023 CI待查询。下一批 VFC-B024，首个待办 `XJ-WKSY-C-V2-P076-1`。

## VFC-B024 续接记录
- [VFC-B024.jsonl](batches/VFC-B024.jsonl)：《外科枢要》卷二20个缺译案（P076-1至P106-1，按待办顺序）；固定提交 `029a2b8d25012457fa8239276c293a5ad71165c1`，blob `4c76cc8c8a45259f79a0bc64d7c49a594f5376d2`。
- [validation-B024.json](validation-B024.json)：20案冻结文本、跨度及覆盖/待办远端回读；613个既有译解引用未修改。累计633案，待办899案；外科枢要122/277，卷二75/118。P077心患疑字、P078否定判断、P079型克疑字及死亡、P084/P092拟议与实际、P088/P092安不扩为痊愈、P093栝子仁汤原名、P099病程与疮敛、P101膿㨮疑义、P102𡠚姻疑字及巫者承诺与真实死亡区分。7个隔离案保持排除。未新增书影校勘或专家审定。
- B021/B022/B023 CI：[{"batch":"B021","commit":"af4e06b3ac7e2f71fff656ef22fa0a002425a5f3","runs":[{"id":49483715487,"status":"completed","conclusion":"success"}]},{"batch":"B022","commit":"d86c8dacd821867a0f2436f2aad4d8caa794982d","runs":[{"id":49485125888,"status":"in_progress","conclusion":null}]},{"batch":"B023","commit":"b770292fbdc8febe164a62fe2c98f40f9a07751f","runs":[{"id":49486993820,"status":"in_progress","conclusion":null}]}]；B024 CI待查询。下一批 VFC-B025，首个待办 `XJ-WKSY-C-V2-P107-1`。

## VFC-B025 续接记录
- [VFC-B025.jsonl](batches/VFC-B025.jsonl)：《外科枢要》卷二20个缺译案（P107-1至P138-1，按待办顺序）；固定提交 `6f97cbe037633da976a64214eab19bf581b6f93f`，blob `f06cfbfccb10f4ccd15064033a1fb50abc63110e`。
- [validation-B025.json](validation-B025.json)：20案冻结文本、跨度及覆盖/待办远端回读；633个既有译解引用未修改。累计653案，待办879案；外科枢要142/277，卷二95/118。P110拟议治法与一般逆证、P111有限好转及他人承诺、P118附子毒性顾虑、P125残余症状、P127病变数量、P130两次病程、P131类比、P132/P138首次处方服用不明。7个隔离案保持排除。未新增书影校勘或专家审定。
- B022/B023/B024 CI：[{"batch":"B022","commit":"d86c8dacd821867a0f2436f2aad4d8caa794982d","runs":[{"id":49485125888,"status":"completed","conclusion":"success"}]},{"batch":"B023","commit":"b770292fbdc8febe164a62fe2c98f40f9a07751f","runs":[{"id":49486993820,"status":"in_progress","conclusion":null}]},{"batch":"B024","commit":"6b230a5d29d09f2a798b2291c805daa9341621db","runs":[{"id":49488138176,"status":"queued","conclusion":null}]}]；B025 CI待查询。下一批 VFC-B026，首个待办 `XJ-WKSY-C-V2-P139-1`。

## VFC-B026 续接记录
- [VFC-B026.jsonl](batches/VFC-B026.jsonl)：《外科枢要》卷二最后23个缺译案（P139-1至P166-1，按待办顺序）；固定提交 `9c4e1834681e1d0870d2bbd15f869d8bbcf447b7`，blob `ba29171bc30367bf014efab2d9de5fbc728c208a`。
- [validation-B026.json](validation-B026.json)：23案冻结案文、跨度、覆盖与待办远端回读；653个既有译解引用未改。累计676案，待办856案；外科枢要165/277，卷一39/39，卷二118/118，卷三8/120。P142两人分案，P146三阶段病程，P149两臂原读，P155腐骨数量疑义，P158间足及预后警示，P162建议与实治区分，P166血止三四及实际死亡。7个隔离案保持排除。未新增书影校勘或专家审定。
- B023/B024/B025 CI：[{"batch":"B023","commit":"b770292fbdc8febe164a62fe2c98f40f9a07751f","runs":[{"id":49486993820,"status":"completed","conclusion":"success"}]},{"batch":"B024","commit":"6b230a5d29d09f2a798b2291c805daa9341621db","runs":[{"id":49488138176,"status":"in_progress","conclusion":null}]},{"batch":"B025","commit":"2ac049b2b4a2a9dc9c96d1fb0a75f0efc8c25793","runs":[{"id":49488916344,"status":"in_progress","conclusion":null}]}]；B026 CI待查询。下一批 VFC-B027，首个待办 `XJ-WKSY-C-V3-P004-1`。

## VFC-B027 续接记录
- [VFC-B027.jsonl](batches/VFC-B027.jsonl)：《外科枢要》卷三20个缺译案（P004-1至P033-1，按待办顺序）；固定提交 `330201db34cd3762d22e41dd77c5790bf096c401`，blob `a8bc60500d250e743b0b3cbc0629611f5a386805`。
- [validation-B027.json](validation-B027.json)：20案冻结案文、跨度、覆盖与待办远端回读；676个既有译解引用未改。累计696案，待办836案；外科枢要185/277，卷三28/120。P004建议与实治、P007针刺前后、P011辞治死亡、P018未及时服首方、P020多阶段病程、P027个案与通论、P028不同辨证、P029残余流脓与复发。7个隔离案保持排除。未新增书影校勘或专家审定。
- B024/B025/B026 CI：[{"batch":"B024","commit":"6b230a5d29d09f2a798b2291c805daa9341621db","runs":[{"id":49488138176,"status":"in_progress","conclusion":null}]},{"batch":"B025","commit":"2ac049b2b4a2a9dc9c96d1fb0a75f0efc8c25793","runs":[{"id":49488916344,"status":"in_progress","conclusion":null}]},{"batch":"B026","commit":"e34cc1eb83b8813e317c2d8a070c3ab523084e54","runs":[{"id":49490286206,"status":"queued","conclusion":null}]}]；B027 CI待查询。下一批 VFC-B028，首个待办 `XJ-WKSY-C-V3-P034-1`。

## VFC-B028 续接记录
- [VFC-B028.jsonl](batches/VFC-B028.jsonl)：《外科枢要》卷三20个缺译案（P034-1至P058-1，按待办顺序）；固定提交 `836180d088566bdb255e48643936fe9be2206192`，blob `e9926e7820e0dfbafd9356b7b8788aeeefdac372`。
- [validation-B028.json](validation-B028.json)：20案冻结案文、跨度、覆盖与待办远端回读；696个既有译解引用未改。累计716案，待办816案；外科枢要205/277，卷三48/120。P034便涩、P038条件性治法、P040人门、P043脾气滞、P045死亡、P046调补肝火、P055禀、P056一般说明、P058肿痛痊愈的范围。7个隔离案保持排除。未新增书影校勘或专家审定。
- B024—B027 CI：[{"batch":"B024","commit":"6b230a5d29d09f2a798b2291c805daa9341621db","runs":[{"id":49488138176,"status":"in_progress","conclusion":null}]},{"batch":"B025","commit":"2ac049b2b4a2a9dc9c96d1fb0a75f0efc8c25793","runs":[{"id":49488916344,"status":"in_progress","conclusion":null}]},{"batch":"B026","commit":"e34cc1eb83b8813e317c2d8a070c3ab523084e54","runs":[{"id":49490286206,"status":"queued","conclusion":null}]},{"batch":"B027","commit":"4ce1065980469cd219b7419a88c4a0ee49063dd8","runs":[{"id":49490774574,"status":"queued","conclusion":null}]}]；B028 CI待查询。下一批 VFC-B029，首个待办 `XJ-WKSY-C-V3-P062-1`。

## VFC-B029 续接记录
- [VFC-B029.jsonl](batches/VFC-B029.jsonl)：《外科枢要》卷三20个缺译案（P062-1至P098-1，按待办顺序）；固定提交 `368ca3244fcb6101878e0239cdeefde89d101c5f`，blob `1ba86b893213477b1c558a8bccab3fc154171157`。
- [validation-B029.json](validation-B029.json)：20案冻结案文、跨度、覆盖与待办远端回读；716个既有译解引用未改。累计736案，待办796案；外科枢要225/277，卷三68/120。P062未痊愈、P064两个年余、P067历史纪日与临终陈述、P068建议非实治、P073不起及反事实、P078安、P089欲发痉、P097一般评论、P098患者预期。7个隔离案保持排除。未新增书影校勘或专家审定。
- B024—B028 CI：[{"batch":"B024","commit":"6b230a5d29d09f2a798b2291c805daa9341621db","runs":[{"id":49488138176,"status":"in_progress","conclusion":null}]},{"batch":"B025","commit":"2ac049b2b4a2a9dc9c96d1fb0a75f0efc8c25793","runs":[{"id":49488916344,"status":"in_progress","conclusion":null}]},{"batch":"B026","commit":"e34cc1eb83b8813e317c2d8a070c3ab523084e54","runs":[{"id":49490286206,"status":"queued","conclusion":null}]},{"batch":"B027","commit":"4ce1065980469cd219b7419a88c4a0ee49063dd8","runs":[{"id":49490774574,"status":"queued","conclusion":null}]},{"batch":"B028","commit":"e718616227b32e57859a7ffdceba56c94b264376","runs":[{"id":49491327413,"status":"queued","conclusion":null}]}]；B029 CI待查询。下一批 VFC-B030，首个待办 `XJ-WKSY-C-V3-P099-1`。

## VFC-B030 续接记录
- [VFC-B030.jsonl](batches/VFC-B030.jsonl)：《外科枢要》卷三20个缺译案（P099-1至P127-1，按待办顺序）；固定提交 `589e33cfa74abab30d0a9e32a150f4271eb007f9`，blob `832aecf7e747d57ea3cb8dc15e246583f2172a82`。
- [validation-B030.json](validation-B030.json)：20案冻结案文、跨度、覆盖与待办远端回读；736个既有译解引用未改。累计756案，待办776案；外科枢要245/277，卷三88/120。P099未载最终转归、P100两次病程、P102理论与实治、P114梦兆与死亡、P117同一冻结案号含两名患者分别译解不拆号、P118反事实、P124多年复发及死亡、P127目即开。7个隔离案保持排除。未新增书影校勘或专家审定。
- B024—B029 CI：[{"batch":"B024","commit":"6b230a5d29d09f2a798b2291c805daa9341621db","runs":[{"id":49488138176,"status":"completed","conclusion":"success"}]},{"batch":"B025","commit":"2ac049b2b4a2a9dc9c96d1fb0a75f0efc8c25793","runs":[{"id":49488916344,"status":"completed","conclusion":"success"}]},{"batch":"B026","commit":"e34cc1eb83b8813e317c2d8a070c3ab523084e54","runs":[{"id":49490286206,"status":"in_progress","conclusion":null}]},{"batch":"B027","commit":"4ce1065980469cd219b7419a88c4a0ee49063dd8","runs":[{"id":49490774574,"status":"in_progress","conclusion":null}]},{"batch":"B028","commit":"e718616227b32e57859a7ffdceba56c94b264376","runs":[{"id":49491327413,"status":"queued","conclusion":null}]},{"batch":"B029","commit":"da447d8102a9a6b1b3fe954213d4f5deb9c84597","runs":[{"id":49491772258,"status":"queued","conclusion":null}]}]；B030 CI待查询。下一批 VFC-B031，首个待办 `XJ-WKSY-C-V3-P128-1`。

## VFC-B031 续接记录
- [VFC-B031.jsonl](batches/VFC-B031.jsonl)：《外科枢要》卷三20个缺译案（P128-1至P153-1，按待办顺序）；固定提交 `93cf8fc2e3cf5cff16a939afc18d975f8ca6b661`，blob `14f033cfbb5c83e288bab1d4811d4ddbcea8e45c`。
- [validation-B031.json](validation-B031.json)：20案冻结案文、跨度、覆盖与待办远端回读；756个既有译解引用未改。累计776案，待办756案；外科枢要265/277，卷三108/120。P128预后与死亡、P129建议与实治、P130辞治及反事实、P134姓名疑字、P136/P140历史疾病解释、P137有限转归、P146不同医者判断、P151句读疑点。7个隔离案保持排除。未新增书影校勘或专家审定。
- B026—B030 CI：[{"batch":"B026","commit":"e34cc1eb83b8813e317c2d8a070c3ab523084e54","runs":[{"id":49490286206,"status":"in_progress","conclusion":null}]},{"batch":"B027","commit":"4ce1065980469cd219b7419a88c4a0ee49063dd8","runs":[{"id":49490774574,"status":"in_progress","conclusion":null}]},{"batch":"B028","commit":"e718616227b32e57859a7ffdceba56c94b264376","runs":[{"id":49491327413,"status":"queued","conclusion":null}]},{"batch":"B029","commit":"da447d8102a9a6b1b3fe954213d4f5deb9c84597","runs":[{"id":49491772258,"status":"queued","conclusion":null}]},{"batch":"B030","commit":"263eb1c04c7b33e5f213da9a7032dc6da8fe68ec","runs":[{"id":49492647890,"status":"queued","conclusion":null}]}]；B031 CI待查询。下一批 VFC-B032，首个待办 `XJ-WKSY-C-V3-P154-1`，外科枢要余12案。

## VFC-B032 续接记录
- [VFC-B032.jsonl](batches/VFC-B032.jsonl)：《外科枢要》卷三最后12个缺译案（P154-1至P167-1，按待办顺序）；固定提交 `a595372fd66fd20d3572d6a54546a2ae269bcaef`，blob `13f6dd2d6689aa868feabe8d7e16f2081d526df7`。
- [validation-B032.json](validation-B032.json)：12案冻结案文、跨度、覆盖与待办远端回读；776个既有译解引用未改。累计788案，待办744案；外科枢要277/277，卷三120/120。7个隔离案保持排除。未新增书影校勘或专家审定。
- [book-audit-WKSY.json](book-audit-WKSY.json)：整书277案引用独立复核，257案新增草稿冻结文本及跨度字段核对，20案历史引用核对，18个文件，未发现违规；固定提交 `86ee4d752f3ce6a8a943ee5144a5f779945456a7`。非专家译文审定。
- B026—B031 CI：[{"batch":"B026","commit":"e34cc1eb83b8813e317c2d8a070c3ab523084e54","runs":[{"id":49490286206,"status":"completed","conclusion":"success"}]},{"batch":"B027","commit":"4ce1065980469cd219b7419a88c4a0ee49063dd8","runs":[{"id":49490774574,"status":"in_progress","conclusion":null}]},{"batch":"B028","commit":"e718616227b32e57859a7ffdceba56c94b264376","runs":[{"id":49491327413,"status":"in_progress","conclusion":null}]},{"batch":"B029","commit":"da447d8102a9a6b1b3fe954213d4f5deb9c84597","runs":[{"id":49491772258,"status":"queued","conclusion":null}]},{"batch":"B030","commit":"263eb1c04c7b33e5f213da9a7032dc6da8fe68ec","runs":[{"id":49492647890,"status":"queued","conclusion":null}]},{"batch":"B031","commit":"f738cd65b755daa1f316ce9e7c59b0a3ad5b1897","runs":[{"id":49493163900,"status":"queued","conclusion":null}]}]；B032 CI待查询。下一批 VFC-B033，首个待办 `XJ-LZWKFH-C-V1-P005-1`，转入《立斋外科发挥》。

## VFC-B033 续接记录
- [VFC-B033.jsonl](batches/VFC-B033.jsonl)：《立斋外科发挥》卷一20个缺译案（P005-1至P060-1，按待办顺序）；固定提交 `23d533ae65b0fc04260e7305b7ccfadd8fb5ed33`，blob `59aff9a333f1a5d53eadf1e2813aabcaa6834ab5`。
- [validation-B033.json](validation-B033.json)：20案冻结案文、字符跨度及覆盖待办集合检查；788个既有译解引用未改。累计808案，待办724案；立斋外科发挥42/445。P009通论独立，P017建议与实治、P055丹溪引语、P058后发痼疾、P059患者拟议与实际治法分开。7个隔离案保持排除。未新增书影校勘或专家审定。
- B027—B032 CI：[{"batch":"B027","commit":"4ce1065980469cd219b7419a88c4a0ee49063dd8","runs":[{"id":49490774574,"status":"completed","conclusion":"success"}]},{"batch":"B028","commit":"e718616227b32e57859a7ffdceba56c94b264376","runs":[{"id":49491327413,"status":"completed","conclusion":"success"}]},{"batch":"B029","commit":"da447d8102a9a6b1b3fe954213d4f5deb9c84597","runs":[{"id":49491772258,"status":"completed","conclusion":"success"}]},{"batch":"B030","commit":"263eb1c04c7b33e5f213da9a7032dc6da8fe68ec","runs":[{"id":49492647890,"status":"in_progress","conclusion":null}]},{"batch":"B031","commit":"f738cd65b755daa1f316ce9e7c59b0a3ad5b1897","runs":[{"id":49493163900,"status":"in_progress","conclusion":null}]},{"batch":"B032","commit":"7a5afff5186db644e87512159eea61f1ab6cd79d","runs":[{"id":49494593282,"status":"in_progress","conclusion":null}]}]；B033 CI待查询。下一批 VFC-B034，首个待办 `XJ-LZWKFH-C-V1-P061-1`。

## VFC-B034 续接记录
- [VFC-B034.jsonl](batches/VFC-B034.jsonl)：《立斋外科发挥》20个缺译案（卷一P061-1至卷二P005-1，按待办顺序）；固定提交 `6f4ec3f1167babbe51b6eeb34d4199ee7f933a10`，blob `6630cf4a59cf538df296ee9ff524eb6bb7602fdb`。
- [validation-B034.json](validation-B034.json)：20案冻结案文、字符跨度及覆盖待办集合检查；808个既有译解引用未改。累计828案，待办704案；立斋外科发挥62/445。P063-1/2原案界问题保留并注记，P065后去二次句读待核，P066区分患者引语、拟议与实治、后附通论，P086区分拟议与实际补法。7个隔离案保持排除。未新增书影校勘或专家审定。
- B030—B033 CI：[{"batch":"B030","commit":"263eb1c04c7b33e5f213da9a7032dc6da8fe68ec","runs":[{"id":49492647890,"status":"completed","conclusion":"success"}]},{"batch":"B031","commit":"f738cd65b755daa1f316ce9e7c59b0a3ad5b1897","runs":[{"id":49493163900,"status":"in_progress","conclusion":null}]},{"batch":"B032","commit":"7a5afff5186db644e87512159eea61f1ab6cd79d","runs":[{"id":49494593282,"status":"in_progress","conclusion":null}]},{"batch":"B033","commit":"10099bb62f8c55e4d10737c4165d8fd28167b6a7","runs":[{"id":49499471642,"status":"in_progress","conclusion":null}]}]；B034 CI待查询。下一批 VFC-B035，首个待办 `XJ-LZWKFH-C-V2-P007-1`。

## VFC-B035 续接记录
- [VFC-B035.jsonl](batches/VFC-B035.jsonl)：《立斋外科发挥》卷二20个缺译案（P007-1至P052-1，按待办顺序）；固定提交 `a060921f068fc657a62a485534e6300937a65b2d`，blob `aec6e106eeb56c51dba69d5267c159cb55f7d192`。
- [validation-B035.json](validation-B035.json)：20案冻结案文、字符跨度及覆盖待办集合检查；828个既有译解引用未改。累计848案，待办684案；立斋外科发挥82/445。P007大料待核，P016有而似无不作无脉，P017热入血室不补月经病史，P050区分已愈与一口不敛，P052一眼依发背语境暂译一个疮口。7个隔离案保持排除。未新增书影校勘或专家审定。
- B031—B034 CI：[{"batch":"B031","commit":"f738cd65b755daa1f316ce9e7c59b0a3ad5b1897","runs":[{"id":49493163900,"status":"completed","conclusion":"success"}]},{"batch":"B032","commit":"7a5afff5186db644e87512159eea61f1ab6cd79d","runs":[{"id":49494593282,"status":"completed","conclusion":"success"}]},{"batch":"B033","commit":"10099bb62f8c55e4d10737c4165d8fd28167b6a7","runs":[{"id":49499471642,"status":"in_progress","conclusion":null}]},{"batch":"B034","commit":"f78d785f23fa3dfe90946046fc4fc00a5d5cc55e","runs":[{"id":49500429239,"status":"in_progress","conclusion":null}]}]；B035 CI待查询。下一批 VFC-B036，首个待办 `XJ-LZWKFH-C-V2-P053-1`。

## VFC-B036 续接记录
- [VFC-B036.jsonl](batches/VFC-B036.jsonl)：《立斋外科发挥》卷二发背、脑疽20个缺译案（P053-1至P108-1，按待办顺序）；固定提交 `176613cea6b05b20aa109ae3ec574cd0c4b0b86a`，blob `493129f7a29dd6b48c273bfca002652c3b2a5608`。
- [validation-B036.json](validation-B036.json)：20案冻结案文、字符跨度及覆盖待办集合检查；848个既有译解引用未改。累计868案，待办664案；立斋外科发挥102/445。P053/P057案末一字、P054共同转归与拟议治法、P059不治亦死歧义、P105初拟与实际治疗均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B033—B035 CI：[{"batch":"B033","commit":"10099bb62f8c55e4d10737c4165d8fd28167b6a7","runs":[{"id":49499471642,"status":"completed","conclusion":"success"}]},{"batch":"B034","commit":"f78d785f23fa3dfe90946046fc4fc00a5d5cc55e","runs":[{"id":49500429239,"status":"completed","conclusion":"success"}]},{"batch":"B035","commit":"0e86ba807e404517bcdc7a7d9f25486b5c66eab7","runs":[{"id":49501402405,"status":"completed","conclusion":"success"}]}]；B036 CI待查询。下一批 VFC-B037，首个待办 `XJ-LZWKFH-C-V2-P109-1`。

## VFC-B037 续接记录
- [VFC-B037.jsonl](batches/VFC-B037.jsonl)：《立斋外科发挥》卷二脑疽、卷三鬓疽及时毒20个缺译案（V2-P109-1至V3-P028-1，按待办顺序）；固定提交 `f2186ee71968f26507f9c72fce6b160a92dfc5e9`，blob `3e0ce4e2b46fa51cb4336af15bfcd4f0e5c287be`。
- [validation-B037.json](validation-B037.json)：20案冻结案文、字符跨度及覆盖待办集合检查；868个既有译解引用未改。累计888案，待办644案；立斋外科发挥122/445。V2 P112肿少起、P113分阶段用方及患者自服，V3 P009当归补血原称及并愈共同转归，P005潰之歧义均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B035—B036 CI：[{"batch":"B035","commit":"0e86ba807e404517bcdc7a7d9f25486b5c66eab7","runs":[{"id":49501402405,"status":"completed","conclusion":"success"}]},{"batch":"B036","commit":"e1f41f827d334ee9e9eb3eb906dab13569c3b363","runs":[{"id":49506070870,"status":"in_progress","conclusion":null}]}]；B037 CI待查询。下一批 VFC-B038，首个待办 `XJ-LZWKFH-C-V3-P029-1`。

## VFC-B038 续接记录
- [VFC-B038.jsonl](batches/VFC-B038.jsonl)：《立斋外科发挥》卷三时毒、疔疮、臀痈（附腿痈）20个缺译案（P029-1至P076-2，按待办顺序）；固定提交 `042792a1dcaae91f84d8d452aa2543c17d23fc07`，blob `d4170a64be2d9baab8afe1bccd70df91bb42b7c4`。
- [validation-B038.json](validation-B038.json)：20案冻结案文、字符跨度及覆盖待办集合检查；888个既有译解引用未改。累计908案，待办624案；立斋外科发挥142/445。P055始痛、肿始起，P056未实施拟议灸法，P075脉诊如丝，P076跨案「一」及苏醒与痊愈区别均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B036—B037 CI：[{"batch":"B036","commit":"e1f41f827d334ee9e9eb3eb906dab13569c3b363","runs":[{"id":49506070870,"status":"in_progress","conclusion":null}]},{"batch":"B037","commit":"87547529d806f266bde42034520b560ad39a6dee","runs":[{"id":49506684379,"status":"in_progress","conclusion":null}]}]；B038 CI待查询。下一批 VFC-B039，首个待办 `XJ-LZWKFH-C-V3-P077-1`。

## VFC-B039 续接记录
- [VFC-B039.jsonl](batches/VFC-B039.jsonl)：《立斋外科发挥》卷三臀痈附腿痛脚气等20个缺译案（P077-1至P098-1，按待办顺序）；固定提交 `83ac61aabcefe823f54e05152e172dd5402f609e`，blob `fbc9b4e55007432fad4f6625727b942a624a7846`。
- [validation-B039.json](validation-B039.json)：20案冻结案文、字符跨度及覆盖待办集合检查；908个既有译解引用未改。累计928案，待办604案；立斋外科发挥162/445。P085句读与转归疑义、P086引文与实症区别、P093二便、P098迟而数均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B036—B038 CI：[{"batch":"B036","commit":"e1f41f827d334ee9e9eb3eb906dab13569c3b363","runs":[{"id":49506070870,"status":"in_progress","conclusion":null}]},{"batch":"B037","commit":"87547529d806f266bde42034520b560ad39a6dee","runs":[{"id":49506684379,"status":"in_progress","conclusion":null}]},{"batch":"B038","commit":"80539e59c61bb67bcc1d7aae6633498e3e109d0f","runs":[{"id":49507200416,"status":"in_progress","conclusion":null}]}]；B039 CI待查询。下一批 VFC-B040，首个待办 `XJ-LZWKFH-C-V3-P099-1`。

## VFC-B040 续接记录
- [VFC-B040.jsonl](batches/VFC-B040.jsonl)：《立斋外科发挥》卷三臀痈附腿痛脚气末17案、卷四脱疽3案（按待办顺序）；固定提交 `99b33492b43b1d311deebd9208005efcc5dc4fca`，blob `250ecdbc6f11392ebb873259e9ebb289ee459263`。
- [validation-B040.json](validation-B040.json)：20案冻结案文、字符跨度及覆盖待办集合检查；928个既有译解引用未改。累计948案，待办584案；立斋外科发挥182/445。P103上、西、留跨案称谓，P103-4自用主体及勿救疑义，P107跨案一字及共同转归，P111频愈均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B036—B039 CI：[{"batch":"B036","commit":"e1f41f827d334ee9e9eb3eb906dab13569c3b363","runs":[{"id":49506070870,"status":"in_progress","conclusion":null}]},{"batch":"B037","commit":"87547529d806f266bde42034520b560ad39a6dee","runs":[{"id":49506684379,"status":"in_progress","conclusion":null}]},{"batch":"B038","commit":"80539e59c61bb67bcc1d7aae6633498e3e109d0f","runs":[{"id":49507200416,"status":"in_progress","conclusion":null}]},{"batch":"B039","commit":"3a392b09e4df3caaf52e9b7e879394f89b6cbf1b","runs":[{"id":49507752232,"status":"queued","conclusion":null}]}]；B040 CI待查询。下一批 VFC-B041，首个待办 `XJ-LZWKFH-C-V4-P008-1`。

## VFC-B041 续接记录
- [VFC-B041.jsonl](batches/VFC-B041.jsonl)：《立斋外科发挥》卷四脱疽末3案、肺痈肺痿17案（按待办顺序）；固定提交 `00aeb32e2cc46ff3783b177406c235b3d52d8004`，blob `64f1ca9f37c5624dd84a19b126d548b079564a06`。
- [validation-B041.json](validation-B041.json)：20案冻结案文、字符跨度及覆盖待办集合检查；948个既有译解引用未改。累计968案，待办564案；立斋外科发挥202/445。P009未采纳的切除建议，P010预后原文，P022拓黄丸，P024/025拟议与实际治疗，P026/027共同转归，P034癧婦均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B036—B040 CI：[{"batch":"B036","commit":"e1f41f827d334ee9e9eb3eb906dab13569c3b363","runs":[{"id":49506070870,"status":"completed","conclusion":"success"}]},{"batch":"B037","commit":"87547529d806f266bde42034520b560ad39a6dee","runs":[{"id":49506684379,"status":"in_progress","conclusion":null}]},{"batch":"B038","commit":"80539e59c61bb67bcc1d7aae6633498e3e109d0f","runs":[{"id":49507200416,"status":"completed","conclusion":"success"}]},{"batch":"B039","commit":"3a392b09e4df3caaf52e9b7e879394f89b6cbf1b","runs":[{"id":49507752232,"status":"in_progress","conclusion":null}]},{"batch":"B040","commit":"ff24195868f637e20b43a53f6c61d5db70e80e7d","runs":[{"id":49508162142,"status":"in_progress","conclusion":null}]}]；B041 CI待查询。下一批 VFC-B042，首个待办 `XJ-LZWKFH-C-V4-P035-1`。

## VFC-B042 续接记录
- [VFC-B042.jsonl](batches/VFC-B042.jsonl)：《立斋外科发挥》卷四肺痈肺痿末案、肠痈及卷五瘰疬初段20案（按待办顺序）；固定提交 `896fb821bdadac88cd197d9c5b9cb5bcfeeec1e8`，blob `9907aaa4b6968c427173194cadbcdef385022f5c`。
- [validation-B042.json](validation-B042.json)：20案冻结案文、字符跨度及覆盖待办集合检查；968个既有译解引用未改。累计988案，待办544案；立斋外科发挥222/445。P085/P089疑似跨书重录未合并，P087先愈后不救、P091纵字疑义、卷五P008结核及P009拟议疗程均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B037、B039—B041 CI：[{"batch":"B037","commit":"87547529d806f266bde42034520b560ad39a6dee","runs":[{"id":49506684379,"status":"completed","conclusion":"success"}]},{"batch":"B039","commit":"3a392b09e4df3caaf52e9b7e879394f89b6cbf1b","runs":[{"id":49507752232,"status":"in_progress","conclusion":null}]},{"batch":"B040","commit":"ff24195868f637e20b43a53f6c61d5db70e80e7d","runs":[{"id":49508162142,"status":"in_progress","conclusion":null}]},{"batch":"B041","commit":"6e48d28d37eee42ef05b13ddcb896cf01c972144","runs":[{"id":49509484785,"status":"in_progress","conclusion":null}]}]；B042 CI待查询。下一批 VFC-B043，首个待办 `XJ-LZWKFH-C-V5-P013-1`。

## VFC-B043 续接记录
- [VFC-B043.jsonl](batches/VFC-B043.jsonl)：《立斋外科发挥》卷五瘰疬20案（P013-1至P028-1，按待办顺序）；固定提交 `20a7a2659258d9aa39985e1032f83b617096de46`，blob `bc09c123a5986d0c14a7c9e156b835fd3b9df8d6`。
- [validation-B043.json](validation-B043.json)：20案冻结案文、字符跨度及覆盖待办集合检查；988个既有译解引用未改。累计1008案，待办524案；立斋外科发挥242/445。P015-4疑似跨书重录未合并，P016共同转归，P019/020拟议与实治，P023饮食少思及益养荣汤原称，P027复发死亡，P028月经迟少与旁人判断均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B039—B042 CI：[{"batch":"B039","commit":"3a392b09e4df3caaf52e9b7e879394f89b6cbf1b","runs":[{"id":49507752232,"status":"completed","conclusion":"success"}]},{"batch":"B040","commit":"ff24195868f637e20b43a53f6c61d5db70e80e7d","runs":[{"id":49508162142,"status":"completed","conclusion":"success"}]},{"batch":"B041","commit":"6e48d28d37eee42ef05b13ddcb896cf01c972144","runs":[{"id":49509484785,"status":"in_progress","conclusion":null}]},{"batch":"B042","commit":"5088a3aa688c959ddae15c742ad4d22998ead48c","runs":[{"id":49510615426,"status":"in_progress","conclusion":null}]}]；B043 CI待查询。下一批 VFC-B044，首个待办 `XJ-LZWKFH-C-V5-P029-1`。

## VFC-B044 续接记录
- [VFC-B044.jsonl](batches/VFC-B044.jsonl)：《立斋外科发挥》卷五瘰疬及流注20案（P029-1至P114-1，按待办顺序）；固定提交 `27ca2a89af69f28e32f8d464d1eac871ab204bc3`，blob `3024eeb67e4e11f8993c677d5d16c73df528be66`。
- [validation-B044.json](validation-B044.json)：20案冻结案文、字符跨度及覆盖待办集合检查；1008个既有译解引用未改。累计1028案，待办504案；立斋外科发挥262/445。7案疑似跨书重录未合并，P031病程与方名简称、P106补中益气痛、P107闪朒、P112背𩨹、P113紝之均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B041—B043 CI：[{"batch":"B041","commit":"6e48d28d37eee42ef05b13ddcb896cf01c972144","runs":[{"id":49509484785,"status":"completed","conclusion":"success"}]},{"batch":"B042","commit":"5088a3aa688c959ddae15c742ad4d22998ead48c","runs":[{"id":49510615426,"status":"in_progress","conclusion":null}]},{"batch":"B043","commit":"ce3139d252e0cbbb9427e765f46ddf902ce7cca8","runs":[{"id":49512535169,"status":"in_progress","conclusion":null}]}]；B044 CI待查询。下一批 VFC-B045，首个待办 `XJ-LZWKFH-C-V5-P115-1`。

## VFC-B045 续接记录
- [VFC-B045.jsonl](batches/VFC-B045.jsonl)：《立斋外科发挥》卷五流注及疮疡作渴20案（P115-1至P165-1，按待办顺序）；固定提交 `0bb238dc701dc2ee1ea0df790b7f71855db64320`，blob `bd457957bfaeff356d085ec69e0215db93b68d03`。
- [validation-B045.json](validation-B045.json)：20案冻结案文、字符跨度及覆盖待办集合检查；1028个既有译解引用未改。累计1048案，待办484案；立斋外科发挥282/445。P116/117/119拟议及实际治疗、P118僅年、P119木旺之月、P120肿痛亦甚、P152恃壮切喜、P155时序、P158此方均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B042—B044 CI：[{"batch":"B042","commit":"5088a3aa688c959ddae15c742ad4d22998ead48c","runs":[{"id":49510615426,"status":"completed","conclusion":"success"}]},{"batch":"B043","commit":"ce3139d252e0cbbb9427e765f46ddf902ce7cca8","runs":[{"id":49512535169,"status":"in_progress","conclusion":null}]},{"batch":"B044","commit":"47aaf241c02a8a5e48c9b6eaced3cd3a3f73a359","runs":[{"id":49513215321,"status":"in_progress","conclusion":null}]}]；B045 CI待查询。下一批 VFC-B046，首个待办 `XJ-LZWKFH-C-V5-P182-1`。

## VFC-B046 续接记录
- [VFC-B046.jsonl](batches/VFC-B046.jsonl)：《立斋外科发挥》卷五作呕5案及卷六咽喉15案（按待办顺序）；固定提交 `0ee6de4ac956b105c91462cfd694a146fa11a98f`，blob `71c7661c2201a11f27d09ec5af3adec90daffd16`。
- [validation-B046.json](validation-B046.json)：20案冻结案文、字符跨度及覆盖待办集合检查；1048个既有译解引用未改。累计1068案，待办464案；立斋外科发挥302/445。P182不从篇题增补呕吐，P185下十余剂及咳逆、卷六P007疑似重录、P008丸剂与剂量单位、P012酒炒修饰范围、P016句读及拟议与实治均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B043—B045 CI：[{"batch":"B043","commit":"ce3139d252e0cbbb9427e765f46ddf902ce7cca8","runs":[{"id":49512535169,"status":"completed","conclusion":"success"}]},{"batch":"B044","commit":"47aaf241c02a8a5e48c9b6eaced3cd3a3f73a359","runs":[{"id":49513215321,"status":"in_progress","conclusion":null}]},{"batch":"B045","commit":"70bd26ddecf36526cfee0b36f28bc303f3e8f294","runs":[{"id":49516119049,"status":"in_progress","conclusion":null}]}]；B046 CI待查询。下一批 VFC-B047，首个待办 `XJ-LZWKFH-C-V6-P017-1`。

## VFC-B047 续接记录
- [VFC-B047.jsonl](batches/VFC-B047.jsonl)：《立斋外科发挥》卷六咽喉及癍疹20案（P017-1至P058-1，按待办顺序）；固定提交 `89cd23ce73704e9b41096a6eb512ceb053ff20b7`，blob `0d92e343e7d68df15f2734a4d9f111b2a7103df1`。
- [validation-B047.json](validation-B047.json)：20案冻结案文、来源引用、字符跨度及覆盖待办集合检查；1068个既有译解引用未改。累计1088案，待办444案；立斋外科发挥322/445。P017色已绝、P023拟议与实治、P024跨案一字、P025方剂互见、P027荆防风及3案疑似跨书重录均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B044—B046 CI：[{"batch":"B044","commit":"47aaf241c02a8a5e48c9b6eaced3cd3a3f73a359","runs":[{"id":49513215321,"status":"completed","conclusion":"success"}]},{"batch":"B045","commit":"70bd26ddecf36526cfee0b36f28bc303f3e8f294","runs":[{"id":49516119049,"status":"in_progress","conclusion":null}]},{"batch":"B046","commit":"12c1366a5dbda2d984b7d842f96303fdfd977341","runs":[{"id":49516598945,"status":"in_progress","conclusion":null}]}]；B047 CI待查询。下一批 VFC-B048，首个待办 `XJ-LZWKFH-C-V6-P059-1`。

## VFC-B048 续接记录
- [VFC-B048.jsonl](batches/VFC-B048.jsonl)：《立斋外科发挥》卷六癍疹附小儿丹毒、天泡疮及杨梅疮20案（P059-1至P103-1，按待办顺序）；固定提交 `5b02e7d98b8d0cfe2c9adb1c0c2101c9f45b138a`，blob `3e5c7ea787389f6347341307b545553012dfe1dc`。
- [validation-B048.json](validation-B048.json)：20案冻结案文、来源引用、字符跨度及覆盖待办集合检查；1088个既有译解引用未改。累计1108案，待办424案；立斋外科发挥342/445。P059拟议攻下、吐泻及七至，P064历史病因解释，P095肝木弦数，P101轻粉熏治后皮肤受损及皮塌疑义，P102病程及1案疑似跨书重录均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B045—B047 CI：[{"batch":"B045","commit":"70bd26ddecf36526cfee0b36f28bc303f3e8f294","runs":[{"id":49516119049,"status":"in_progress","conclusion":null}]},{"batch":"B046","commit":"12c1366a5dbda2d984b7d842f96303fdfd977341","runs":[{"id":49516598945,"status":"in_progress","conclusion":null}]},{"batch":"B047","commit":"18cb64b1a7ecf114270786df8e36f2b799f6f30d","runs":[{"id":49517559417,"status":"in_progress","conclusion":null}]}]；B048 CI待查询。下一批 VFC-B049，首个待办 `XJ-LZWKFH-C-V6-P104-1`。

## VFC-B049 续接记录
- [VFC-B049.jsonl](batches/VFC-B049.jsonl)：《立斋外科发挥》卷六杨梅疮及卷七便痈、悬痈20案（V6-P104-1至V7-P044-1，按待办顺序）；固定提交 `0a5d8102c6d7d765a319410a1e7fa44200ea23e3`，blob `20562b868dd6fce1740a859dd89e49778ce2300d`。
- [validation-B049.json](validation-B049.json)：20案冻结案文、来源引用、字符跨度及覆盖待办集合检查；1108个既有译解引用未改。累计1128案，待办404案；立斋外科发挥362/445。卷六P104残留溃疮范围及病程、卷七P009大小便秘、P011十全大补、P013补中汤与房劳解释、P038/P039制甘草、P042湿退及3案疑似同书重录均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- B045—B048 CI：[{"batch":"B045","commit":"70bd26ddecf36526cfee0b36f28bc303f3e8f294","runs":[{"id":49516119049,"status":"in_progress","conclusion":null}]},{"batch":"B046","commit":"12c1366a5dbda2d984b7d842f96303fdfd977341","runs":[{"id":49516598945,"status":"in_progress","conclusion":null}]},{"batch":"B047","commit":"18cb64b1a7ecf114270786df8e36f2b799f6f30d","runs":[{"id":49517559417,"status":"in_progress","conclusion":null}]},{"batch":"B048","commit":"94b74b6c7a42c60768c8693f4d2ca9be80ee1042","runs":[{"id":49518358155,"status":"in_progress","conclusion":null}]}]；B049 CI待查询。下一批 VFC-B050，首个待办 `XJ-LZWKFH-C-V7-P045-1`。

## VFC-B050 续接记录
- [VFC-B050.jsonl](batches/VFC-B050.jsonl)：《立斋外科发挥》卷七悬痈、下疳、囊痈20案（P045-1至P089-1，按待办顺序）；固定提交 `32a2c1e666b49e71159f1e70aa7591515290d3d9`，blob `f14147b33c1b6dab23ce5006b9ee047b7bf628d0`。
- [validation-B050.json](validation-B050.json)：20案冻结案文、来源引用、字符跨度及覆盖待办集合检查；1128个既有译解引用未改。累计1148案，待办384案；立斋外科发挥382/445。P046未采纳拟议治法及死亡转归，P065–067及P068–069共同治法转归，P086历史病因解释，P089相对改善程度及便利歧义均保留或标注；3案疑似同书重录未合并。7个隔离案保持排除。未新增书影校勘或专家审定。
- B045—B049 CI：[{"batch":"B045","commit":"70bd26ddecf36526cfee0b36f28bc303f3e8f294","runs":[{"id":49516119049,"status":"completed","conclusion":"success"}]},{"batch":"B046","commit":"12c1366a5dbda2d984b7d842f96303fdfd977341","runs":[{"id":49516598945,"status":"completed","conclusion":"success"}]},{"batch":"B047","commit":"18cb64b1a7ecf114270786df8e36f2b799f6f30d","runs":[{"id":49517559417,"status":"in_progress","conclusion":null}]},{"batch":"B048","commit":"94b74b6c7a42c60768c8693f4d2ca9be80ee1042","runs":[{"id":49518358155,"status":"in_progress","conclusion":null}]},{"batch":"B049","commit":"773b5ac359942113f879fcf30985e14355b27c46","runs":[{"id":49519059161,"status":"in_progress","conclusion":null}]}]；B050 CI待查询。下一批 VFC-B051，首个待办 `XJ-LZWKFH-C-V7-P090-1`。

## VFC-B051 续接记录
- [VFC-B051.jsonl](batches/VFC-B051.jsonl)：《立斋外科发挥》卷七囊痈末2案、痔漏13案及卷八便秘5案（按待办顺序）；固定提交 `1a9cbd298c193ddfb7d728fb677c86a7747b22ca`，blob `c32d7799aa1788fc4fed8810dc163d85ce797926`。
- [validation-B051.json](validation-B051.json)：20案冻结案文、来源引用、字符跨度及覆盖待办集合检查；1148个既有译解引用未改。累计1168案，待办364案；立斋外科发挥402/445。P090腫已成及他医处置未明、P091针迟句读、P110止痛与不再下脱、P121便血与经血、卷八P006复发及丸剂先后均保留或标注。7个隔离案保持排除。未新增书影校勘或专家审定。
- 前批 CI：[{"batch":"B047","commit":"18cb64b1a7ecf114270786df8e36f2b799f6f30d","runs":[{"id":49517559417,"status":"completed","conclusion":"success"}]},{"batch":"B048","commit":"94b74b6c7a42c60768c8693f4d2ca9be80ee1042","runs":[{"id":49518358155,"status":"completed","conclusion":"success"}]},{"batch":"B049","commit":"773b5ac359942113f879fcf30985e14355b27c46","runs":[{"id":49519059161,"status":"completed","conclusion":"success"}]},{"batch":"B050","commit":"19b79dc88eb07af18eb200da6d579399f9179e6b","runs":[{"id":49520777039,"status":"in_progress","conclusion":null}]}]；B051 CI待查询。下一批 VFC-B052，首个待办 `XJ-LZWKFH-C-V8-P007-1`。

## VFC-B052 续接记录
- [VFC-B052.jsonl](batches/VFC-B052.jsonl)：《立斋外科发挥》卷八便秘门1案、乳痈19案（按待办顺序）；固定提交 `a554cf9d3c8f2f96700543c97db7a3da4a2e89af`，blob `f66d007c6281b4a1e1f4e92b1363b675ea781483`。
- [validation-B052.json](validation-B052.json)：20案冻结案文、来源引用、字符跨度及覆盖待办集合检查；1168个既有译解引用未改。累计1188案，待办344案；立斋外科发挥422/445。9个疑似跨书重录案保留独立案号，P007/P022/P024/P034区分拟议与实际治法，P020/P028区分初拒和后行处置，P021乳岩不等同现代癌症诊断，P025热血入室保留原读，P034患子不立事与龙荟丸原称保留疑义。7个隔离案保持排除。未新增书影校勘或专家审定。
- 前批 CI：[{"batch":"B050","commit":"19b79dc88eb07af18eb200da6d579399f9179e6b","runs":[{"id":49520777039,"status":"in_progress","conclusion":null}]},{"batch":"B051","commit":"894fe8286a07765fd275604abef58f0c022ba403","runs":[{"id":49522395357,"status":"in_progress","conclusion":null}]}]；B052 CI待查询。下一批 VFC-B053，首个待办 `XJ-LZWKFH-C-V8-P035-1`。

## VFC-B053 续接记录
- [VFC-B053.jsonl](batches/VFC-B053.jsonl)：《立斋外科发挥》卷八最后23个缺译案（P035-1至P126-1，按待办顺序）；固定提交 `049f20ced5161ff93b9ef65bef66ab57f7da430f`，blob `6e7732461ba1b7531d6303b434c449632c1de54b`。
- [validation-B053.json](validation-B053.json)：23案冻结案文、来源引用及字符跨度检查，1188个既有译解引用未改。累计1211案，待办321案；立斋外科发挥445/445，整书覆盖已齐，独立整书引用回读尚待执行。7个隔离案保持排除，未新增书影校勘或专家审定。P117/P119犬伤及P126历史破伤风不作现代诊疗依据。
- B052 CI：[{"id":49523400362,"status":"in_progress","conclusion":null}]；B053 CI待查询。下一批 VFC-B054，首个待办 `XJ-KCLY-C-H1-P007-1`。

## VFC-B054 续接记录
- [VFC-B054.jsonl](batches/VFC-B054.jsonl)：《口齿类要》茧唇3案、口疮9案、齿痛8案（按待办顺序）；固定提交 `287dda2243ba0466deef6f1ebf5b1705e7fc738d`，blob `11ba61c5a9382e01d51de1bdc46a795335e50898`。
- [validation-B054.json](validation-B054.json)：20案冻结案文、来源引用及字符跨度检查，1211个既有译解引用未改。累计1231案，待办301案；口齿类要42/81。7个隔离案保持排除，未新增书影校勘或专家审定。H1 P013区分拟议与实际治疗，H2 P003赵君言句读待核，H3 P008善饮保留原称。
- B053 CI：[{"id":49524987646,"status":"in_progress","conclusion":null}]；B054 CI待查询。下一批 VFC-B055，首个待办 `XJ-KCLY-C-H3-P013-1`。

## VFC-B055 续接记录
- [VFC-B055.jsonl](batches/VFC-B055.jsonl)：《口齿类要》齿痛11案、舌症9案（按待办顺序）；固定提交 `c48677e4ab6d837b9f4da4b3ce8ac20abb9ad19b`，blob `0c96abc0cf393adf44414350d142316bb37401be`。
- [validation-B055.json](validation-B055.json)：20案冻结案文、来源引用及字符跨度检查，1231个既有译解引用未改。累计1251案，待办281案；口齿类要62/81。7个隔离案保持排除，未新增书影校勘或专家审定。H3 P024/P025保留史羊生、郁貌署名见证及叙述视角；H4 P013保留先兄身份；H4 P011历史处方不转化为现代可执行用药指导。
- B054 CI：[{"id":49525981275,"status":"completed","conclusion":"success"}]；B055 CI待查询。下一批 VFC-B056，首个待办 `XJ-KCLY-C-H5-P010-1`。

## VFC-B056 续接记录
- [VFC-B056.jsonl](batches/VFC-B056.jsonl)：《口齿类要》喉痹诸症五末4案、喉痛六末15个缺译案；固定提交 `59b47da9d70ba5c3424d75405bf30e474427aa31`，blob `12710f50aa799c482ca34d7cafeee93e0a3987ae`。
- [validation-B056.json](validation-B056.json)：19案源文、字符跨度、覆盖及待办集合检查；1251个已有译解引用未改。累计1270案，待办262案；口齿类要81/81，独立整书引用回读尚待执行。H5 P013顿苏不作痊愈，H6 P016保留痛与无痛表述、他医针刺及死亡转归，H6 P020/P021互见案不合并。7个隔离案保持排除，未新增书影校勘或专家审定。
- B055 CI：[{"id":49533297652,"status":"completed","conclusion":"success"}]；B056 CI待查询。下一批 VFC-B057，首个待办 `XJ-ZTLY-C-V1-P024-1`，转入《正体类要》。

## VFC-B057 续接记录
- [VFC-B057.jsonl](batches/VFC-B057.jsonl)：《正体类要》上卷扑伤之症治验20个缺译案（P024-1至P050-1，按待办顺序）；固定提交 `14956ae9b5ed4a35f59b32014cf7431ac3fcd526`，blob `206674f24a7ca235fc6ddd5ab7aa4494c1153cea`。
- [validation-B057.json](validation-B057.json)：20案冻结案文、字符跨度、来源引用、覆盖及待办集合检查；1270个已有译解引用未改。累计1290案，待办242案；正体类要42/84。P024保留元气少复后死亡，P026/P046/P050区分未从与后续实治，P041保留药后加重及句读疑点，P049患此不增补症状。古代针刺、附子用量保留原文，不改为现代操作指导。7个隔离案保持排除，未新增书影校勘或专家审定。
- B056 CI：[{"id":49544911049,"status":"in_progress","conclusion":null}]；B057 CI待查询。下一批 VFC-B058，首个待办 `XJ-ZTLY-C-V1-P051-1`。

## VFC-B058 续接记录
- [VFC-B058.jsonl](batches/VFC-B058.jsonl)：《正体类要》上卷扑伤、坠跌金伤治验20个缺译案（P051-1至P079-1，按待办顺序）；固定提交 `9777694afc9f38874cbeb5c3bbbdd2efd05aa5d7`，blob `327ef5c9edf4707366ee175aeb46959ff133ddbb`。
- [validation-B058.json](validation-B058.json)：20案冻结案文、字符跨度、来源引用、覆盖及待办集合检查；1290个已有译解引用未改。累计1310案，待办222案；正体类要62/84。P069/P073保留𩨽异文，P064不补写骨伤愈合，P075不补写最终生死，P077保留复发及相对改善，P079保留死亡。7个隔离案保持排除，未新增书影校勘或专家审定。
- B056/B057 CI：[{"batch":"B056","commit":"d42093405b84cca131b9c6db464af9ec620451ae","runs":[{"id":49544911049,"status":"in_progress","conclusion":null}]},{"batch":"B057","commit":"05a4a607af9f67d30eb36a2cbcad907a57903a2b","runs":[{"id":49545720022,"status":"in_progress","conclusion":null}]}]；B058 CI待查询。下一批 VFC-B059，首个待办 `XJ-ZTLY-C-V1-P080-1`。

## VFC-B059 续接记录
- [VFC-B059.jsonl](batches/VFC-B059.jsonl)：《正体类要》上卷末22个缺译案，固定提交 `9dacdef0038ba4dad464c05312193a224d63398d`，blob `10867997273f03af59c19efcea7c27795943942c`。
- [VFC-B059-R01.jsonl](revisions/VFC-B059-R01.jsonl)：5案版本化修订，固定提交 `f0a25c8637eb89cdda9ecf466bd28e09d6f228c8`，blob `0aca5f40ddb708d7bb5debd02db2965c932943e6`。P027/P041/P064/P066/P097 恢复历史操作及剂量信息，历史单位照录，不构成现代诊疗指导；保留旧版并在 coverage 更新引用。
- [译解完整性纠偏规范](COMPLETENESS_POLICY.md) 自本批执行；既有1310案完整性审计另行登记，不把覆盖率作为完整性审定结果。
- [validation-B059.json](validation-B059.json)：新增22案、修订5案；累计1332案、待译200案，正体类要84/84。7个隔离案保持排除。独立整书引用审计、书影校勘及专家审定仍待处理；CI另查。下一批 VFC-B060，首个待办 `XJ-LYJY-C-V1-P062`。

## VFC-B060 续接记录
- [VFC-B060.jsonl](batches/VFC-B060.jsonl)：《疠疡机要》上卷本症、类症治验20个缺译案（P062至P099，按待办顺序）；固定提交 `ccafb358b2d49b5e0d69ef8494b1f02a414aa26b`，blob `c844ab1debea3d5d64baacaf77a67a8875cab98e`。
- [validation-B060.json](validation-B060.json)：20案源文、字符跨度、覆盖及待办集合检查；1332个既有译解引用未改。累计1352案，待办180案；疠疡机要42/125。P063/P067/P071保留死亡转归；P070原载各斤许按历史单位保留；P071区分毒药误治与作者判断；P076分段病程；P098保留全部或然症状。7个隔离案保持排除。未新增书影校勘或专家审定。完整性筛查待续，CI另查。
- 下一批 VFC-B061，首个待办 `XJ-LYJY-C-V1-P100`。

## VFC-B061 续接记录
- [VFC-B061.jsonl](batches/VFC-B061.jsonl)：《疠疡机要》上卷末14案及中卷首6个缺译案，固定提交 `fb18ebf4bb2f83501e62fe719266d06fb9ac8f6d`，blob `272393be604c82c3f52aaeff06097ba01bfae0f6`。
- [validation-B061.json](validation-B061.json)：20案冻结案文、字符跨度、覆盖及待办集合检查；1352个既有译解引用未改。累计1372案，待办160案；疠疡机要62/125。上卷P102疑字渐胤待校，P106区分一般性死亡评论与本案转归，P110不推定初潮，P113保留朱大经署名、师生诊疗分工及历史计量；中卷P001/P004保留方名差异，P005/P006区分历史方名及阶段转归。7个隔离案保持排除。未新增书影校勘或专家审定，完整性筛查待续。
- B060 CI 49552221505 已成功；B061 CI 待查。下一批 VFC-B062，首个待办 `XJ-LYJY-C-V2-P008`。

## VFC-B062 续接记录
- [VFC-B062.jsonl](batches/VFC-B062.jsonl)：《疠疡机要》中卷20个缺译案，固定提交 `f4714b50e48e128f9af694bfbd4ea65f51548549`，blob `76336bcfe1f11715a8f3cdaf1057272d4b03a989`。
- [validation-B062.json](validation-B062.json)：20案冻结案文、字符跨度、覆盖及待办集合检查；1372个既有译解引用未改。累计1392案，待办140案；疠疡机要82/125。P008开胤疑字待校，P012/P014原方名区别保留，P019保留亲属身份、瘵证病程与历史累计量，P021区分未从建议与实际施治，P025分别记录首位患者痊愈及另一患者死亡，P026归稍疑读，P028保留阶段剂数与转归。7个隔离案保持排除。未新增书影校勘或专家审定，完整性筛查待续。
- B061 CI 核查：[{"id":49698245702,"status":"completed","conclusion":"success"}]；B062 CI 待查。下一批 VFC-B063，首个待办 `XJ-LYJY-C-V2-P029`。

## VFC-B063 续接记录
- [VFC-B063.jsonl](batches/VFC-B063.jsonl)：《疠疡机要》中卷20个缺译案 P029—P048，固定提交 `3bfb834a05db2e26ef0eaa9f20f0efb3e871f964`，blob `2953b10ddde4350bc1ed6d1f8d17d1f3c97549c9`。
- [validation-B063.json](validation-B063.json)：20案冻结案文、字符跨度、覆盖及待办集合检查；1392个既有译解引用未改。累计1412案，待办120案；疠疡机要102/125。P029「如五味子」待校，P030保留多阶段病程、引经、经期及剂量关系，P031炒焦修饰范围待核，P034变身疑读，P036区分预测与实治，P037与上卷P098近似段落并保留各自案界，P042七十余剂归属范围待核，P045保留两次而愈，P046保留非真风症否定。7个隔离案保持排除。未新增书影校勘或专家审定，完整性筛查待续。
- B062 CI 核查：[{"id":49700371079,"status":"completed","conclusion":"success"}]；B063 CI 待查。下一批 VFC-B064，首个待办 `XJ-LYJY-C-V2-P049`。

## VFC-B064 续接记录
- [VFC-B064.jsonl](batches/VFC-B064.jsonl)：《疠疡机要》中卷末23个缺译案 P049—P071，固定提交 `4bf613113572e5b6c4b1df75a3ceb795381a5624`，blob `d02b28a4894e94fdaccfda1a545706ed81cc8730`。
- [validation-B064.json](validation-B064.json)：23案冻结案文、字符跨度、覆盖及待办集合检查；1412个既有译解引用未改。累计1435案，待办97案；疠疡机要125/125，独立整书引用验收待执行。P049两名妇人及并殁句读、P050各五十余帖、P051多阶段转归、P052绐之、P053/P066相似案独立、P062三段病程、P063不推定初潮、P065句读、P071历史计量均保留或注明。7个隔离案保持排除。未新增书影校勘或专家审定，完整性筛查待续。
- B063 CI 49703111903 已成功；B064 CI 待查。下一批 VFC-B065，首个待办 `XJ-BYCY-C-V5-L0397`，转《保婴粹要》。

## VFC-B065 续接记录
- [VFC-B065.jsonl](batches/VFC-B065.jsonl)：《保婴粹要》卷五瘡疥、痘毒、天疱瘡、楊梅瘡、黄水粘瘡、痔瘡20个缺译案（L0397至L0495，按待办顺序），固定提交 `751f773ef7657fb1bdb930695617f3e40dcfd647`，blob `4a8f40148ddd44d676dc2a3e5190e0413a2ddb9b`。
- [validation-B065.json](validation-B065.json)：20案冻结案文、首行及全部续行字符跨度、覆盖及待办集合检查；1435个既有译解引用未改。累计1455案，待办77案；保婴粹要42/119。L0397/L0400区分患儿和乳母，L0423保留前散及一般性评论，L0428/L0430同名亲属案不合并，L0459区分实际处置与条件性评论，L0475保留拟议治法及句读疑点，L0479/L0482/L0484保留未解字形编码 &KR1792;。历史方药照录，不作现代临床指导。7个隔离案保持排除。未新增书影校勘或专家审定，完整性筛查待续。
- B064 CI 核查：[{"id":49745107827,"status":"in_progress","conclusion":null}]；B065 CI 待查。下一批 VFC-B066，首个待办 `XJ-BYCY-C-V5-L0509-1`。

## VFC-B066 续接记录
- [VFC-B066.jsonl](batches/VFC-B066.jsonl)：《保婴粹要》卷五肛門作痒、下疳并陰痿、胎毒發丹、傷食發丹20个缺译案（L0509-1至L0237，按冻结待办顺序），固定提交 `4bba8bb211e886ba6fc93af8301e4950cedda5ac`，blob `70aaa689a313d42e4a3aac253f2e8ac38be5e487`。
- [validation-B066.json](validation-B066.json)：20案冻结案文、首行及全部续行字符跨度、覆盖及待办集合检查；1455个既有译解引用未改。累计1475案，待办57案；保婴粹要62/119。L0570-2/L0571-1/L0571-2保留原首行全角空格；L0570及L0571四个短案冻结跨度仅载症状，不擅补个案治法与转归；L0539保留人物断句疑点，L0201-2及L0209保留死亡及未实施的拟议治法，L0216不推定初潮。7个隔离案保持排除。未新增书影校勘或专家审定，完整性筛查待续。
- B065 CI 核查：[{"id":49745588833,"status":"in_progress","conclusion":null}]；B066 CI 待查。下一批 VFC-B067，首个待办 `XJ-BYCY-C-V5-L0240`。

## VFC-B067 续接记录
- [VFC-B067.jsonl](batches/VFC-B067.jsonl)：《保婴粹要》卷五伤食发丹、癍疹、五脏疳疮及口疮20个缺译案（L0240至L0335，按待办顺序），固定提交 `301c1e39a32f000f17df7e75fc8a7b0572e17981`，blob `29444cda8968302098279633c60e6ce808d19dc3`。
- [validation-B067.json](validation-B067.json)：20案冻结正文、首行及续行字符跨度检查；1512条其他覆盖行未改；覆盖及待办远端逐字回读。累计1495案，待办37案；保婴粹要82/119。L0292「青肝火」、L0299「瀉清丸」、L0305句读待校；L0308两案保留独立案界及共同治法转归；L0312疑似跨书重录不合并。7个隔离案保持排除。未新增书影校勘或专家审定，完整性筛查待续。CI另查。
- 下一批 VFC-B068，首个待办 `XJ-BYCY-C-V5-L0338`。

## VFC-B068 续接记录
- [VFC-B068.jsonl](batches/VFC-B068.jsonl)：《保婴粹要》卷五口疮、疮疡治验及寒热瘰疬、惊搐瘰疬20个缺译案（按冻结待办顺序），固定提交 `5440aa5c213109bcd59c1543823d15c4d48f2c56`，blob `f9fed88bd0797c917501ba252b1ed6096df1d745`。
- [validation-B068.json](validation-B068.json)：20案冻结正文逐案匹配，首行及全部续行字符跨度检查通过；1512条其他覆盖记录未改；1532个案号唯一，待译17案，7个隔离案仍全部保持排除；覆盖、待办及译文文件均完成远端回读。累计1515案，待译17案；保婴粹要102/119。L0359保留「寅关脉」原词；L0366区分个案经过与母亲用药的一般论述；L0375/L0376/L0378为三个不同小儿；L0383保留未被采纳的拟议治法；L0034「莖痿/竅出臭津」待考；L0063保留先好转后改治并死亡的完整时序。未新增书影校勘或专家审定。
- GitHub Actions `validate-corpus` run `49749036952` 在记录时仍为 in_progress，最终结论待确认。下一批 VFC-B069，首个待办 `XJ-BYCY-C-V5-L0087`。

## VFC-B069 续接记录（固定 CORE 初稿覆盖完成）
- [VFC-B069.jsonl](batches/VFC-B069.jsonl)：《保婴粹要》卷五惊搐瘰癧、流注、鹤膝风最后17个缺译案，固定提交 `c69a32b43e7110452cb04f425eb54ff210150fe8`，blob `fb44828dd221cc7f3ad9811351c75068394c8fee`。
- [validation-B069.json](validation-B069.json)：17案冻结正文及字符跨度逐案匹配；1532个唯一案号全部有白话，pending.jsonl 为空；8书分别全覆盖；7个隔离案仍保持检索排除。累计新增模型译解1372案，连同旧160案，固定CORE共1532/1532案有对应白话。L0137-1、L0137-2、L0138、L0139、L0140、L0141为症状片段，不补写未载治法或转归；L0142与《外科枢要》候选重出、L0152与《正体类要》候选重出，均未确认同一患者，保留独立案号；L0142「諸症遂可一二」待校。未新增书影校勘或专家审定。
- GitHub Actions `validate-corpus`：B068 run `49749036952`、B069 run `49750839240` 在记录时均为 in_progress，最终结论待确认。
