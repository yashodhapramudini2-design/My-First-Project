# Notes & Todos — Testing Plan

## Purpose and status

This plan turns the confirmed MVP in [backlog.md](./backlog.md) and the ten stories in [stories.md](./stories.md) into checks the individual developer can run while building and before submission. It follows the proposed structure in [architecture.md](./architecture.md).

**Status:** Implementation is in progress. Automated account, task, and notes tests have run; task create/list pages have also been checked in a browser. NT-02b edit/delete behavior has automated coverage and SQLite process-restart verification. Broader account and notes browser checks remain. Known bugs are not assessed yet. The project uses Django 5.2.20 and SQLite; update these examples if the stack changes.

## Test approach

- Add focused tests with each story and run them before opening its pull request.
- Use automated tests for Python behavior, forms, views, and data access. Use a separate test database so tests do not change a developer's saved data.
- Run the full automated suite and the acceptance checks before submission.
- Keep evidence in `tests/` and update this plan's result column when a test is run. Do not mark planned checks as passed.

If Django is adopted, use its built-in test runner and test client; do not add a separate test framework unless the project owner decides it is needed. The final test command should be documented in the project README once the app exists.

## 1. Unit testing

Test small pieces of Python behavior without opening a browser or relying on a running web server.

| What to test | Example checks | Related stories |
|---|---|---|
| Task and note forms | A task title and a note title/content are required; course and due details can be omitted for a daily task; optional note course and tags can be empty. Invalid input shows a useful validation error. | NT-02a — Create and view tasks; NT-05a — Create and view notes |
| Task status | Marking an active task complete changes its status; it is no longer treated as active. | NT-03 — Complete and review tasks |
| Task search and ordering | Title search and course/status filters return matching tasks; date-only due dates sort nearest first. | NT-04a — Search, filter, and order tasks |
| Note search | Searching matches note title and content; course and tag filters select the expected notes. | NT-06 — Search and filter notes |
| Priority values | Low, Medium, and High are accepted; Medium is selected by default and displayed consistently. | NT-04b — Set and change task priority |

Keep these tests fast and focused. Tests that need accounts and saved records belong in integration or privacy tests below.

## 2. Integration testing

Check that pages, authentication, forms, and database operations work together. With Django, use its test client and test database rather than a live local database.

- Register a Student account and a Lecturer account. For each, verify the stored role matches the registration choice, sign in, open the account view at the location selected by the project owner, confirm the displayed role, reload, and sign in again to confirm it remains correct.
- Create, list, edit, and delete a task through the application; confirm the saved values appear in the response.
- Mark a task complete and confirm it appears in the Completed section.
- Create, list, edit, and delete a note through the application.
- Search and filter saved tasks and notes, including empty-result cases.
- Run migrations against a clean test database and confirm the application can read and write its records.

For each changed story, run the focused tests first. Run the full suite before accepting the pull request.

## 3. User interface testing

Manually check the server-rendered pages in a browser at desktop, tablet, and mobile widths.

- Confirm navigation, labels, buttons, and validation messages are in English.
- Confirm task and note forms can be completed using the visible controls and that errors do not erase valid input.
- Check empty lists, populated lists, search results, no-match results, and the Completed section.
- Confirm task and note content remains readable without horizontal scrolling at desktop, tablet, and mobile widths.
- Check that students and lecturers can use the same MVP pages and workflows.

Use the automated test client for response and form checks; use a real browser for layout and interaction checks. No browser automation package is required for this MVP.

## 4. Database persistence testing

- Use the test database for automated persistence checks; do not point automated tests at the developer's local `db.sqlite3`.
- Create a task and a note, stop and restart the local application without deleting the database, then confirm both records still appear for their owner.
- Confirm edits, deletions, and task completion state remain correct after restart.
- Confirm a clean database can be created from the project's migrations.
- Keep the local SQLite file out of Git, as required by the architecture and course handout.

## 5. Account privacy testing

Use two test accounts, Account A and Account B, with different tasks and notes. Check privacy at every data boundary, not only by hiding links in the page.

