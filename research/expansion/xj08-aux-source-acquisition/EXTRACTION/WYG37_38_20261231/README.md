# 四庫《婦人良方》卷37–38（原书卷13–14）｜RE35 原图补证

2026-12-31 13:30。承接13:00卷39的18条；本次完成RE35剩余16+9个既有ID的原四庫见证定位、案首案尾及关键语义回图。实际阅读26幅案文所在半叶（4、5、6、7、8、10、13、17、22、24、25、26、31、35、39、47、48、51、52、53、54、76、77、78、87、88），另检查卷首和卷末映射页。未逐字终校全卷，也不将25条计为新患者。

- [完整案文及图证JSONL](SOURCE_CASES.jsonl)：25个旧ID、逐条保留未经改写的原始电子行、单独抽取完整叙事、原图起止、前次臺北NCL见证、归属及读图记录。JSON使用Unicode转义以无损保留异体字，标准JSON解析后得到原字。SHA-256 5f8db4a4931e1ea173f4762d86b27a1083c2d6fe51c180c7150141ac27e6ca2b（45048 bytes），[固定文件](https://github.com/rilakkuromi/xue-ji-corpus/blob/c39b855821ad48f57cc623a0e15299f4e0c98818/research/expansion/xj08-aux-source-acquisition/EXTRACTION/WYG37_38_20261231/SOURCE_CASES.jsonl)远端回读正文完全一致。
- [RE35固定25条](https://github.com/rilakkuromi/xue-ji-corpus/blob/f12f3d1f225336c576fce03026c8b88e6089d687/research/expansion/xj04-furen-liangfang/re35/case_matches.jsonl)已有臺北影像匹配，但original_wyg_scan_status为not_started；本次独立补四庫。卷37–39全部43个旧ID已有四庫图证覆叠，尚未正式合入XJ04。
- 原始四庫143幅DjVu复用已验收[私库Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-wyg37-39-20261231-v1)，asset 976063308，SHA-256 e9cbdc5e914c199cc3988925f2550dd4b9a5c2924a9e878f4d8ea42e1ae04dc9；[独立复验](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/52905709095)。卷37 1a=第3幅，卷38 1a=第43幅，半叶按a、b递增，卷37末空叶第42幅/卷38末空叶第92幅；卷39 1a=第94幅。
- 固定Kanripo [037](https://raw.githubusercontent.com/kanripo/KR3e0070/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_037.txt) SHA 2574776ce0a8d67dd45b77f7dd5895cd4e062e1ad42dec78bacb653624201c9b；[038](https://raw.githubusercontent.com/kanripo/KR3e0070/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_038.txt) SHA ef47fbc16f02ec134b70421ddf1597bff58f0bb0366a951d4e798a09ebfdf7a1。重新下载固定commit文件并与本地master副本cmp一致，原始行号均从文件第一行起算。
- 另复用已归档[早稻田东溪堂本第7册](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-zhuanbao-20261231-v1) asset 975961644，针对卷14 p5L、16R放大对读，未声称卷13早稻田册6全量对读。

## 关键语义及检索控制（历史文献，不作临床建议）

| 旧ID | 证据 | 处理 |
|---|---|---|
| WYG38-L0408 | 四庫87–88幅「如是旬月而愈」；东溪堂第7册16R「如是旬餘而愈」 | 明确疗程异文，不合并为固定天数；霍亂已止在先，患者另服人參養胃湯后才呕酸水胎不安。 |
| WYG38-L0105 | 四庫53–54幅「非胎也」「彼欲速效別服通經丸」；早稻田第7册5L同一否定；方名次序「加味逍遥歸脾二藥」/「加味歸脾逍遙二藥」 | 非妊娠案，不将经闭八月作妊娠八月；他服药与医者治疗分别记录，方名顺序不证明治疗先后。 |
| WYG37-L0017 | 四庫3–4幅「愚按丹溪先生曰」+「嘗治賈氏婦」 | 引丹溪案，不列薛亲诊；案后议论保留源行但不混入患者叙事。 |
| WYG37-L0179 | 四庫22幅「吾聞閣老張羅峯太常李恒齋俱因服斷産之劑自謂形體俱怯」 | 两名男子合述见闻，不拆为两则薛亲诊或孕妇病例。 |
| WYG37-L0208 / L0334 | 四庫25幅「嗽則便自出」对39幅「後…小便自遺」 | 前案原文未明大小便，不强行补小便；后案为治疗后出现症状，不作初发。 |
| WYG38-L0083 | 四庫51–52幅「遺屎」与「後因怒前症復作小便下血」 | 同一患者复发，前后症状有别。 |
| WYG38-L0315 | 四庫77幅「患瘧已愈但寒熱少食」 | 瘧已愈是前史，不能将当前患者标为初发。 |
| WYG38-L0324 | 四庫78幅七寶散后「一姙婦先寒後熱六脈浮緊用前散一劑而愈」 | 方下注具体叙事，与一般服法分开；医者归属未定。 |

主线、XJ04均未修改；仅AUX附加证据级覆叠，保持RE35原有归属，待主线接受。既有臺北见证与四庫定位均已保留；本轮不重新验收原件或计新增独立患者。