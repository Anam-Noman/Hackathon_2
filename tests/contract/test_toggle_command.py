"""
Contract test for toggle command.
"""
import pytest
import sys
from io import StringIO
from unittest.mock import patch, MagicMock
from src.cli.main import handle_toggle
from src.services.task_service import TaskService
from src.exceptions import TaskNotFoundError


class TestToggleCommandContract:
    """Contract tests for the toggle command."""
    
    def test_toggle_command_valid_task_id(self):
        """Test that toggle command works with a valid task ID."""
        # Mock the service to return a task
        mock_service = MagicMock(spec=TaskService)
        mock_task = MagicMock()
        mock_task.id = "123"
        mock_task.status = "complete"
        mock_service.toggle_task_status.return_value = mock_task
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            result = handle_toggle(mock_service, type('Args', (), {'task_id': '123'})())
            
            # Restore stdout
            sys.stdout = sys.__stdout__
            
            # Verify the service method was called with correct arguments
            mock_service.toggle_task_status.assert_called_once_with('123')
            
            # Verify the output
            output = captured_output.getvalue().strip()
            assert output == "Task 123 marked as complete"
            
            # Verify return code is 0 (success)
            assert result == 0
            
        finally:
            # Ensure stdout is restored even if test fails
            sys.stdout = sys.__stdout__
    
    def test_toggle_command_invalid_task_id(self):
        """Test that toggle command handles invalid task ID gracefully."""
        # Mock the service to raise an exception
        mock_service = MagicMock(spec=TaskService)
        mock_service.toggle_task_status.side_effect = TaskNotFoundError('invalid_id')
        
        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output
        
        try:
            result = handle_toggle(mock_service, type('Args', (), {'task_id': 'invalid_id'})())
            
            # Restore stderr
            sys.stderr = sys.__stderr__
            
            # Verify the service method was called with correct arguments
            mock_service.toggle_task_status.assert_called_once_with('invalid_id')
            
            # Verify return code is 1 (error)
            assert result == 1
            
        finally:
            # Ensure stderr is restored even if test fails
            sys.stderr = sys.__stderr__
    
    def test_toggle_command_empty_task_id(self):
        """Test that toggle command handles empty task ID."""
        # Mock the service to raise an exception for validation
        mock_service = MagicMock(spec=TaskService)
        mock_service.toggle_task_status.side_effect = ValueError("Task ID must be a non-empty string")
        
        # Capture stderr
        captured_output = StringIO()
        sys.stderr = captured_output
        
        try:
            result = handle_toggle(mock_service, type('Args', (), {'task_id': ''})())
            
            # Restore stderr
            sys.stderr = sys.__stderr__
            
            # Verify the service method was called with correct arguments
            mock_service.toggle_task_status.assert_called_once_with('')
            
            # Verify return code is 1 (error)
            assert result == 1
            
        finally:
            # Ensure stderr is restored even if test fails
            sys.stderr = sys.__stderr__