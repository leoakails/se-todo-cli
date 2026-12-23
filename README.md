# se-todo-cli

軟體工程自主學習專案：**AI 輔助軟體開發流程實作（以 Git 版本管理、程式碼審查與自動化測試為例）**。

本專案以小型 Python 命令列待辦事項管理工具為實作案例，完整練習「需求拆解（GitHub Issues）→ 功能分支開發（Git Branches）→ Pull Request 程式碼審查（自我審查與 AI 建議評估）→ 自動化測試（`pytest` 與 GitHub Actions）」的軟體工程流程。

## 環境需求
- Python 3.10 以上（工具執行階段僅使用 Python 標準函式庫，無第三方執行期相依套件）
- 測試相依：`pytest>=8.0.0`（見 `requirements-dev.txt`）

## 快速開始（CLI 操作範例）

工具預設將資料儲存於當前目錄的 `todos.json`，亦可透過 `--file`（或 `-f`）指定資料檔路徑：

```bash
# 新增待辦事項
python todo.py add "完成軟體工程自主學習報告"
python todo.py add "撰寫 pytest 單元測試"

# 查看所有待辦事項
python todo.py list

# 標記指定編號為已完成
python todo.py done 1

# 刪除指定編號的待辦事項
python todo.py delete 2

# 指定自訂 JSON 檔案路徑
python todo.py --file my_tasks.json list
```

## 執行自動化測試

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## 專案結構

```text
se-todo-cli/
├── .github/workflows/ci.yml # GitHub Actions 自動化測試工作流程
├── docs/
│   ├── requirements.md      # 需求清單與驗收條件
│   ├── ai_collaboration_log.md # AI 協作提示詞與 PR 審查取捨紀錄
│   └── evidence_index.md    # Issue / PR / CI / 官方文件證據索引
├── src/todo_cli/
│   ├── models.py            # TodoItem 資料模型與領域例外
│   ├── storage.py           # JsonTodoStorage（JSON 檔案讀寫與損毀檢查）
│   ├── service.py           # TodoService（新增、查看、完成、刪除核心邏輯）
│   ├── cli.py               # argparse 命令列介面
│   └── __main__.py          # python -m todo_cli 入口
├── tests/
│   ├── test_storage.py      # 儲存層單元測試（5 個）
│   ├── test_service.py      # 業務邏輯單元測試（10 個）
│   └── test_cli.py          # CLI 端對端整合測試（5 個）
├── todo.py                  # 命令列快速啟動入口
├── pyproject.toml           # 專案與 pytest 設定
└── requirements-dev.txt     # 開發測試相依套件
```

## 開發流程與 Issue 進度
- [x] Issue #1：建立 JSON 資料儲存模組與待辦資料模型（PR #6）
- [x] Issue #2：實作待辦事項核心功能（新增、查看、完成、刪除）（PR #7）
- [x] Issue #3：建立命令列介面（CLI）與操作說明（PR #8）
- [x] Issue #4：撰寫 `pytest` 測試套件並建立 GitHub Actions 自動化測試（PR #9）
- [x] Issue #5：驗證 CI 自動測試偵測缺陷（取消空白檢查並修正）（PR #10）
