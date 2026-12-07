# XJ-ER｜薛立斋医案专家人工审核

XJ-ER 为本次交接采用的专项编号。主控仓库为 `rilakkuromi/xue-ji-corpus`，专项分支为 `research/expert-review-handoff`，目录为 `research/expert-review/`。历史上游为 `caic99/xue-ji-corpus`。本次交接归档既有审核工程，研究范围保留在原定 24 案。

## 目标与原有规范

专家逐案对照整页书影、校订简体正文和白话译解，按纵向顺序阅读。每案一个审核结论，通过或不通过。选择不通过须填意见或存疑点。HTML 单文件离线运行，支持书影放大、本地草稿及可下载、可回导的 JSON。跨页按索引顺序完整展示。技术验收包含案号、固定源稿、页序、图像 SHA-256、断网浏览器一轮实际导出与重导入。专家意见回收与专家审定另行登记。

这是古籍文献审阅。保留原案号、底本、案界与已有校订证据，不从译解推出现代诊断、处方或剂量，也不将审核通过作为临床准入。沿用固定输入，存疑点由专家确认。正式版本不得以远程书影、测试图、局部裁切或替代底本作为发布内容。P036 只采用国图藏本 NCL-06248-0011 的 PDF 第 17 页。收到专家反馈后保留原始 JSON 的版本与批次，按授权使用受控存储。

## 已完成与技术复核

| 成果 | 固定范围 | 验收 |
| --- | --- | --- |
| 第一批 `lizhai_expert_review_10.html` | 名单 1–10，8 部医书，13 个整页字节对象，3 案跨页 | 实际 Chromium 断网打开、逐张放大、必填意见、自动保存、JSON 导出回导。用户已发专家，回收未核实 |
| 第二批 `lizhai_expert_review_batch2_10.html` | 名单 11–20，5 部医书，10 个整页字节对象、12 次引用，2 案跨页 | 同等技术验证。第一、二批 JSON 双向拒绝跨批导入。是否发送未核实 |
| 合计 | 20 个唯一案号、19 张不同整页、25 次引用 | 两批共享 4 张图像。其余 4 案尚未发布为可审阅 HTML |
| 原 24 案预验 | 固定 24 案、23 张不同整页、29 次引用、5 案跨页 | 预验版与其装配包是历史来源。预验时模拟书影的测试不代表真实整页验收 |

`work/selection.json` 与 `work/batch2/selection.json` 保存案号和接续范围。各批 `verified_checkpoint.json` 保存书影路径、SHA-256、尺寸和字节数，`browser_acceptance.json` 记录浏览器实测。合计范围以唯一案号和书影路径计数。HTML 原件的 SHA-256、受控访问位置及重建方法见 [assets.json](assets.json)。浏览器测试覆盖 Chromium，Safari、微信内置浏览器、手机真机未测。

## 固定 Git 输入与承接关系

