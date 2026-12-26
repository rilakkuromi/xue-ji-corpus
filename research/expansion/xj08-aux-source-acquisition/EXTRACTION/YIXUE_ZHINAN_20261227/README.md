# 《醫學指南》十卷：精確實物定位與偽託辨析（2026-12-27 06:00輪）

## 核心增量
此前僅見明《醫藏書目》題名，研究中一度將它列為待尋佚著。今輪首次取得館方書目原始IIIF元資料，並在影印出版社的專業資料庫找到針對同一實物的詳盡鑑別，**不能把十卷《醫學指南》作為薛己獨立真著或其親診病例的來源。**

- [明殷仲春《醫藏目錄》原圖著錄第22頁](https://upload.wikimedia.org/wikipedia/commons/2/22/Shanghai_%E9%86%AB%E8%97%8F%E7%9B%AE%E9%8C%84%E4%B8%80%E5%8D%B7%E7%96%B9%E5%AD%90%E5%BF%83%E6%B3%95%E4%B8%80%E5%8D%B7.pdf#page=22) 列《醫學指南》十卷、薛立齋，證明早期書目已採用此題署，不能證明實際作者。2004年韓國研究仍列僅存書名。
- [日本國立公文書館內閣文庫母目1079716](https://www.digital.archives.go.jp/file/1079716)：子026-0009，明刊，原紅葉山文庫8冊。從 [Japan Search聯合檢索API](https://jpsearch.go.jp/api/item/search/jps-cross?keyword=%E5%8C%BB%E5%AD%A6%E6%8C%87%E5%8D%97&size=100) 得八冊正式子目；母目IIIF原始JSON確切Creator標薛己（明）。這是題署層著錄，不當作者終審。
- [中華書局古聯海外中醫古籍庫1594994](https://books.ancientbooks.cn/banke/viewContent/1594994.htm) 本輪瀏覽器實際打開：同館同號子26-9、八冊、明刊，每半葉10行20字，版框17.3×13公分，白口上黑魚尾，四周單邊。首序署王世貞，卷一題署薛己輯著、吳勉學校正。其編者詳考後指出，此書原版為周禮《醫聖階梯》，改換序言、書名、責任者題署，正文及版式相同；**凡例首、卷一末尚殘留「醫聖階梯」四字**，是可直接回圖驗證的明確位置。出版社凡例也說明題署前「題」用於存疑或偽託，不能直接按作者欄採信。
- 《醫聖階梯》本身的周禮著述與萬曆元年序可由[《中國醫籍考》卷五十九](https://ctext.org/wiki.pl?chapter=874231&if=gb)及[湖州府志子部](https://www.shidianguji.com/zh/book/HY0305/chapter/1kjnwn2d6gw1i)相互印證；[山東大學子海書目](https://zhyhb.sdu.edu.cn/info/1116/2247.htm)另載周禮撰、張崑校十卷。《醫學指南捷徑六書》指徐春甫另一作品，勿混。
- **結論口徑：** 建議從薛氏真著查漏隊列移至偽託／待原圖複核。出版社所作具明確原圖位置的版本研究屬強證，非本輪自主影像逐字驗證；如《醫聖階梯》另有明署薛氏引案，仍可按他書轉引個別調查，但不能把整書改署薛己。

## 原始元資料與取得範圍
館方9份IIIF清單實際HTTP 200下載，保存原位元組及 SHA-256，[EVIDENCE_MANIFEST.json](EVIDENCE_MANIFEST.json)，全部GitHub遠端回讀逐字一致；母目為1佔位canvas，八冊子目為84、56、78、74、68、66、61、50合537個canvas（非537個已下載書影）。分冊連結及全部圖像定位均在原始metadata：
- 冊1：84幅 [IIIF](https://www.digital.archives.go.jp/api/iiif/4432560/manifest.json)，[保存原始JSON](manifests/NAJDA-026-0009-1.json)
- 冊2：56幅 [IIIF](https://www.digital.archives.go.jp/api/iiif/4418597/manifest.json)，[保存原始JSON](manifests/NAJDA-026-0009-2.json)
- 冊3：78幅 [IIIF](https://www.digital.archives.go.jp/api/iiif/4418598/manifest.json)，[保存原始JSON](manifests/NAJDA-026-0009-3.json)
- 冊4：74幅 [IIIF](https://www.digital.archives.go.jp/api/iiif/4422754/manifest.json)，[保存原始JSON](manifests/NAJDA-026-0009-4.json)
- 冊5：68幅 [IIIF](https://www.digital.archives.go.jp/api/iiif/4423682/manifest.json)，[保存原始JSON](manifests/NAJDA-026-0009-5.json)
- 冊6：66幅 [IIIF](https://www.digital.archives.go.jp/api/iiif/4423684/manifest.json)，[保存原始JSON](manifests/NAJDA-026-0009-6.json)
- 冊7：61幅 [IIIF](https://www.digital.archives.go.jp/api/iiif/4423686/manifest.json)，[保存原始JSON](manifests/NAJDA-026-0009-7.json)
- 冊8：50幅 [IIIF](https://www.digital.archives.go.jp/api/iiif/4418601/manifest.json)，[保存原始JSON](manifests/NAJDA-026-0009-8.json)
館方[二次利用條件](https://www.digital.archives.go.jp/secondary-use?lang=en)允許圖像再利用並建議注明來源、元資料CC0；八冊原始JPEG圖像的manifest指向的正式圖像服務對冊1首8幅及冊8前2/末3幅實測403，官網正文頁4432560在雲瀏覽器亦403 CloudFront通用拒絕頁（未見明示需登錄或自動化偵測）。不繞過，不作排程反覆重試。出版社可公開讀書目和提要；[全書閱讀](https://books.ancientbooks.cn/banke/readContent_1594994.jspx)明示「暂无权限」；不繼續訪正文。
因此本輪**未取得任何圖像原件、不計新增案文或已歸檔書影數**；但已把準確數字化實物、來源、8冊全部定位和版刻偽託證據落地。若後續合法原圖可讀，優先核凡例首、卷一末、卷一首題及周禮本相應葉，無須為十卷全文提取延長薛己主線工作。

主線HEAD仍a3d682a79bab272482e6c7911f32aaa41496ac79，未有正式接收；未改main或主線。
