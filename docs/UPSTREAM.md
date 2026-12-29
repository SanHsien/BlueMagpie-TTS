# Upstream Sync

- 上游：`https://github.com/OpenFormosa/BlueMagpie-TTS.git`（`main`）
- 基準水位：見 [`tools/upstream_baseline.json`](../tools/upstream_baseline.json)

同步步驟：

1. 執行 `python tools/check_upstream_updates.py --strict` 確認新增 commit／PR／issue。
2. 逐筆審查差異與 `NOTICE` 授權異動後再 `git merge`。
3. 重跑 `pwsh -NoProfile -File tools/dev_check.ps1` 並更新 `docs/DECISIONS.md` 與 `tools/upstream_baseline.json`。
