# XJ-08 主線接收 AUX A03
2026-12-15；主線B44固定60cec7454fa8a2f3f5fc5c8653667161afaff652；AUX含龍谷補證的固定cbe5054960f05649ecf9a48392a895c0962308e7， [README](https://github.com/rilakkuromi/xue-ji-corpus/blob/cbe5054960f05649ecf9a48392a895c0962308e7/research/expansion/xj08-aux-source-acquisition/A03/README.md)，[清單](https://github.com/rilakkuromi/xue-ji-corpus/blob/cbe5054960f05649ecf9a48392a895c0962308e7/research/expansion/xj08-aux-source-acquisition/A03/EVIDENCE_MANIFEST.json) blob 6edd3b501238d131ee1e20797db0242e8f6cb98b。
## 遠端核驗
三個京都正式私有Release的資產ID、文件名、大小、SHA-256摘要逐項與AUX一致。首爾4幅固定Git tree的路徑、blob、大小全部一致。核閱三個工作流狀態與具體job/step：49500884528整體failure但kyoto job與127幅/ZIP獨立重下載步驟success；seoul job failure後由49501099946獨立檢出/驗收success；49500983507兩京都job皆success。不可把初次混合run稱全成功。
| 見證 | 幅 | 容量bytes | Release asset | SHA-256 |
|---|---:|---:|---:|---|
| RB00002247 | 127 | 39862309 | [884183780](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-a03-surgical-20261215-v1) | 2d8044ac8342c1867a477d83d5d8c0bd913a751461ad2f73cdbb41160feb9241 |
| RB00003800 | 268 | 83081505 | [884186567](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-a03-rb00003800-20261215-v1) | 42f26f8f45430e4a89c721bd5f8484cc977022b2dd92a17250fe3cd7bf6158fd |
| RB00003831 | 250 | 75191440 | [884187069](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-a03-rb00003831-20261215-v1) | bfafd1e911ae61fcb5618557095e941bda46254d3b62faadb6c21ac4996ceee3 |
首爾GA00143_00固定2dd2e6e81f7f0be090b75a4ef7b48a9d57c64e9e，4幅2069443 bytes；詳AUX清單逐幅哈希。總649幅，200204697 bytes；與A01/A02的717 PDF頁及70幅無重計，累計719幅另8 PDF。京都官方IIIF 2000px非母檔；署名與權利同AUX；首爾僅首冊辨版4幅，057b空白框非刊記，整套22卷8冊未取。主線本輪核遠端元數據、Git tree與獨立驗收步驟，非自行下載或逐圖讀。
## 內容覆蓋糾偏與使用
- 京都RB00002247 1654陸鶴校《外科精要》127幅：9右目錄「續補附錄」，9左卷端，46右/左上終中起、80右/左中終下起、119右附錄「瘡瘍隱括關鍵處治之法」、125右下終及刊記。與四庫76末附録標題相應，據AUX圖讀，不等同逐段校合。此前B42的四庫附録可優先用此見證核對；05933指定明刻卷中下仍未取得，東洋另本亦未替代。
- 龍谷明刻690.9-352-W-1 [館圖](https://da.library.ryukoku.ac.jp/page/980009) [IIIF](https://da.library.ryukoku.ac.jp/iiif/980009/1/manifest.json)：據AUX實見70卷下起、107附錄同題、112針治條、113卷下終。館目缺獨立《補錄》一卷，不是卷末同源附錄缺失。區分卷末附錄文字、目錄稱續補附錄、獨立補錄一卷，後者內容與關係待核；未獲再分發許可，不下載轉載入主控。
- 京都RB00003800黃承昊評輯1653存六個物理組（上、上二、3、4、6、7），缺卷五，268幅；234左卷七、265右刊記。與臺北06024三卷本、國立公文書館七卷附方二卷各立見證；不得稱七卷完整或新增醫案。臺北卷末附論仍待提取。
- 京都RB00003831《全九集》1661七卷二冊250幅，月湖著、曲直瀨道三編，作後出編纂散見引文來源；不作薛己著作，不以目錄定案。待定位薛氏實際引文。
- 1632十竹齋四卷、1667胡訂二卷、東洋魏校一卷缺原件仍分列。研醫會1667胡訂四卷是不同卷冊著錄；內閣文庫萬歷魏一元校識典NA06104為比較見證，非東洋指定物。未歸檔此兩件；不合併版本、不計案。早稻田12月17復查與館方申請由AUX維持，不重派；未寄件、不付費。
## 主線優先級
A03接收完成，B44 3544文獻記錄、264舊池不變；B45回接金鏡録44既有候選並分層，不重計。京都精要中下/附錄與龍谷同題段加入優先影文對讀隊列（先附錄及B42四案，再B41 35案）；黃氏存卷對照、全九集散見引文待電子來源或實際圖讀。外科心法五卷圖讀仍待。保持主線不受取件阻塞；未修改main、AUX或其他專項。
