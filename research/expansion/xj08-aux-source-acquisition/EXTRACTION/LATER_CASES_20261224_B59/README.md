# B59｜《醫宗撮精》四卷機器定位與十組原圖覆疊

## 實質交付
[十組完整原圖案文及編者語](IMAGE_CHECKED_OVERLAYS.jsonl)（1153字符，含本次分層符號）。對應 18 個既有HCH來源記錄，**並非新獨立案數**。保留影像頁碼、不同見證、相關舊源ID，未替換舊HCH原文。
- 顧桐石、孟有涯、陳東谷的三人身份與不同轉歸，今本及四庫補身份；顧先是詢問者而後自患。
- 楊澤之「生肝火」/「生肝血」、江節夫「肝水」/「肝木」、楊啟元「脾腎」/「脾胃」為原圖實見異文，不直接改寫其他版本。
- 眉間/鬢間二男子共享「悉用…而愈」；江孝廉為前案江節夫，末句明言喪生。男夏月食冰案與徐民則為兩人，四庫另有劉華甫，不強行同定匿名者。
- 黃氏弱冠咳血自述補足上下文，泛論不當作其本人療效。兩處編者明載「移入」或「改附」的段落解釋同案在不同類目的重出，非新增病例。
- 以上為針對原圖的初錄，不是最終校定；疑字、版本差文由主線決定採用方式。

## 機器定位層（不得當作正文）
本次使用 B56 已驗收的四冊《醫宗撮精》原件：[原件清單](https://github.com/rilakkuromi/xue-ji-corpus/blob/7d86b8b893d6a5eadd411153916b81c7e4d59ac5/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B56/MANIFEST.json)。不重傳。
原 PDF 494頁；每冊第3頁至末頁，分別138/116/106/126，共486頁全數生成機器定位文本（非人工完整閱讀）。傳統直排 Tesseract best 繁體模型：`chi_tra_vert.traineddata`，來源 https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/main/chi_tra_vert.traineddata ，SHA-256 bbe518f94b9e3852109113507357bfe7e257834d88d2d1ead44178046bcd2181。使用 adaptive threshold、去表線、PSM5、7 processes；模型在本地重新命名為 chi_tra_vert_best.traineddata。
[實際OCR程式](ocr.py)；[實際匹配程式](match.py)；[369個匹配輸入](HCH_MATCH_INPUT.jsonl) 由固定HCH READY c4b41183bf9824c7695d957d8a5e2b9059fde2f1 製成。復現需將四本PDF以13376267.pdf至13376270.pdf置於程式指定路徑，輸出與模型按腳本路徑配置，將HCH_MATCH_INPUT.jsonl存為 hch.jsonl；依賴 PyMuPDF、numpy、Pillow、scipy、Tesseract。
- [原始OCR卷一](OCR_LOCATOR_V1.jsonl)、[卷二](OCR_LOCATOR_V2.jsonl)、[卷三](OCR_LOCATOR_V3.jsonl)、[卷四](OCR_LOCATOR_V4.jsonl)：嚴重錯字及漏字存在，只作定位。
- [標記卷一](OCR_MARKERS_V1.jsonl)、[卷二](OCR_MARKERS_V2.jsonl)、[卷三](OCR_MARKERS_V3.jsonl)、[卷四](OCR_MARKERS_V4.jsonl)：199個規則窗口；109無匹配或最高分<0.4，非候選病例數，存在大量方論、OCR假命中。
- 部分低分窗口定向核圖：卷一37頁疫病泛述、48頁醫論、79頁馮開之、97頁劉紫巖與陶天爵、138頁黃氏自述（既有）；卷三25、30、45、103–107頁主要一般性論述；卷四60、64、72、73、88、108、128頁方論。其餘未逐窗人工清理，不能以機篩代替人工覆蓋。
- 不重複抄錄HCH已確認正文；後續僅用上述定位資料追明確未覆蓋原文或醫者歸屬。沒有明確新線索不再反覆全卷重跑。
主線最新核查仍 B87（a3d682a79bab272482e6c7911f32aaa41496ac79），未收到本批或近批正式接收。待統籌 Agent 審閱，不計新增獨立案。
