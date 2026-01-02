# Requirements Checklist — Rich-enhanced Interactive CLI

- [ ] `show_tasks(tasks)` implemented using Rich `Table` and `Console`.
- [ ] Status values styled: green for done, yellow for pending.
- [ ] Interactive commands implemented: `view`, `add`, `toggle`, `quit`.
- [ ] Prompts use `rich.prompt` when available, fallback to `input()` otherwise.
- [ ] Graceful fallback when `rich` is not installed (no ImportError crashes).
- [ ] Unit tests added: `test_show_tasks_prints_table`, `test_show_tasks_fallback_without_rich`.
- [ ] Integration test for a short interactive flow (`test_interactive_flow_add_view_toggle_quit`).
- [ ] Dependency note: `rich` added to `pyproject.toml` or documented in the spec.
- [ ] README or docs updated to mention improved CLI (optional).

Notes:
- Keep changes minimal and maintain backward compatibility with `task_service` API.
- Use `capsys` or capture of `Console` output in tests.
