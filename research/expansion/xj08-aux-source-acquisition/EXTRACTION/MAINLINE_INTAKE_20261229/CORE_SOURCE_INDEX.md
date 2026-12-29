# CORE 1532｜专家演示接收索引（2026-12-29）

固定分母是 CORE 已有1532个案号，并非全体存世薛氏医案或新增患者数。单一 [CORE_SOURCE_INDEX.jsonl](CORE_SOURCE_INDEX.jsonl) 已对冻结 coverage 核对1532唯一ID，无漏项无多项。不要将来源图位与原文逐字终审混为一谈。

|来源级别|案号数|演示时如何显示|
|---|---:|---|
|same_book_visual_anchor|1368|同书实际图位、起止锚点；不是逐字校定|
|legacy_manifest_reused|160|沿用旧图位记录；本轮不重验|
|same_book_prior_visual_anchor_restricted|4|同书越南R.3458已有关键句原图；仅非商业研究权限，保留《妇人良方》平行见证|
|合计|1532|覆盖100%，其中4条为限非商业研究的同书见证；28条原卢复节本已全部升级同书实图锚点|

## 使用（只读）
- 固定 CORE/VR 覆盖索引：`811db105a1d13adf5e037a142a3d5ca26ada876c:research/vernacular_full_core_v1/coverage.jsonl`。每条 `coverage_line`（从1起）含对应固定 `translation_ref`（路径和行或案号与blob）及 `simplified_reading_ref`；1372个VFC翻译记录含冻结原文及白话翻译，**没有独立简体原文文本字段**；仅160案在固定覆盖表有独立简体文件引用，另1372案此项真实缺失。86个固定译文文件已全部远端回读，1532案号皆匹配，见 [简体字段核验](CORE_VR_SIMPLIFIED_SCHEMA_AUDIT.json)。勿把白话当简体原文；未校订的机器简繁转换如需要，仅可标注为生成稿。
- `overlay` 为本目录相对文件名及1基行号，若记录含 `overlay_commit` 则优先按其固定提交读取，否则沿用固定引用提交 `5879320fc5cad2b7b5b3028e532d152af1288674`；读取该行验证 ID 相等，再使用其实际资产标识、图像哈希及页半叶。不增造文件或重写正文。仅NKZY 20旧案没有新覆叠，直接读取冻结旧manifest。
- 冻结旧书影manifest：`ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3:research/scan_images/manifest.jsonl`，每条 `legacy_manifest_lines` 是实际行号。原资产按既有私库或历史归档路径访问。
- 按书读取 [CORE_NKZY](CORE_NKZY/README.md)、[CORE_NKCZ](CORE_NKCZ/README.md)、[CORE_WKSY](CORE_WKSY/README.md)、[CORE_LZWKFH](CORE_LZWKFH/README.md)、[CORE_KCLY](CORE_KCLY/README.md)、[CORE_ZTLY](CORE_ZTLY/README.md)、[CORE_LYJY](CORE_LYJY/README.md)、[CORE_BYCY](CORE_BYCY/README.md) 的异文警示与原件入口。原图与电子底本文字有差异时分别展示；不能用未核对的白话代替见证原文。不能做现实患者辨证开方。
- 96+2内科候选已完成承应本首尾原图定位（上卷60、下卷38；分别在 `CORE_NKZY/NCL_06248_0008/PARALLEL_UPGRADE_1.jsonl` 至 `_3.jsonl`）。4条女科原先跨书的见证已与R.3458原图关键句回接，仍须注明非商业许可；28条原卢复节本连接亦已补齐承应本同书原图首尾，旧节本仍作并列见证；主线接收尚未明确。本索引未改主线、CORE、VR或main，不宣称MVP已集成或专家已审定。


## 17:30 承应本实图补核
- 98条均核实首尾图位（其中两条先前仅节录）。原印『妻弟婦』与电子『表弟婦』、『陰囊』与『陰中』、『鬢髮』与『眉發』等关系/部位差异保留在新覆叠 `note`；不静默替换冻结文本。98条旧节本记录仍由 `previous_overlay` 指回，原件无需重复归档。
- 这是可定位证据而非逐字审定。调用者不得忽略 `note`、不得把不同见证的方药拼接。


## 17:40 女科四案及简体字段实际核验
- [四条女科同书见证回接](CORE_NKCZ/VN_R3458_SAME_BOOK_LINKS.jsonl)复用12月27日已验R.3458第47R/L关键句，非重读；原文逐字与冻结电子案对接，保留《妇人良方》不同否定、部位和身份作为对照。R.3458非商业许可，商业使用前须重新核权。
- [86份译文源文件核验](CORE_VR_SIMPLIFIED_SCHEMA_AUDIT.json)：1532个案号全匹配（71个VFC文件1372案、15个旧白话文件160案），独立简体字段1372/1372缺失，不能说简体全文已具备。MVP应先保证检索、原文、白话及图位可用，另外由简体专项补齐或明确标注机器辅助转换；此索引没有取代主线接收。

## 23:00 余28条盧復節本全部補同書見證
- [固定28條新覆疊](CORE_NKZY/NCL_06248_0008/PARALLEL_UPGRADE_4.jsonl)，本次直接查已验NCL-06248-0008原PDF（SHA256 31242d851036ad788b187f52f606dcc130b83606da845232fd91549b4f54106c），按原图实读28条首尾，非重新下载、非终校。原先节本链接保留在每条previous_overlay。统一索引现1368同书实图锚点、160旧图位、4条同书受限见证，仍1532唯一ID。
- 关键案界：V1-P022/P024五患者共有结语，承应本明记『俱不從余言各執搜風天麻二丸并愈風丹而殞』，盧復本『而不治』；不可将建议方视作实际使用及成功。V2-P030本人愈，后另有同患者不信而死，勿合；V1-P037、V2-P038近重见保留各原文。原文、译文及其他分支未改。
