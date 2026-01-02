# Evolution of Todo - CLI Application

A simple command-line todo application that stores tasks in memory.

## Features

- Add new tasks with titles and descriptions
- List all tasks with their status
- Toggle task completion status
- Update existing tasks
- Delete tasks

## Installation

This project requires Python 3.13+ and UV for dependency management.

1. Clone the repository
2. Install UV if you don't have it:
   ```bash
   pip install uv
   # Or on macOS/Linux with Homebrew:
   brew install uv
   # Or using the official installer:
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```
3. Create a virtual environment with UV:
   ```bash
   uv venv
   ```
4. Install dependencies with UV:
   ```bash
   uv sync
   ```

## Usage

The application is run with the `todo` command:

```bash
# Add a new task
todo add "My task title" --description "Optional description"

# List all tasks
todo list

# Toggle task status (complete/incomplete)
todo toggle <task-id>

# Update a task
todo update <task-id> --title "New title" --description "New description"

# Delete a task
todo delete <task-id>

# Start interactive mode
todo --interactive
# or
todo -i
```

### Interactive Mode

The application also features an interactive menu mode with the following options:

1. Add Task        - Create new todo items
2. View Task List  - Display all tasks
3. Update Task     - Modify existing task details
4. Toggle Status   - Mark as Complete/Incomplete
5. Delete Task     - Remove tasks from the list
6. Exit            - Close the application gracefully

## Development

To run the application directly:

```bash
uv run python -m src.cli.main [command] [args]
```

To run tests:

```bash
uv run pytest
```

To activate the virtual environment (optional, uv run does this automatically):

```bash
# Create virtual environment (one time)
uv venv

# Activate manually (if needed)
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Or run commands directly with uv run (recommended)
uv run python -m src.cli.main [command] [args]
```

## Virtual Environment Management

The project uses UV for virtual environment management:

```bash
# Create a virtual environment
uv venv

# Create a virtual environment with a specific Python version
uv venv --python 3.13

# Create a virtual environment in a specific location
uv venv .venv

# Activate the virtual environment
source .venv/bin/activate    # On Unix/Linux/macOS
.venv\Scripts\activate      # On Windows

# Deactivate the virtual environment
deactivate

# Run commands in the virtual environment without activating it
uv run [command]

# Run Python directly in the virtual environment
uv run python [args]

# Run the todo CLI directly in the virtual environment
uv run python -m src.cli.main [command] [args]
```

## Example Scripts

We've included example scripts to help you get started:

- `run_with_uv.bat` - Windows batch script with common commands
- `run_with_uv.sh` - Unix shell script with common commands

## Architecture

The application follows a clean architecture pattern:

- `src/models/` - Data models (e.g., TodoTask)
- `src/services/` - Business logic (e.g., TaskService)
- `src/cli/` - Command-line interface
- `src/lib/` - Utilities and infrastructure (e.g., storage)
- `tests/` - Unit, integration, and contract tests

## Project Status

This is Phase I of the Evolution of Todo project, focusing on a CLI in-memory todo app with the core features implemented.