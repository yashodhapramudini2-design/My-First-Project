# Product Backlog — Notes & Todos

## Scope and estimation

This backlog covers the confirmed MVP, ordered by rank. Story priorities (High/Medium) and Fibonacci story-point estimates are provisional until approved by the project owner; the estimates are not commitments.

Shared MVP constraints: local Python web application; English interface; responsive on desktop, tablet, and mobile; SQLite persistence; saved records are loaded automatically after restarting the application. AI features, external deadline notifications, and lecturer-specific workflows are out of scope.

Implementation is underway. NT-01 is partially complete; NT-02, NT-03, and NT-04 are complete; NT-05 is partially complete (NT-05a done, NT-05b remains); NT-06 is not done.

## Course-assignment minimum and core development stories

The account registration/login slice, NT-02a, NT-03, and NT-05a are complete core work for the university assignment:

1. **NT-02a — Create and view assignments and daily tasks (complete):** add tasks, display all of the signed-in user's saved tasks, persist them in SQLite, and load them automatically at application start or restart.
2. **NT-02b — Edit and delete personal tasks (complete):** edit and delete tasks while enforcing owner privacy and preserving changes.
3. **NT-03 — Complete and review tasks (complete):** mark a task complete and keep that status saved.
4. **NT-05a — Create and view study notes (complete):** add notes, display all of the signed-in user's saved notes, persist them in SQLite, and load them automatically at application start or restart.

These stories cover adding, listing, editing, and deleting tasks; marking tasks done; adding and listing notes; database persistence; and automatically showing saved entries after a restart. Task search/filtering and priority are complete; note search/filtering and note editing/deletion remain separate follow-up work.

## Ranked stories

### Rank 1 — NT-01: Register and keep records private

- **Priority:** High (provisional; pending project-owner approval)
- **Estimate:** 5 story points (provisional; pending project-owner approval)
- **Value:** Students and lecturers can use the application without exposing their personal records to other accounts.
- **User story:** As a student or lecturer, I want my own account so my records remain private.
- **Acceptance criteria:**
  1. A user can register and select Student or Lecturer as their role.
  2. A registered user can sign in and access the application.
  3. Given two accounts with different records, each account can view and change only its own records.
  4. After sign-in, the account view displays the role saved for that user.
- **Status:** Partially done — account registration/login is implemented; task privacy is covered by NT-02a, while notes remain future work.

### Rank 2 — NT-02: Manage assignments and daily tasks

- **Priority:** High (provisional; pending project-owner approval)
- **Estimate:** 5 story points (provisional; pending project-owner approval)
- **Value:** Students can keep assignments and daily study tasks together instead of tracking them in separate places.
- **User story:** As a student, I want one list for assignments and daily tasks so I can manage academic work in one place.
- **Acceptance criteria:**
  1. A signed-in user can add, edit, and delete tasks in one list.
  2. A task has a title and can include a course, due date, optional due time, description, and manual priority. Course and deadline details can be omitted for daily tasks.
  3. Tasks belong to the signed-in user's account.
  4. All of the signed-in user's saved tasks are stored in SQLite and loaded automatically into the task list when the application starts or restarts.
- **Status:** Complete — NT-02a create/view and NT-02b edit/delete are implemented and covered by tests.

### Rank 3 — NT-03: Complete tasks and review completed work

- **Priority:** High (provisional; pending project-owner approval)
- **Estimate:** 3 story points (provisional; pending project-owner approval)
- **Value:** Students can distinguish remaining work from completed work and review what they have finished.
- **User story:** As a student, I want to mark tasks complete and still find them later.
- **Acceptance criteria:**
  1. A user can mark an incomplete task as complete.
  2. A completed task appears in a separate Completed section.
  3. Completion status remains saved after restarting the application.
- **Status:** Complete — pending/completed sections and owner-protected persisted completion are implemented.

### Rank 4 — NT-04: Find and prioritize tasks

- **Priority:** High (provisional; pending project-owner approval)
- **Estimate:** 5 story points (provisional; pending project-owner approval)
- **Value:** Students can quickly identify upcoming work and decide what to do next.
- **User story:** As a student, I want to find and order tasks so I can focus on upcoming work.
- **Acceptance criteria:**
  1. Active tasks are ordered by nearest due date first by default.
  2. A user can set a manual priority of Low, Medium, or High; a task defaults to Medium when no priority is selected.
  3. A user can search tasks by title and organize them by course and completion status.
  4. Priority changes are limited to the task's owner and remain saved after reload and application restart.
- **Status:** Complete — NT-04a search/filter/order and NT-04b owner-scoped priority assignment are implemented and verified.

### Rank 5 — NT-05: Manage study notes

- **Priority:** Medium (provisional; pending project-owner approval)
- **Estimate:** 5 story points (provisional; pending project-owner approval)
- **Value:** Students can keep study material organized by course and tags in the same application as their tasks.
- **User story:** As a student, I want to keep study notes organized by course and tags.
- **Acceptance criteria:**
  1. A signed-in user can add, edit, and delete notes.
  2. Each note has a title and content, and can include a course and tags.
  3. Notes belong to the signed-in user's account.
  4. All of the signed-in user's saved notes are stored in SQLite and loaded automatically into the notes list when the application starts or restarts.
- **Status:** Partially done — NT-05a create/view notes is complete; NT-05b edit/delete remains separate work.

### Rank 6 — NT-06: Find study notes

- **Priority:** Medium (provisional; pending project-owner approval)
- **Estimate:** 3 story points (provisional; pending project-owner approval)
- **Value:** Students can retrieve relevant study material without scanning every note.
- **User story:** As a student, I want to find notes without scanning everything.
- **Acceptance criteria:**
  1. A user can browse their notes.
  2. A user can search note titles and content.
  3. A user can filter notes by course or tag.
- **Status:** Not done — implementation has not started.

## Out of MVP

- AI-assisted note or task features; consider only after the core MVP works.
- External deadline reminders or notifications.
- Lecturer-specific workflows beyond the shared student features.
