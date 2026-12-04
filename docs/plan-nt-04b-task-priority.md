---
title: "Set and change task priority"
type: feature
ticket: ""
created: "2026-12-04"
status: built
baseline_revision: "3748ba357f465c4431a7c322d489191b53dbdd0c"
route: oneshot
route_source: auto
risk: medium
review: quick
review_source: pinned
lenses_ran: []
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Users cannot set or change task priority, so they cannot distinguish the work they want to focus on.

**Approach:** Add Low, Medium, and High task priorities. Default new and existing tasks to Medium, allow owners to set or change the value, and show it with the task.

</frozen-after-approval>

## Implementation Notes

One-shot route selected because the approved change is bounded to a single task-priority field, existing create/edit form flow, task list display, focused tests, and story documentation. Risk is medium because a faulty non-null migration could affect every saved task; the migration backfill test reduces that risk.

Implemented Low/Medium/High as `Task.Priority` choices with Medium as the model and form default. Empty priority submissions use Medium on create and preserve the current value on edit. The migration backfills existing tasks to Medium. The shared form and owner-scoped edit view were reused; priority is displayed in both task sections.

Added focused coverage for defaulting, changing and displaying priorities, invalid input, owner isolation, and migration backfill. Updated the NT-04b story, NT-04 backlog status, AT-06 verification evidence, architecture decision table, and project decision log.

Reviewed the complete feature diff directly; no actionable defects were found.

## Verification

**Commands:**
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests.test_tasks` -- expected: focused task tests pass.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests` -- expected: complete Django suite passes.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py check` -- expected: no system-check issues.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py makemigrations --check --dry-run` -- expected: no uncommitted model changes.

**Results (2026-12-04):**
- Focused task suite: 35 tests passed.
- Complete Django suite: 48 tests passed.
- Django system checks passed; migration consistency reported no changes.
- Existing-task migration test passed. A High-priority task persisted when a second Django process reopened a temporary SQLite database.

**Manual checks:**
- Browser interaction was not performed; the automated tests cover defaulting, display, owner-only changes, and fresh-request persistence.
