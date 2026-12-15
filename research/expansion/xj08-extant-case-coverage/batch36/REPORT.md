# B36 後世引案逆查：卷16、56定點及背疽引案
2026-12-15。接續 e92ac70d51d0e5f04977e8a26f588ce208b1b800，V3口徑。
## 方法
實際檢索：續名醫類案 薛立齋、古今圖書集成 薛己醫案 背脊、經素不調 紅花 薛氏、下血不已 四神丸 薛、小便出血 蒲黃 薛己 婦人良方、胸乳 尿血 薛己 婦人良方、陳鳴岐 背疽、面黃體倦 噯氣 瘰癧、素性急 秦艽、瘰癧 五心煩熱。2026-12-15實讀維基文庫續名醫類案卷16五個、卷56四個明示薛立齋起首的段落及藝術典199一案；不代表全卷或其「又治」等承接案窮盡。固定CORE文件完整讀取，按三級案ID標題與YAML之後正文解析1532個單元，以漢字二元組交集／查詢二元組數排序，每條短查詢取前二人工對讀，共15320對；非完整案全文相似度、非排除重出依據。CORE ref ccfee0a63c9c2c1d3a58701ce21010f9f2cb8ba3；path outputs/薛己核心医案_结构化样本.md；blob e8459e27e93711c44357fafcf7d106f97ecaca26。
## 逐條記錄（十條，含B35-U2、U4續核）
| ID | 引案定位／特徵 | 來源對讀 | 判斷及差異 |
|---|---|---|---|
| BIB36-01 | [續16](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷16) 脾肝風、怒後吐血及遺尿，五年後再發 | CORE XJ-WKSY-C-V3-P152-1（首段特徵查詢召回0.5625） | possible_parallel：首段高度關聯，但核心案記瘙癢及項核，引案記肝風、秦艽及五年後病程，待其他原著核實，不合併 |
| BIB36-02 | [續16](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷16) 經不調、怒後鼻衄 | [薛氏31](https://zh.wikisource.org/wiki/薛氏醫案_(四庫全書本)/卷31) 經不調衂血段 | strong_parallel_source：治療次序、兩劑及三十餘劑、經行如期一致；待XJ04正式ID |
| BIB36-03 | [續16](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷16) 下血、面黃、四肢冷 | [婦人良方／薛氏32](https://zh.wikisource.org/wiki/薛氏醫案_(四庫全書本)/卷32)；[證治準繩女科大便下血](https://www.cntcm.org/shu/569-8-18.html)；[CTP卷32第260段](https://ctext.org/wiki.pl?chapter=632077&if=en) | strong_parallel_source：四肢「長冷／畏冷」；三來源同一敘事候選，待XJ04 ID |
| BIB36-04 | [續16](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷16) 尿血、蒲黃後吐痰及食少 | [婦人良方／薛氏32](https://zh.wikisource.org/wiki/薛氏醫案_(四庫全書本)/卷32) 婦人小便出血方論第五附治驗；[證治準繩62第165段](https://ctext.org/wiki.pl?chapter=407988&if=en)；[赤水元珠21](https://zh.wikisource.org/wiki/赤水元珠_(四庫全書本)/卷21) | strong_parallel_source：肝氣風熱／肝經風熱、統攝／統血、余用／用；待XJ04 ID |
| BIB36-05 | [續16](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷16) 怒後尿血、乳間脹（B35-U4） | [薛氏39妊娠尿血方論第七](https://wk.100ke.info/zh-hant/薛氏醫案_(四庫全書本)/卷39)；[赤水元珠22](https://zh.wikisource.org/wiki/赤水元珠_(四庫全書本)/卷22)；[濟陰綱目](https://jicheng.tw/tcm/book/%E6%BF%9F%E9%99%B0%E7%B6%B1%E7%9B%AE_1/index.html) | strong_parallel_source：續本省妊娠身份，其他三文本保留孕婦身份；不得以後世引案覆寫原案身份；待原圖及XJ04 ID |
| BIB36-06 | [續56](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷56) 男子瘰癧、寒熱便秘（B35-U2） | CORE XJ-LZWKFH-C-V5-P002-1，首段查詢召回0.78125 | strong_parallel_core：患此／瘰癧、劑／帖，症候及兩段劑數相同 |
| BIB36-07 | [續56](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷56) 癧婦面黃、吞酸、四肢冷 | [婦人良方／薛氏48](https://zh.wikisource.org/wiki/薛氏醫案_(四庫全書本)/卷48)；[CTP卷48第99段](https://ctext.org/wiki.pl?chapter=615323&if=en) | strong_parallel_source：余謂／此、尋愈／全愈；待XJ04 ID |
| BIB36-08 | [續56](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷56) 婦人瘰癧延及胸腋、經不調 | CORE首段查詢最大召回0.25，未見可信對應 | unresolved，擴查婦人良方及外科文獻；不當新增獨立病例 |
| BIB36-09 | [續56](https://zh.wikisource.org/wiki/續名醫類案_(四庫全書本)/卷56) 暴怒後腰腫塊 | CORE XJ-LZWKFH-C-V5-P099-1，短查詢召回0.363636 | strong_parallel_core：方脈流氣飲後小柴胡合四物及香附貝母，月餘而愈均同；引本另加營氣鬱滯判語 |
| BIB36-10 | [古今圖書集成藝術典199背脊門五醫案二](https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第199卷) 江陰舉人陳鳴岐背疽 | [薛氏75外科精要中](https://wk.100ke.info/zh-hant/薛氏醫案_(四庫全書本)/卷75)；[圖書集成對應轉錄頁87](https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_438_(1700-1725).djvu/87) | strong_parallel_source：人名、寓京、謝席、家信、食梨、夜瀉、死亡一致，原本有「欲回先期」等語；待XJ07外科精要對應ID，非原圖校勘 |
## 既有專項核查
讀XJ04固定2a43d4c0e6d3f0a9763737eca510461a3acd8ea2之candidate_cases.jsonl及batch02、batch03同名文件，46+77+59=182條，為既有局部卷次；以四神丸、蒲黃／蒲黄、尿血、鳴岐／鸣岐、噯氣／嗳气、秦艽、紅花／红花、胸臆篩未命中。不是全婦人良方查重。XJ07固定26b2cde3fc455ea38361068d98b44c9aa1fba802讀case_candidates.jsonl 22條，同詞篩查未命中；未讀其他XJ07候選文件，不能據此排除既有案。原著卷31、32、39、48、75均須回接固定底本案文及定位，不在本輪建立新正式case_id。
## 結果
10條定點：2條CORE強平行、6條已定位非CORE來源強平行、1條可能平行、1條未定位。B35兩條未核線索取得對應；所有引案維持獨立文獻見證但不合併患者、不計入3309。新確認三種後世引案載體（證治準繩、赤水元珠、濟陰綱目）的具體案文關聯，非認定新作品。未做書影校勘、未新增正式候選、未窮盡來源、未修改main。本輪優先由已找到的引案反查原著，海外館藏及十種本目錄續留隊列。下一批：從已定位未覆蓋的婦人良方卷31/32起，固定電子底本，按卷首篩或交由主線補全，避免重做XJ04既有卷；續掃引案承接段及其他卷。
