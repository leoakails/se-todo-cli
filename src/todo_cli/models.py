"""待辦事項資料模型與領域例外定義。"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


class TodoError(Exception):
    """待辦事項應用程式的基礎例外類別。"""


class StorageError(TodoError):
    """資料檔案讀取、解析或寫入失敗時拋出的例外。"""


class ValidationError(TodoError):
    """輸入資料不符合業務規則時拋出的例外。"""


class TodoNotFoundError(TodoError):
    """找不到指定編號的待辦事項時拋出的例外。"""


@dataclass
class TodoItem:
    """單筆待辦事項資料模型。"""

    id: int
    title: str
    completed: bool = False

    def to_dict(self) -> dict[str, Any]:
        """將待辦事項轉為可序列化的字典格式。"""
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
        }

    @classmethod
    def from_dict(cls, data: Any) -> TodoItem:
        """從字典資料還原 TodoItem，並檢查必要欄位型別。"""
        if not isinstance(data, dict):
            raise StorageError("待辦資料格式錯誤：每筆項目必須為 JSON 物件。")

        item_id = data.get("id")
        title = data.get("title")
        completed = data.get("completed", False)

        if isinstance(item_id, bool) or not isinstance(item_id, int) or item_id <= 0:
            raise StorageError(f"待辦資料格式錯誤：無效的編號 {item_id!r}。")
        if not isinstance(title, str) or not title.strip():
            raise StorageError(f"待辦資料格式錯誤：無效的標題 {title!r}。")
        if not isinstance(completed, bool):
            raise StorageError(f"待辦資料格式錯誤：完成狀態必須為布林值，實際為 {completed!r}。")

        return cls(id=item_id, title=title, completed=completed)
