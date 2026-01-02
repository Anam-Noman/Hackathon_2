"""
CLI interface and command routing for the todo application.
"""
import argparse
import sys
import os
from typing import List
from ..services.task_service import TaskService
from ..lib.short_id_storage import ShortIdStorage
from ..models.task import TodoTask
from .interactive import run_interactive_mode


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog='todo',
        description='A simple CLI todo application'
    )

    # Add argument for interactive mode
    parser.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Start the interactive menu mode'
    )

    # Optionally force color output in interactive mode
    parser.add_argument(
        '--force-color',
        action='store_true',
        help='Force color output in interactive mode (sets RICH_FORCE_TERMINAL=1)'
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Title of the task')
    add_parser.add_argument('--description', '-d', help='Description of the task')

    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')

    # Toggle command
    toggle_parser = subparsers.add_parser('toggle', help='Toggle task completion status')
    toggle_parser.add_argument('task_id', help='ID of the task to toggle')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('task_id', help='ID of the task to update')
    update_parser.add_argument('--title', help='New title for the task')
    update_parser.add_argument('--description', '-d', help='New description for the task')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('task_id', help='ID of the task to delete')

    return parser


def main(args_list: List[str] = None) -> int:
    """
    Main entry point for the CLI application.

    Args:
        args_list: List of arguments to parse. If None, uses sys.argv.

    Returns:
        Exit code (0 for success, non-zero for errors)
    """
    if args_list is None:
        args_list = sys.argv[1:]

    parser = create_parser()
    args = parser.parse_args(args_list)

    # Check if interactive mode is requested
    if args.interactive:
        # If user requested forced color, set the environment variable used by interactive mode
        if getattr(args, 'force_color', False):
            os.environ['RICH_FORCE_TERMINAL'] = '1'
        run_interactive_mode()
        return 0

    # Initialize the storage and service
    storage = ShortIdStorage()
    service = TaskService(storage)

    # Route to appropriate command handler
    if args.command == 'add':
        return handle_add(service, args)
    elif args.command == 'list':
        return handle_list(service, args)
    elif args.command == 'toggle':
        return handle_toggle(service, args)
    elif args.command == 'update':
        return handle_update(service, args)
    elif args.command == 'delete':
        return handle_delete(service, args)
    else:
        parser.print_help()
        return 1


def handle_add(service: TaskService, args) -> int:
    """Handle the add command."""
    try:
        task = service.add_task(args.title, args.description)
        print(f"Task added successfully with ID: {task.id}")

        # Display the task details in table form
        print("\nTask Details:")
        print("-" * 50)
        print(f"ID:          {task.id}")
        print(f"Title:       {task.title}")
        print(f"Description: {task.description if task.description else 'N/A'}")
        print(f"Status:      {task.status}")
        print(f"Created:     {task.created_at}")
        print("-" * 50)

        return 0
    except Exception as e:
        print(f"Error adding task: {e}", file=sys.stderr)
        return 1


def handle_list(service: TaskService, args) -> int:
    """Handle the list command."""
    try:
        tasks = service.list_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                status_indicator = "[x]" if task.status == "complete" else "[ ]"
                print(f"{status_indicator} [{task.id}] {task.title}")
                if task.description:
                    print(f"    {task.description}")
        return 0
    except Exception as e:
        print(f"Error listing tasks: {e}", file=sys.stderr)
        return 1


def handle_toggle(service: TaskService, args) -> int:
    """Handle the toggle command."""
    try:
        task = service.toggle_task_status(args.task_id)
        print(f"Task {task.id} marked as {task.status}")
        return 0
    except Exception as e:
        print(f"Error toggling task: {e}", file=sys.stderr)
        return 1


def handle_update(service: TaskService, args) -> int:
    """Handle the update command."""
    try:
        updated_task = service.update_task(args.task_id, args.title, args.description)
        print(f"Task {updated_task.id} updated successfully")
        return 0
    except Exception as e:
        print(f"Error updating task: {e}", file=sys.stderr)
        return 1


def handle_delete(service: TaskService, args) -> int:
    """Handle the delete command."""
    try:
        service.delete_task(args.task_id)
        print(f"Task {args.task_id} deleted successfully")
        return 0
    except Exception as e:
        print(f"Error deleting task: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())