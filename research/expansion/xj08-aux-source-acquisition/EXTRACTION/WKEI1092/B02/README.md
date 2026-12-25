# B02 《真本外科精要》全本取件完成及七组完整早源案文（2026-12-25 16:48）
## 本轮实质成果
1. 东京大学V11:1092三册（DIG-TOKY-01754；NIJL BID100347083）128幅原尺寸JPEG全部完成合法取得、正式私库归档及独立远端逐组复取比对。原件[正式Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-wkei1092-20261225-v1)，57 ZIP合计258,582,531 bytes，另原官方IIIF清单、128幅逐项SHA256清单共59附件，[完整成功工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51755720708)。文件清单见 RELEASE_ASSETS.json。每组解包核SHA/ZIP完整性，最后断言128条连续记录。逐图校验清单Asset939562005、SHA256 e64f794a4459116237cc247a2dad5ec6b723cf06a42200995828a04ccd0f8257。公领域PDM，原图署藏所。此完整比较本并非遗留11指定组之一，因此4/11不变。
2. 实际逐幅放大23–44共22幅、44半叶位置首筛（27–28骑竹马图、42L/43R植物图，其余多通论、方论、图说），含首篇闭合、第二至十三论。24L眉批明确参校熊本、薛本、《醫方類聚》，30R、44R亦有薛本异文标记。**32R–34R史氏序实际署名「壬午上元日頴昌史源序」；32L实际见「等慈寺尼知全」，不是薛校本所说一僧。** 原叙述长达四半叶加署名，主患者与嵌入另一位患者不可混为一人。保留原本甲戌/二七、普济方甲申/二十七、人物名差异及疑字。39R黄礬元方后蛇头状疮老本明确有之，早期《普济方》也直接载此案。
3. 新归档三份《普济方》原件（共458幅、16,485,256 bytes），全部公领域、源SHA1/尺寸/页数核验、远端重新下载等字节通过，并且 actual 定点原图用于案文核查。
| 原件 | 页幅 | bytes | SHA256 | 私库 |
|---|---:|---:|---|---|
| CADAL06042393 卷284–285 |164|5726729|7d5855282c0488a419917938a8e2779070a944cb856435ebd5bb723725fac2bb|[Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal06042393-20261225-v1) |
| CADAL06042392 卷282–283 |194|7462991|adc240257df506d96560b4320e354c7cb6d599f4b07b64af51299e990767a91b|[Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal06042392-20261225-v1) |
| CADAL06042396 卷288 |100|3295536|1e71272ffe8811a7bdf97a2f4d74e92de32f656db03a528e791830d4b797f89a|[Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-cadal06042396-20261225-v1) |
[284–285核验](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51757220787)；[282–283及288核验](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/51757383984)。重用前批289不重复。
4. [7组完整源案/覆疊](overlays.jsonl)对应NCL05933 B04-11、21，B03-02、06–09。史母组内两患者，李氏数人组不定数；另外士夫患者为同一方后上下文中的另起患者。均为更早材料，不计为新增独立薛案；五条原图明确较早方论/叙事，保障后续模型不把别家治验认作薛氏。未全库去重、未作临床建议。

## 后续
东京全本取得但全文筛查仅目前23–44加此前21–22，其他序跋及末叶局部核验不算正文通读。45–70派生图已安排[固定工作流](https://github.com/rilakkuromi/xue-ji-corpus-assets/blob/f51f05c11dd6086e1a67be43ca901c0ac6664d89/.github/workflows/xj08-aux-wkei1092-view-next.yml)，下一轮从45开始继续正文，结合旧态本实际来源，不把旧方论当患者。指定A05 4/11，仍需寻找其他可行高价值缺本；主线接收独立认定，未改main。
