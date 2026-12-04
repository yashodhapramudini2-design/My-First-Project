---
title: "NT-03 — Complete and review tasks"
type: feature
ticket: ""
created: "2026-12-04"
status: built
baseline_revision: "844668eaebb6d349020bdf9df2081b7301abf2c5"
route: full
route_source: pinned
risk: medium
review: quick
review_source: pinned
lenses_ran: [quick]
review_loop_iteration: 0
context:
  - docs/architecture.md
  - docs/stories.md
  - docs/testing.md
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Users can create and view tasks, but cannot distinguish unfinished tasks from work they have completed.

**Approach:** Add persisted completion state, an owner-protected POST action to complete a task, and separate Pending and Completed sections on the existing task list.

**Success signal:** A user's completed task leaves Pending, appears in Completed, and remains completed after refresh and application restart; another user cannot complete it.

## Boundaries & Constraints

**Always:** Keep task ownership enforced by the authenticated user and persist completion state in SQLite. New tasks default to pending. Use a CSRF-protected POST action and keep the existing task-list route and create flow.

**Never:** Change the custom user model or registration/login behavior. Add an uncomplete/toggle action, edit/delete, search/filter/order, or priority behavior (NT-02b and NT-04).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Complete own task | Signed-in owner submits the completion POST | Task moves from Pending to Completed and remains stored as completed | Redirect to the task list |
| Complete another user's task | Signed-in non-owner submits the task ID | No state change and no task details disclosed | Return 404 |
| Wrong method | Signed-in user sends GET to completion route | No state change | Return 405 |

</frozen-after-approval>

## Code Map

- `docs/stories.md` -- NT-03 acceptance criteria; NT-04a depends on completion status for filtering.
- `docs/backlog.md` -- NT-03 parent story status and later task work.
- `docs/testing.md` -- AT-04 covers completion; AT-09 additionally includes notes and restart checks.
- `src/tasks/models.py` -- `Task` currently has owner and optional details but no completion field.
- `src/tasks/views.py` -- `task_list` filters by owner; reuse `login_required` and add a separate owner-scoped completion action.
- `src/tasks/urls.py` -- task list/create routes; add the completion route here.
- `src/tasks/templates/tasks/task_list.html`, `src/static/css/app.css` -- currently renders one task list; split it into Pending and Completed, show a completion form only for pending tasks, and preserve task-title styling.
- `tests/test_tasks.py` -- existing Django test-client coverage for login, owner isolation, creation, and task-list rendering.

## Tasks & Acceptance

**Execution:**
- [x] `src/tasks/models.py`, generated `src/tasks/migrations/0002_task_is_completed.py` -- add `is_completed` with a false default so existing tasks remain pending; generate and apply the migration.
- [x] `src/tasks/views.py`, `src/tasks/urls.py` -- add a login-protected POST-only completion action that looks up by task ID and owner, sets completion true, and redirects to the task list.
- [x] `src/tasks/views.py`, `src/tasks/templates/tasks/task_list.html`, `src/static/css/app.css` -- provide owner-filtered pending/completed collections, render separate sections with a CSRF-protected action on pending tasks only, and preserve task-title styling.
- [x] `tests/test_tasks.py` -- test completion, list transition, persisted status after a fresh list request, owner isolation, anonymous access, rejection of GET, and CSRF enforcement.
- [x] `docs/stories.md`, `docs/backlog.md`, `docs/testing.md` -- record completion after verified tests and persistence checks.

**Acceptance Criteria:**
- Given a signed-in owner has a pending task, when they complete it, then it no longer appears in Pending and appears in Completed.
- Given a completed task, when the owner refreshes the task list, then its completion state remains saved in SQLite and it remains in Completed.
- Given a completed task, when the application restarts and the owner signs in again, then the task remains in Completed.
- Given a task belongs to another account, when a user attempts to complete it, then the request does not change or disclose that task.

## Implementation Notes

- Django system checks, migration consistency, migration application, and all 17 account/task tests passed with `.venv314`.
- A completed task remained visible in Completed after a second Django process reopened the same temporary SQLite database.

## Plan Change Log

- 2026-12-04: Implemented NT-03 and verified completion persistence across a fresh process; marked the plan built.

## Review Triage Log

- Quick review found test gaps around mixed pending/completed lists and CSRF enforcement; both are covered. Updated the task-title CSS selector to match the new heading level. No open review findings.

## Design Notes

Use one Boolean field rather than a status choice set: NT-03 only requires pending versus completed. Keep `TaskForm` unchanged so users cannot set completion during creation; the dedicated POST view owns the state transition. Repeated completion POSTs may safely leave the task completed.

## Verification

**Commands:**
- `cd src && ../.venv314/bin/python manage.py check` -- expected: no Django configuration issues.
- `cd src && ../.venv314/bin/python manage.py makemigrations --check --dry-run` -- expected: no ungenerated model changes.
- `cd src && ../.venv314/bin/python manage.py migrate --noinput` -- expected: completion migration applies.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests` -- expected: account and task completion tests pass.

**Persistence and authorization acceptance checks:**
- Completed a task in one Django process and confirmed it remained in Completed after a second process reopened the same temporary SQLite database.
- Cross-account completion returned 404 and left the task unchanged in automated tests; no separate browser check was run.
