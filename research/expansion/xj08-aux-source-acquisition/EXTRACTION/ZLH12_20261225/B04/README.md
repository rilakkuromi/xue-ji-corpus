# 16:00 證治理會 B04｜陳三農異署原圖復驗
[原件私庫Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal02055085-20261225-v1) 100幅、2,276,331 bytes，SHA256 d87a61ef69650bfd420e65a637655aafb949e7033300df99c5da6ceed6cbefc9，Asset939272238。實見卷端「陳氏醫學近編卷之十四」「雲間陳治三農甫述」，貞白堂本。[原始驗收](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51748876184)、[定點放大21–30](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51751608234)均成功。來源為CADAL02055085獨立下載、公領域標示核查、私庫復取逐字節驗證。
回圖22–26實見醫按前薛立齋、陳三農的通論分開；24–25明印「陳三農治一人」，和晚抄64頁「周慎齋」相矛盾；25–26明印隣婦、日夜六七、五味子、二劑愈，晚抄省略；再後新起「余弟」三患者分明。5條完整源案／上下文見[CHEN14_OVERLAYS.jsonl](CHEN14_OVERLAYS.jsonl)，非5個新增薛案。這證明書系互相轉引時可以改署，不能以晚抄第一人稱或相鄰薛署確定親診。
B02-04定位修正：早前所稱《續名醫類案》卷1為網站分頁「/1」，不是四庫實際卷一。固定Kanripo KR3e0096_008.txt 32a 直見陳三農；四庫卷25 47b–48a另兩案陳氏分組。兩個精確原件CADAL06064055/66官方PDM與公示SHA1/size已確認，[私庫工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/7c08987a174047a83f480ad390aa0137e0d4274e/.github/workflows/xj08-aux-xmyla8-25.yml)正在執行，未計入已驗收，按目標頁回圖，不重跑全書。
東京V11:1092 16幅已驗；本輪从17續取改更短包、每幅2.5秒保守間隔，[續取工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51751577013)。ZLH卷7相隔1小時單次復查仍HTTP429/Retry-After10，未取得；目前停止再查該入口，8/9/13不以其他資料替代。主線HEAD仍B87，不把未接收當已接收，不改main。

## 原圖增量完成（16:06）
兩份四庫精確對照本均實際取得、驗源SHA1、原件大小、DJVU頁數及私庫獨立復取逐字節相等，[工作流51752055634](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51752055634)成功。
| 原件 | 幅數 | bytes | SHA256 | Release |
|---|---:|---:|---|---|
| CADAL06064055 卷七–八 |159|5866063|8b8c1be4729c8dac937799a4942dc8d3de682ea6e6900a41286b16d34060b20a|[私庫](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal06064055-20261225-v1)|
| CADAL06064066 卷二十四–二十五 |196|7040871|b7e1b1b420bd5cec7e1751d9f4afd6023b0418b60c08cd140ba554d55293d9c3|[私庫](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal06064066-20261225-v1)|
實見卷25第166–167幅，47b–48a，[兩案完整源文](WYG25_OVERLAYS.jsonl)：第一案原刻明署陳三農，第二案緊接，晚抄插入的滋補士人非此處；朱丹溪另起，患者界限清楚。實見卷8第136幅32a，[完整源文](WYG08_OVERLAY.jsonl)：陳三農明署，原圖確係「腦後」非胸後，晚抄另加「予」並刪末尾告戒，不能當薛氏親診。B02五個晚出候選均有直接早文本原圖覆疊，全數核清應隔離的來源依據；此處不宣稱是醫者最早手稿，亦無新薛親診案。原件只取得指定卷，未全冊對讀。東京進展22/128，26幅連線超時，未完成的23–25未計，已實讀陳序、伍起予序及韓本眉批；[早態本核查](../../SOURCE_LEADS/WKEI_EARLY_LINEAGE_20261225.md)。
