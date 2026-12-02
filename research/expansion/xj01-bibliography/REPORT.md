# XJ-01 批次001：三套合刊目錄對勘

日期 2026-12-02；上游基線 0b6208d000c0ef2823456a970f60b14782183dfa；fork main 3266f7ba3bbf01806b44e01f7cfe415b03f8da2a。

## 核查結果
- 四庫提要16種77卷；承應目錄16種78卷，唯一著錄卷數差為婦人良方23/24，非全文差異結論。早稻田檢索結果另有承應卷24薛巳補遺，須核原書。
- 東溪堂東京大學藏本24種80冊8帙，子書卷數合計107（含原機啟微附1卷）；與前二套共有15種；目錄不列保嬰粹要，新增9種（十四經發揮、難經本義、本草發揮、平治會萃、傷寒鈐法、立齋外科發揮、外科心法、外科經驗方、癰疽神祕驗方）。不等於新增9部薛己自著；不能推論保嬰粹要被併入保嬰撮要。
- 三套合計25個暫定書目身份，56條版本收錄關係；非25部薛己自著。原機啟微、錢氏小兒直訣、保嬰金鏡錄、明醫雜著、敖氏傷寒金鏡錄等責任衝突見works.jsonl。四庫提要質疑增收十四經發揮等書，不能以提要概括取代卷端證據。
- Commons承應合刊主文件只有5頁，非78卷全書。另有16個子書檔名列於備份清單，四個優先子書頁本輪打開失敗，均未下載或核完卷葉，不宣稱完整。
- 早稻田外科心法1-7卷、婦人良方卷24為檢索線索，尚未核詳目；日本公文書館301-0148為另一見證線索，不能與東京大學藏本合併。

## 來源
- 四庫提要及既有快照：[轉錄](https://zh.wikisource.org/wiki/薛氏醫案_(四庫全書本))；repo work/source-snapshots/wikisource-skqs/toc.json；MANIFEST記錄v01-v19，不是77卷完整快照。
- [臺灣國圖詳目](https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?HasImage=&SourceID=1&item=1ac5515bcbeb46f0b9d502e7ec36b7f4fDkwODA4MA2.SRWeSyeUAy_LPq5VYNizUSLbUwJW81P24gRgc2CneqA_&page=&sourceWhereString=&whereString=IChEYXRlX0NyZWF0ZWQgbGlrZSAnJTE2NTQlJyBvciBEb2N1bWVudF9ZZWFyIGxpa2UgJyUxNjU0JScgKSA1.ps4HKtXS3Yw8ttpJknhUMDss8o_dbFGzeNj7ViZEz_c_)，附註項16種、書號06248。
- [東京大學館藏詳目](https://ci.nii.ac.jp/ncid/BB16937850)，注記及収録内容。
- [Commons子書備份清單](https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/Rare_Books_%26_Special_Collections,_National_Central_Library/古籍與特藏文獻1)，NCL-06248條目。
- [Commons主文件](https://commons.wikimedia.org/wiki/File:NCL-06248_薛氏方書.pdf)，5頁、PDM及站方報告SHA-1；未核PDF位元。
- [早稻田檢索](https://www.wul.waseda.ac.jp/kotenseki/search.php?cndbn=%E8%96%9B+%E5%B7%B1)；[公文書館檢索線索](https://www.digital.archives.go.jp/img/1076281)。

## 邊界及校驗
本批只新增專項文件。核心源文不變。目錄事實不等於原書核讀或作者認定。原始PDF未下載，SHA-256留空，權利未明只登記索引。GitHub介面讀取了要求的主要規範、state鍵及摘要、來源目錄/提要/MANIFEST、scan manifest前三行及校驗器入口，未逐讀所有快照和整份manifest；本地git DNS失敗，原有Python校驗未運行，不能聲稱CI通過。專項JS校驗25書、56條、唯一ID、外鍵及卷數加總通過。後續使用validate.py。
