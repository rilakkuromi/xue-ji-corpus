# XJ-OCR-01
Mac arm64，Python 3.12.14，Homebrew gh 和 Tesseract 5.5.3。将本目录置于独立运行根目录下并命名 src。工作目录不得纳入公开仓库。已有部署直接用下列命令。
```sh
cd "$HOME/Library/Application Support/XJ-OCR-01"
src/ocr status
src/ocr pause
src/ocr resume
src/ocr once
src/ocr local job.json
src/ocr retry 42
src/ocr stop
src/ocr start
```
local 命令接收根目录下 JSON，文件放 inbox，仅本地执行。正式任务走私库 Issues。pause 在页间生效，resume 后等待下一轮。日志 service.log 2 MB × 6，worker.db 按页事务。电池供电延后 all 和超过 20 页的远端任务。磁盘余量低于 12 GiB 或 memory_pressure 余量低于 10% 暂停。单机锁，300 秒，执行期间 caffeinate -i，不绕过合盖休眠。
## 从源码安装
在独立根目录执行，PYTHON312 指向可用 Python 3.12；默认使用本机已有的 Codex Python。不要从 Application Support 目标目录执行 deploy。环境转移后直接使用 vl/bin/python 和 core/bin/python。
```sh
chmod +x src/ocr src/deploy
src/ocr install
core/bin/python -m venv vl
vl/bin/python -m pip install --upgrade pip
vl/bin/python -m pip install -r src/mlx.lock
core/bin/python src/models.py
gh auth login --hostname github.com --git-protocol https --web
src/ocr init
src/deploy
```
测试用 core/bin/python src/test_worker.py。基准测试要求原项目含 scan_images 档案，先 mkdir -p bench，再以 core 运行 samples.py，以 vl 运行 mlx_test.py PaddleOCR-VL-1.5-4bit，以 core 运行 base_test.py、eval_pages.py。勿将 bench、任务文件或数据库提交到公开仓库。

非商业 CHAT 复现实验另用 core/bin/python -m venv kr，kr/bin/python -m pip install -r src/kraken.lock，core/bin/python src/chat_models.py，kr/bin/python src/chat_test.py。不要在商业项目启用该模型。GLM 先以 core/bin/python src/models.py GLM-OCR-bf16 安装，测试用 vl/bin/python src/mlx_test.py GLM-OCR-bf16。
