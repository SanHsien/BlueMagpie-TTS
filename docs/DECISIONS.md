# Decisions

## 2026-12-29：建立維護 Fork 並區隔研究用內附語者向量

- 選擇 `OpenFormosa/BlueMagpie-TTS`（活躍至 2026-12-07、Apache-2.0 程式碼與權重）取代 `mtkresearch/BreezyVoice`（2025-06 後停更且依賴 Linux-only `modelscope.cn` wheel）。
- 依上游 `NOTICE` 醒目標註 `checkpoints/*.pt` 內附語者向量僅限研究用途，不將模型或語者檔提交進 repo。
- `mlx`、`numpy`、`torch`、`transformers` 上游下限登錄 `.github/dependency-deferrals.json` 與 `dependabot.yml` ignore。
