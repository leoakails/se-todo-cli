"""命令列快速啟動入口（無須額外安裝套件即可直接以 `python todo.py` 執行）。"""

from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from todo_cli.cli import run_cli  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(run_cli())
