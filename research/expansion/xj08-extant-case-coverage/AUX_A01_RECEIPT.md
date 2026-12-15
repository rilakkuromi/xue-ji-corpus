# XJ-08 主線接收 AUX A01
日期：2026-12-15；主線基線 05bc73184bfe965983a2e78b05a768a2bf062daa。

## 固定輸入及遠端核對
- [AUX NEXT](https://github.com/rilakkuromi/xue-ji-corpus/blob/64fd7d027c84a5e547b532c8bbb747dca6b0017d/research/expansion/xj08-aux-source-acquisition/NEXT.md)；blob fd7a325c8a3213bf2129dd32557931a9fb4e187f。
- [AUX EVIDENCE_MANIFEST](https://github.com/rilakkuromi/xue-ji-corpus/blob/64fd7d027c84a5e547b532c8bbb747dca6b0017d/research/expansion/xj08-aux-source-acquisition/EVIDENCE_MANIFEST.json)；blob 24108dce317aa2f49d2fa2ada747351022451a63。全部讀取。
- [私有Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-ncl-06023-20261215-v1)：API實讀資產883931036，NCL-06023_Nuke-Cuoyao.pdf，33659884 bytes，digest sha256:cb716698c064f60a172be13bc5212e9559c2bfc0e6ea530aa85fb10dde072e57；與清單一致。
- [Actions](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/49490184242) API實讀 completed/success，head caf4d5abcd6c0bf7635c983e7d18fa58849ffcb1；[固定驗收憑據](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/cb301fe30469b3afbbbf87e8b85bc58ae60c1b14/XJ-08-AUX/A01_NCL_06023_ACCEPTANCE.json) 實讀 independent_download_sha256_pass=true。本輪未自行下載原PDF，引用AUX的獨立復驗。

## 主線接收與分類
| 線索 | 接收狀態 | 主線用途 |
|---|---|---|
| P0-03 臺北國圖304.1 06023 | 完整既有子目女科撮要上下卷，110頁，已歸檔 | CORE NKCZ新見證；1546王舜耕序/薛己跋與1548范慶合集序分欄；頁3–10、59、64–65、107–108先核，9/10近重複保留。不得說整套家居醫錄已取得 |
| P1-01 1993影印四PDF | AUX下載核驗、未重傳；89+87+101+94=371頁；SSID 12641262–65 | 內科摘要上/下、女科撮要上/下，兩既有作品，非四種古籍。依固定清單保留來源及哈希，現代出版內容權利待核，不再分發 |
| P1-02 識典NCM011X411999029543 | 兩電子章、8預覽書影，原藏號未定、未完整歸檔 | 錢氏小兒直訣、保嬰粹要；薛鎧校注按實讀題署，與P1-01同名不同內容；續核父子編校、原藏與文本平行。未將電子目錄378頁視作完整書影 |
| P1-03 東洋文庫III-6-A-6 | 官目103001261，64冊24種，24子目連結已固定 | 與XJ01基線及東京/臺北見證回接。子目12陳氏小兒痘疹方論一卷、薛己注魏一元校；子目11錢氏小兒直訣亦著錄薛己注魏一元校，與識典薛鎧題署分開。版次未裁定，未取圖 |
| P0-02 1667年二卷本 | 早稻田E1445維護；神戶Sh-168/169官目 | 兩獨立館藏線索，刊記未比；AUX繼續取件，不重複查取 |
| P0-01 十竹齋1632四卷痘疹撮要 | 僅書目，無新書影 | 仍須獨立取件；不與1667二卷或保嬰撮要末四卷合併 |

## 接續決策
主線不複製受控PDF、原始HTML或預覽圖，不更改AUX分支或main；保留跨分支固定引用。B37仍以婦人良方未覆蓋卷的案文提取為先，後續書影集中核校使用06023；待AUX取件成功再接收。AUX A01新增版本證據，不新增獨立作品/正式醫案，3309不變。所有原件頁面判讀均引用AUX報告，本輪主線僅遠端清單、Release元數據、Actions狀態及憑據交叉核對，未新圖讀。
