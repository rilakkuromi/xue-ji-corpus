# 四庫《婦人良方》卷36（原书卷12）｜原图裁决与宋代前源

2026-12-31 14:00自动轮。RE34已在臺北1654本定位24个既有ID，其中L0489疑电子错识，L0487及L0489方后归属未决。本轮直接取得独立四庫原图，读取24个完整患者叙事所在23个半叶及卷首末。保留原始电子字、案文单独抽取、图位、先后和归属；不是全卷逐字终校。

## 实质性纠偏

**L0489「孕七月止衝腹痛」不是Kanripo录错。** CADAL原书145幅（卷36 27b）清晰写「止衝腹痛」，而RE34在台北独立本461R实见「上衝腹痛」。两版均保留，不能只将四庫电子改为上。

进一步回到[宋陈自明《婦人大全良方》卷16第八论L630–635](https://github.com/kanripo/KR3e0038/blob/baca0c6b052285eab2e3370a204096a69659fd8a/KR3e0038_016.txt#L630-L635)，发现紧接前一许学士案的具名患者「丁未六月間羅新恩孺人黄氏」，孕七月远出而归，胎上衝心痛；两医误说胎死，而记述者指出「靣色不赤舌色不靑」，判为子懸，紫蘇飲十服胎近下。薛校本两条方后案的顺序、孕月、子懸、罕见的双否定及方名一致，后条极可能系此宋代具名病例的节录。不能作为确定薛亲诊；不自动将其患者结局改为十服，也不自动完成全库去重。原宋文本已固定，宋原图尚待复核。

同页上一案L0487早已由[B79](https://github.com/rilakkuromi/xue-ji-corpus/blob/d4c07f5f118cf0c80624391223c17202d25a7e81/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B79/XJ04_OVERLAYS.jsonl)确认许叔微宋案来源。本次新增原书实际圈号、边界与第二案的早源候选，不重复计为新案。两条均在紫蘇飲方后而非附治驗。

## 其他对检索/显示有意义的证据

- L0401：第135–136幅明确「小便下血」，应保留部位，不将所有下血都等同胎漏；相邻L0406为另一孕妇。
- L0370/0374：凉血药后益甚与血止后因怒复作分别为不同案/不同阶段；不能只展示最终缓解。
- L0579：原图155幅先「按之則痛」后「按之不痛」，属于服用不同方前后的所见，不能当作时间相同的自相矛盾。
- L0518：原图148–149幅，便黄水或带白是原有症状加重后的阶段，不是初发。L0708的「或用」前方、病情益甚、余用后愈及后小腹痞悶均保留。
- 原图未给新亲诊署名的患者继续保持原归属；L0215方后有「予嘗治」而无明确分娩结局。

## 交付及可复验来源

- [机器可读完整24条](SOURCE_CASES.jsonl)（JSON Unicode逃逸无损保留异体字），[固定原文文件](https://github.com/rilakkuromi/xue-ji-corpus/blob/652aa28c754e03150ac9ad0ebfdd9d87474fd2f4/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WYG36_20261231/SOURCE_CASES.jsonl) SHA256 4f1e9b4ed2cdd2a23d3d5565f6ebfc966d0c6e3495e5e15b3699a94d175f54be 44559；远端正文逐字节一致。
- [RE34既有案号定位](https://github.com/rilakkuromi/xue-ji-corpus/blob/f12f3d1f225336c576fce03026c8b88e6089d687/research/expansion/xj04-furen-liangfang/re34/case_matches.jsonl)，[RE34异文原报告](https://github.com/rilakkuromi/xue-ji-corpus/blob/f12f3d1f225336c576fce03026c8b88e6089d687/research/expansion/xj04-furen-liangfang/re34/findings.jsonl)。
- [Commons原件及公有领域声明](https://commons.wikimedia.org/wiki/File:CADAL06040575_%E8%96%9B%E6%B0%8F%E9%86%AB%E6%A1%88%C2%B7%E5%8D%B7%E4%B8%89%E5%8D%81%E4%B8%89~%E5%8D%B7%E4%B8%89%E5%8D%81%E5%85%AD.djvu)：CADAL06040575=卷33–36，共171幅，4498499 bytes，SHA256 88fc498a11a2d5070907687146b29406ceed05ca9b3c2d331e08a0ca6a70fa24。卷36 1a=第92幅，40b=171幅。原件正式[私库Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-wyg33-36-20261231-v1)，asset 976287473，已检查私有属性、已有同文件名资产、独立下载、cmp和两次SHA复验，[凭证](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/52912689659)。
- [四庫卷36固定电子正文](https://raw.githubusercontent.com/kanripo/KR3e0070/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_036.txt)，SHA256 cbedbc21bafd34f94e8b3e5e5a5fb8beea01ba86a262350e42a8298e5282a29f。

未修改main、主线、XJ04；旧24个ID无重复新编号，0新增独立患者确认。下一步优先获取L0489的宋原图，核实具名原案、双否定及剂数。主线B87仍未正式接收。