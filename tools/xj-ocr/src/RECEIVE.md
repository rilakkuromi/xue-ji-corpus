# 研究接收
从私库 Issue 的评论进入 manifest，核实版本、权利、原件 SHA、物理范围、completed、missing。获取同目录 checksums.sha256 并用 shasum -a 256 -c checksums.sha256 校验。首 50 页直接在目录中，后续查看 part-0002 等分块。依 page、original 关联 pages、layout、review。raw.txt 分页符为换行、换页、换行。
遇 limit、repeat、blank、short、edge、疑字、夹注、数字剂量或模型分歧，回到同版书影人工复核。secondary 是独立候选，不自动合并。模型无字符坐标、置信度时为 null。禁止以另一版本或医学常识回填。未辨字在校订表记录页、位置、上下文及未定原因。
校订另存私库 revisions/<job_id>/，记录底稿 commit、逐条证据和复核人。知识库另存 knowledge/，不得覆盖机器层或直接推公开库。研究负责人确认后才改 ocr:accepted。
