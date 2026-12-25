# 《真本外科精要》B01｜早期文本层与薛校本源案分离

## 实际原图阅读
- 东京大学V11:1092，DIG-TOKY-01754，官方公领域清单：https://kokusho.nijl.ac.jp/biblio/100347083/manifest 。
- [已归档原件](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-wkei1092-20261225-v1)，原图第21–22幅通过独立下载ZIP及逐图SHA验证，派生图工作流[51755796034](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51755796034)成功。实际放大21R（空白、透印）、21L卷上一a、22R一b、22L二a。正文三半叶一般治论，没有具体患者，不报新案。
- [21幅](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/archive/xj08-aux-ncl05933-20261225/verification/WKEI1092/verified-page-021.jpg) 原印题「療癰疽發背首先用藥及點灸要訣第一」，从「凡人年四十歲已上」展开，眉批明确参校熊本及《醫方類聚》。[22幅](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/archive/xj08-aux-ncl05933-20261225/verification/WKEI1092/verified-page-022.jpg) 继续治论，左半末「若一見此病而便投熱藥轉助」未闭，不能擅补后页。
- [薛校四库卷74 1a–3b](https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_074.txt#L11-L54) 相应首篇已改写题名、压缩原先大段论述并另起愚按/附治验。旧态本与薛校本并非仅有字体/版式差异。尚未核旧态本完整首篇，不能由22L截止处推断其后全部无薛氏案。

## 新发现的在线旧态本独立参照
识典 NA06331（津轻健寿校订）可读[卷上](https://www.shidianguji.com/zh/book/NA06331/chapter/1m63ub8bymko6)、[目录](https://www.shidianguji.com/zh/book/NA06331/chapter/1m3nwwgymisry)、[卷下](https://www.shidianguji.com/zh/book/NA06331/chapter/1m3nwwkz6yhop)。其首条与东京21–22相比顺序与核心文字一致；并保存小段缺字/OCR异文，不能当作东京同一实物的完整转录。馆藏底本及全文再利用未确定，仅作在线定位，不下载/重传平台全文。
- NCL05933-B04-11（史母及嵌套案例）：NA06331卷上约97–100行，原长叙述保留叙述者自大学回乡、母亲发病及亲属争议；嵌套病例旧态本疑为尼而明刻薛校本改为僧，尚待书影核性别、人名和案尾。不以电子乱码替换已见原图。
- B04-21（遍身蛇头状疮）旧态本卷上约193行亦有此方后患者段，建议从薛亲诊候选隔离，待原图验证。
- B04-22/23（鼻衄后背疽、另患痛过而呕）：旧态本卷上约318行明确引杨氏家藏方，患者2起首为瘰疬字形可能性高，NCL05933原图初录为癰/微，四库有缺码。本轮取得更早编纂的固定《普济方》卷289（四库3b–4a）文字，两个案例皆有来源且分开；第一条增加三四服及中夜，第二条痛过即呕。详见 overlays.jsonl。四库晚抄不是1406年原刻，文本早源证据仍需原图核其字形。已启动精确卷289 CADAL06042397 取件，不将尚未完成归档算实际新书影。

此批是早源层的定向研究，不新增独立薛亲诊、不改主线、不反复全库去重。后续优先原图23起及史氏序、方后蛇头条、杨氏引案实际半叶。

## 16:36 原图证据取得
[正式私库]( https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal06042397-20261225-v1 ) 原DJVU 148幅，5,061,260 bytes，SHA256 e554a967c02c82559a71db6bcadba6f4a0e6512f8cb06cf7ebe5c91942f8e214；Commons公开公领域及SHA1、原字节、实际页数、独立远端复取逐字节一致，[Actions51756251435](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51756251435)成功。第8幅末及9幅首为两患者完整案文。**原图明确第一案「其腎如石」、第二案「瘰癧者痛過即嘔」**；前者异文不更改，后者补四库电子缺码。两案归杨氏传述层，后一患者并非前一病程。已更新源案覆叠，不重复上传、未逐字读148幅。
