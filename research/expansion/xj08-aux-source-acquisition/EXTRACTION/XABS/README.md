# 《薛案辨疏》｜中醫笈成完整電子底本

- [git-source.html](git-source.html)：笈成自己的 GitLab 单书原始文件，无改字。
- [original.html](original.html)：实际 GET 200 的原始发布网页，含全部标记与外部链接。
- [xabs-source.txt](xabs-source.txt)、[xabs-web.txt](xabs-web.txt)：分别从两个 HTML 提取；保留原字、原标点、原段序，原字不转简，每标题或原段一行。
- [line-map.tsv](line-map.tsv)：两份 TXT 共用的逐行映射，指向源HTML与网页HTML物理行；按段首显式「疏曰」等标记语层，未标记段落并非自动归薛案。
- [verify.json](verify.json)、[verify_extract.py](verify_extract.py)：逐段验收及复现（Python 3.10+、lxml）；[MANIFEST.json](MANIFEST.json)、[SHA256SUMS](SHA256SUMS) 记录大小与哈希。

## 底本结构和接续
源文件与网页的全书结构一致：序一、序二、卷上9门、卷下12门，489个段落，纯文本517行；首尾完整可读，末门「肝脾腎虧損下部瘡腫等症」末案及其疏文均在。电子本末未见独立跋标题，不推定其他纸本无跋。逐段比对只差两处异体字，TXT第322行「録／錄」、394行「廁／厠」，按来源分别保留。网页搜索视图第397行不同于物理行或本TXT行号，主线请用已读原句定位，不直接套用数字。此为冻结电子见证，不是与纸本逐字校勘、医案筛查或去重成果。

## 来源、署名和许可
- [发布正文](https://jicheng.tw/tcm/book/%E8%96%9B%E6%A1%88%E8%BE%A8%E7%96%8F/index.html) 2026-12-16取得；网站署薛己撰、錢臨疏，公元1737年为网站元数据，不作实体底本的刊年。两序分别署民国六年、七年，亦提到稿本辨疏者原未署名；这些信息分别保存。未见该电子本所据具体版次的单书说明。
- [官方下载指引](https://jicheng.tw/tcm/download.html) 指向其 [固定 GitLab 原件](https://gitlab.com/jicheng/jc.data/-/blob/4e95fff6c57bad2401bff023b64c1d59caa41503/pages/book/%E8%96%9B%E6%A1%88%E8%BE%A8%E7%96%8F/index.html)；Git blob ca02891acb3b96902405dd669bec046c1871c213。
- [站点权利声明](https://jicheng.tw/tcm/copyright.html)对公有领域古籍的编排、标点、附注等编辑采用 CC0；单页另有声明以单页为准。已检查本书源与发布页，未见单书限制；不将源文本 CC0 外推到网站身份、外链和扫描影像。原网页框架随原始HTML保存，未打包外部媒体。
