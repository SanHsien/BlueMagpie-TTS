# Development

維護檢查僅需 Python 3.12+ 與 PowerShell 7（不需安裝 PyTorch）：

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python tools/check_upstream_updates.py --strict
python tools/check_dependency_freshness.py --output (Join-Path $env:TEMP 'bm-fresh.md')
```

實際推理需依上游 `README.md` 建立獨立 Python 3.10–3.12 環境。
