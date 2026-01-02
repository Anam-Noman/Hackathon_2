"""
In-memory storage implementation for the todo application.
"""
from typing import Dict, Optional, List
from ..models.task import TodoTask


class InMemoryStorage:
    """
    A simple in-memory storage implementation using a dictionary.
    Key: Task ID (string)
    Value: TodoTask object
    """
    
    def __init__(self):
        self._tasks: Dict[str, TodoTask] = {}
    
    def add_task(self, task: TodoTask) -> None:
        """Add a task to the storage."""
        self._tasks[task.id] = task
    
    def get_task(self, task_id: str) -> Optional[TodoTask]:
        """Get a task by its ID."""
        return self._tasks.get(task_id)
    
    def update_task(self, task: TodoTask) -> bool:
        """Update an existing task. Returns True if successful."""
        if task.id in self._tasks:
            self._tasks[task.id] = task
            return True
        return False
    
    def delete_task(self, task_id: str) -> bool:
        """Delete a task by its ID. Returns True if successful."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def get_all_tasks(self) -> List[TodoTask]:
        """Get all tasks."""
        return list(self._tasks.values())
    
    def clear_all_tasks(self) -> None:
        """Clear all tasks from storage."""
        self._tasks.clear()
    
    def task_exists(self, task_id: str) -> bool:
        """Check if a task exists by its ID."""
        return task_id in self._tasks