- A signed-out visitor cannot open private task or note pages.
- Account A sees only Account A's tasks and notes in lists, search results, and filters; Account B sees only Account B's.
- If Account B requests a task or note belonging to Account A directly, the application does not reveal its content.
- Account B cannot edit, delete, complete, or change the priority of Account A's records.
- Repeat the checks after a reload and application restart.

Record a failing cross-account check as a release blocker; account privacy is a confirmed MVP requirement.

## 6. Acceptance tests

Run these end-to-end checks in the browser against the local app before submission. Use sample data only. **Result** stays “Not run” until the developer records the outcome.

| ID | Story coverage | Test case and steps | Expected result | Result |
|---|---|---|---|---|
| AT-01 | NT-01a — Register an account and choose a role; NT-01b — Sign in to a protected workspace | Register a Student account and a Lecturer account. For each, record the selected role, sign in, open the account view at the location selected by the project owner, and confirm the displayed role. Reload, sign out, sign in again, and check the display again. While signed out, try to open a private page. | Each account saves and displays its correct role after reload and a new sign-in; both roles use the same MVP workflows; the signed-out request asks the visitor to sign in. | Not run |
| AT-02 | NT-02a — Create and view assignments and daily tasks | As a signed-in user, add “Essay” with a course and due date, then add “Review flashcards” without course or due details. Open the task list. | Both tasks appear in one list with the entered details; the daily task is accepted without course or deadline details. | Automated and browser checks passed on temporary data |
| AT-03 | NT-02b — Edit and delete personal tasks | Edit the “Essay” title or due date, then delete “Review flashcards.” Reload the list. | The edited values appear; the deleted task is absent. | Automated tests and SQLite process-restart verification passed |
| AT-04 | NT-03 — Complete and review tasks | Mark “Essay” complete and open the Pending and Completed sections. | “Essay” leaves Pending and appears in Completed. | Automated Django checks and SQLite restart verification passed |
| AT-05 | NT-04a — Search, filter, and order tasks | At test time, create tasks with date-only due dates two and seven days from today, plus one with no due date. Search by title, filter by course and status, then view the active list. | Search and filters return matching tasks. The task due in two days appears before the one due in seven days; the task without a date remains available. | Automated: 30 task tests and 43 full-suite tests passed; five targeted NT-04a tests (included in the task suite) passed. Browser/responsive check pending. |
| AT-06 | NT-04b — Set and change task priority | Create a task without selecting a priority, then set it to Low and change it to High. Reload the page and restart the app. As another account, attempt to change the task's priority. | The task defaults to Medium; the owner's selected value is visible and remains saved; another account cannot change it. | Automated checks passed. Browser verified Low, Medium default, and High selection, plus persistence after app restart. Cross-account behavior is covered by automated tests; not manually rechecked. |
| AT-07 | NT-05a — Create and view study notes; NT-05b — Edit and delete personal notes | Create a note with a title, content, course, and two tags. Edit its content and tags, then delete it. | The note and its updates appear in the owner's notes list; after deletion it is absent. | Not run |
| AT-08 | NT-06 — Search and filter study notes | Create notes with different titles, content, courses, and tags. Search by a title word and a content word, then filter by course and tag. | Each search returns matching notes; each filter returns notes matching the selected course or tag. | Not run |
| AT-09 | NT-02a — Create and view tasks; NT-03 — Complete and review tasks; NT-05a — Create and view study notes | Save a task, mark it complete, and save a note. Stop and restart the application without deleting its database, then sign in again. | The task, its completion state, and the note are still present for that account. | Not run |
| AT-10 | NT-01 — Register and keep records private; NT-02a — Create and view tasks; NT-05a — Create and view study notes | Create separate records under Accounts A and B. Sign in as each account, search and filter, then try direct requests to the other account's records and attempt changes. | Each account sees and changes only its own records; the other account's record content is not disclosed or changed. | Not run |
| AT-11 | Shared English and responsive UI requirement | Open account, task, and note pages at desktop, tablet, and mobile widths; check forms, messages, lists, and navigation at each size. | Text and controls are English, usable at all three sizes, and readable without horizontal scrolling. | Not run |

