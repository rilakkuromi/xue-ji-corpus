# 《古今名醫彙粹》B03：低相似度案文全文回接與結局、敘事者糾偏

2026-12-26 10:30（CST）。B01的64段有16段最高機器相似度低於0.85，本輪逐一讀完整早期案段及相鄰醫論，全部確定可回接的早期原段。B01原始JSONL不改動；16筆覆疊保留原始晚電子全文、早期全文、各源HTML行/哈希、原件頁及歸屬判斷。此為定向補證，不是16個新增獨立病例。

**最重要的三處：**
- 蔣大用，後本只記病愈；早刻完整敘事還記再次自行服藥後病重而歿。應保留分階段結局，不將截短後本作最終療效。
- 朱紹原是患者本人署信，後本改為「余曰」且將脾腎寫成脾肺。兩圖確證，不作無聲統一。
- 朱介庵就是早刻自署朱佐。早電子一段混有未具名婦人及朱佐兩個患者；原圖可分界，左足麻木不是手足麻木。陸伷母另案也恢復了家屬敘事與朱存默、立齋診療責任。

其他重要差異：徐道夫姓名、羅給事脾腎/脾胃、朱省庵早本木香在後本省去、張禹功茯神/茯苓、陳國華胸腹作脹在自行服藥之後、李北川每勞咳嗽與自用藥、許梅村代問馬生。正文及通論分離。晚抄個別疑字仍待終校，不從早本強改晚本。

## 可復核來源
- 晚抄：天一閣330000-1705-0004764，[已驗私庫原件](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-mingyi-huicui-20261226-v1)，asset 943801703，206879782 bytes，SHA256 0bf78d82e6ebc0625f2205040c41c369006ea1378922ff53accfc373b8988083；B01凍結[e99d612](https://github.com/rilakkuromi/xue-ji-corpus/tree/e99d6120a988ca284ef5629d76035b959631271d/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MINGYI-HUICUI/B01_20261226)。
- 早期原件：已驗NCL-06248-0008《內科摘要》106頁，SHA256 31242d851036ad788b187f52f606dcc130b83606da845232fd91549b4f54106c，既有[GONG B03入口](https://github.com/rilakkuromi/xue-ji-corpus/blob/de3e85a2ed8e61a462fde6389d3947025b53b37e/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GONG-CORPUS/B03_20261226/README.md)。本輪复用，未再次上傳。
- 早期電子來源：B01 SOURCE_COMPARISONS.json；本輪10個凍結電子底本SHA均相符。早刻《內科摘要》PDF5–6、12–15、18、21–22、30–31、34–35、37–39、42–43、63–64、74定向圖證；早期其他電子平行文獻不冒稱新回圖。
- 頁碼是PDF頁碼（1-based），R/L為圖面右/左。完整早電子原段不等於已逐字校定；本輪不重新審查全書。

## 交付
LOW_SCORE_OVERLAYS.jsonl（16筆），build.py（電子全文抽取及所列人工校核記錄；路徑需按凍結資產本地配置）。不修改B01/B02、不新增獨立病例計數。
