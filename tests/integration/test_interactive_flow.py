import builtins
import sys
import pytest
from src.cli import interactive
from src.lib.short_id_storage import ShortIdStorage


def test_interactive_add_view_toggle_quit(tmp_path, monkeypatch):
    # Use a temporary file for storage to avoid touching repo files
    test_file = str(tmp_path / "tasks_test.json")

    # Ensure plain input mode (no rich prompts) for predictable input
    interactive.HAS_RICH = False
    interactive.console = None

    # Monkeypatch the ShortIdStorage to use the temp file
    monkeypatch.setattr(interactive, "ShortIdStorage", lambda: ShortIdStorage(file_path=test_file))

    # Prepare input sequence:
    # 1 -> add, then title, then description (empty), then press Enter
    # 2 -> view, then press Enter
    # 4 -> toggle, then enter task id (task-1), then press Enter
    # 6 -> exit
    inputs = iter([
        "1",              # choice: Add Task
        "Test Task",      # title
        "",               # description
        "",               # press Enter to continue
        "2",              # choice: View Task List
        "",               # press Enter to continue
        "4",              # choice: Toggle Status
        "task-1",         # task id to toggle
        "",               # press Enter to continue
        "6"               # choice: Exit
    ])

    monkeypatch.setattr(builtins, "input", lambda prompt='': next(inputs))

    # run_interactive_mode will call sys.exit(0) on exit, catch SystemExit
    with pytest.raises(SystemExit) as exc:
        interactive.run_interactive_mode()
    assert exc.value.code == 0

    # Verify the task exists and was toggled to complete
    storage = ShortIdStorage(file_path=test_file)
    task = next(iter(storage.get_all_tasks()), None)
    assert task is not None
    assert task.title == "Test Task"
    assert task.status == "complete"
