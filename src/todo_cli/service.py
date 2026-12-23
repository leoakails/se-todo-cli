"""待辦事項核心業務邏輯（新增、查看、完成、刪除與輸入驗證）。"""

from __future__ import annotations

from todo_cli.models import TodoItem, TodoNotFoundError, ValidationError
from todo_cli.storage import JsonTodoStorage


class TodoService:
    """封裝待辦事項的核心操作與商業規則驗證。"""

    def __init__(self, storage: JsonTodoStorage) -> None:
        self.storage = storage

    @staticmethod
    def _validate_title(title: str) -> str:
        """驗證並正規化待辦事項標題，拒絕空白或純空白輸入。"""
        if not isinstance(title, str) or not title.strip():
            raise ValidationError("待辦事項內容不可為空白。")
        return title.strip()

    @staticmethod
    def _validate_id(item_id: int) -> int:
        """驗證待辦編號必須為正整數。"""
        if isinstance(item_id, bool) or not isinstance(item_id, int) or item_id <= 0:
            raise ValidationError(f"無效的待辦編號：{item_id}，編號必須為大於 0 的整數。")
        return item_id

    def add(self, title: str) -> TodoItem:
        """新增一筆待辦事項並指派唯一遞增編號。"""
        cleaned_title = self._validate_title(title)
        items, next_id = self.storage.load()
        new_item = TodoItem(id=next_id, title=cleaned_title, completed=False)
        items.append(new_item)
        self.storage.save(items, next_id + 1)
        return new_item

    def list_items(self) -> list[TodoItem]:
        """取得目前所有待辦事項清單。"""
        items, _ = self.storage.load()
        return items

    def complete(self, item_id: int) -> tuple[TodoItem, bool]:
        """將指定編號的待辦事項標記為已完成。

        回傳 (目標項目, 是否實際變更狀態)；若原本已完成則不重複寫檔並回傳 False。
        """
        valid_id = self._validate_id(item_id)
        items, next_id = self.storage.load()
        for item in items:
            if item.id == valid_id:
                if item.completed:
                    return item, False
                item.completed = True
                self.storage.save(items, next_id)
                return item, True
        raise TodoNotFoundError(f"找不到編號 #{valid_id} 的待辦事項。")

    def delete(self, item_id: int) -> TodoItem:
        """刪除指定編號的待辦事項，維持其餘項目編號與遞增序號不變。"""
        valid_id = self._validate_id(item_id)
        items, next_id = self.storage.load()
        for index, item in enumerate(items):
            if item.id == valid_id:
                removed = items.pop(index)
                self.storage.save(items, next_id)
                return removed
        raise TodoNotFoundError(f"找不到編號 #{valid_id} 的待辦事項。")
