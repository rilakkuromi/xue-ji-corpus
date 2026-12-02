# XJ-05-SCAN 交接｜2026-12-03

- 上游核对基线 `0b6208d000c0ef2823456a970f60b14782183dfa`。
- XJ-05 研究工作读到 `d958c48ee94094fbca6b529cfe49523fb160ef00`，电子临床候选 66 条。卷二十一已覆盖泄泻、痢疾。
- 独立校验分支读到 `9a3583c17ffd8bafeb6699c57a4f364efa72a3e9`。[专项运行 46919575126](https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/46919575126) 的 Python 校验覆盖固定研究快照 `6f5520a5c8e7fc3054c898f46c91e4db22f6eac4` 的卷二十及卷二十一第一篇。该运行确实临时下载了 CADAL 06040566，SHA-256 与本次本机下载一致，未保留下载附件。
- [原件归档固定提交](https://github.com/rilakkuromi/xue-ji-corpus/commit/be92c21f2f77a8c1c626187e2f90749727de80ea) 有四件原始 DjVu。当前专项目录另含优先页及索引。其余页均可从原件离线无损生成。
- Mac 原件在 `/Users/haiyunwang/Documents/ChatGPT/中医大模型/xj05-scan-witnesses-local/originals/`。PNG 在同目录的 `pages-06040566/` 至 `pages-06040569/`，裁剪在 `crops/`。本机命令行对 GitHub、Commons、upload.wikimedia.org 返回 DNS 错误；Chrome 的 Commons 原件下载路径可用。固定提交回读方式及结果见远端核验回执。
- 卷端均见《欽定四庫全書》《薛氏醫案》卷号、《明醫雜著》及「明薛己訂」。卷二十原貌与固定 Kanripo WYG 页标及重点正文吻合。版本级暂定为四库影印见证，文渊阁具体底件、影印批次、实体馆藏号仍待鉴定。Commons 机构栏的浙江大学随来源引用。
- 卷二十 5a 对应 06040566 物理 11 页。51b–54b 对应物理 104–110 页。卷二十一 4a 对应 06040567 物理 9 页，7a–16b 对应物理 15–34 页。六卷端分别为四件中的物理页 3、3、108、3、82、3。
- MYZ-001 与 MYZ-002 的断接次序确见于 CADAL 见证。MYZ-003 两处小字「闕」在图可见。MYZ-004 图作「子素不善調攝」，前面本列可见「煎聖散子普濟老幼並服」，仍须以早刊核定标点、主语及是否为共同底本问题。

续做顺序

1. 让主研究 Agent 从 GitHub 固定链接取得优先 PNG，按 `priority_scan_evidence.jsonl` 直接复核卷二十、二十一既有候选。
2. 逐叶消化 561 条 `provisional`，先核卷界、低墨率页和卷二十五 24a–25a，再依版心和正文锚点填证据并提升状态。未核叶可通过物理页模式打开。
3. 以龙谷 1551 年六卷、台北 1654 年六卷及故宫 1603 年二卷优先核 MYZ-001、002、004。馆藏来源及不同题署见 `edition_witnesses.json`，取得前核对各件图片使用条件。
