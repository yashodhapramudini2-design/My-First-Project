---
title: "NT-04a — Search, filter, and order tasks"
type: feature
ticket: ""
created: "2026-12-04"
status: built
baseline_revision: "223fca824f8daba75000ec4aad88da91f96eb3fd"
route: full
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

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Users with many saved tasks cannot quickly find a title or narrow their list by course and completion state.

**Approach:** Add title search and course/status filters to the existing task list, and order pending tasks by due date while retaining tasks without a due date.

**Success signal:** A signed-in user can combine these controls to see matching tasks from their own account, with dated pending tasks before undated ones.

## Boundaries & Constraints

**Always:** Require sign-in and start every query from tasks owned by the current user. Use GET controls so searches and filters are bookmarkable and do not mutate tasks. Preserve the existing Pending and Completed sections and all create, edit, delete, and completion behavior.

**Never:** Implement NT-04b priority, search task descriptions, order by optional due time, change task schema, or work on any other story.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|----------------------------|----------------|
| Search | Signed-in user submits a title term | Matching own tasks remain in their status section | A no-match result shows an empty state and keeps the entered term |
| Filter | User selects a course and/or status | Results satisfy all selected filters | Invalid or stale filter values show a field error and no task results |
| Ordering | Pending tasks include dated and undated records | Due dates sort ascending; undated tasks remain after dated tasks | No task is dropped because its date is null |
| Privacy | Another account has matching title/course values | Only the signed-in user's tasks and course options are exposed | No cross-account task or course data is returned |

</frozen-after-approval>

## Code Map

- `docs/stories.md` -- NT-04a acceptance criteria; title-only search, course/completion filters, active-task ordering, and privacy.
- `docs/backlog.md` -- NT-04 parent status; record NT-04a only and leave NT-04b pending.
- `docs/testing.md` -- AT-05 and task privacy checks; update results only after verification.
- `src/tasks/models.py` -- `Task` already has `owner`, `course`, `due_date`, and `is_completed`; no schema change is indicated.
- `src/tasks/forms.py` -- `TaskForm` is for writes; add a separate GET filter form without changing create/edit fields.
- `src/tasks/views.py` -- `task_list` already scopes by owner and splits Pending/Completed; apply validated filters to that owner-scoped queryset and order only pending tasks by date, nulls last.
- `src/tasks/templates/tasks/task_list.html` -- add a GET search/filter form and preserve the two task sections, actions, and empty states.
- `src/static/css/app.css` -- style filter controls to match existing fields and keep the list usable at mobile widths.
- `tests/test_tasks.py` -- extend existing two-user test-client coverage for search, filters, ordering, and privacy.

## Tasks & Acceptance

**Execution:**
- [x] `src/tasks/forms.py` -- add a filter form for title, an owner-derived course choice, and All/Pending/Completed status; keep invalid choices explicit.
- [x] `src/tasks/views.py` -- apply valid filters after owner scoping; split the filtered queryset into the existing sections; sort pending tasks by ascending due date with nulls last.
- [x] `src/tasks/templates/tasks/task_list.html`, `src/static/css/app.css` -- render a GET form with retained values, show only the requested status section when selected, and provide clear no-match feedback.
- [x] `tests/test_tasks.py` -- cover each filter, combined filters, empty results, date ordering including undated tasks, anonymous access, and cross-account isolation of results and course choices.
- [x] `docs/stories.md`, `docs/backlog.md`, `docs/testing.md` -- record NT-04a completion and verified outcomes only.

**Acceptance Criteria:**
- Given a signed-in user with matching and non-matching titles, when they search, then only their matching tasks appear.
- Given a signed-in user with tasks in different courses and statuses, when they apply one or both filters, then only tasks satisfying the selected filters appear.
- Given pending tasks with different due dates and tasks without due dates, when the list is shown, then dated pending tasks are ordered nearest first and undated tasks remain available after them.
- Given another account has matching tasks, when a user searches, filters, or inspects course options, then no other account's task data is exposed.

## Implementation Notes

Added a separate `TaskFilterForm` with owner-derived course choices and GET status/search fields. The task list now filters the authenticated user's queryset, orders pending tasks by due date with nulls last, and retains the existing separate sections and task actions. Responsive filter styles place the actions on a full grid row; diff inspection caught and corrected an initial implicit-grid-column issue.

Django system checks and migration consistency passed; all 29 task tests and 42 project tests passed. The tests cover the search, filter, ordering, empty-result, invalid-filter, and cross-account matrix cases. Browser and responsive-width checks remain pending: the shared browser page redirected to login on reload, and no credentials were used. Quick review found no significant issues.

## Plan Change Log

## Review Triage Log

## Design Notes

Use query parameters `q`, `course`, and `status`. The course select contains distinct non-empty course values from the current user's tasks, with “All courses” as its default. Search matches title case-insensitively; course and status filters combine with it. Status values are All, Pending, and Completed; All keeps both sections visible, while a selected status shows that section only. Order pending tasks by date only, with null dates last; leave completed-task ordering and due-time display unchanged.

## Verification

**Commands:**
- `cd src && ../.venv314/bin/python manage.py check` -- expected: no Django configuration issues.
- `cd src && ../.venv314/bin/python manage.py makemigrations --check --dry-run` -- expected: no ungenerated model changes.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests.test_tasks` -- expected: focused task tests pass.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests` -- expected: the full account/task/note suite passes.

**Manual checks:**
- Search and combine course/status filters in the browser; verify selected values persist after submission and empty results are clear.
- Check filter controls and results at desktop, tablet, and mobile widths.
