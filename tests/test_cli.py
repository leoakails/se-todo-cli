"""CLI 命令列介面端對端整合測試。"""

from pathlib import Path

import pytest

from todo_cli.cli import run_cli


def test_cli_list_when_empty_prints_friendly_message(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    data_file = tmp_path / "todos.json"
    exit_code = run_cli(["--file", str(data_file), "list"])
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "目前沒有任何待辦事項" in captured.out
    assert captured.err == ""


def test_cli_full_workflow_add_list_done_delete(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    data_file = tmp_path / "todos.json"

    assert run_cli(["--file", str(data_file), "add", "撰寫報告"]) == 0
    assert run_cli(["--file", str(data_file), "add", "錄製截圖"]) == 0
    assert run_cli(["--file", str(data_file), "done", "1"]) == 0
    capsys.readouterr()

    assert run_cli(["--file", str(data_file), "list"]) == 0
    list_output = capsys.readouterr().out
    assert "[x] #1 撰寫報告" in list_output
    assert "[ ] #2 錄製截圖" in list_output

    assert run_cli(["--file", str(data_file), "delete", "2"]) == 0
    delete_output = capsys.readouterr().out
    assert "已刪除待辦事項：#2 錄製截圖" in delete_output


def test_cli_add_blank_title_prints_error_to_stderr_and_returns_one(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    data_file = tmp_path / "todos.json"
    exit_code = run_cli(["--file", str(data_file), "add", "   "])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert captured.out == ""
    assert "待辦事項內容不可為空白" in captured.err


def test_cli_done_nonexistent_id_returns_one(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    data_file = tmp_path / "todos.json"
    exit_code = run_cli(["--file", str(data_file), "done", "999"])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "找不到編號 #999" in captured.err


def test_cli_corrupted_json_reports_storage_error(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    data_file = tmp_path / "todos.json"
    data_file.write_text("{broken", encoding="utf-8")

    exit_code = run_cli(["--file", str(data_file), "list"])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "JSON 格式損毀" in captured.err
