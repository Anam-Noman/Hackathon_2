"""
Interactive menu for the todo application.
Provides a user-friendly interface with numbered options for all core operations.
"""
import sys
from typing import List
from ..services.task_service import TaskService
from ..lib.short_id_storage import ShortIdStorage
from ..models.task import TodoTask

# Optional Rich integration — fall back gracefully if not installed
import os
try:
    from rich.console import Console
    from rich.table import Table
    from rich.prompt import Prompt, Confirm
    from rich.panel import Panel

    HAS_RICH = True
    # Allow forcing terminal mode via env var (useful in some terminal/IDE consoles)
    _force_terminal = os.environ.get("RICH_FORCE_TERMINAL", "").lower() in ("1", "true", "yes", "on")
    # If forced, request truecolor for best rendering
    console = Console(force_terminal=_force_terminal, color_system="truecolor" if _force_terminal else None)
except Exception:
    HAS_RICH = False
    Console = None
    Table = None
    Prompt = None
    Confirm = None
    Panel = None
    console = None


def create_interactive_parser():
    """Create and configure the argument parser for interactive mode."""
    import argparse
    parser = argparse.ArgumentParser(
        prog='todo-interactive',
        description='Interactive mode for the todo application'
    )
    parser.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Start the interactive menu mode'
    )
    return parser


def display_menu():
    """Display the interactive menu options."""
    print("\n" + "="*50)
    print("           TODO CLI - INTERACTIVE MODE")
    print("="*50)
    print("1. Add Task        - Create new todo items")
    print("2. View Task List  - Display all tasks")
    print("3. Update Task     - Modify existing task details")
    print("4. Toggle Status   - Mark as Complete/Incomplete")
    print("5. Delete Task     - Remove tasks from the list")
    print("6. Exit            - Close the application gracefully")
    print("="*50)


