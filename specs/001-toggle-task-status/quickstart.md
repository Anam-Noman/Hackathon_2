# Quickstart: Toggle Task Status Feature

## Overview
This document provides a quick guide to implementing the toggle task status feature for the CLI todo application.

## Implementation Steps

### 1. Update Task Model
- Modify the TodoTask class to include a `toggle_status()` method
- Ensure the method switches the status between "complete" and "incomplete"
- Preserve all other attributes during the toggle operation

### 2. Implement Task Service
- Create a method in the task service to handle the toggle operation
- Validate that the task ID exists before attempting to toggle
- Return appropriate success/error responses

### 3. Add CLI Command
- Implement the `todo toggle <task-id>` command using argparse
- Connect the CLI command to the task service toggle method
- Format appropriate success and error messages for the user

### 4. Update In-Memory Storage
- Ensure the storage mechanism supports O(1) lookup by task ID
- Verify that the toggle operation updates the task in the storage

## Testing
- Test successful toggling of incomplete tasks to complete
- Test successful toggling of complete tasks to incomplete
- Test error handling for non-existent task IDs
- Test error handling for invalid task IDs
- Test error handling when toggling from an empty task list

## Validation Criteria
- The toggle operation completes in under 2 seconds
- All task attributes except status remain unchanged after toggle
- Appropriate error messages are returned for invalid inputs
- The task status is accurately reflected in the in-memory list after toggling