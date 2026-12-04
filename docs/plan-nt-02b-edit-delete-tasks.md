---
title: "NT-02b — Edit and delete personal tasks"
type: feature
ticket: ""
created: "2026-12-04"
status: built
baseline_revision: "5264b901002a75ee85c5a4497ebc94de27ea2d3b"
route: oneshot
route_source: pinned
risk: medium
review: "quick"
review_source: "pinned"
lenses_ran: ["quick"]
review_loop_iteration: 0
context:
  - docs/stories.md
  - docs/backlog.md
  - docs/architecture.md
  - docs/testing.md
---

## Intent

**Problem:** Users can create and complete their tasks but cannot correct or remove tasks that are no longer accurate.

**Approach:** Add owner-scoped edit and confirmed delete flows, reusing the existing task form and preserving task ownership and completion state.

## Implementation Notes

One-shot route selected because the user approved the implementation plan before this build. The existing `TaskForm` already excludes owner and completion state, so this slice required no model or migration change. Added owner-scoped edit and confirmed delete views, list controls in both task sections, and focused tests. Django checks and migration consistency passed; all 22 task tests and 35 project tests passed. A fresh Django process verified edited and deleted records against the same temporary SQLite database.

## Verification

**Commands:**
- `cd src && ../.venv314/bin/python manage.py check` — expected: no Django configuration issues.
- `cd src && ../.venv314/bin/python manage.py makemigrations --check --dry-run` — expected: no ungenerated model changes.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests.test_tasks` — expected: all task tests pass, including edit/delete privacy and method checks.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests` — expected: all account, task, and notes tests pass.

**Manual checks:**
- Edit a task and delete another, reload the task list, and confirm the edit persists and the deleted task stays absent.
- Repeat against the same SQLite database after restarting the application.
