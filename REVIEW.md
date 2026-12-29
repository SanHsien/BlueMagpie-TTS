# REVIEW.md

## 2026-12-29 初次 Fork 授權與維護覆核

- **基準版本**：`OpenFormosa/BlueMagpie-TTS` `main` `1aef3579454af9bea0323a35f68a916684012759`（PR 14、issue 10）
- **授權**：
  - 程式碼、文件與 V1 模型權重：`Apache-2.0`（含 OpenBMB VoxCPM 元件，見 `src/bluemagpie/_vendor/voxcpm/`）。
  - **重要限制**：Hugging Face `checkpoints/*.pt` 三個內附語者向量檔明定**僅限研究用途（非商用）**，已同步標註於 `NOTICE.md`、`README.md`、`README.en.md` 與 `ROADMAP.md`。
- **尚未實測範圍**：本機僅執行 `compileall` 與維護合約測試；尚未建立 Python 3.12 + PyTorch CUDA venv 執行實際模型推理。
