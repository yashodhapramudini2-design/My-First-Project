---
title: "NT-02a — Create and view assignments and daily tasks"
type: feature
ticket: ""
created: "2026-12-04"
status: built
baseline_revision: "53c7263a1ee37be41cfa05a343150ff37cc6d5ed"
route: full
route_source: auto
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

**Problem:** Signed-in users cannot yet save and view assignments or daily tasks, which are part of the university project's core MVP.

**Approach:** Add a Django tasks app that stores each task in SQLite under its owner, provides authenticated create/list pages, and displays optional course, due date, due time, and description.

**Success signal:** A signed-in user can create a task, see it in their list after reload and application restart, and cannot see another account's tasks.

## Boundaries & Constraints

**Always:** Use the existing Django project, SQLite database, configured custom user model, server-rendered templates, and responsive English UI. Require a title; treat course, due date, due time, and description as optional. Assign ownership from the authenticated request and scope every list query to that owner. Store course as text; do not compare or order tasks by due time.

**Never:** Change the custom user model or existing registration/login behavior. Implement NT-02b edit/delete, NT-03 completion, NT-04 search/filter/order or NT-04b priority. Do not add a separate course model or commit the local SQLite database.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Create a task | Authenticated user submits a title and optional details | Task is saved for that user and appears in their list | Redirect to the list after success |
| Missing title | Authenticated user submits an empty title | No task is saved; form is re-rendered | Show the title validation error |
| Private list | Another account has saved tasks | Current user's tasks only are rendered | Anonymous users are redirected to login |

</frozen-after-approval>

## Code Map

- `docs/stories.md` -- NT-02a acceptance criteria; NT-02b is a separate follow-up.
- `docs/backlog.md` -- parent NT-02 also includes later task work; keep its status partial until that scope is done.
- `docs/testing.md` -- AT-02 and AT-09/AT-10 acceptance checks; record only checks actually run.
- `src/config/settings.py` -- register the new app; configured custom user model and SQLite remain unchanged.
- `src/config/urls.py` -- current account/auth routes; include task URLs without changing them.
- `src/accounts/models.py` and `src/accounts/views.py` -- reuse the configured user relation and `login_required` view convention.
- `src/templates/base.html` and `src/static/css/app.css` -- shared navigation, styles, and mobile layout to extend.
- `tests/test_accounts.py` -- existing Django `TestCase` and test-client patterns; preserve account behavior.

## Tasks & Acceptance

**Execution:**
- [x] `src/tasks/__init__.py`, `src/tasks/apps.py`, `src/config/settings.py` -- create and register the tasks app.
- [x] `src/tasks/models.py`, `src/tasks/migrations/__init__.py`, generated `src/tasks/migrations/0001_initial.py` -- add a task with required title, optional course/date/time/description, and owner FK to `settings.AUTH_USER_MODEL`; create the schema with Django migrations.
- [x] `src/tasks/forms.py`, `src/tasks/views.py`, `src/tasks/urls.py`, `src/config/urls.py` -- validate create input, protect list/create views, set owner server-side, and expose list/create routes.
- [x] `src/tasks/templates/tasks/task_list.html`, `src/tasks/templates/tasks/task_form.html`, `src/templates/base.html`, `src/static/css/app.css` -- render task details, empty state, form errors, navigation, and responsive styling.
- [x] `tests/test_tasks.py` -- cover required/optional fields, create/list persistence, owner isolation, and anonymous redirects.
- [x] `docs/stories.md`, `docs/backlog.md`, `docs/testing.md` -- record NT-02a completion, keep parent NT-02 partial, and report only verified acceptance results.

**Acceptance Criteria:**
- Given a signed-in user submits a valid task, when it is saved, then it appears with its submitted details in that user's task list.
- Given a user creates a daily task without course or deadline details, when the form is submitted, then the task is accepted and displayed.
- Given two users with different tasks, when either opens the task list, then only that user's tasks appear.
- Given a signed-out visitor requests a task page, when the request is handled, then the visitor is redirected to login.
- Given a saved task, when the SQLite-backed application is restarted and its owner signs in, then the task remains in the list.
- Given task pages are viewed at desktop, tablet, and mobile widths, when the layout is checked, then English text and controls remain readable and usable without horizontal scrolling.

## Implementation Notes

- Django checks, migration verification, and all 11 account/task tests passed with `.venv314`.
- A task persisted in a temporary SQLite database across a Django server restart; task create/list pages were checked at desktop, tablet, and mobile widths without horizontal overflow.

## Plan Change Log

- 2026-12-04: Implemented NT-02a; marked the plan complete after Django checks, migration verification, and the account/task test suite passed.

## Review Triage Log

## Design Notes

Use a `ForeignKey` owner relation and explicit owner-filtered list query; never accept owner identity from form input. Keep the optional course as a plain string. Use a date field and a separate optional time field, with no due-date ordering in this story because that belongs to NT-04a.

## Verification

**Commands:**
- `cd src && ../.venv314/bin/python manage.py check` -- expected: no Django configuration issues.
- `cd src && ../.venv314/bin/python manage.py makemigrations --check --dry-run` -- expected: no ungenerated model changes.
- `cd src && ../.venv314/bin/python manage.py migrate --noinput` -- expected: the new task migration applies.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests` -- expected: all account and task tests pass.

**Manual checks:**
- Create a task, stop and restart the local server without deleting SQLite, sign in again, and confirm the task remains visible.
- Check task list and form at desktop, tablet, and mobile widths.
