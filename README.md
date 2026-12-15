# Daily News Info

每天的 AI / 科技简报存档。

- `reports/`：每天的日报（2025-10 到 2026-10 由 n8n 生成，之后由 Horizon 生成）。
- 从 2026-12 起，日报由 [Horizon](https://github.com/Thysrael/Horizon)（MIT 许可，见 `HORIZON_LICENSE`）在 GitHub Actions 上生成：
  每天东京时间 07:00 触发，配置在 `data/config.github.json`，栏目提示词在 `profiles/`，定时任务在 `.github/workflows/daily-report.yml`。
- 运行需要在仓库 Settings → Secrets and variables → Actions 里加 4 个 Secrets：
  `GOOGLE_API_KEY`、`GMAIL_ADDRESS`、`GMAIL_APP_PASSWORD`、`REPORT_TO`。
