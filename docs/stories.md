# Notes & Todos — MVP User Stories

## Scope and planning notes

These small stories refine the six ranked items in [backlog.md](./backlog.md), using the privacy and component boundaries in [architecture.md](./architecture.md). Each is sized for the individual developer to handle in its own branch and pull request.

The project owner has selected Django 5.2.20 and SQLite for implementation. The stories describe user outcomes and do not add a separate frontend or service architecture.

The story-level estimates preserve the backlog's proposed total of 26 Fibonacci points. Story priorities (High/Medium) and story-point estimates remain provisional pending project-owner approval. NT-01a, NT-01b, NT-02a, NT-02b, NT-03, NT-04a, NT-04b, and NT-05a are implemented; NT-05b and NT-06 remain planned. English text and responsive behavior apply on desktop, tablet, and mobile. AI features, external reminders, and lecturer-specific workflows remain out of scope.

### Core development stories after account registration/login

The registration/login slice, NT-02a, NT-02b, NT-03, and NT-05a deliver the university assignment's core Notes & Todos requirements. Task search/filtering and priority (NT-04a and NT-04b) are also implemented; note search/filtering and note editing/deletion remain planned:

1. **NT-02a (complete):** add tasks and display all saved tasks from SQLite automatically, including after an application restart.
2. **NT-02b (complete):** edit and delete personal tasks while preserving account privacy.
3. **NT-03 (complete):** mark tasks complete and retain their completion state.
4. **NT-05a (complete):** add notes and display all saved notes from SQLite automatically, including after an application restart.

Together these stories cover adding tasks and notes, displaying saved entries, completing tasks, SQLite persistence, and automatic reload after restart.

## Ranked stories

### NT-01a — Register an account and choose a role

- **Source:** NT-01 — Register and keep records private.
- **User story:** As a student or lecturer, I want to register with my role so I can use my own account for the shared academic workflows.
- **Acceptance criteria:**
  1. Given a visitor without an account, when they register and select Student or Lecturer, then an account is created with that role.
  2. Given a successful registration, the user can proceed to sign in.
  3. Student and Lecturer accounts use the same MVP workflows; selecting a role does not grant lecturer-specific features.
- **Priority:** High (provisional; pending project-owner approval)
- **Estimated story points:** 3 (provisional; pending project-owner approval)
- **Dependencies:** None.
- **Owner:** Individual developer.

### NT-01b — Sign in to a protected workspace

- **Source:** NT-01 — Register and keep records private.
- **User story:** As a registered student or lecturer, I want to sign in and see my saved role so I can verify I am using my account.
- **Acceptance criteria:**
  1. Given valid credentials for a registered account, when the user signs in, then the application recognizes that account for subsequent requests.
  2. Given a signed-out visitor, when they request a private application page, then they are asked to sign in rather than shown private content.
  3. Given two accounts, each signed-in session identifies only its own current user.
  4. After sign-in, the account view displays the Student or Lecturer role saved for that account.
- **Priority:** High (provisional; pending project-owner approval)
- **Estimated story points:** 2 (provisional; pending project-owner approval)
- **Dependencies:** NT-01a — Register an account and choose a role.
- **Owner:** Individual developer.

### NT-02a — Create and view assignments and daily tasks

- **Source:** NT-02 — Manage assignments and daily tasks.
- **User story:** As a student or lecturer, I want one list for assignments and daily tasks so I can keep academic work together.
- **Acceptance criteria:**
  1. Given a signed-in user, when they add a task with a title, then it appears in their task list alongside all other saved tasks belonging to that user.
  2. A task can include a course, due date, optional due time, and description; course and deadline details may be omitted for a daily task.
  3. Given two accounts with different tasks, each account's list shows only its own tasks.
  4. Given saved tasks, when the application starts or restarts, then all of the signed-in user's tasks are loaded from SQLite and displayed automatically.
- **Priority:** High (provisional; pending project-owner approval)
- **Estimated story points:** 3 (provisional; pending project-owner approval)
- **Dependencies:** NT-01b — Sign in to a protected workspace.
- **Owner:** Individual developer.
- **Status:** Complete — implemented and covered by focused Django tests.

### NT-02b — Edit and delete personal tasks

- **Source:** NT-02 — Manage assignments and daily tasks.
- **User story:** As a student or lecturer, I want to edit or delete my tasks so my list stays accurate.
- **Acceptance criteria:**
  1. Given a task owned by the signed-in user, when they edit its title or optional details, then the updated task appears in their list.
  2. Given a task owned by the signed-in user, when they delete it, then it no longer appears in their list.
  3. Given a task owned by another account, the signed-in user cannot view it through a direct request, edit it, or delete it.
  4. Edits and deletions remain in effect after the page is reloaded or the application restarts.
- **Priority:** High (provisional; pending project-owner approval)
- **Estimated story points:** 2 (provisional; pending project-owner approval)
- **Dependencies:** NT-02a — Create and view assignments and daily tasks.
- **Owner:** Individual developer.
- **Status:** Complete — owner-scoped edit and confirmed delete flows are implemented and covered by focused tests.

### NT-03 — Complete and review tasks

- **Source:** NT-03 — Complete tasks and review completed work.
- **User story:** As a student or lecturer, I want to mark a task complete and find it later so I can distinguish finished work from work still to do.
- **Acceptance criteria:**
  1. Given an active task owned by the signed-in user, when they mark it complete, then it is no longer shown as active and its completion state is saved in SQLite.
  2. The completed task appears in a separate Completed section.
  3. Completion status remains saved after a reload and application restart.
  4. A user cannot mark another account's task complete.
