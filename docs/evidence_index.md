# 學習證據與資料來源索引

本文件依日期與 Issue／PR 編號彙整「AI 輔助軟體開發流程實作」之所有實作證據與參考官方文件。

- **GitHub 儲存庫**：`https://github.com/leoakails/se-todo-cli`

## 一、Issue、分支與 Pull Request 追蹤對照表

| 日期 | 對應 Issue | 功能分支 | Pull Request | 合併提交 | 審查與驗證重點 |
| --- | --- | --- | --- | --- | --- |
| 2026-12-23 | [#1](https://github.com/leoakails/se-todo-cli/issues/1) JSON 資料儲存模組 | `feat/json-storage` | [#6](https://github.com/leoakails/se-todo-cli/pull/6) | `17737da` | 修正 AI 靜默吞掉 JSON 損毀錯誤之建議，改拋 `StorageError` |
| 2026-12-23 | [#2](https://github.com/leoakails/se-todo-cli/issues/2) 核心業務邏輯 | `feat/todo-service` | [#7](https://github.com/leoakails/se-todo-cli/pull/7) | `d919f1e` | 修正 AI 刪除後重排 ID 之提議，改採遞增不重用 `next_id` |
| 2026-12-23 | [#3](https://github.com/leoakails/se-todo-cli/issues/3) 命令列介面與說明 | `feat/cli-interface` | [#8](https://github.com/leoakails/se-todo-cli/pull/8) | `6d92586` | 修正 AI 錯誤訊息印至 `stdout`，改輸出至 `stderr` 並維持零外部依賴 |
| 2026-12-23 | [#4](https://github.com/leoakails/se-todo-cli/issues/4) pytest 測試與 CI | `test/pytest-and-ci` | [#9](https://github.com/leoakails/se-todo-cli/pull/9) | `08d171f` | 補齊 20 個單元與整合測試，GitHub Actions 首度綠燈通過（10s） |
| 2026-12-23 | [#5](https://github.com/leoakails/se-todo-cli/issues/5) CI 失敗與修正驗證 | `experiment/ci-failure-verification` | [#10](https://github.com/leoakails/se-todo-cli/pull/10) | 合併於 PR #10 | 刻意移除空白檢查觸發 CI 失敗（`3 failed, 17 passed`），修正後恢復 `20 passed` |

## 二、自動化測試與 CI 實驗紀錄
- **本機測試環境**：Windows / Python 3.11.0 / pytest 8.4.2
- **CI 失敗驗證紀錄（PR #10 階段一）**：
  - 提交：`edfa2a1`（`test(experiment): 暫時取消空白輸入檢查以驗證 CI 攔截缺陷`）
  - Actions Run：`https://github.com/leoakails/se-todo-cli/actions/runs/51264196100/job/158353216732?pr=10`
  - 結果：`3 failed, 17 passed`（成功攔截 `test_cli_add_blank_title_prints_error_to_stderr_and_returns_one`、`test_add_empty_title_raises_validation_error`、`test_add_whitespace_only_title_raises_validation_error`）
- **CI 修正恢復紀錄（PR #10 階段二）**：
  - 恢復 `TodoService._validate_title` 檢查後再次推送至 PR #10，本機與 GitHub Actions CI 皆恢復 `20 passed` 綠燈通過。

## 三、查閱之官方文件與資料來源

| 編號 | 資源類別 | 文件標題 | 網址 | 查閱日期 |
| --- | --- | --- | --- | --- |
| 1 | Git 官方文件 | Git Branching - Basic Branching and Merging | https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging | 2026-12-23 |
| 2 | GitHub Docs | Linking a pull request to an issue | https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue | 2026-12-23 |
| 3 | GitHub Docs | Building and testing Python (GitHub Actions) | https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python | 2026-12-23 |
| 4 | Python 官方文件 | argparse — Parser for command-line options, arguments and sub-commands | https://docs.python.org/3/library/argparse.html | 2026-12-23 |
| 5 | Python 官方文件 | json — JSON encoder and decoder / pathlib — Object-oriented filesystem paths | https://docs.python.org/3/library/json.html | 2026-12-23 |
| 6 | pytest 官方文件 | How to use temporary directories and files in tests (`tmp_path`) & Capturing output (`capsys`) | https://docs.pytest.org/en/stable/how-to/tmp_path.html | 2026-12-23 |
