# Decisions

## 2026-12-29：建立維護 Fork 並區隔研究用內附語者向量

- 選擇 `OpenFormosa/BlueMagpie-TTS`（活躍至 2026-12-07、Apache-2.0 程式碼與權重）取代 `mtkresearch/BreezyVoice`（2025-06 後停更且依賴 Linux-only `modelscope.cn` wheel）。
- 依上游 `NOTICE` 醒目標註 `checkpoints/*.pt` 內附語者向量僅限研究用途，不將模型或語者檔提交進 repo。
- `mlx`、`numpy`、`torch`、`transformers` 上游下限登錄 `.github/dependency-deferrals.json` 與 `dependabot.yml` ignore。

## 2026-12-30：減少不必要的 Actions 執行

維護者有 fork 因為推送時執行太多流程而被 GitHub 停用 Actions。本 fork 改為：只改維護紀錄的推送不跑 CI，只改文件的推送不跑 CodeQL。PR、排程與手動執行不變，所以必過檢查不受影響。維護紀錄的連結由推送前的本機檢查把關。

**重審條件**：文件類修改弄壞檢查卻沒被發現時。
