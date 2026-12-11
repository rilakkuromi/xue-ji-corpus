# XJ-05-SCAN continuation, 2026-12-11

User-specified baseline: 7bb6a16930c8861aebf59d52b29a86a95e18b4b6. Read HANDOFF, NEXT_AGENT, task_status, asset_inventory, migration_log, verification_receipt, acquisition notes, rights_register, and validator. Branch comparison at start: ahead 21, behind 0. Continue current branch, no rollback, no changes to main or XJ-05 main research.

## Actual prior CI verification rechecked this session

GitHub Actions job records queried directly, all completed successfully:
- 47973266338 / 147164356695: independent Release download, three original PDFs, SHA-256 and sizes; 260787298 bytes per registered receipt.
- 47975100052 / 147170455179: retrieved actual job log. Command `python3 scan/research/expansion/xj05-scan-witnesses/validate_scan_witnesses.py --parallel-original recovered/NCL-06248-0003.pdf` printed `{"originals":4,"physical_pages":628,"mapping_rows":617,"visually_verified":617,"priority_leaves":40,"priority_pngs":44,"parallel_priority_pngs":11}`. This verifies prior fresh-run result, not a new local execution.
- 47975390498 / 147171397546 and 147172099746: archived and independently redownloaded NAJ 578183 frames 133–136. No historic image hash available. Exact archived bytes and hashes in current task_status.json.
- Current chat container: GitHub and NAJ DNS resolution failed; no originals available to this container and DjVuLibre djvused not installed. No new local validator run claimed.

## P1 acquisition update, metadata only

1. SONG: second copy 1551 Song Yangshan edition, BNU national precious-book list 04596 (https://zh.wikisource.org/zh/第二批國家珍貴古籍名錄); BNU feature resource platform https://libtese.bnu.edu.cn/ and institutional description https://gwh.pku.edu.cn/info/1156/1190.htm. Ryukoku 690.9-31-4 remains the other target. The series 域外汉籍珍本文库 second series vol. 5 (start p.503) is a photographic-reprint lead, not original foliation; its source holding and actual target pages unverified. Catalogue https://guji99.com/blog/1427/. No target leaf images obtained. Do not infer same-edition relationship from catalogue alone; retain the exact anchors in myz001_same_edition_followup.md. Institution copy request not sent.
2. QIAO: additional institutional scholarly evidence, 故宫学刊 2016, 《清宫遗存明代医籍考》 printed p.280 (PDF physical p.8), https://www.dpm.org.cn/Uploads/File/2020/03/30/u5e81be0d10729.pdf#page=8. Visually checked the article page. It reports the Palace Museum copy as 1603 Liu Longtian Qiaoshantang, one volume/one case, 11 columns per half leaf, 24 characters per column, white mouth, double borders and double fish tails, 19 × 13.8 cm text frame; no preface, contents or editorial notes; seals and colophon reported; upper volume explicitly includes 化痰丸论. The article attributes annotations to Xue Ji, but this is secondary description, not a direct image of the text. It does not resolve Mayanagi's competing unannotated-edition description. Article page not archived as original book image. Museum image request remains unsent; no image reproduction permission assumed. No new original bytes, folio or column verified.
3. LZP: official item 4245717, 別045-0001, volume 8, official IIIF https://www.digital.archives.go.jp/api/iiif/4245717/manifest.json. Direct access in chat failed. Alternate route newly checked: https://www.shuge.org/view/liu_zhen_pu/ lists two digitized first-edition impressions (NAJ early impression and NDL later impression), volume bookmarks and CC0 for first edition as stated by the site. Large downloads 1.75GB and 1.48GB; prefer only relevant vol. 8 and exact frame from official IIIF. The site explains the facsimile plates are partial tracing, not complete text. NDL alternate https://dl.ndl.go.jp/info:ndljp/pid/2569663. NAJ general reuse conditions https://www.digital.archives.go.jp/secondary-use?lang=en and item-specific conditions need preserving. No new frame identified or fetched in this session yet; do not count transcription or catalogue as image evidence.
4. No recipient handoff of new images until exact bytes, image decode, SHA-256, institution/item, canvas/folio/columns and use conditions are checked and persisted. All previously known archives remain intact. No new permissions or original-device access asserted.


## Superseding final result

## 2026-12-11 新增取证（优先读取）

[主研究交接](handoff_to_xj05_20261211.md) 已固化（3fd7f7feb777413499d002bca26b842aa56e6545）。NAJ 4245717 第13帧及 NDL 2569670 第34帧左页均已识别《留真谱》卷端摹刻；两套图录78帧、原始清单、目标图与哈希固定于 fb579f2645bb3390d18caaa1f916d306984749f8。原检查器本轮新运行成功（48702508705），归档及目标图回读通过（48703769236及连接器实际回读）。[逐栏及权利记录](lzp_title_plate_evidence_20261211.json)；[最新任务](task_status.json)；[资产](asset_inventory.json)。前期缩略图漏判已纠正。此证据不能替代第二部宋阳山本或故宫乔山堂原刻，二者目标原叶仍未取得；机构索图未发送。只在本分支提交，主研究接收回执未确认。

---

