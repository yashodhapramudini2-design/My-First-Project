---
title: "Django project configuration and user registration/login"
type: feature
ticket: ""
created: "2026-12-03"
status: built
baseline_revision: "3fb472c7dd26501b7c0a6695aa956c3c0b0476ef"
route: full
route_source: auto
risk: medium
review: quick
review_source: pinned
lenses_ran: [quick]
review_loop_iteration: 0
context:
  - docs/architecture.md
  - docs/backlog.md
  - docs/stories.md
  - docs/testing.md
  - docs/decisions.md
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The repository has no Django project or account code. Registration and login are the foundation for protecting users' future notes and tasks.

**Approach:** Configure a minimal Django 5.2.20 project using SQLite, then implement account registration, login, and the signed-in account view that displays the saved Student/Lecturer role. Add focused automated tests.

**Confirmed decisions:** Store the role in a custom Django user model based on `AbstractUser`; show it on a dedicated account page after login.

**Scope clarification:** Update the backlog and stories to make the university's add/list/complete/SQLite/restart baseline explicit as the next development stories after this account slice. Do not implement those task or note features now.

## Boundaries & Constraints

**Always:** Use the existing `.venv314` Python 3.14 environment and Django 5.2.20; use Django's authentication, sessions, forms, CSRF protection, ORM, and migrations; keep English pages responsive; store each account's selected role and display it after login; add tests for registration and login.

**Never:** Implement tasks, notes, search, priorities, tags, or unrelated features; store plaintext passwords; commit or push; include `.venv314` or `db.sqlite3` in source control; overwrite the university handout in `README.md`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Valid registration | New username, matching valid password entries, selected role | Account is saved with the selected role; password is hashed | No error |
| Invalid registration | Duplicate username, invalid password, or mismatched confirmation | No account is created; form is re-rendered with field errors | Explain validation errors without exposing sensitive data |
| Valid login | Existing username and correct password | Authenticated session starts and user reaches the account view | No error |
| Invalid login | Unknown username or incorrect password | No authenticated session; login form remains available | Show a generic credential error |
| Protected account view | Signed-out visitor requests it | Redirect to login; after login, show the signed-in user's saved role | Do not reveal account information |

</frozen-after-approval>

## Code Map

- `src/.gitkeep` -- only current application placeholder; replace with the Django project files required by this slice.
- `tests/.gitkeep` -- only current test placeholder; replace with focused account tests.
- `README.md` -- university handout; preserve it.
- `docs/architecture.md` -- specifies the `config` and `accounts` boundaries, server-rendered templates, SQLite, and local layout.
- `docs/stories.md` -- NT-01a and NT-01b define registration, role persistence, sign-in, and protected account view.
- `docs/testing.md` -- defines role persistence/display and signed-out access checks.
- No existing Django config, account implementation, migrations, requirements file, or test conventions exist.

## Tasks & Acceptance

**Execution:**
- [x] `requirements.txt` -- pin `Django==5.2.20` -- make the selected framework reproducible.
- [x] `src/manage.py`, `src/config/__init__.py`, `src/config/asgi.py`, `src/config/wsgi.py` -- create the Django project entry points using the `src/config/` settings module.
- [x] `src/config/settings.py`, `src/config/urls.py` -- configure the custom user model, SQLite, templates, static files, built-in session/auth/CSRF middleware, account routes, and login/logout redirects.
- [x] `src/accounts/__init__.py`, `src/accounts/apps.py`, `src/accounts/migrations/__init__.py`, `src/accounts/models.py` -- add the `AbstractUser` subclass and a constrained Student/Lecturer role field; register the app.
- [x] `src/accounts/forms.py`, `src/accounts/views.py`, `src/accounts/urls.py` -- implement role-aware registration and the authenticated account view; use Django's built-in login/logout views.
- [x] `src/templates/base.html`, `src/templates/registration/login.html`, `src/accounts/templates/accounts/register.html`, `src/accounts/templates/accounts/account.html`, `src/static/css/app.css` -- add shared responsive pages and clear form errors.
- [x] `tests/__init__.py`, `tests/test_accounts.py` -- test both role choices, invalid registration, hashed passwords, valid/invalid login, role display after reload and re-login, per-account role isolation, and anonymous redirects.
- [x] `src/accounts/migrations/0001_initial.py` -- generate the initial migration after configuring the custom user model; keep the generated local SQLite database out of Git.
- [x] `docs/backlog.md`, `docs/stories.md` -- clearly map the course's add/list/complete/SQLite/restart requirements to the next post-account stories; preserve the README and do not implement those features in this slice.

**Acceptance Criteria:**
- Given a new visitor, when they register with valid details and choose either role, then the account is saved with that role and a hashed password.
- Given invalid registration details, when submitted, then validation errors are shown and no account is created.
- Given valid credentials, when a user logs in, then they reach an authenticated account view showing their saved role.
- Given two accounts with different roles, when each signs in, reloads, and signs in again after logout, then each account view shows only that account's saved role.
- Given invalid credentials or a signed-out request to the account view, then authentication fails safely and private account information is not shown.
- Given a clean database, when migrations are applied and the focused test suite runs with the selected Python 3.14 environment, then the schema is current and all registration and login checks pass against Django's test database.
- Given the account pages at desktop, tablet, and mobile widths, when the UI is inspected, then the English text and controls remain readable and usable without horizontal scrolling.
- Given the planning documents, when the next development stories are reviewed, then they explicitly cover adding and listing all saved notes and tasks, task completion, SQLite persistence, and automatic loading after restart, with all such implementation excluded from this slice.

## Design Notes

Use Django's built-in password hashing and session handling rather than custom credential storage. The custom user model must be configured before any initial migration. Keep registration and login as ordinary server-rendered forms; use Django's CSRF protection for state-changing requests. The account page is the post-login destination and displays the saved role. No task or note models, task/note routes, or task/note templates are part of this slice.

## Implementation Notes

Management commands and tests were run from `src/` with the explicit `.venv314` interpreter. The local database already had all migrations applied; Django's test runner created and migrated its separate test database.

## Plan Change Log

## Review Triage Log

- **Quick finding — false:** The claimed ability to forge this app's authentication/session state with `SECRET_KEY` is disproved by the active `django.contrib.sessions.backends.db` backend, which stores sessions in the database rather than signing them with `SECRET_KEY`. The documented app is for local coursework, not public production use; revisit secret management and debug settings before any deployment.

## Verification

**Commands:**
- `cd src && ../.venv314/bin/python manage.py check` -- expected: no Django configuration issues.
- `cd src && ../.venv314/bin/python manage.py makemigrations --check --dry-run` -- expected: no ungenerated model changes.
- `cd src && ../.venv314/bin/python manage.py migrate --noinput` -- expected: all migrations apply to local SQLite.
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests` -- expected: all account registration and login tests pass.

**Manual checks:**
- Open registration, login, and account pages at desktop, tablet, and mobile widths; confirm English labels, readable controls, and no horizontal scrolling.
