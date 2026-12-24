# B72–B84 接收索引（B85）

本輪從13批固定提交逐檔讀取全部15個結構化來源檔、231條原記錄／覆疊，核對blob SHA一致，無重抄原文或新增病例。先接收 [INTAKE_INDEX.json](INTAKE_INDEX.json) 的 priority、refs；各原始文本、欄位、書影座標及疑字均保留在固定原檔。

## 最先處理

- **P0-core-formula-narrative**（B72、B73）：B73優先於B69/71早源未定位；P204原方後案李驗封邦秀童僮，晚引高度可能節錄，不另建患者。P077魏戶部邦寧子仍需主線確認析案狀態。
- **P0-exclude-misattributed**（B75、B78、B79、B81、B82）：青林／宋陳自明／宋許叔微之案不得冠薛親診；B79實際候選ID與B81原圖優先。B82後一婦不得因前案薛署推為薛診，仍未定。
- **P0-case-boundaries-and-variants**（B74、B76、B77、B79、B80、B82、B83）：二觔誤二劑修訂；20餘歲早本、晚引方差保留；復患混接與不同患者各別；條件性通論不能作實際轉歸；B83晚抄6案仍未找到薛時代早源。
- **P0-annotation-attribution**（B84）：26條實有愚治（25屬63第一人稱組，另1多醫者）；孫星衍晚出考證與1551薛己序互證，非全面薛按歸薛己、非26新案。
- **P1-later-witness-full-text**（B75、B76、B77、B80）：35個晚抄患者段按既有ID連接；用B78–83覆疊，不將晚抄明署或同序當作獨立早期證據。B80九段既有案的晚出比較。

## 實際修正

B81五條結構化記錄的兩個資產下載URL漏斜線；已依GitHub正式Release資產清單修正，舊固定提交保留。修正版：b2ee69682e99ab63b2c855bef73a23e2643c2ffc。原件不重傳、已驗收的SHA不變。
- [CADAL02055076.djvu](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b81-20261224-v1/CADAL02055076.djvu)，Asset 933187775，sha256:82097d3d5e7bbba4181c67970fd25b8ae918b990bf6fa34e7f13ff21f1dc839b
- [CADAL02055098.djvu](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b81-20261224-v1/CADAL02055098.djvu)，Asset 933187756，sha256:f8ea1a4e24aec4494893d2e30d7e621fa10a56c153052cacf3adb915873aa0a6

## 狀態

主線HEAD仍為B87（a3d682a79bab272482e6c7911f32aaa41496ac79），沒有接收回執。本索引不是主線接收、不重複建立醫案ID。新增後世《瘍科選粹》及《雜病廣要》定向搜尋只見通論及已知方論，未取得新確切患者案文；不宣稱全書已檢。已知兩指定刻本無新取件條件。當前以實質新線索或主線新回執重新接續，不進行重複低價值檢索。
