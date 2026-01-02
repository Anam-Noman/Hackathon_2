# 001 — Rich-enhanced Interactive CLI for Todo App

## Summary
Add a Rich-powered interactive CLI view to the existing Todo application to provide a more colorful and user-friendly command-line experience while keeping behavior backward-compatible.

## Motivation
Rich provides an easy way to produce readable, colorful CLI output (tables, panels, prompts). This feature improves usability for interactive users and helps make the app more pleasant to use during local development or demos.

## Context
- CLI implementation entrypoint: `src/cli/interactive.py`
- Task service: `src/services/task_service.py`
- Task model: `src/models/task.py`
- Tests: `tests/unit/`, `tests/integration/`

## Acceptance Criteria
1. A `show_tasks(tasks)` function exists and prints the task list using `rich.console.Console` and `rich.table.Table` with columns: **ID**, **Title**, **Status**.
2. Status should be visually distinct: **green** for done, **yellow** for pending (e.g., `[green]Done[/]` / `[yellow]Pending[/]`).
3. An interactive loop supports commands: `view`, `add`, `toggle`, `quit`. Prompts should use `rich.prompt.Prompt` and `rich.prompt.Confirm` when available.
4. If `rich` is not installed, the CLI degrades gracefully to plain text output and builtin `input()` prompts — the app must not crash.
7. Add a CLI flag `--force-color` that sets `RICH_FORCE_TERMINAL=1` for users who want to force colored output even when their terminal or IDE does not advertise ANSI support.
5. At least one unit test asserts `show_tasks` runs without error and that output contains the table title or status markers.
6. Add a dependency note (add `rich` to `pyproject.toml` or document dependency update).

## UX / CLI Flow Examples
- View tasks
  - Input: `view`
  - Output: a `Todo List` table with ID, Title, Status rows colored.

- Add task
  - Input: `add` → Prompt `Task title:` → On success: panel `Task added: <title>`

- Toggle task
  - Input: `toggle` → Prompt `Task ID:` → Toggles completion and shows confirmation.

- Quit
  - Input: `quit` → Prompt `Exit?` using confirm; exits on confirm.

### Sample table (rendered)
A textual sample for spec purposes:

| ID | Title           | Status       |
|----|-----------------|--------------|
| 1  | Buy milk        | [yellow]Pending[/] |
| 2  | Read book       | [green]Done[/] |

## Tests (Suggested)
- Unit: `test_show_tasks_prints_table` — call `show_tasks` with a small set of Task objects and assert no exception and that captured output contains `Todo List` and either `Pending` or `Done` strings.
- Unit: `test_show_tasks_fallback_without_rich` — simulate `ImportError` for rich (monkeypatch `sys.modules`) and assert `show_tasks` still runs and outputs plain text markers (e.g., `PENDING`, `DONE`).
- Integration: `test_interactive_flow_add_view_toggle_quit` — use `monkeypatch` to simulate user inputs (`add`, `<title>`, `view`, `toggle`, `<id>`, `quit`) and assert the expected service method calls and that CLI returns/ends cleanly.

## Compatibility & Migration Notes
- Keep the service API (add, list, toggle) unchanged.
- If adding `rich` to `pyproject.toml`, mark it as an optional dependency if desired (or a normal dependency) and update README / docs to mention the improved interactive CLI.

## Deliverables
- New files: updated `src/cli/interactive.py` implementation using Rich (with fallback), new/updated tests, and `pyproject.toml` dependency addition or documented note.
- Tests should run via `pytest -q` and the CI should pass.

---

*Author: generated spec (based on user prompt).*