def get_valid_choice():
    """Get a valid menu choice from the user."""
    while True:
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice.isdigit() and 1 <= int(choice) <= 6:
                return int(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except (ValueError, KeyboardInterrupt):
            print("\nInvalid input. Please enter a number between 1 and 6.")
        except EOFError:
            print("\n\nGoodbye!")
            sys.exit(0)


def get_task_details():
    """Get task details from user input."""
    if HAS_RICH and Prompt is not None:
        try:
            title = Prompt.ask("Task title").strip()
            if not title:
                console.print("[red]Title cannot be empty.[/]")
                return None, None
            description = Prompt.ask("Task description (optional)", default="").strip()
            if not description:
                description = None
            return title, description
        except (KeyboardInterrupt, EOFError):
            # Handle early exit gracefully
            if console:
                console.print()
            return None, None

    # Fallback to plain input
    title = input("Enter task title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return None, None
    description = input("Enter task description (optional, press Enter to skip): ").strip()
    if not description:
        description = None

    return title, description


def get_valid_choice():
    """Get a valid menu choice from the user."""
    while True:
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice.isdigit() and 1 <= int(choice) <= 6:
                return int(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except (ValueError, KeyboardInterrupt):
            print("\nInvalid input. Please enter a number between 1 and 6.")
        except EOFError:
            print("\n\nGoodbye!")
            sys.exit(0)


def add_task_interactive(service: TaskService):
    """Handle adding a task interactively."""
    print("\n" + "-"*30)
    print("ADDING NEW TASK")
    print("-"*30)
    
    title, description = get_task_details()
    if title is None:
        return
    
    try:
        task = service.add_task(title, description)
        print(f"\nTask added successfully!")
        print(f"ID:          {task.id}")
        print(f"Title:       {task.title}")
        print(f"Description: {task.description if task.description else 'N/A'}")
        print(f"Status:      {task.status}")
        print(f"Created:     {task.created_at}")
        print("-"*30)
    except Exception as e:
        print(f"Error adding task: {e}")


def show_tasks(tasks: List[TodoTask]):
    """Render a list of tasks using Rich Table when available, otherwise plain text."""
    if HAS_RICH and console and Table:
        table = Table(title="Todo List")
        table.add_column("ID", justify="right")
        table.add_column("Task")
        table.add_column("Status", justify="center")

        for t in tasks:
            status = "[green]Done[/]" if t.status == "complete" else "[yellow]Pending[/]"
            table.add_row(str(t.id), t.title, status)

        console.clear()
        console.print(table)
    else:
        print("\nTODO LIST")
        print("-" * 30)
        for t in tasks:
            status = "DONE" if t.status == "complete" else "PENDING"
            print(f"{status} [{t.id}] {t.title}")
            if t.description:
                print(f"    Description: {t.description}")
            print("-" * 30)


def view_tasks_interactive(service: TaskService):
    """Handle viewing all tasks interactively."""
    try:
        tasks = service.list_tasks()
        if not tasks:
            if HAS_RICH and console and Panel is not None:
                console.print(Panel("No tasks found.", title="Info"))
            else:
                print("No tasks found.")
            return

        show_tasks(tasks)
    except Exception as e:
        if HAS_RICH and console:
            console.print(f"[red]Error listing tasks: {e}[/]")
        else:
            print(f"Error listing tasks: {e}")


def get_valid_task_id():
    """Get a valid task ID from user input."""
    task_id = input("Enter task ID: ").strip()
    if not task_id:
        print("Task ID cannot be empty.")
        return None
    return task_id


def update_task_interactive(service: TaskService):
    """Handle updating a task interactively."""
    print("\n" + "-"*30)
    print("UPDATING TASK")
    print("-"*30)
    
    task_id = get_valid_task_id()
    if not task_id:
        return
    
    try:
        # Get current task details
        task = service.get_task(task_id)
        if not task:
            print(f"Task with ID '{task_id}' not found.")
            return
        
        print(f"Current details for task {task_id}:")
        print(f"  Title:       {task.title}")
        print(f"  Description: {task.description if task.description else 'N/A'}")
        print(f"  Status:      {task.status}")
        
        # Get new details
        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
        if not new_title:
            new_title = None  # Keep current title
        
        new_description = input(f"Enter new description (current: '{task.description if task.description else 'N/A'}', press Enter to keep current): ").strip()
        if new_description == "":
            new_description = None  # Keep current description or set to None if empty
        
        # Update the task
        updated_task = service.update_task(task_id, new_title, new_description)
        print(f"\nTask {updated_task.id} updated successfully!")
        print(f"New details:")
        print(f"  Title:       {updated_task.title}")
        print(f"  Description: {updated_task.description if updated_task.description else 'N/A'}")
        print(f"  Status:      {updated_task.status}")
        print("-"*30)
    except Exception as e:
        print(f"Error updating task: {e}")


def toggle_task_status_interactive(service: TaskService):
    """Handle toggling task status interactively."""
    print("\n" + "-"*30)
    print("TOGGLING TASK STATUS")
    print("-"*30)
    
    task_id = get_valid_task_id()
    if not task_id:
        return
    
    try:
        task = service.toggle_task_status(task_id)
        status_text = "completed" if task.status == "complete" else "incomplete"
        print(f"\nTask {task.id} marked as {status_text}!")
        print("-"*30)
    except Exception as e:
        print(f"Error toggling task status: {e}")


def delete_task_interactive(service: TaskService):
    """Handle deleting a task interactively."""
    print("\n" + "-"*30)
    print("DELETING TASK")
    print("-"*30)
    
    task_id = get_valid_task_id()
    if not task_id:
        return
    
    try:
        # Confirm deletion
        confirm = input(f"Are you sure you want to delete task '{task_id}'? (y/N): ").strip().lower()
        if confirm not in ['y', 'yes']:
            print("Deletion cancelled.")
            return
        
        success = service.delete_task(task_id)
        if success:
            print(f"\nTask {task_id} deleted successfully!")
        else:
            print(f"Task with ID '{task_id}' not found.")
        print("-"*30)
    except Exception as e:
        print(f"Error deleting task: {e}")


def run_interactive_mode():
    """Run the interactive menu mode."""
    # Debug/info: show Rich detection when RICH_DEBUG env var is set
    if os.environ.get("RICH_DEBUG") and HAS_RICH and console is not None:
        console.print(f"[bold]Rich debug:[/] is_terminal={console.is_terminal}, color_system={console.color_system}")

    print("Starting Todo CLI Interactive Mode...")
    
    # Initialize the storage and service
    storage = ShortIdStorage()
    service = TaskService(storage)
    
    while True:
        display_menu()
        choice = get_valid_choice()
        
        if choice == 1:
            add_task_interactive(service)
        elif choice == 2:
            view_tasks_interactive(service)
        elif choice == 3:
            update_task_interactive(service)
        elif choice == 4:
            toggle_task_status_interactive(service)
        elif choice == 5:
            delete_task_interactive(service)
        elif choice == 6:
            print("\nThank you for using Todo CLI! Goodbye!")
            sys.exit(0)
        
        # Pause before showing menu again
        input("\nPress Enter to continue...")


def main_interactive(args_list=None):
    """
    Main entry point for the interactive application.
    
    Args:
        args_list: List of arguments to parse. If None, uses sys.argv.
    """
    if args_list is None:
        args_list = sys.argv[1:]
    
    parser = create_interactive_parser()
    args = parser.parse_args(args_list)
    
    if args.interactive:
        run_interactive_mode()
    else:
        # If not in interactive mode, show help
        parser.print_help()
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main_interactive())