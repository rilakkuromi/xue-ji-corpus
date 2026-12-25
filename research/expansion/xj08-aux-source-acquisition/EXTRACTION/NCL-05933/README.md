# NCL 05933｜明嘉靖《外科精要》指定原件取件
2026-12-25 12:02 CST，A05遗留取件目标 `ncl-05933-exact` 取得指定馆号PDF并完成独立远端复取，**卷页范围仍需实际看图验收**，未提前将馆藏三册等同于PDF三卷。

- 馆方[书目（304.1 05933，rarecatx0226881）](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=4d9ca18bf864483ea525ab3bff17b658fDQ4MDUxNg2.XQ9rAfritz1GXnirbOb67lHgpP3HAVxPzetSiEQRnTo_&page=&sourceWhereString=&whereString=IChDcmVhdGVyX05hbWUgbGlrZSAnJeiWm-W3sSUnIG9yIERvY3VtZW50X1dyaXRlciBsaWtlICcl6Jab5bexJScgb3IgSm91cm5hbF9Xcml0ZXIgbGlrZSAnJeiWm-W3sSUnICkg0.b_jHb0IYZBz3BQpjkXkmpk78ax79W2pMNJaYZtTzJQk_)题外科精要三卷、附录一卷，陈自明撰、薛己注、王询序，明嘉靖刊本，馆藏3册。真柳诚[实物解题](https://square.umin.ac.jp/mayanagi/paper01/TwKokka.html)辨为嘉靖戊申（1548）序刊本。注意嘉靖丁未（1547）薛己序在书末。
- [Commons文件记录](https://commons.wikimedia.org/wiki/File:NCL-05933_%E5%A4%96%E7%A7%91%E7%B2%BE%E8%A6%81.pdf)，据imageinfo原始文件直链 [PDF](https://upload.wikimedia.org/wikipedia/commons/d/d3/NCL-05933_%E5%A4%96%E7%A7%91%E7%B2%BE%E8%A6%81.pdf)。API实际返回Public domain，原始文件12,140,464 bytes，SHA-1 f59cd3c3d406350d8b51cfe48dfe635cda481ca7，匹配本次下载；未改变原件。
- [私有正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-ncl05933-20261225-v1)，非草稿，Asset 938415889 `NCL-05933.pdf`，SHA-256 `86f7ac41c2dfc5130843106cd6b6e3eb23f3050bc4578315705caa3ae9fa4809`。另有API原始元数据及SHA256SUMS。
- [取件验收日志](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51721341362)成功，私库可见性、公开原文件大小与SHA1、PDF文件头、私库重下逐字节cmp、SHA256全部通过。云端直取公开原PDF另遇403，不影响私库中已实际验收的原始字节。
- 此前[A05所记LOC WDL18718](https://www.loc.gov/item/2021666527/)只包含目录、序及卷上（LOC明确如此），不能作为缺卷替代。现取得的是NCL指定文件，尚需核原PDF是否覆盖卷中卷下、附录及书末薛己序，并辨独立补录是否在其中；已启动[从正式Release复取并生成物理页检查图](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51721557083)，不得将机器页计数当作完整卷目。


## 12:07 原书三册与附录实际目检完成
私有Release独立复取后使用PyMuPDF渲染全部137个物理PDF页（首尾封皮及空白含在内），[全页缩图](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933)均实际阅读，确认3册原装封面及连续扫描。实际精读卷端、卷末、目录和序文页（非全书逐字校勘）如下：

| 内容 | PDF页/半叶 | 实际依据 |
|---|---|---|
| 前序 | 5L–8R | [5](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-005.jpg)原书序题及藏印；6见薛氏校补背景 |
| 目录 | 8L–12R | [8](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-008.jpg)起目录，[11](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-011.jpg)末列「續補附錄」「瘡瘍隱括關鍵處治之法」 |
| 卷上 | 12L–47R | [12](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-012.jpg)题外科精要卷上、陳自明編、薛己校註；[47](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-047.jpg)「外科精要卷之上畢」 |
| 卷中 | 52L–84R | [52](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-052.jpg)卷中第二十三論；[84](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-084.jpg)「外科精要卷中畢」 |
| 卷下（含附录） | 89L–133R | [89](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-089.jpg)卷下第三十九論；[133](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-133.jpg)「外科精要卷下終」 |
| 續補附錄 | 126R–132L | [126](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-126.jpg)实际标题「附錄」，下「瘡瘍隱括關鍵處治之法」；[132](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-132.jpg)末条后留白 |
| 薛己序 | 133L–135R | [134](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-134.jpg)「釐為四卷」「補錄一卷則出余管見」及嘉靖丁未署；[135](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/dcb9e3f17dbd6ec5734191da7602906ab91b1c67/verification/NCL05933/boundary-135.jpg)题署结尾 |

**判定：** NCL指定05933实物三册与馆藏所称附录已取得、可读并远端验收；A05该馆藏取件组可算完成。独立成卷的《補錄》仍非已得第四册：本实物目录作「續補附錄」，正文附于卷下，卷下始末未另出现独立卷号；是否与薛序所称「補錄一卷」完全相同，仍须版本及正文层对照，不以附录题名证明另一独立作品存在或不存在。三卷首末和附录均可直接进入后续医案查漏。

**本次实质案文位置增量：** PDF124R末、124L首，标题「附治驗」，记錦衣楊永興廚下夜間回祿后的群体事件，左右半叶连读，前一段为「治驗見正體部」提示。此处系历史记载，与[《外科精要》同段电子见证](https://ctext.org/wiki.pl?chapter=993609&if=gb)第32行及后世《景岳全書》引文相应，陆续处置人数不明，无明确单人亲诊关系；不把笼统多人描述计为新增独立案，也不将古籍做法视作现代医疗建议。尚未逐页筛查本新见证的患者段，下一轮优先卷中/下及附录中已有明确叙事的位置，避免整卷重抄平行本。

[全页复取渲染工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51721557083)与[卷首末放大核验工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51721712249)均成功；图是已验原PDF的研究派生视图，未覆盖、未重新传入原始PDF。
