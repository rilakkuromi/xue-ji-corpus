# CORE 1532｜专家演示接收索引（2026-12-29）

固定分母是 CORE 已有1532个案号，并非全体存世薛氏医案或新增患者数。单一 [CORE_SOURCE_INDEX.jsonl](CORE_SOURCE_INDEX.jsonl) 已对冻结 coverage 核对1532唯一ID，无漏项无多项。不要将来源图位与原文逐字终审混为一谈。

|来源级别|案号数|演示时如何显示|
|---|---:|---|
|same_book_visual_anchor|1242|同书实际图位、起止锚点；不是逐字校定|
|legacy_manifest_reused|160|沿用旧图位记录；本轮不重验|
|entire_core_case_contained|28|卢复节本原图曾读，去标点比对完整包含凍結案文；仍须区分版本|
|strong_parallel_candidate_variant|96|卢复节本高相似候选，待完整承应本回图，不可展示为已验证全文|
|printed_excerpt_contained_in_core|2|节录可回图，末文未必完整|
|cross_book_parallel_visual_anchor|4|女科明确互见《妇人良方》；实际为另一书见证，必须注明|
|合计|1532|覆盖100%，102条存在以上节录／跨书／近似限制|

## 使用（只读）
- 固定 CORE/VR 覆盖索引：`811db105a1d13adf5e037a142a3d5ca26ada876c:research/vernacular_full_core_v1/coverage.jsonl`。每条 `coverage_line`（从1起）含对应固定 `translation_ref`（路径和行或案号与blob）及 `simplified_reading_ref`；翻译记录含冻结原文及简白稿。只有160案独立简体文件引用，另1372需要使用相应冻结译文记录内的简体字段（先校验字段是否实际存在，不得称另有独立稿）。
- `overlay` 为本目录相对文件名及1基行号，固定引用提交 `5879320fc5cad2b7b5b3028e532d152af1288674`；读取该行验证 ID 相等，再使用其实际资产标识、图像哈希及页半叶。不增造文件或重写正文。仅NKZY 20旧案没有新覆叠，直接读取冻结旧manifest。
- 冻结旧书影manifest：`ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3:research/scan_images/manifest.jsonl`，每条 `legacy_manifest_lines` 是实际行号。原资产按既有私库或历史归档路径访问。
- 按书读取 [CORE_NKZY](CORE_NKZY/README.md)、[CORE_NKCZ](CORE_NKCZ/README.md)、[CORE_WKSY](CORE_WKSY/README.md)、[CORE_LZWKFH](CORE_LZWKFH/README.md)、[CORE_KCLY](CORE_KCLY/README.md)、[CORE_ZTLY](CORE_ZTLY/README.md)、[CORE_LYJY](CORE_LYJY/README.md)、[CORE_BYCY](CORE_BYCY/README.md) 的异文警示与原件入口。原图与电子底本文字有差异时分别展示；不能用未核对的白话代替见证原文。不能做现实患者辨证开方。
- 当前优先完成96+2内科候选对承应本的回图，4条女科跨书仍独立标记；主线接收尚未明确。本索引未改主线、CORE、VR或main，不宣称MVP已集成或专家已审定。
