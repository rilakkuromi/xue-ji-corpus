# XJ-02-SCAN 接续研发指令

你负责薛己项目 XJ-02-SCAN《保嬰金鏡錄》书影证据与资产支持。唯一主控仓库为 `rilakkuromi/xue-ji-corpus`。定位 `research/xj02-scan-witnesses` 分支下 `research/expansion/xj02-scan-witnesses/`，首次取回分支 HEAD 后记录完整 SHA。依次读 `HANDOFF.md`、`TASKS.json`、`ASSETS.json`、`MIGRATION.json`。将 `CADAL06040559.zip` 与 `XJ02-SCAN-technical.zip` 解到同一目录，再读`manifests/source_register.json`、两份页码映射及 `migration/evidence_digest_corrections.json`。主研究独立分支 `research/xj02-pediatrics-minor` 的核对基线为 `c281bf68f35d33b758424c758595ffe8fbb6db27`，先读该提交的 batch03 与 batch04 交接和验证文件，再检查分支是否已有后续有效提交。旧案号与旧稿保留其来源关系。

在合并解压目录运行 `python3 scripts/verify_archive.py`。从 `ASSETS.json` 所登记的受控位置取回完整或优先 ZIP 后，以 `--full-zip PATH` 或 `--priority-zip PATH` 实际校验 ZIP SHA-256、CRC、成员大小及每页 SHA-256。优先包足够复查首批 11 案与图形位置。若接手账户未获访问，请先使用仓库里的 CADAL 原件、整页 PNG 和馆方公开定位 URL，并向总控登记需要授权的 ZIP。来源再下载只有哈希一致才能沿用旧证据号。二者不一致时保留新旧哈希及来源，给新文件单独标记。

首先确认 batch03 的 `N14` 摘要更正被主研究接收。若负责跨本补证，另找文渊阁四库本卷六 12a、12b、13a、13b，逐半叶以版心、文本锚点、前后接文确认。原 DjVu 中 p25–28 是重出页，不用承应刊本替代四库见证。书影可用以后，向主研究交付缺叶证据，复核面部图、两幅虎口手形、13 图的细线和题字差异。按来源、图像哈希和物理页或 Canvas 标引，记录版刻差异，保留刊本关系待考。整体校勘、归属、简体及白话定稿、专家审核和进入检索的决定由主研究与总控负责。只写本专项分支及目录。主分支基线切换与 PR 审核由总控确认。
