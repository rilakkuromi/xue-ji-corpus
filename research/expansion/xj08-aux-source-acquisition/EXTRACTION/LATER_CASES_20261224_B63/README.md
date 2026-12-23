# B63｜取得 A04 長期待取的 1714 年日本抄本，初篩正誤歸屬

東大總合圖書館 V11:1090，DIGTOKY01752，DOI 10.20730/100347081：《呉郡薛己先生外科濟世經驗心法奇方抜萃内療集》。[館藏](https://da.dl.itc.u-tokyo.ac.jp/portal/en/assets/da530dbf-07bd-96c5-4963-d6afe7821bba)；[原 IIIF](https://kokusho.nijl.ac.jp/biblio/100347081/manifest)。這是 A04 所列「東京大學1714年《外科心法奇方》相關抄本」的精確實物。不是《立齋外科心法》嘉靖刻本的電子正文。

153 幅官方 1600px IIIF 取閱衍生圖均實際下載，24,405,239 bytes，PIL verify 全部通過。官供 full/full JPEG 原尺寸另由[私庫工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51454004527)歸檔並回下載校驗；截至本次記錄仍進行中，**不稱原件歸檔完成**。先交可回圖正文和歸屬證據。

* 35L 明題「吳郡薛立齋先生外科群書拔萃集相傳誓詞之案」「薛巳流之外科」；誓文有日本國神祇、不得混亂他流之說。36R 誓詞格式留名欄。39L 內題；39R 目錄終；151R 明見「正德四甲午年六月五日　寫之終」，1714 抄成，非薛己在世原撰、非卷端獨立署著的證明。
* 實際逐幅讀了88–153（66幅），另抽讀前段序、誓文、目錄和39–87的若干正文頁；前段尚未完整逐幅細讀。內容以圖、分病方論、用法為主，不把泛稱「婦人」「病人」或服後預測當個案。
* 95R 魏戶部之子 16歲、鼻目蝕爛、三年病、服後退而痊，完整匿名方後治驗，未明署醫者。姓名與一疑字保留待復校；未取得確定較早平行原文，不宣稱獨立新增薛案。
* 132R 陶節庵婦人經閉腹塊案，實際明署他醫；《攝生眾妙方》卷八及《醫便》有平行段落，證明抄本可引其他醫家的實驗。不得整本歸薛己。
* 兩則案文均在 CANDIDATES.jsonl，各有官方原圖深鏈。下一步僅補未細讀的39–87正文（重點查具名患者與第一人稱），查明95R來源；不用轉錄普通方論。已明確兩受阻指定本暫停泛搜。主線 B87 未接收 B38–62；未動主線、未發正式案號、未作最終去重。

## 同輪補完正文及歸檔狀態（06:39）
- 已讀完39–150所有正文112幅，151–153寫終和後封亦實見；37–39目錄、33–34臟腑經絡通論、35–36日本相傳誓文皆已細看；8–32為圖版總覽（非全圖訓讀轉錄）。全部已下載153/153，正文患者敘事首篩112/112。補讀39–87未發現第三個具體患者；95R、132R是本輪兩則完整敘事（1醫者未明、1陶節庵）。未進行全書逐字轉錄。
- 私庫首次全幅歸檔 Actions 51454004527 因網路連接超時（8幅已傳入 runner 本地，未發布）失敗，不是401/403/429。雲端本地針對第9、10幅官方原尺寸重試均HTTP200，實取1,538,298與1,506,185 bytes。已改用每8幅獨立發布、逐包回下載cmp、遇明確存取限制立即停止的[可接續工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/d5f5cf0d2b422c354aabc92461d0bdda7318a9fa/.github/workflows/xj08-aux-b63-20261224.yml)（[Actions 51455313538](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51455313538)）。未完成153全幅原尺寸正式歸檔，下一輪先查實際已發布分包、缺口和校驗；正文首篩無需重做。


## 2026-12-24 07:00 自動輪｜B63補證：查明魏戶部子案早源；19幅原尺寸已在私庫
**95R 歸屬已查明。** 《立齋外科發揮》「下疳・附方・蘆薈丸」電子全文 L1786–1788 與抄本具體患者、年齡、鼻目蝕爛、肝脈、三年病程、服後轉歸完全相符；《續名醫類案》四庫卷48明署薛立齋治。此為薛氏原案晚出摘錄見證，不另計獨立案；原抄本疑字仍留原尺寸回校。固定回接[ATTRIBUTION_UPDATE.json](https://github.com/rilakkuromi/xue-ji-corpus/blob/49220e09bee88874cccc6edb430c1bab375cf40d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B63/ATTRIBUTION_UPDATE.json)。附方案文存在CORE漏收風險，本地1413條CORE快照未命中姓名，非全庫證明，交主線精確回接。132R仍陶節庵他醫案。
**原件傳輸實進展：** 51455313538在第11幅連接超時，先前1–8已獨立驗收。改用本地官方原尺寸下載（9–19均完整JPEG、尺寸相符）→私庫Git Blob，逐個Git SHA與本地一致→獨立GitHub Actions讀取、SHA-256驗證、發布及再下載比對。私庫[正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b63-20261224-v1)已有1–16幅兩包（26,481,493 bytes，資產930877470、930986632）及原manifest（930875914）；17–19幅在[私庫固定傳輸分支](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/9cf2fec49f4cfc3bc1bf853c4a9f188ab0ae2f51/B63)已獨立SHA驗證，[Actions 51459497106](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51459497106)成功。**全153幅未完成**，第20幅本地curl 28，35秒零字節、未收到HTTP回應；停止本輪原站連續請求，下一輪從20續接，不修改已驗收包。SOURCE_MANIFEST.json保存精確斷點、分支tree SHA與各包驗收數據。正文112/112首篩已完成，毋須重抄。主線HEAD仍B87，等待明確接收。


## 2026-12-24 07:30–07:56 自動輪｜B63結項：全153幅原件正式歸檔，確認CORE未獨立建案的具名患者
**完整原件已取得且遠端驗收。** 從第20幅續接，正常間隔5秒逐幅下載，末第152幅HTTP200傳輸逾時後正常重試，152–153完整。145幅雲端原尺寸（9–153）逐幅PIL驗證、Git Blob SHA匹配；首8幅為此前已獨立驗收批。153幅官供原尺寸JPEG總247,535,614 bytes，全書[正式私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b63-20261224-v1)共20個原圖ZIP、官方manifest、全書逐幅SHA-256清單，22資產247,840,484 bytes。最後[Actions 51467823954](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51467823954)成功，從正式Release重下載20包、CRC/逐幅SHA驗證，總153/153，清單遠端重讀一致、非草稿。[固定傳輸分支](https://github.com/rilakkuromi/xue-ji-corpus-assets/tree/a0c20332e2acfee61af3c8af2e8852c4793dafc4/B63)及SOURCE_MANIFEST.json含所有資產ID、大小、雜湊、逐幅下載位置；不再重傳或重驗整書。
**醫案補全的實質結果：** 在CORE固定ccfee0a原稿L78549明確發現「魏戶部邦寧子」已留於方劑單元，未析獨立case_id；L79729的XJ-LZWKFH-V7-P077、formula_text、區間[67:114]是完整47字符具名患者敘事。保存[CORE_FORMULA_CASE_GAP.json](https://github.com/rilakkuromi/xue-ji-corpus/blob/fa0c0f39b671c33937550594afac7a647adc2214/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B63/CORE_FORMULA_CASE_GAP.json)，此為CORE既有原文的結構化漏項（非新發現獨立患者），由主線核其他專項再建正式案號。95R、132R兩則已用原尺寸逐字復看，邦寧、恚、後隨前云、治證等原疑字確認，保留原文及他醫歸屬。[FULL_RESOLUTION_READBACK.json](https://github.com/rilakkuromi/xue-ji-corpus/blob/302f8e6f2900850f2ecc95d11e06e48917bd2448/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261224_B63/FULL_RESOLUTION_READBACK.json)。正文112/112首篩隨A04原件缺口閉合。主線B87仍未接收，勿擅自新增正式案號、勿重新掃描本書。下一輪轉向真正有實質患者敘事或原文缺口的文獻；無有效增量不泛搜兩受阻指定本。
