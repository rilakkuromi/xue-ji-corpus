# 四患兒群組的兩種書影對校

B01 GONG-SCREEN-085，《古今醫鑑》電子正文 L4101；早見《明醫雜著》卷五。主線 B04 已登記 XJ08-MYZ-V05-G-L0612（群組，不計入確認單獨案數）。本輪回查兩種已歸檔影像，釐清症狀部位及群組案界。

| 來源 | 固定位置 | 第四患兒關鍵讀法 |
|---|---|---|
| [上海本既有原件](https://github.com/rilakkuromi/xue-ji-corpus/releases/download/xj05-originals-20261207-v1/shanghai-mingyi-zazhu.pdf) | PDF 229（1-based），左半葉，第3–8欄（從右讀；起首承上「○一小」，止「並愈」） | **項間結核、兩眼連劄** |
| [NCL-06248-0003 既有原件](https://github.com/rilakkuromi/xue-ji-corpus/releases/download/xj05-originals-20261207-v1/NCL-06248-0003.pdf) | PDF 241（1-based），右半葉，第5–10欄（從右讀） | **莖間結核、兩眼連劄** |
| [四庫電子正文 KR3e0070_024](https://github.com/rilakkuromi/xue-ji-corpus/blob/f9ac61301a1fcc388b41a05571cf7c3d32a4dee6/research/expansion/xj05-mingyi-zazhu/source/KR3e0070_024.txt#L612-L615) | 34b，L612–615 | **莖間結核、兩腿連劄**（尚需四庫原圖判定兩腿是異文或轉錄問題） |
| 古今醫鑑電子本 | B01 GONG-SCREEN-085 L4101 | 項中結核、兩眼連札，另有「年餘矣」 |

兩件原影實見「○一小兒」開始的一組四個「一小兒」分述，前三個各有症狀，第四個接「目癢出水」等，末以「俱屬肝火皆用九味蘆薈丸並愈」共用治法轉歸，小字「餘見各類」。前面十五歲女子另有案首、獨立轉歸，不併入群組；後面「治小兒大病後」為方論。不把四位重複相同稱謂合成一患者，亦不因本輪核圖生成四個新確定案號。上海本整份 PDF 已有刊本資訊，但個別影頁是否其他版本配補，本輪未另行證實。電子本詞形不能覆蓋任一書影原讀。

## 原件及重取校驗

- Shanghai PDF 29,472,893 bytes, SHA-256 2a20d1fbd6c4044dfaf9078b00a74cf06c54946c8dca61128ebf3b23fca6fbb3
- NCL PDF 78,291,538 bytes, SHA-256 cce0e355362abb0594b6c45d707e3bbc4a45a46561492eb82ebb6b243fda923d
- 四庫文本（固定 Git blob 61330db0997a64eff46ca2f96d8531e8b3cad722）SHA-256 d2bfff64b036669ca05ededc31aaf37d0dc1bf294b643ecf786572984953e184
- [主線群組實際記錄](https://github.com/rilakkuromi/xue-ji-corpus/blob/a3d682a79bab272482e6c7911f32aaa41496ac79/research/expansion/xj08-extant-case-coverage/batch04/grouped_narratives.jsonl)
- 2026-12-23 09:07 (UTC+8) 從 GitHub 既有 Release 重取後以 pdftoppm -f 229 -l 229 及 -f 241 -l 241 分別渲染，查讀實頁。未重傳原件。

建議主線維持四庫來源原文字段不動，增加版本分層的部位異文及待核書影標記，避免症狀檢索將「項間」「莖間」及「眼」「腿」當成同一臨床部位。
