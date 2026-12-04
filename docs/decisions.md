# Notes & Todos — Decision Log

Each row records a decision, its status, and the reason. “Confirmed by user” means the project owner explicitly confirmed the requirement. Unapproved choices remain pending. Setup decisions made by the project owner are labeled separately.

## Confirmed requirements and scope

| Date | Decision | Status | Reason | Recorded by |
|---|---|---|---|---|
| 2026-12-03 | This is an individual project with one developer, not a team project. | Confirmed project context | Planning, ownership, and approvals should reflect one developer. | User |
| 2026-12-03 | Target users are university students and lecturers, who use the same basic workflows. | Confirmed requirement | Supports everyday study and teaching organization without separate applications. | User-confirmed requirements |
| 2026-12-03 | Save each user's selected Student/Lecturer role and display it in the signed-in account view. | Confirmed requirement | Lets users verify which role is saved to their account. | User-confirmed requirements |
| 2026-12-03 | The interface is in English. | Confirmed requirement | English is the agreed MVP language. | User-confirmed requirements |
| 2026-12-03 | Support desktop, tablet, and mobile screen sizes with a responsive interface. | Confirmed requirement | The app should remain usable across common devices. | User-confirmed requirements |
| 2026-12-03 | Accounts are private; each user can access only their own records. | Confirmed requirement | Protects personal notes and tasks. | User-confirmed requirements |
| 2026-12-03 | Assignments and daily tasks use one list. Course and deadline details may be omitted for daily tasks. | Confirmed requirement | Keeps academic work together while allowing simple daily tasks. | User-confirmed requirements |
| 2026-12-03 | Users can add, edit, delete, and complete tasks, and review completed tasks. | Confirmed in backlog | Covers task management and the course MVP's “mark as done” requirement. | Project-owner-approved backlog scope |
| 2026-12-03 | Tasks can be searched by title, filtered by course and completion status, ordered by due date, and manually prioritized. | Confirmed in backlog | Helps users find upcoming work. | Project-owner-approved backlog scope |
| 2026-12-03 | Users can add, edit, delete, search, and browse study notes, with course and tag filters. | Confirmed in backlog | Keeps study material organized and retrievable. | Project-owner-approved backlog scope |
| 2026-12-03 | Saved tasks and notes must persist in a database and appear after the application restarts. | Confirmed requirement | Prevents users from losing saved academic work. | User-confirmed requirements |
| 2026-12-03 | AI features are excluded from the MVP. External deadline reminders and lecturer-specific workflows are also out of scope. | Confirmed scope | Keeps the first release focused on the core notes and task workflows. | Approved requirements and backlog |
| 2026-12-04 | Task priorities are Low, Medium, and High; Medium is the default when no priority is selected. | Confirmed requirement | Gives users an agreed, consistent set of manual priority values. | User |

## BMAD setup decisions

| Date | Decision | Status | Reason | Recorded by |
|---|---|---|---|---|
| 2026-12-03 | Project name: Notes and Todos Web Application. | Setup decision recorded | Identifies the project in BMAD configuration. | Project owner |
| 2026-12-03 | Store BMAD planning artifacts in `docs/`. | Setup decision recorded | Follows the university handout. | Project owner |
| 2026-12-03 | Configure BMAD for a single-repository workspace and leave the design-system path empty. | Setup decision recorded | The project uses one repository and has no design-system asset. | Project owner |
| 2026-12-03 | Leave model tiers unconfigured. | Setup decision recorded | Use the active Copilot session model rather than selecting project-wide tiers. | Project owner |

## Recommendations and decisions pending project-owner approval

| Date | Decision | Status | Reason | Owner |
|---|---|---|---|---|
| 2026-12-03 | Use Django 5.2 LTS with Python 3.11–3.14 as the web framework baseline. | Recommended; project-owner approval pending | Django provides authentication, forms, ORM, migrations, and templates in one framework. | Project owner |
| 2026-12-03 | Use SQLite for the local MVP database. | Recommended; project-owner approval pending | It requires little setup and supports persistent local data without a separate database server. | Project owner |
| 2026-12-03 | Use Django templates, responsive HTML/CSS, and small amounts of vanilla JavaScript rather than a separate frontend application. | Recommended; project-owner approval pending | The confirmed workflows are primarily forms and lists. | Project owner |
| 2026-12-03 | If Django is adopted, choose a custom user model or a separate role profile before the first database migration. | Pending project-owner approval | Both can represent Student/Lecturer roles; the choice affects the initial schema. | Project owner |
| 2026-12-03 | Choose the available task-priority values. | Superseded 2026-12-04 — see confirmed decision above | Manual priority is in scope, but the backlog left its values for the project owner to decide. | Project owner |
| 2026-12-03 | Choose how note tags are represented, such as per-note labels or reusable tags. | Pending project-owner approval | Tag filtering is required, but the storage model has not been selected. | Project owner |
| 2026-12-03 | Define time-zone and same-day ordering behavior for optional task due times. | Pending project-owner approval | The stories include optional due times; time-based comparisons need consistent rules. | Project owner |
| 2026-12-03 | Choose where the saved Student/Lecturer role appears in the signed-in account view. | Pending project-owner approval | The role must be displayed, but the UI location is not specified. | Project owner |
| 2026-12-03 | Decide whether self-review alone satisfies course expectations or independent review is required. | Pending project-owner approval | The course guidance does not specify how its review expectation applies to an individual project. | Project owner |
| 2026-12-03 | Approve the proposed story priorities (High/Medium) and story-point estimates. | Pending project-owner approval | Current story labels and estimates are provisional, not approved commitments. | Project owner |

## Pending deferral decision

| Date | Decision | Status | Reason | Owner |
|---|---|---|---|---|
| 2026-12-03 | Defer choosing a production database or hosting platform for the local course MVP; reconsider if public hosting or higher write concurrency becomes a requirement. | Pending project-owner approval to defer | No non-local deployment target or numeric load requirement is currently approved. | Project owner |

Implementation is underway. The architecture proposal is in [architecture.md](./architecture.md), the ranked scope is in [backlog.md](./backlog.md), and the detailed stories are in [stories.md](./stories.md).
