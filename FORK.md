# Fork 維護說明

本 repo fork 自 [`OpenFormosa/BlueMagpie-TTS`](https://github.com/OpenFormosa/BlueMagpie-TTS)，保留完整 Git 歷史、[`LICENSE`](LICENSE) 與 [`NOTICE`](NOTICE)。

## 為什麼維護 fork

- 提供台灣華語中英混讀離線 TTS，作為後續串接 `voice-advisor` 破音字驗收管線的候選引擎。
- 補齊 Windows-first 維護骨架、語法檢查、授權範圍醒目聲明、依賴新鮮度與上游三水位追蹤。

## 與上游的差異

| 項目 | 類型 | 說明 |
| --- | --- | --- |
| `README.md` / `README.en.md` | 微調 | 頂部新增 fork 資訊與 `checkpoints/*.pt` 僅限研究用途提醒 |
| `.gitignore` | 微調 | 附加兩份維護報告檔忽略規則 |
| `AGENTS.md`、`FORK.md`、`NOTICE.md`、`ROADMAP.md`、`CONTRIBUTING.md`、`SECURITY.md`、`REVIEW.md`、`CODE_OF_CONDUCT.md`、`.gitattributes`、`.editorconfig`、`docs/`、`tools/`、`tests_fork/`、`.cursor/`、`.github/`（含 `ISSUE_TEMPLATE/config.yml` 與 `pull_request_template.md`） | 新增 | 艦隊標準維護骨架、分岔登記檢查與 Windows CI |

`src/`、`tests/`、`pyproject.toml`、`NOTICE` 與 `LICENSE` 均未改動。
