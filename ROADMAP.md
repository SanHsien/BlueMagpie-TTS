# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-29` fork 自 `OpenFormosa/BlueMagpie-TTS`（`main` `1aef3579454a`，PR 14，issue 10），完成維護骨架、授權邊界提醒、Windows Python 3.12 語法／合約 CI、依賴延後與上游三水位追蹤。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 在 Windows 11 + RTX 3060 隔離 venv（Python 3.12）實測推理並評估與 `voice-advisor` 串接 | 維護者啟動離線中文配音管線整合 | 成功產出 48 kHz `.wav` 並記錄耗時與顯存用量；嚴禁使用非授權商用場景下之內附研究語者向量 | 維護者 | `NOTICE.md`；`pyproject.toml` |
| 評估 `torch`、`transformers`、`numpy` 宣告更新 | `.github/dependency-deferrals.json` 到期（2027-01-29）或 PyPI 超過 `deferredLatest` | 在 RTX 3060 Python 3.12 venv 完成實測後再移除 deferral／ignore | 維護者 | `.github/dependency-deferrals.json` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 在 CI 安裝 `torch` / 下載模型權重 | 免費 runner 體積與耗時過高且無 GPU | 自建 GPU runner |
| 在商用流程使用 Hugging Face `checkpoints/*.pt` 內附語者向量 | 上游 `NOTICE` 明定僅限研究用途 | 改以自有／獲授權聲音抽取語者向量 |

## 維護方式

自有 fork，直推 `main`。改動後跑 `pwsh -NoProfile -File tools/dev_check.ps1`。
