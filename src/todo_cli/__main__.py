"""支援以 `python -m todo_cli` 執行工具。"""

from todo_cli.cli import run_cli

if __name__ == "__main__":
    raise SystemExit(run_cli())
