"""
Integration test for invalid task ID handling.
"""
import pytest
from src.services.task_service import TaskService
from src.lib.storage import InMemoryStorage
from src.models.task import TodoTask
from src.exceptions import TaskNotFoundError, EmptyTaskListError


class TestInvalidTaskIdHandling:
    """Integration tests for handling invalid task IDs."""
    
    def setup_method(self):
        """Set up a fresh storage and service for each test."""
        self.storage = InMemoryStorage()
        self.service = TaskService(self.storage)
    
    def test_toggle_nonexistent_task_id(self):
        """Test toggling a task with a non-existent ID."""
        # Try to toggle a task that doesn't exist
        with pytest.raises(TaskNotFoundError) as exc_info:
            self.service.toggle_task_status("nonexistent_id")
        
        # Verify the error message
        assert "nonexistent_id" in str(exc_info.value)
    
    def test_toggle_with_empty_task_list(self):
        """Test toggling when the task list is empty."""
        # Verify the list is empty
        assert self.storage.get_all_tasks() == []
        
        # Try to toggle a task when there are no tasks
        with pytest.raises(TaskNotFoundError) as exc_info:
            self.service.toggle_task_status("any_id")
        
        # The error should be TaskNotFoundError, not EmptyTaskListError
        # because we're looking for a specific task that doesn't exist
        assert "any_id" in str(exc_info.value)
    
    def test_toggle_with_malformed_task_id(self):
        """Test toggling with a malformed task ID."""
        # Add a valid task first
        valid_task = TodoTask("valid-id", "Test task")
        self.storage.add_task(valid_task)
        
        # Try to toggle with an empty string as ID
        with pytest.raises(TaskNotFoundError) as exc_info:
            self.service.toggle_task_status("")
        
        # The service's validation should catch this and raise TaskNotFoundError
        assert "" in str(exc_info.value)
    
    def test_toggle_with_whitespace_task_id(self):
        """Test toggling with a whitespace-only task ID."""
        # Add a valid task first
        valid_task = TodoTask("valid-id", "Test task")
        self.storage.add_task(valid_task)
        
        # Try to toggle with a whitespace-only ID
        with pytest.raises(TaskNotFoundError) as exc_info:
            self.service.toggle_task_status("   ")
        
        # The service should treat this as a non-existent task
        assert "   " in str(exc_info.value)
    
    def test_service_validation_methods(self):
        """Test the validation methods in the service."""
        # Test validate_task_id method
        assert self.service.validate_task_id("valid-id") is True
        assert self.service.validate_task_id("") is False
        assert self.service.validate_task_id("   ") is False
        assert self.service.validate_task_id(None) is False
        
        # Test check_empty_list method
        assert self.service.check_empty_list() is True  # Initially empty
        
        # Add a task
        task = TodoTask("test-id", "Test task")
        self.storage.add_task(task)
        
        assert self.service.check_empty_list() is False  # No longer empty