"""待辦事項管理工具命令列介面（CLI）。"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from todo_cli.models import TodoError
from todo_cli.service import TodoService
from todo_cli.storage import JsonTodoStorage

DEFAULT_DATA_FILE = Path("todos.json")


def build_parser() -> argparse.ArgumentParser:
    """建立命令列參數解析器。"""
    parser = argparse.ArgumentParser(
        prog="todo",
        description="小型 Python 命令列待辦事項管理工具（JSON 儲存）",
    )
    parser.add_argument(
        "-f",
        "--file",
        default=str(DEFAULT_DATA_FILE),
        help="指定待辦事項 JSON 資料檔案路徑（預設：todos.json）",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="新增一筆待辦事項")
    add_parser.add_argument("title", help="待辦事項內容（不可為空白）")

    subparsers.add_parser("list", help="查看所有待辦事項與完成狀態")

    done_parser = subparsers.add_parser("done", help="將指定編號的待辦事項標記為已完成")
    done_parser.add_argument("id", type=int, help="待辦事項編號（正整數）")

    delete_parser = subparsers.add_parser("delete", help="刪除指定編號的待辦事項")
    delete_parser.add_argument("id", type=int, help="待辦事項編號（正整數）")

    return parser


def run_cli(argv: Sequence[str] | None = None) -> int:
    """執行命令列指令並回傳標準結束代碼（0 表示成功，1 表示錯誤）。"""
    parser = build_parser()
    args = parser.parse_args(argv)
    service = TodoService(JsonTodoStorage(args.file))

    try:
        if args.command == "add":
            item = service.add(args.title)
            print(f"已新增待辦事項：#{item.id} {item.title}")
            return 0

        if args.command == "list":
            items = service.list_items()
            if not items:
                print("目前沒有任何待辦事項。")
                return 0
            for item in items:
                marker = "x" if item.completed else " "
                print(f"[{marker}] #{item.id} {item.title}")
            return 0

        if args.command == "done":
            item, changed = service.complete(args.id)
            if changed:
                print(f"已完成待辦事項：#{item.id} {item.title}")
            else:
                print(f"待辦事項 #{item.id} 原本即為已完成狀態：{item.title}")
            return 0

        if args.command == "delete":
            item = service.delete(args.id)
            print(f"已刪除待辦事項：#{item.id} {item.title}")
            return 0

        print(f"錯誤：未知指令 {args.command}", file=sys.stderr)
        return 1
    except TodoError as exc:
        print(f"錯誤：{exc}", file=sys.stderr)
        return 1