### Verification recorded 2026-12-04

- NT-04a Django system checks and migration consistency passed; the 30-test task suite and 43-test full suite passed. A separate five-test focused run (tests included in the task suite) passed for title search, course-only filtering, combined title/course/status filtering, status-only filtering, and owner-specific course choices/results.
- Title search passed in `test_search_matches_title_case_insensitively_for_owner_only`. Course-only filtering passed in `test_course_filter_only_returns_selected_course`; course and status filtering together with title search passed in `test_course_and_status_filters_combine`. Status-only filtering passed in `test_completed_status_shows_only_completed_section`. Account isolation for both results and course choices passed in `test_course_choices_and_results_exclude_other_accounts`.
- Automated NT-04a coverage also checks no-match feedback, invalid course/status values, due-date ordering with undated tasks retained, and visibility of the selected status section. Manual browser and responsive-width checks remain pending; the shared browser redirected to login, so no UI result was recorded.
- NT-04b Django system checks and migration consistency passed; the 35-test task suite and 48-test full suite passed. Tests cover the Medium default when priority is omitted, owner priority changes, preservation of existing priority on an edit without a submitted value, invalid-value rejection, display in both task sections, and cross-account edit protection. A migration test confirms existing tasks are backfilled to Medium.
- Browser interaction verified that Low, Medium, and High can be selected; Medium is selected by default; and all three saved values remained visible after restarting Django. The server initially returned an error because migration `0003_task_priority` had not been applied; applying the migration to the local development database resolved it. The browser test tasks were deleted afterward. Cross-account protection remains covered by automated tests.
- A High-priority task remained High when a second Django process reopened the same temporary SQLite database; temporary data was removed afterward.
- NT-03 completion implementation passed Django system checks, migration checks, migration application, and 17 focused account/task tests.
- Completion tests cover default pending state, mixed pending/completed lists, owner transition, persisted status across fresh requests, CSRF enforcement, cross-account isolation, anonymous access, and rejection of GET.
- A completed task created and marked complete through one Django process remained visible in Completed when a second process opened the same temporary SQLite database.
- NT-02b system checks, migration consistency, 22 task tests, and all 35 account/task/note tests passed.
- NT-02b tests cover owner-scoped edits and deletes, invalid edits, protected owner/completion fields, confirmation without deletion on GET, CSRF enforcement, unsupported methods, anonymous redirects, cross-account 404 responses, and unknown task IDs.
- An edited task remained saved and a deleted task remained absent when a fresh Django process reopened the same temporary SQLite database; temporary data was removed afterward.
- Django system check, migration consistency check, migration application, and all 11 account/task tests passed.
- `tests/test_tasks.py` covers required and optional task fields, owner assignment, owner-isolated task lists, and anonymous redirects.
- A task written to a temporary SQLite database remained visible after restarting the Django server and reloading the authenticated task list.
- Task form and list pages were checked at 1440px, 768px, and 375px; the document width matched each viewport, with no horizontal overflow.
- Broader account/note UI, edit/delete, and completion checks have not been run for this slice. Those results remain `Not run` or are covered by a later story.
- NT-05a note implementation passed Django system checks, migration checks, migration application, and 24 focused account/task/note tests.
- Note tests cover required title/content, optional course and tags, trimmed tag parsing, reusable owner-scoped tags, owner-isolated lists, anonymous redirects, CSRF enforcement, submitted-owner rejection, and persisted visibility across fresh requests.
- A note and its tags remained visible in the owner's list after a second Django process reopened the same temporary SQLite database.

## Open test decisions

- **Pending project-owner approval:** choose where the saved Student/Lecturer role appears in the signed-in account view; AT-01 checks the saved value against that display.
- **Pending project-owner approval:** define same-day due-time ordering and time-zone behavior. AT-05 intentionally tests date-only ordering.
- The project uses Django 5.2.20, SQLite, and server-rendered templates; revise test tooling only if the selected stack changes.
