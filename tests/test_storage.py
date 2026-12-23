"""JsonTodoStorage 資料持久化與異常處理測試。"""

from pathlib import Path

import pytest

from todo_cli.models import StorageError, TodoItem
from todo_cli.storage import JsonTodoStorage


def test_load_missing_file_returns_empty_and_next_id_one(tmp_path: Path) -> None:
    storage = JsonTodoStorage(tmp_path / "not_exist.json")
    items, next_id = storage.load()
    assert items == []
    assert next_id == 1


def test_save_and_load_preserves_utf8_chinese_items(tmp_path: Path) -> None:
    file_path = tmp_path / "todos.json"
    storage = JsonTodoStorage(file_path)
    original = [
        TodoItem(id=1, title="閱讀 pytest 官方文件", completed=False),
        TodoItem(id=2, title="整理軟體工程自主學習報告", completed=True),
    ]

    storage.save(original, next_id=3)
    loaded_items, loaded_next_id = storage.load()

    assert loaded_items == original
    assert loaded_next_id == 3
    raw_content = file_path.read_text(encoding="utf-8")
    assert "閱讀 pytest 官方文件" in raw_content


def test_save_creates_nested_parent_directories(tmp_path: Path) -> None:
    nested_path = tmp_path / "nested" / "data" / "todos.json"
    storage = JsonTodoStorage(nested_path)

    storage.save([TodoItem(id=1, title="建立子目錄存檔")], next_id=2)

    assert nested_path.exists()
    items, next_id = storage.load()
    assert len(items) == 1
    assert next_id == 2


def test_load_corrupted_json_raises_storage_error(tmp_path: Path) -> None:
    file_path = tmp_path / "broken.json"
    file_path.write_text("{invalid json", encoding="utf-8")
    storage = JsonTodoStorage(file_path)

    with pytest.raises(StorageError, match="JSON 格式損毀"):
        storage.load()


def test_load_invalid_schema_raises_storage_error(tmp_path: Path) -> None:
    file_path = tmp_path / "bad_schema.json"
    file_path.write_text('{"items": "not-a-list", "next_id": 1}', encoding="utf-8")
    storage = JsonTodoStorage(file_path)

    with pytest.raises(StorageError, match="items"):
        storage.load()
