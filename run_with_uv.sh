#!/bin/bash
# Shell script to demonstrate UV usage with the todo app

echo "Creating virtual environment with UV..."
uv venv

echo ""
echo "Installing dependencies with UV..."
uv sync

echo ""
echo "Running the todo application..."
uv run python -m src.cli.main --help

echo ""
echo "To add a task:"
echo "uv run python -m src.cli.main add \"Sample task\" --description \"This is a sample task\""

echo ""
echo "To list tasks:"
echo "uv run python -m src.cli.main list"

echo ""
echo "To toggle a task (replace TASK_ID with actual ID):"
echo "uv run python -m src.cli.main toggle TASK_ID"

echo ""
echo "To run tests:"
echo "uv run pytest"

echo ""
echo "To activate the virtual environment manually:"
echo "source .venv/bin/activate"

echo ""
echo "To deactivate the virtual environment:"
echo "deactivate"

echo ""
echo "For more commands, run: uv run python -m src.cli.main --help"