# AGENTS.md

本 repo 是 [`OpenFormosa/BlueMagpie-TTS`](https://github.com/OpenFormosa/BlueMagpie-TTS) 的 Windows-first 維護 fork（`SanHsien/BlueMagpie-TTS`）。專案指令檔只放本檔，不建 `CLAUDE.md`、`GEMINI.md`。

## 鐵律

1. **授權邊界**：不得將 Hugging Face 內附語者向量（`checkpoints/*.pt`，僅限研究用途）用於商用或非研究用途，也不得提交任何權重或音檔進 repo。
2. **只推 `SanHsien/BlueMagpie-TTS`**：不對上游推送或開 PR。
3. **Python 版本**：依上游 `pyproject.toml` 鎖定 `>=3.10,<3.13`（CI 採 Windows Python 3.12）。
4. **驗證**：`pwsh -NoProfile -File tools/dev_check.ps1`、`python tools/check_upstream_updates.py --strict`。