- **Priority:** High (provisional; pending project-owner approval)
- **Estimated story points:** 3 (provisional; pending project-owner approval)
- **Dependencies:** NT-02a — Create and view assignments and daily tasks.
- **Owner:** Individual developer.
- **Status:** Complete — implemented and covered by focused Django completion and privacy tests.

### NT-04a — Search, filter, and order tasks

- **Source:** NT-04 — Find and prioritize tasks.
- **User story:** As a student or lecturer, I want to search and organize my tasks so I can find the work I need to do.
- **Acceptance criteria:**
  1. Given a signed-in user, searching by task title returns matching tasks from that user's records only.
  2. The user can filter their tasks by course and completion status.
  3. Active tasks with due dates are ordered by nearest due date first; tasks without a due date remain available in the results.
  4. Search, filters, and ordering never reveal another account's tasks.
- **Priority:** High (provisional; pending project-owner approval)
- **Estimated story points:** 3 (provisional; pending project-owner approval)
- **Dependencies:** NT-02a — Create and view assignments and daily tasks; NT-03 — Complete and review tasks.
- **Owner:** Individual developer.
- **Status:** Complete — title search, owner-scoped course/status filters, pending date ordering, and cross-account privacy are implemented and covered by focused Django tests.

### NT-04b — Set and change task priority

- **Source:** NT-04 — Find and prioritize tasks.
- **User story:** As a student or lecturer, I want to set a manual priority on my tasks so I can decide what to focus on.
- **Acceptance criteria:**
  1. Given a task owned by the signed-in user, they can set or change its priority to Low, Medium, or High. If no priority is selected, it defaults to Medium.
  2. The selected priority is visible with the task and remains saved after reload and application restart.
  3. A user cannot set or change the priority of another account's task.
- **Priority:** High (provisional; pending project-owner approval)
- **Estimated story points:** 2 (provisional; pending project-owner approval)
- **Dependencies:** NT-02a — Create and view assignments and daily tasks; NT-02b — Edit and delete personal tasks.
- **Owner:** Individual developer.
- **Status:** Complete — Low, Medium, and High priorities, the Medium default, owner-scoped editing, and display are implemented and covered by focused tests.

### NT-05a — Create and view study notes

- **Source:** NT-05 — Manage study notes.
- **User story:** As a student or lecturer, I want to create and browse notes organized by course and tags so I can keep academic material together.
- **Acceptance criteria:**
  1. Given a signed-in user, they can create a note with a title and content, with an optional course and optional tags; the note is stored in SQLite.
  2. The note appears in its owner's notes list alongside all other saved notes belonging to that user.
  3. Given two accounts with different notes, each account sees only its own notes.
  4. Given saved notes, when the application starts or restarts, then all of the signed-in user's notes are loaded from SQLite and displayed automatically.
- **Priority:** Medium (provisional; pending project-owner approval)
- **Estimated story points:** 3 (provisional; pending project-owner approval)
- **Dependencies:** NT-01b — Sign in to a protected workspace.
- **Owner:** Individual developer.
- **Status:** Complete — owner-scoped notes and reusable owner-scoped tags are implemented and covered by focused Django tests.

### NT-05b — Edit and delete personal notes

- **Source:** NT-05 — Manage study notes.
- **User story:** As a student or lecturer, I want to edit or delete my notes so they remain useful and accurate.
- **Acceptance criteria:**
  1. Given a note owned by the signed-in user, they can update its title, content, course, or tags.
  2. The owner can delete the note, after which it no longer appears in their list.
  3. A user cannot view through a direct request, edit, or delete another account's note.
  4. Edits and deletions remain in effect after a reload and application restart.
- **Priority:** Medium (provisional; pending project-owner approval)
- **Estimated story points:** 2 (provisional; pending project-owner approval)
- **Dependencies:** NT-05a — Create and view study notes.
- **Owner:** Individual developer.

### NT-06 — Search and filter study notes

- **Source:** NT-06 — Find study notes.
- **User story:** As a student or lecturer, I want to search and filter my notes so I can quickly retrieve relevant study material.
- **Acceptance criteria:**
  1. Given a signed-in user, searching matches text in their note titles and content.
  2. The user can filter their notes by course or tag.
  3. Search and filter results contain only notes owned by the signed-in user.
- **Priority:** Medium (provisional; pending project-owner approval)
- **Estimated story points:** 3 (provisional; pending project-owner approval)
- **Dependencies:** NT-05a — Create and view study notes.
- **Owner:** Individual developer.

## Decisions to settle before implementation

- **Task priority choices:** Approved — Low, Medium, and High; Medium is the default when no priority is selected.
- **Account role representation:** Pending project-owner approval; if Django is adopted, choose a custom user model or separate role profile before the first migration.
- **Note tags:** Approved — optional tags use reusable owner-scoped records related to notes.
- **Optional due times:** Pending project-owner approval; confirm time-zone and same-day ordering behavior before implementing time-based comparisons in NT-04a.
- **Role display location:** Pending project-owner approval; choose where the signed-in user's saved Student/Lecturer role appears in the account view.
- **Architecture adoption:** Pending project-owner approval; record the framework, database, and frontend choices in [decisions.md](./decisions.md) before implementation.