| 输入 | 固定提交 | 主控承接 | 历史记录 |
| --- | --- | --- | --- |
| 名单与译解 | `921cf2922a5ebe668c4bf03b823c18818cb3efc8` | [固定 JSONL](https://github.com/rilakkuromi/xue-ji-corpus/blob/921cf2922a5ebe668c4bf03b823c18818cb3efc8/research/vernacular_reading/pilot_24_v1.jsonl) | [上游 PR #5](https://github.com/caic99/xue-ji-corpus/pull/5)，后续 155 案版仍属另一项工作 |
| 校订简体正文 | `668cdc7ed7b9f4a37ffb16da1386289df9b9311e` | 译解记录的 `source_path`、`source_blob`；[主控固定版本](https://github.com/rilakkuromi/xue-ji-corpus/tree/668cdc7ed7b9f4a37ffb16da1386289df9b9311e) | 上游 [PR #3](https://github.com/caic99/xue-ji-corpus/pull/3)、[PR #4](https://github.com/caic99/xue-ji-corpus/pull/4) 属相关校订历史，以固定 SHA 为准 |
| 图像与归档索引 | `7fa20ae6ba4607045548ca291dbe21d65fe6104f` | [固定索引](https://github.com/rilakkuromi/xue-ji-corpus/blob/7fa20ae6ba4607045548ca291dbe21d65fe6104f/research/scan_images/manifest.jsonl)，亦是 `research/scan-image-archive` 的核查分支头 | [上游 PR #6](https://github.com/caic99/xue-ji-corpus/pull/6) |

查询时历史上游 main 为 `0b6208d000c0ef2823456a970f60b14782183dfa`，三个固定提交均在其历史中。主控 main 为 `3266f7ba3bbf01806b44e01f7cfe415b03f8da2a`，三个固定提交均可从主控仓库按 SHA 读取，尚未进入该 main。共享基线交由总控判断。本专项独立提交不携带整库同步，也未新开 PR。两仓已查询分支名和 PR 目录，并查询两个 main 的相关路径；未找到独立的专家审核 HTML 交付分支。依赖 PR 保留原链接及历史。详细快照见 [migration.json](migration.json)。

## 资产恢复与访问

1. 从主控专项分支取得本目录。用 Python 3.10+ 和 Pillow 复建。若运行端有出网限制，需事先取得固定 JSONL、简体稿及 JPEG 原始字节。程序会优先从主控固定提交获取，必要时回读历史上游。重复使用的书影按哈希缓存。
2. 执行 `python3 reproduce.py`，逐案核对固定正文、白话译解和顺序，构建两个 HTML，并比对已交付文件的预期哈希。即使接手者无权访问原交付文件，也可从本目录和主控 Git 固定输入精确重建。
3. 安装 Playwright（本次原环境版本 1.62.0）及 Chromium 后，执行 `python3 reproduce.py --browser`。如使用现成二进制，以 `XUEJI_CHROMIUM` 指定绝对路径。浏览器模式为 file URI 加离线网络上下文。测试生成的反馈 JSON 只供测试。GitHub Actions 与本地浏览器测试分别记录。
4. 原交付 HTML 继续保留在受控位置，仓库记录大小、哈希和访问方式。原始馆藏 PDF、原始 DjVu 与全量图片属于书影归档专项。本专项以固定归档整页 JPEG 为复现资产，档案来源、原始文件哈希与馆方条款从归档索引追溯。原型、拼装器和迁移前交接文件也在资产台账登记。
5. 浏览器安装包、相同书影缓存、可生成 JSON 与测试意见属于可重建临时产物。当前可访问工作区无独立 Git 历史可供检出未 Push 的提交。个人电脑、其他临时工作区、历史对话残片和专家收件端未能核实。发现新材料时，先比较 SHA-256、来源、案号与访问权限。

## 待办及依赖

- 剩余 4 案依次为 `XJ-NKZY-C-V1-P023-1`、`XJ-WKSY-C-V2-P122-1`、`XJ-WKSY-C-V2-P126-1`、`XJ-ZTLY-C-V1-P039-1`。在固定输入中核对影像后另建第三批，保持逐案证据与批次 JSON 相互独立。上游新版白话不可直接覆盖已发版。
- 首批已发专家。真实反馈 JSON、已审案数、回传时间和接收人均待核实。可从用户指定的受控回收渠道收件，记录来源和文件哈希，再进入专家反馈闭环。第二批是否发出由用户确认。
- 原 24 案单文件预验包从未作为真正内嵌交付，可用两批可重复构建的记录与剩余名单衔接。旧版容器下载受限、file URI 测试受阻以及对话上限属于旧装配过程，当前 20 案复现与实测状态单独登记。
- 总控确认主控基线及公共分支承接，在此之后决定专项 PR。历史 PR 的 CI 和其他分支错误不作为本专项验收证据。

## 新 Agent 接续 Prompt

> 接续 XJ-ER 薛立斋医案专家人工审核。主控仓库 rilakkuromi/xue-ji-corpus，分支 research/expert-review-handoff。从该分支最新已回读确认的交接提交读取 research/expert-review/HANDOFF.md、assets.json、tasks.json、migration.json，再读两批 selection.json、verified_checkpoint.json、browser_acceptance.json。对照名单与白话 921cf292、简体 668cdc7e、书影 7fa20ae6，不改 main，不用更新的译解替换已发版。运行 python3 reproduce.py --browser 并比对已发 HTML 哈希。先核实真实专家反馈的收件和授权，再按四个剩余案号完成第三批的整页书影、纵向正文与译解、批次独立 JSON 和离线测试。历史处方只作古籍证据，专家意见保留原始 JSON 及案号。提交至专项研究分支，等总控确认基线后再开主控 PR。收尾按完成、保存、验证、下一步四项交接，明确未核实和未执行项。
