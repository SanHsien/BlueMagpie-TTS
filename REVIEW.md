# REVIEW.md

## 2026-12-29 初次 Fork 授權與維護覆核

- **基準版本**：`OpenFormosa/BlueMagpie-TTS` `main` `1aef3579454af9bea0323a35f68a916684012759`（PR 14、issue 10）
- **授權**：
  - 程式碼、文件與 V1 模型權重：`Apache-2.0`（含 OpenBMB VoxCPM 元件，見 `src/bluemagpie/_vendor/voxcpm/`）。
  - **重要限制**：Hugging Face `checkpoints/*.pt` 三個內附語者向量檔明定**僅限研究用途（非商用）**，已同步標註於 `NOTICE.md`、`README.md`、`README.en.md` 與 `ROADMAP.md`。
- **尚未實測範圍**：本機僅執行 `compileall` 與維護合約測試；尚未建立 Python 3.12 + PyTorch CUDA venv 執行實際模型推理。

## 2026-12-30 深度程式碼、安全與維護審查

### 已發現並修復項目

- **[Low] 維護工具邊界與 lint 問題**（`tools/check_links.py`、`tools/check_divergence.py`、`tests_fork/test_fork_tools.py`）
  - `check_links.py` 未忽略 fenced code block 內的範例連結、圖片語法會同時命中 `LINK_PATTERN` 與 `IMAGE_PATTERN` 導致重複計數，且 docstring 誤植 `skills/`。
  - `check_divergence.py` 有 5 項 `ruff` 告警（`PLW1510`、`FURB188` ×2、`ISC004`、`FURB105`）。
  - `tests_fork/test_fork_tools.py` 有 1 項 `ruff` 排序告警（`I001`：`pyproject.toml` 宣告 `requires-python = ">=3.10,<3.13"`，`tomllib` 需置於獨立區塊）。
  - 修法：補上 `_FENCED_CODE_RE` 與負向回顧 `(?<!\!)`、修正 docstring、清零上述 6 項 `ruff` 告警，並新增 fenced code block、壞圖單次計數與 `check_links.main()` 回歸測試。
  - 狀態：**Fixed in `1eb2fba` (`2026-12-30`)**

### 上游既有風險與維持原狀之設計邊界

- **反序列化安全（上游程式碼）**：
  - `src/bluemagpie/speaker_verifier.py:102` 使用 `torch.load(..., weights_only=False)`；`scripts/evaluate_stability.py:286`、`scripts/generate_tts.py:174`、`scripts/generate_two_mode_examples.py:25` 同樣使用 `weights_only=False`。
  - `src/bluemagpie/mlx/lite.py:327`（及部分 MLX 實驗腳本）使用 `pickle.load`。
  - 處置：僅應載入可信任且核對過來源的模型／語者向量檔；未在無 PyTorch CUDA 與 MLX 環境實測前盲改上游載入邏輯，避免破壞 checkpoint 格式相容性。
- **Shell 指令組合（`scripts/evaluate_stability.py:385`）**：`subprocess.run(command, shell=True, ...)` 搭配 `shlex.quote` 供可選 `--asr-command` 使用。僅應配合可信任的本機指令參數執行，維持上游腳本原狀。
- **既有實驗腳本小瑕疵（`scripts/audit_long.py:30`）**：`if False else None` 死碼區段內含未關閉且未指定 `encoding` 的 `open(...)`，不影響套件本體。
- **測試環境邊界**：本機無 PyTorch 執行環境，逐支試跑上游 `tests/test_*.py`（16 支）皆因缺少相依套件無法收集／通過；需另建 Python 3.12 + CUDA 環境方可驗證模型與上游單元測試。
- **既有工具 `ruff` 提醒**：`tools/check_dependency_freshness.py` 與 `tools/check_upstream_updates.py` 仍有非本次範圍之風格告警（`RUF100`、`RUF007`、`BLE001` 等），未影響執行。

### 驗證紀錄（`2026-12-30`）

- `pwsh -NoProfile -File tools/dev_check.ps1`：`compileall` 通過、`check_links.py` `21` 份維護文件 `0` 缺檔、`check_divergence.py` `3/3` 相符、`tests_fork` `6` 項全過。
- `python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork/test_fork_tools.py`：`All checks passed!`
- `cp1252` 模擬（`PYTHONIOENCODING=cp1252`、`PYTHONUTF8=0`）：`check_links.py` 與 `check_divergence.py` 均 exit `0`。
- `python tools/check_dependency_freshness.py`：exit `0`，延後項目（`mlx`、`numpy`、`torch`、`transformers`）維持既有決策。
- 遠端告警狀態：Dependabot open alerts `0`、Code Scanning open alerts `0`。
