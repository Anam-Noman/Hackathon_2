---
id: 4
title: Toggle Task Status Tasks
stage: tasks
date: 2025-12-30
surface: agent
model: Qwen
feature: toggle-task-status
branch: 001-toggle-task-status
user: user
command: /sp.tasks
labels: [tasks,todo-app,cli,python]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-toggle-task-status/tasks.md
tests:
 - null
---

## Prompt

/sp.tasks

## Response snapshot

# Tasks: Toggle Task Status

**Input**: Design documents from `/specs/001-toggle-task-status/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize Python 3.13+ project with basic dependencies
- [ ] T003 [P] Configure pytest for testing framework

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Setup in-memory storage implementation in src/lib/storage.py
- [ ] T005 [P] Create TodoTask model in src/models/task.py with all required attributes
- [ ] T006 [P] Create CLI argument parser structure in src/cli/main.py
- [ ] T007 Create base exception classes for task operations in src/exceptions.py
- [ ] T008 Setup basic application entry point in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Toggle Task Completion Status (Priority: P1) 🎯 MVP

**Goal**: Implement the core functionality to toggle task status between complete/incomplete using the CLI command

**Independent Test**: Feature can be tested by running the CLI command to toggle a task's status with a valid ID, then verifying that the task's status in the list has been updated and a confirmation message is returned.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Contract test for toggle command in tests/contract/test_toggle_command.py
- [ ] T010 [P] [US1] Unit test for TodoTask.toggle_status() method in tests/unit/test_task.py

### Implementation for User Story 1

- [ ] T011 [P] [US1] Create TaskService with toggle functionality in src/services/task_service.py
- [ ] T012 [US1] Implement toggle_status method in TodoTask model in src/models/task.py
- [ ] T013 [US1] Add CLI command handler for 'toggle' in src/cli/main.py
- [ ] T014 [US1] Implement validation logic for task ID existence in src/services/task_service.py
- [ ] T015 [US1] Add success message formatting for toggle operation in src/cli/main.py
- [ ] T016 [US1] Connect CLI toggle command to TaskService in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Handle Invalid Task IDs (Priority: P2)

**Goal**: Implement proper error handling when toggling tasks with invalid IDs

**Independent Test**: Feature can be tested by attempting to toggle the status of tasks with various invalid IDs (non-existent IDs, malformed IDs, etc.) and verifying that appropriate error messages are returned without crashing the application.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T017 [P] [US2] Integration test for invalid task ID handling in tests/integration/test_error_handling.py

### Implementation for User Story 2

- [ ] T018 [P] [US2] Create specific exception classes for invalid task scenarios in src/exceptions.py
- [ ] T019 [US2] Implement error handling for non-existent task IDs in src/services/task_service.py
- [ ] T020 [US2] Implement error handling for malformed task IDs in src/services/task_service.py
- [ ] T021 [US2] Add error message formatting for invalid ID scenarios in src/cli/main.py
- [ ] T022 [US2] Implement empty list validation in src/services/task_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T023 [P] Documentation updates in docs/
- [ ] T024 Code cleanup and refactoring
- [ ] T025 Performance optimization across all stories
- [ ] T026 [P] Additional unit tests (if requested) in tests/unit/
- [ ] T027 Security hardening
- [ ] T028 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for toggle command in tests/contract/test_toggle_command.py"
Task: "Unit test for TodoTask.toggle_status() method in tests/unit/test_task.py"

# Launch all models for User Story 1 together:
Task: "Create TaskService with toggle functionality in src/services/task_service.py"
Task: "Implement toggle_status method in TodoTask model in src/models/task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

## Outcome

- ✅ Impact: Created comprehensive task breakdown for toggle task status feature
- 🧪 Tests: N/A
- 📁 Files: specs/001-toggle-task-status/tasks.md
- 🔁 Next prompts: Start the implementation in phases
- 🧠 Reflection: Tasks organized by user stories with proper dependencies and parallelization opportunities

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
- Follow-up: Proceed to implementation phase