#!/usr/bin/env python3
"""
Colorful Terminal-Based Todo App
Features:
- Colorful table display with ID, Task, Status
- Colored prompts and menu
- Visual indicators for task status
- Progress bars and spinners
- Modern UI using Rich library
"""

import sys
from typing import List
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt
from rich.progress import Progress, SpinnerColumn
import time


class Task:
    """Represents a single task with ID, description, and status."""
    
    def __init__(self, task_id: int, description: str, completed: bool = False):
        self.id = task_id
        self.description = description
        self.completed = completed

    def toggle_status(self):
        """Toggle the completion status of the task."""
        self.completed = not self.completed


class TodoApp:
    """Main Todo application class."""
    
    def __init__(self):
        self.console = Console()
        self.tasks: List[Task] = []
        self.next_id = 1
    
    def add_task(self, description: str):
        """Add a new task to the list."""
        task = Task(self.next_id, description)
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def delete_task(self, task_id: int):
        """Delete a task by ID."""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False
    
    def get_task(self, task_id: int) -> Task:
        """Get a task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def display_tasks(self):
        """Display all tasks in a colorful table."""
        if not self.tasks:
            self.console.print(Panel("[bold yellow]No tasks available![/bold yellow]", title="Tasks"))
            return
        
        table = Table(title="Your Todo List", title_style="bold magenta")
        table.add_column("ID", style="cyan", no_wrap=True)
        table.add_column("Task", style="white")
        table.add_column("Status", style="bold")
        
        for task in self.tasks:
            status = "Done" if task.completed else "Pending"
            status_color = "green" if task.completed else "yellow"
            table.add_row(
                str(task.id),
                task.description,
                f"[{status_color}]{status}[/{status_color}]"
            )
        
        self.console.print(table)
    
    def show_menu(self):
        """Display the main menu with colorful styling."""
        # Create a table for menu options
        menu_table = Table.grid(padding=(0, 2))
        menu_table.add_column(style="bold yellow", justify="left")
        
        menu_table.add_row("1. Add Task")
        menu_table.add_row("2. Delete Task")
        menu_table.add_row("3. Mark Task as Done/Undone")
        menu_table.add_row("4. View Tasks")
        menu_table.add_row("5. Exit")

        # Create a panel with the menu
        panel = Panel(
            menu_table,
            title="[bold cyan]Todo App Menu[/bold cyan]",
            border_style="cyan",
            padding=(1, 2)
        )
        
        self.console.print(panel)
    
    def run(self):
        """Run the main application loop."""
        welcome_panel = Panel(
            "[bold magenta]Welcome to the Colorful Todo App![/bold magenta]\n"
            "[italic]Manage your tasks in style[/italic]",
            title="[bold cyan]Todo App[/bold cyan]",
            border_style="cyan"
        )
        self.console.print(welcome_panel)
        
        while True:
            self.show_menu()
            
            try:
                choice = Prompt.ask(
                    "[bold yellow]Select an option[/bold yellow]",
                    choices=["1", "2", "3", "4", "5"],
                    default="4"
                )
                
                if choice == "1":
                    self.handle_add_task()
                elif choice == "2":
                    self.handle_delete_task()
                elif choice == "3":
                    self.handle_toggle_task()
                elif choice == "4":
                    self.display_tasks()
                elif choice == "5":
                    self.handle_exit()
                    
            except KeyboardInterrupt:
                self.handle_exit()
            except Exception as e:
                self.console.print(f"[red]Error: {str(e)}[/red]")
    
    def handle_add_task(self):
        """Handle adding a new task."""
        with Progress(
            SpinnerColumn(spinner_name="clock"),
            *Progress.get_default_columns(),
            transient=True,
        ) as progress:
            task_id = progress.add_task("[cyan]Adding task...", total=None)
            
            description = Prompt.ask("[bold green]Enter task description[/bold green]")
            
            if description.strip():
                task = self.add_task(description.strip())
                time.sleep(0.5)  # Simulate processing
                progress.update(task_id, completed=True, description="[green]Task added successfully![/green]")
                self.console.print(f"[green]Task '{task.description}' added with ID {task.id}[/green]")
            else:
                self.console.print("[red]Task description cannot be empty![/red]")
    
    def handle_delete_task(self):
        """Handle deleting a task."""
        if not self.tasks:
            self.console.print(Panel("[bold yellow]No tasks to delete![/bold yellow]", title="Delete Task"))
            return
        
        self.display_tasks()
        
        try:
            task_id = int(Prompt.ask("[bold red]Enter task ID to delete[/bold red]"))
            
            with Progress(
                SpinnerColumn(spinner_name="clock"),
                *Progress.get_default_columns(),
                transient=True,
            ) as progress:
                task_id_progress = progress.add_task("[red]Deleting task...", total=None)
                
                if self.delete_task(task_id):
                    time.sleep(0.5)  # Simulate processing
                    progress.update(task_id_progress, completed=True, description="[green]Task deleted successfully![/green]")
                    self.console.print(f"[green]Task with ID {task_id} deleted![/green]")
                else:
                    progress.update(task_id_progress, completed=True, description="[red]Task not found![/red]")
                    self.console.print(f"[red]Task with ID {task_id} not found![/red]")
        except ValueError:
            self.console.print("[red]Please enter a valid task ID![/red]")
    
    def handle_toggle_task(self):
        """Handle toggling task completion status."""
        if not self.tasks:
            self.console.print(Panel("[bold yellow]No tasks to mark![/bold yellow]", title="Mark Task"))
            return
        
        self.display_tasks()
        
        try:
            task_id = int(Prompt.ask("[bold blue]Enter task ID to mark as done/undone[/bold blue]"))
            task = self.get_task(task_id)
            
            if task:
                with Progress(
                    SpinnerColumn(spinner_name="clock"),
                    *Progress.get_default_columns(),
                    transient=True,
                ) as progress:
                    task_id_progress = progress.add_task("[blue]Updating task...", total=None)
                    
                    task.toggle_status()
                    time.sleep(0.5)  # Simulate processing
                    progress.update(task_id_progress, completed=True, description="[green]Task updated successfully![/green]")
                    
                    status = "completed" if task.completed else "pending"
                    self.console.print(f"[green]Task '{task.description}' marked as {status}![/green]")
            else:
                self.console.print(f"[red]Task with ID {task_id} not found![/red]")
        except ValueError:
            self.console.print("[red]Please enter a valid task ID![/red]")
    
    def handle_exit(self):
        """Handle exiting the application."""
        goodbye_panel = Panel(
            "[bold magenta]Thanks for using the Colorful Todo App![/bold magenta]\n"
            "[italic]See you next time![/italic]",
            title="[bold cyan]Goodbye![/bold cyan]",
            border_style="cyan"
        )
        self.console.print(goodbye_panel)
        sys.exit(0)


if __name__ == "__main__":
    app = TodoApp()
    app.run()