# XJ-08 主線接收 AUX A02（含京都歸檔狀態更新）
日期：2026-12-15。主線基線 a4f6cef1dda42fc963ae0f6b0f9a7e4347008cdd；AUX固定 b1d6fffa1e62627ffbed0164dd5a0149af79d3ef。
## 接收核驗
- [A02 README](https://github.com/rilakkuromi/xue-ji-corpus/blob/b1d6fffa1e62627ffbed0164dd5a0149af79d3ef/research/expansion/xj08-aux-source-acquisition/A02/README.md)；[EVIDENCE_MANIFEST](https://github.com/rilakkuromi/xue-ji-corpus/blob/b1d6fffa1e62627ffbed0164dd5a0149af79d3ef/research/expansion/xj08-aux-source-acquisition/A02/EVIDENCE_MANIFEST.json) blob ee6a6aff03ef41f7e1b8457031af1fe2557be4f3；[私有驗收憑據](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/1fe54d69fd65c2a3401ec4f1b987cd0528fba234/XJ-08-AUX/A02_PDF_ACCEPTANCE.json) blob 3e291baaab2762f2f798ad6c9e49bcd56a933a55。
- [PDF私有Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-a02-20261215-v1)；[Actions 49493244444](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/49493244444) completed/success；head 5223570a38373029bffa9561a24a832b01b89bb8。七件逐件核對AUX清單、驗收憑據及Release API的名稱、ID、大小、SHA-256及兩份清單頁數一致，總179709202 bytes、607頁。
| 文件 | asset ID | bytes | SHA-256 | PDF頁 |
|---|---:|---:|---|---:|
| HCH-06024.pdf | 884018482 | 72665554 | 034c067c0fdc612bd5ee594c218ecf0d2e12ba75831c09ee1953e83a8bea2f5f | 300 |
| JJYL-1.pdf | 884018880 | 28951249 | d2084a9b58b5f726ad17f03142702ee023bacf83168d83297dd1942d8ff80d9c | 84 |
| JJYL-2.pdf | 884019090 | 37627842 | b01f1dd7d3c9d54636a449a4bc9a820adcd3202a58e7514f9914ae3e9c917c17 | 109 |
| WKXF-1.pdf | 884019427 | 16467550 | a299b454c33892ef49a1d79f2b5fc8ff747afb22ae15c2a7ce6028f1545318f0 | 46 |
| WKXF-2.pdf | 884019811 | 8719024 | 0f786f6e868c9dccece7203ab5b1cc1a2296aebc6ce63fe0181bff755e7dcd6d | 25 |
| WKXF-3.pdf | 884019975 | 6779803 | 27736ad3c0ce956f85751cc18fec7abe3af89491c85c5d340a8c09fb12844dd5 | 19 |
| WKXF-4.pdf | 884020161 | 8498180 | a0d0e3bb4e149d381000a4ca5d29f360cf4360340c59a93b90b8210390052cad | 24 |
- 京都RB00004227：AUX固定清單原記歸檔待完成，主線核到[Actions 49493814927](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/49493814927) completed/success，head f9b67be291fc2020831e8d07e05e405321aa2c3f，job 152366713899 實際完成70幅逐張哈希、ZIP重下載哈希核驗步驟；[工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/f9b67be291fc2020831e8d07e05e405321aa2c3f/.github/workflows/xj08-aux-a02-kyoto.yml)已讀。[京都私有Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-a02-kyoto-20261215-v1) asset 884041929，22075790 bytes，sha256:25c934ec2f7d0b6d960a6034178738807b11eb1b338793961494e25fd5d6a605，與AUX一致。[70幅清單](https://github.com/rilakkuromi/xue-ji-corpus/blob/b1d6fffa1e62627ffbed0164dd5a0149af79d3ef/research/expansion/xj08-aux-source-acquisition/A02/KYOTO_CANVASES.json) blob 3a343c1a7d3a292f4c26fcb4b2670cd1cdda8695。官方2000px IIIF JPEG及manifest，非掃描主TIFF。據AUX第67幅刊記為1654承應三年蔣宗澹校一卷；與臺北06248-0012近緣而未判同版同印；不得替代東洋魏校、1667胡訂、1632四卷。
## 主線覆蓋與歸屬修訂
1. 北京05232：1538蔡經刻《立齋外科心法》四冊五卷114頁（末冊卷五附方）；與渔古山房七卷本分別建見證，B41優先核XJ07既有案文及電子文本能否回接五卷實體，不按卷號強配、不假設新增醫案。
2. 臺北06024：300頁三卷六冊，1639黃承昊小引，卷末p291附論嶺南諸病、p297卷下終。黃評與薛正文分層，附論另列候選來源；不與1642標記本直接合併。
3. 北京17490：193頁兩冊，《錢氏小兒直訣》卷一、四實見薛鎧校注；卷四終JJYL-2 p51右，同頁左為《保嬰粹要》目錄，p52左薛己著，p107終。識典八圖與第1冊p4左至p8右對應。四庫WYG050–053題署薛已訂與此見證不同，不能據後出合集題署或第一人稱直接裁定敘述者。B37–40的126條保持「薛氏編校層相關候選」，全數待跨版本與父子歸屬審定，禁止將其標為薛己親診。先君、先兄稱謂以敘述者身份為前提，不倒推。原ID、證據、計數不變；本接收覆蓋舊報告可能造成誤解的稱呼；不重寫歷史固定提交。《保嬰粹要》屬核心八書既有作品，新增見證不重計。
4. 奎章閣奎古143-v.1-8為22卷8冊，吳玄有校；冊1–3外科發揮、4–5外科心法、6–7外科樞要、8癘瘍機要；原圖查看器能開但無全套歸檔、權利未核。最晚序1571非確切刊年。
5. LOC05933已存兩PDF僅卷上，001 p12與002 p1重疊，002 p35卷上終，36–37後衬封，非完整三卷附錄；中、下、續補附錄分別保留缺口。
6. 十竹齋1632四卷、1667胡訂二卷、東洋魏校一卷依然各自缺原件；京都異版已入庫，非上述三項補齊。
## 執行分工
B41首先檢查XJ07既有覆蓋與外科電子底本，優先補未覆蓋部分；黃氏附論及痘疹蔣校本排入案文提取，若電子原文未取得則待實際書影讀取。AUX繼續原件缺口。主線本輪核對遠端元數據、固定清單、Actions狀態及工作流，未獨立重下載PDF/ZIP或讀圖；頁面判讀引用AUX。未增加正式作品或候選案，3435維持不變，未改main或其他分支。
