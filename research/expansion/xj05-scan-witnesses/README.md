# XJ-05-SCAN｜《明醫雜著》六卷书影

四件 Wikimedia Commons 提供的 CADAL DjVu 原件见 `originals/`，合计 628 个物理页。文件字节数及 SHA-1 均与 Commons 文件页一致。DjVuLibre 逐页原尺寸渲染 628 页，页图 SHA-256 与尺寸记录于 `page_manifest.jsonl`。PNG 的编码器和版本会影响文件哈希，ZIP 内的优先页是本次运行的基准 PNG。

- `download_manifest.jsonl` 记录原件 SHA-1、SHA-256、Git blob SHA-1、字节数、页数与取回方式。
- `kanripo_page_mapping.jsonl` 有 617 个 Kanripo 页标，已逐一核对页位。另有 11 个物理页无独立页标，见 `cadal_mapping_audit.json`。物理页号同时提供从 1 和从 0 计数。Kanripo 行号包含文件头及页标行，从 1 计数，正文行范围两端均含。没有 PDF 转换版本。
- `priority_png.zip` 包含 40 张原尺寸整页 PNG 和 4 张无损裁剪。`priority_scan_evidence.jsonl` 为 ZIP 文件内路径、SHA-256 与裁剪坐标索引。裁剪坐标以原尺寸页面左上为原点，单位像素。
- `file_integrity_report.json` 记录原始文件、逐页解码、低墨率及精确重复筛查。四件第 1 页为同一蓝封面。卷二十五物理 49–51 页均有版框、无正文。已核页位可供整案校勘定位，字形及历史缺文仍须正文对读和版本比较。
- `source_register.json`、`rights_register.json` 和 `edition_witnesses.json` 记录版本与使用条件。

从本目录运行，要求 Python 3.9+、DjVuLibre，macOS 使用 sips，其他平台安装 Pillow。

```sh
python3 validate_scan_witnesses.py
python3 render_scan_witnesses.py --leaf 20 5a --output v20-5a.png
python3 render_scan_witnesses.py --physical 06040569 50 --output v25-p50.png
```

按叶提取接受已核页位。无独立电子页标的扫描页请用物理页模式。正式整案核勘、冻本文字更改及候选归属由 XJ-05 主研究负责。

## 承应本平行见证

台湾国图承应三年刊本的 317 页原始 PDF 链接和 SHA-256 见 `parallel/ncl-06248-0003/source.json`。同目录有 11 张保留馆方水印的整页 PNG、证据图索引，以及 MYZ-001 至 MYZ-004 两本对读坐标。四库本和承应本为各自独立的见证。
