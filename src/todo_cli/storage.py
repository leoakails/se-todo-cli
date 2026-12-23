"""使用 JSON 檔案保存與讀取待辦事項的儲存模組。"""

from __future__ import annotations

import json
from pathlib import Path

from todo_cli.models import StorageError, TodoItem


class JsonTodoStorage:
    """以本機 JSON 檔案持久化待辦清單與下一個遞增編號。"""

    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def load(self) -> tuple[list[TodoItem], int]:
        """讀取 JSON 檔案並回傳 (待辦清單, next_id)。

        若檔案尚未建立，回傳空清單與初始編號 1。
        若 JSON 格式損毀或結構不符，明確拋出 StorageError，避免靜默覆寫原有資料。
        """
        if not self.file_path.exists():
            return [], 1

        try:
            raw_text = self.file_path.read_text(encoding="utf-8")
            payload = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            raise StorageError(
                f"資料檔案 {self.file_path} 的 JSON 格式損毀（第 {exc.lineno} 行），請檢查或備份後修正。"
            ) from exc
        except OSError as exc:
            raise StorageError(f"無法讀取資料檔案 {self.file_path}：{exc}") from exc

        if not isinstance(payload, dict):
            raise StorageError(f"資料檔案 {self.file_path} 頂層結構必須為 JSON 物件。")

        raw_items = payload.get("items")
        next_id = payload.get("next_id")

        if not isinstance(raw_items, list):
            raise StorageError(f"資料檔案 {self.file_path} 缺少有效的 'items' 清單。")
        if isinstance(next_id, bool) or not isinstance(next_id, int) or next_id <= 0:
            raise StorageError(f"資料檔案 {self.file_path} 缺少有效的 'next_id' 正整數。")

        items = [TodoItem.from_dict(entry) for entry in raw_items]
        max_existing_id = max((item.id for item in items), default=0)
        resolved_next_id = max(next_id, max_existing_id + 1)
        return items, resolved_next_id

    def save(self, items: list[TodoItem], next_id: int) -> None:
        """將待辦清單與 next_id 以 UTF-8 編碼寫入 JSON 檔案。"""
        payload = {
            "next_id": next_id,
            "items": [item.to_dict() for item in items],
        }
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            serialized = json.dumps(payload, ensure_ascii=False, indent=2)
            self.file_path.write_text(serialized + "\n", encoding="utf-8")
        except OSError as exc:
            raise StorageError(f"無法寫入資料檔案 {self.file_path}：{exc}") from exc
