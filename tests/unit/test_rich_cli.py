import builtins
import types
from src.cli import interactive
from src.models.task import TodoTask


def test_show_tasks_plaintext(capsys):
    # Ensure fallback behavior when Rich is not available
    interactive.HAS_RICH = False
    interactive.console = None

    tasks = [
        TodoTask(task_id="task-1", title="Task One", status="incomplete", description=""),
        TodoTask(task_id="task-2", title="Task Two", status="complete", description="Done")
    ]

    interactive.show_tasks(tasks)
    captured = capsys.readouterr()
    assert "TODO LIST" in captured.out
    assert "PENDING" in captured.out or "DONE" in captured.out


def test_show_tasks_with_rich(monkeypatch):
    # Simulate Rich being available with fake Table and Console
    interactive.HAS_RICH = True

    class FakeTable:
        def __init__(self, title=""):
            self.title = title
            self.columns = []
            self.rows = []

        def add_column(self, name, justify=None):
            self.columns.append((name, justify))

        def add_row(self, *cols):
            self.rows.append(cols)

        def __repr__(self):
            return f"FakeTable(title={self.title}, rows={self.rows})"

    class DummyConsole:
        def __init__(self):
            self.printed = []
            self.cleared = False

        def clear(self):
            self.cleared = True

        def print(self, obj):
            self.printed.append(obj)

    monkeypatch.setattr(interactive, "Table", FakeTable)
    dummy = DummyConsole()
    monkeypatch.setattr(interactive, "console", dummy)

    tasks = [
        TodoTask(task_id="task-1", title="Task One", status="incomplete"),
        TodoTask(task_id="task-2", title="Task Two", status="complete")
    ]

    interactive.show_tasks(tasks)

    assert dummy.cleared is True
    assert len(dummy.printed) == 1
    tbl = dummy.printed[0]
    assert getattr(tbl, "title", None) == "Todo List"
    assert len(tbl.rows) == 2
