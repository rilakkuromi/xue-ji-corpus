# 模型与运行边界
- 默认 [PaddleOCR-VL](https://www.paddleocr.ai/main/en/version3.x/pipeline_usage/PaddleOCR-VL-Apple-Silicon.html) 使用 [MLX 社区转换](https://huggingface.co/mlx-community/PaddleOCR-VL-1.5-4bit/tree/3404726b40ac30b6e4e3d37c504e3f96c9c6c984)，模型卡 Apache-2.0，PaddleOCR 代码 Apache-2.0，MLX-VLM 0.8.5 MIT。仅运行本地实现，禁用 trust_remote_code。
- [GLM-OCR](https://github.com/zai-org/GLM-OCR) MIT，[MLX BF16](https://huggingface.co/mlx-community/GLM-OCR-bf16/tree/24f15402e83baa0a80eeeaecf5480e172abc6f2e) 模型卡 MIT。models.py 使用固定 revision 和文件哈希，不下载第三方模型 Python。
- [CHAT](https://github.com/colibrisson/CHAT_models) CC BY-NC 4.0，仅非商业研究。chat_rec.mlmodel 与 chat_seg.mlmodel 的 Git blob 分别为 beac87e059b6da46851977aad36fdd4ec88ca44d、ca7850a6ad52bd7f9f18c96036511bcdd679aa64。Kraken 7.3 单独环境，不作生产依赖。
- [Tesseract](https://github.com/tesseract-ocr/tessdata_best) Apache-2.0，chi_tra_vert SHA-256 见 engine.py，使用原生 PSM 5 竖排。
- [TongGuOCR](https://github.com/jzzh2004/TongGuOCR) 官方测试栈为 Linux、CUDA 及 NVIDIA GPU，当前 Mac 未验证，暂不部署。[Open Guji CV](https://github.com/open-guji/open-guji-cv) 为图像处理候选，未纳入推理。两者权重再分发权限未确认，不打包。PyMuPDF 使用需遵守其 AGPL 或商业许可。
