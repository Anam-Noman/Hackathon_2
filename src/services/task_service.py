"""
Business logic for task operations.
"""
from typing import List, Optional
from ..models.task import TodoTask
from ..lib.storage import InMemoryStorage
from ..lib.short_id_storage import ShortIdStorage
from ..exceptions import (
    TaskNotFoundError, 
    EmptyTaskListError, 
    InvalidTaskIdError,
    TaskValidationError
)


from typing import Union

class TaskService:
    """
    Service class that handles business logic for task operations.
    """

    def __init__(self, storage: Union[InMemoryStorage, ShortIdStorage]):
        """
        Initialize the TaskService with a storage instance.

        Args:
            storage: An instance of a storage class implementing the storage interface
        """
        self.storage = storage
    
    def add_task(self, title: str, description: Optional[str] = None) -> TodoTask:
        """
        Add a new task with a unique ID.

        Args:
            title: Title of the task
            description: Optional description of the task

        Returns:
            The created TodoTask instance
        """
        # Create a task without an ID initially
        task = TodoTask("", title, description)
        # The storage will assign an appropriate ID
        self.storage.add_task(task)
        return task
    
    def list_tasks(self) -> List[TodoTask]:
        """
        List all tasks.
        
        Returns:
            A list of all TodoTask instances
        """
        return self.storage.get_all_tasks()
    
    def get_task(self, task_id: str) -> Optional[TodoTask]:
        """
        Get a task by its ID.
        
        Args:
            task_id: ID of the task to retrieve
            
        Returns:
            The TodoTask instance if found, None otherwise
        """
        return self.storage.get_task(task_id)
    
    def update_task(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> TodoTask:
        """
        Update an existing task.
        
        Args:
            task_id: ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)
            
        Returns:
            The updated TodoTask instance
        """
        task = self.storage.get_task(task_id)
        if not task:
            raise TaskNotFoundError(task_id)
        
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        
        self.storage.update_task(task)
        return task
    
    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: ID of the task to delete
            
        Returns:
            True if the task was successfully deleted, False otherwise
        """
        return self.storage.delete_task(task_id)
    
    def toggle_task_status(self, task_id: str) -> TodoTask:
        """
        Toggle the completion status of a task.
        
        Args:
            task_id: ID of the task to toggle
            
        Returns:
            The updated TodoTask instance with toggled status
        """
        # Check if the task exists
        task = self.storage.get_task(task_id)
        if not task:
            raise TaskNotFoundError(task_id)
        
        # Toggle the status
        new_status = task.toggle_status()
        
        # Update the task in storage
        self.storage.update_task(task)
        
        return task
    
    def validate_task_id(self, task_id: str) -> bool:
        """
        Validate that a task ID is properly formatted.
        
        Args:
            task_id: The task ID to validate
            
        Returns:
            True if the task ID is valid, False otherwise
        """
        if not task_id or not isinstance(task_id, str) or len(task_id.strip()) == 0:
            return False
        return True
    
    def check_empty_list(self) -> bool:
        """
        Check if the task list is empty.
        
        Returns:
            True if the task list is empty, False otherwise
        """
        return len(self.storage.get_all_tasks()) == 0