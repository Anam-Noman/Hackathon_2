"""
File-based storage implementation for the todo application.
"""
import json
import os
from typing import Dict, Optional, List
from ..models.task import TodoTask


class FileStorage:
    """
    A file-based storage implementation that persists tasks to a JSON file.
    Key: Task ID (string)
    Value: TodoTask object
    """

    def __init__(self, file_path: str = "tasks.json"):
        self._file_path = file_path
        self._tasks: Dict[str, TodoTask] = self._load_tasks()

    def _load_tasks(self) -> Dict[str, TodoTask]:
        """Load tasks from the JSON file."""
        if os.path.exists(self._file_path):
            try:
                with open(self._file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    tasks = {}
                    for task_data in data:
                        task = TodoTask.from_dict(task_data)
                        tasks[task.id] = task
                    return tasks
            except (json.JSONDecodeError, KeyError):
                # If there's an error loading the file, return empty dict
                return {}
        return {}

    def _save_tasks(self) -> None:
        """Save tasks to the JSON file."""
        tasks_list = [task.to_dict() for task in self._tasks.values()]
        with open(self._file_path, 'w', encoding='utf-8') as f:
            json.dump(tasks_list, f, indent=2)

    def add_task(self, task: TodoTask) -> None:
        """Add a task to the storage."""
        self._tasks[task.id] = task
        self._save_tasks()

    def get_task(self, task_id: str) -> Optional[TodoTask]:
        """Get a task by its ID."""
        return self._tasks.get(task_id)

    def update_task(self, task: TodoTask) -> bool:
        """Update an existing task. Returns True if successful."""
        if task.id in self._tasks:
            self._tasks[task.id] = task
            self._save_tasks()
            return True
        return False

    def delete_task(self, task_id: str) -> bool:
        """Delete a task by its ID. Returns True if successful."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            self._save_tasks()
            return True
        return False

    def get_all_tasks(self) -> List[TodoTask]:
        """Get all tasks."""
        return list(self._tasks.values())

    def clear_all_tasks(self) -> None:
        """Clear all tasks from storage."""
        self._tasks.clear()
        self._save_tasks()

    def task_exists(self, task_id: str) -> bool:
        """Check if a task exists by its ID."""
        return task_id in self._tasks