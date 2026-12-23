"""TodoService 核心功能、邊界條件與錯誤輸入測試。"""

from pathlib import Path

import pytest

from todo_cli.models import TodoNotFoundError, ValidationError
from todo_cli.service import TodoService
from todo_cli.storage import JsonTodoStorage


@pytest.fixture
def service(tmp_path: Path) -> TodoService:
    """提供使用獨立暫存 JSON 檔的 TodoService 實例。"""
    return TodoService(JsonTodoStorage(tmp_path / "todos.json"))


def test_add_item_assigns_incremental_ids_and_strips_whitespace(service: TodoService) -> None:
    first = service.add("  準備期末展示  ")
    second = service.add("建立 GitHub Actions")

    assert first.id == 1
    assert first.title == "準備期末展示"
    assert first.completed is False
    assert second.id == 2
    assert second.title == "建立 GitHub Actions"


def test_add_empty_title_raises_validation_error(service: TodoService) -> None:
    with pytest.raises(ValidationError, match="不可為空白"):
        service.add("")


def test_add_whitespace_only_title_raises_validation_error(service: TodoService) -> None:
    with pytest.raises(ValidationError, match="不可為空白"):
        service.add("   \t\n  ")


def test_list_items_returns_saved_todos_with_status(service: TodoService) -> None:
    service.add("任務 A")
    service.add("任務 B")
    service.complete(1)

    items = service.list_items()
    assert len(items) == 2
    assert (items[0].id, items[0].title, items[0].completed) == (1, "任務 A", True)
    assert (items[1].id, items[1].title, items[1].completed) == (2, "任務 B", False)


def test_complete_item_marks_done_and_persists(service: TodoService) -> None:
    service.add("寫單元測試")

    item, changed = service.complete(1)
    assert changed is True
    assert item.completed is True
    assert service.list_items()[0].completed is True


def test_complete_already_done_item_is_idempotent(service: TodoService) -> None:
    service.add("重複完成測試")
    _, first_changed = service.complete(1)
    item, second_changed = service.complete(1)

    assert first_changed is True
    assert second_changed is False
    assert item.completed is True


def test_complete_nonexistent_id_raises_not_found_error(service: TodoService) -> None:
    service.add("既有項目")
    with pytest.raises(TodoNotFoundError, match="#99"):
        service.complete(99)


def test_complete_zero_or_negative_id_raises_validation_error(service: TodoService) -> None:
    with pytest.raises(ValidationError, match="大於 0"):
        service.complete(0)
    with pytest.raises(ValidationError, match="大於 0"):
        service.complete(-3)


def test_delete_item_removes_target_without_reindexing(service: TodoService) -> None:
    service.add("第一個任務")
    service.add("第二個任務")

    removed = service.delete(1)
    third = service.add("第三個任務")
    remaining = service.list_items()

    assert removed.id == 1
    assert [item.id for item in remaining] == [2, 3]
    assert third.id == 3


def test_delete_nonexistent_and_invalid_id_raises_error(service: TodoService) -> None:
    with pytest.raises(TodoNotFoundError, match="#42"):
        service.delete(42)
    with pytest.raises(ValidationError, match="大於 0"):
        service.delete(0)
