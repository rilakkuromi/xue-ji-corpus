# 松氏暇筆倭漢嬰童醫按會萃｜新增原件与候选筛查入口（2026-12-25）
 
本书为樋口好運（玄信）所辑日本儿科医案汇编，元禄九年（1696）序刊。馆方明确有十二卷，本轮发现其按作者分别引薛己、薛新甫、松氏等患者叙事，具后世引案与医者分层的价值。不是薛己本人新著，不能按引案数新增正式病例。此前项目提交关键词检索“松氏”“嬰童”“195-0249”未命中；该检索仅作初步排重，主线仍应核既有候选。

## 实取原件
[日本国立公文书馆医学馆 195-0249](https://www.digital.archives.go.jp/file/en/4333531)；[Commons 公领域馆源索引](https://commons.wikimedia.org/wiki/Commons:Library_back_up_project/file_list/NAJDA/06)列出文件1–11。另有[京都大学富士川文库 ワ/3 官方12卷12册](https://rmda.kulib.kyoto-u.ac.jp/item/rb00005847)（RB00005847；官方IIIF清单实际返回541幅，开放利用要求署名）。此为补缺入口，不重复下载全部异版。国立公文书馆本两PDF已实际验证可打开、上传私库并独立下载CMP一致；文件号不是刊本卷号。

| 原件 | 页数 | 字节数 | SHA256 |
|---|---:|---:|---|
| NAJDA-195-0249-file3.pdf | 49 | 15573949 | 59a4e464c73e7d4fe1e2ec331124a2249ebb3fdb19cc594ce8cc8d91563c9ffe |
| NAJDA-195-0249-file9.pdf | 47 | 14714188 | 748b4093ce16ec14e0f044e2ea83fbd5fe903dacd1c4b16581334f3f150e5767 |

[私库正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-matsushi1950249-20261225-v1)；[原PDF下载与独立复验工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51771241084)成功。原始PDF源：[文件3](https://upload.wikimedia.org/wikipedia/commons/1/1f/NAJDA-195-0249_%E6%9D%BE%E6%B0%8F%E6%9A%87%E7%AD%86%E5%80%AD%E6%BC%A2%E5%AC%B0%E7%AB%A5%E5%8C%BB%E6%8C%89%E4%BC%9A%E8%90%833.pdf)；[文件9](https://upload.wikimedia.org/wikipedia/commons/8/84/NAJDA-195-0249_%E6%9D%BE%E6%B0%8F%E6%9A%87%E7%AD%86%E5%80%AD%E6%BC%A2%E5%AC%B0%E7%AB%A5%E5%8C%BB%E6%8C%89%E4%BC%9A%E8%90%839.pdf)。公领域古籍，私库保存。两PDF 96页、30,288,137字节，已完成部分取件；其余文件正在逐个获取，以完成的实际下载为准。所有文件须核印刷卷次，切勿以11文件当11卷或完整12卷。
 
## 取件接续
- 现有两件先实际原图筛查，尤其文件3 PDF26、文件9 PDF3：分别有薛新甫与薛已署名的患者段初步线索（搜索图页提示，须重新读原图后才转录）。
- 保留日文训点与松氏自述归属，不把邻案视为薛氏亲诊。先做完整案文及坐标，不逐案全库查重。
- 后续优先同馆剩余PDF；对确实缺卷才用京都ワ/3补足。
- 本轮同时确认东北大学BD03652499的联合馆目仅列纸本，序为抄本、序时间嘉靖辛亥，并非确定刊年。另有两条东北非薛校熊宗立本明确无图，不替代目标。奎章阁GA00143_00官方目录可取HTML，明确公开书影及出处署名自由利用，公开查看入口可见；整册公开下载入口仍未确认。两项目保持未决，不把目录当作取件。

## 18:38 更新｜原件已全部完成公开索引范围
11/11份PDF，511页，158,593,253 bytes。逐件上传后独立复取并cmp一致。[剩余9件的工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51771471441)成功；[完整哈希及Asset ID](EVIDENCE_MANIFEST.json)。实图确认文件3为卷四（封签第四、馆签11册第3），文件9卷十（PDF3L卷端，PDF47后封）；其他卷册须核实卷端，以判断是否缺卷。首批[B01案文](B01_CASES.jsonl)实读文件3 PDF26R、文件9 PDF3L–7，8个具体患者段（2明确薛己/薛已署，1仅薛署，5未明署，其余非本次提取）、1个一般方论；记录完整边界、疑字及附随医论。原图纠正搜索摘要将嬰兒误作眼眶兒、黃柏误作黃耆。并非8新增病例。先开展各册卷端核查，必要时用京都12卷补缺；随后集中正文提取。
