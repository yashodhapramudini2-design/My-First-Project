---
title: "NT-05a — Create and view study notes"
type: feature
ticket: ""
created: "2026-12-04"
status: built
baseline_revision: "3f6dbebd90f1d3de51a3adb386e5eb5b157e9a35"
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

**Problem:** Signed-in users cannot save and browse study notes organized by course and tags.

**Approach:** Add an owner-scoped notes app with SQLite persistence, a note creation form, and an owner-filtered notes list. Notes have required titles and content, optional course, and optional tags.

**Success signal:** A signed-in user can create a note, see its details and tags in their list after reload and application restart, and cannot see another account's notes or tags.

## Boundaries & Constraints

**Always:** Use the existing Django project, SQLite database, authenticated custom user model, server-rendered templates, and responsive English UI. Scope note and tag reads/writes to the authenticated owner. Assign note/tag ownership from the request, not form input.

**Never:** Implement editing/deletion (NT-05b), note search/filter (NT-06), or change account/task behavior.

**Approved decisions:** Tags are optional. Use reusable owner-scoped `Tag` records and a many-to-many relation to notes; accept comma-separated tag names and trim/discard empty entries.

</frozen-after-approval>

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Create a note | Signed-in owner submits title, content, and optional course/tags | Note and owner-scoped tags are stored in SQLite; redirect to notes list | Render form errors if invalid |
| Missing required data | Signed-in owner omits title or content | No note is stored | Show field validation errors |
| Private notes list | Another account has saved notes | Current owner sees only their notes and tags | Anonymous users redirect to login |
| Saved note after restart | Note exists in the same SQLite database | Owner's note remains in the list after application restart | Do not use browser-only storage |

## Code Map

- `docs/stories.md` -- NT-05a acceptance criteria and approved optional-tag decision.
- `docs/backlog.md` -- NT-05 parent story status.
- `docs/architecture.md` -- notes boundary and tag ownership/storage decision.
- `docs/testing.md` -- note form, privacy, and SQLite restart acceptance evidence.
- `src/config/settings.py`, `src/config/urls.py` -- register the notes app and expose `/notes/`.
- `src/tasks/` and `src/tasks/templates/tasks/` -- existing owner-scoped Django patterns to follow.
- `src/templates/base.html`, `src/static/css/app.css` -- shared navigation and responsive styles.
- `tests/test_tasks.py` -- existing Django test-client patterns for authentication and privacy.

## Tasks & Acceptance

**Execution:**
- [x] Create and register `src/notes/` with `Note`, owner-scoped `Tag`, and the generated initial migration.
- [x] Add a `NoteForm` that validates title/content and accepts optional course and comma-separated tags; never accept owner identity from submitted data.
- [x] Add login-protected create/list views and `/notes/` routes; scope notes and tags to `request.user`.
- [x] Add note list/form templates, Notes navigation, and responsive styling.
- [x] Add `tests/test_notes.py` for required fields, optional data/tags, create/list behavior, ownership, anonymous access, and persistence.
- [x] Update story/backlog/architecture/testing documentation only with verified implementation and test results.

**Acceptance Criteria:**
- Given a signed-in user, when they create a note with a title and content plus optional course/tags, then the note is stored in SQLite.
- Given saved notes, when the owner opens the notes list, then all and only their notes and associated tags are displayed.
- Given two accounts with different notes, when either opens the notes list, then only that account's notes appear.
- Given saved notes, when the application restarts against the same SQLite file, then the signed-in owner's notes remain available.

## Implementation Notes

- Django system checks, migration consistency, migration application, and all 24 account/task/note tests passed with `.venv314`.
- A note and its owner-scoped tags remained visible after a second Django process reopened the same temporary SQLite database.

## Plan Change Log

- 2026-12-04: Implemented NT-05a notes app, migration, owner-scoped tags, protected create/list routes, templates, styles, tests, and verified documentation updates.

## Review Triage Log

- Quick review removed unused generated app placeholders and corrected the story status placement. No open review findings.

## Design Notes

Use an owner foreign key on both notes and tags; constrain tag names per owner and connect notes to tags with a many-to-many relation. Parse comma-separated tag input, trimming whitespace and ignoring empty entries. Keep edit/delete and search/filter out of this slice.

## Verification

**Commands:**
- `cd src && ../.venv314/bin/python manage.py check`
- `cd src && ../.venv314/bin/python manage.py makemigrations --check --dry-run`
- `cd src && ../.venv314/bin/python manage.py migrate --noinput`
- `cd src && PYTHONPATH=.. ../.venv314/bin/python manage.py test tests`

**Persistence and privacy checks:**
- A note and its tags remained visible after a fresh Django process reopened the same temporary SQLite database.
- Two-account tests confirm notes and tags are owner-isolated; creating a same-named tag does not attach another owner's tag record.
- Browser layout and interaction checks were not run.
