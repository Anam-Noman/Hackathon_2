"""
Main entry point for the todo application.
This file can be used for alternative entry points or for running the application programmatically.
"""
import sys
import os

# Add the project root directory to the path so imports work correctly
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.cli.main import main


def run():
    """Run the application."""
    return main()


if __name__ == "__main__":
    exit_code = run()
    exit(exit_code)