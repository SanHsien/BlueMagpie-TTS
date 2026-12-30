# 分岔登記表

本檔登記本 fork（`SanHsien/BlueMagpie-TTS`）對**上游持有檔案**的每一筆修改——上游原本就有這個檔案，本 fork 動了它。新增的維護檔案（上游沒有對應版本）不算分岔，清單見 [`FORK.md`](../FORK.md)。

本表由 [`tools/check_divergence.py`](../tools/check_divergence.py) 機器強制檢查（已接入 `tools/dev_check.ps1`、`ci.yml` 與 `upstream-check.yml`）：改動任何上游檔案必須在此補列，還原或與上游一致時移除該列，每列固定 5 欄。

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
| --- | --- | --- | --- | --- |
| `.gitignore` | Python、虛擬環境、模型與暫存檔忽略規則。 | 尾端新增 `# Fork maintenance` 區塊（`upstream-review-report.md`、`dependency-freshness-report.md`）。 | 維護工具會產生兩份報告檔，不應入版控。 | 上游新增忽略規則時合併在 fork 區塊之上，保留 `# Fork maintenance` 區塊。 |
| `README.md` | 上游繁體中文說明。 | 頂部新增 fork 資訊與 Hugging Face 內附語者向量 `checkpoints/*.pt` 僅限研究用途提醒。 | 明確揭露 fork 來源與非商用授權邊界。 | 上游更新正文時人工合併，保留頂部 fork 與授權提醒區塊。 |
| `README.en.md` | 上游英文說明。 | 頂部新增英文 fork notice 與 `checkpoints/*.pt` 僅限研究用途提醒。 | 與 `README.md` 同步揭露來源與授權邊界。 | 上游更新英文正文時人工合併，保留頂部 fork notice 區塊。 |
