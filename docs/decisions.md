# Notes & Todos — Decision Log

Each row records a decision, its status, and the reason. “Confirmed by user” means the requirement was confirmed in planning; it does not claim that all four team members voted on it. Setup-owner decisions are labeled separately. Architecture recommendations remain pending until the team records its choice.

## Confirmed requirements and scope

| Date | Decision | Status | Reason | Recorded by |
|---|---|---|---|---|
| 2026-12-03 | Target users are university students and lecturers, who use the same basic workflows. | Confirmed requirement | Supports everyday study and teaching organization without separate applications. | User-confirmed requirements |
| 2026-12-03 | Save each user's selected Student/Lecturer role and display it in the signed-in account view. | Confirmed requirement | Lets users verify which role is saved to their account. | User-confirmed requirements |
| 2026-12-03 | The interface is in English. | Confirmed requirement | English is the agreed MVP language. | User-confirmed requirements |
| 2026-12-03 | Support desktop, tablet, and mobile screen sizes with a responsive interface. | Confirmed requirement | The app should remain usable across common devices. | User-confirmed requirements |
| 2026-12-03 | Accounts are private; each user can access only their own records. | Confirmed requirement | Protects personal notes and tasks. | User-confirmed requirements |
| 2026-12-03 | Assignments and daily tasks use one list. Course and deadline details may be omitted for daily tasks. | Confirmed requirement | Keeps academic work together while allowing simple daily tasks. | User-confirmed requirements |
| 2026-12-03 | Users can add, edit, delete, and complete tasks, and review completed tasks. | Confirmed in backlog | Covers task management and the course MVP's “mark as done” requirement. | Approved backlog |
| 2026-12-03 | Tasks can be searched by title, filtered by course and completion status, ordered by due date, and manually prioritized. | Confirmed in backlog | Helps users find upcoming work; the available priority values are still open. | Approved backlog |
| 2026-12-03 | Users can add, edit, delete, search, and browse study notes, with course and tag filters. | Confirmed in backlog | Keeps study material organized and retrievable. | Approved backlog |
| 2026-12-03 | Saved tasks and notes must persist in a database and appear after the application restarts. | Confirmed requirement | Prevents users from losing saved academic work. | User-confirmed requirements |
| 2026-12-03 | AI features are excluded from the MVP. External deadline reminders and lecturer-specific workflows are also out of scope. | Confirmed scope | Keeps the first release focused on the core notes and task workflows. | Approved requirements and backlog |

## BMAD setup decisions

| Date | Decision | Status | Reason | Recorded by |
|---|---|---|---|---|
| 2026-12-03 | Project name: Notes and Todos Web Application. | Setup decision recorded | Identifies the project in BMAD configuration. | Setup owner |
| 2026-12-03 | Store BMAD planning artifacts in `docs/`. | Setup decision recorded | Follows the university handout. | Setup owner |
| 2026-12-03 | Configure BMAD for a single-repository workspace and leave the design-system path empty. | Setup decision recorded | The project uses one repository and has no design-system asset. | Setup owner |
| 2026-12-03 | Leave model tiers unconfigured. | Setup decision recorded | Use the active Copilot session model rather than selecting project-wide tiers. | Setup owner |

## Recommendations and decisions pending team approval

| Date | Decision | Status | Reason | Owner |
|---|---|---|---|---|
| 2026-12-03 | Use Django 5.2 LTS with Python 3.11–3.14 as the web framework baseline. | Recommended; team approval pending | Django provides authentication, forms, ORM, migrations, and templates in one framework. | Team |
| 2026-12-03 | Use SQLite for the local MVP database. | Recommended; team approval pending | It requires little setup and supports persistent local data without a separate database server. | Team |
| 2026-12-03 | Use Django templates, responsive HTML/CSS, and small amounts of vanilla JavaScript rather than a separate frontend application. | Recommended; team approval pending | The confirmed workflows are primarily forms and lists. | Team |
| 2026-12-03 | If Django is adopted, choose a custom user model or a separate role profile before the first database migration. | Pending team approval | Both can represent Student/Lecturer roles; the choice affects the initial schema. | Team |
| 2026-12-03 | Choose the available task-priority values. | Pending team approval | Manual priority is in scope, but the backlog leaves its values for the team to agree. | Team |
| 2026-12-03 | Choose how note tags are represented, such as per-note labels or reusable tags. | Pending team approval | Tag filtering is required, but the storage model has not been selected. | Team |
| 2026-12-03 | Define time-zone and same-day ordering behavior for optional task due times. | Pending team approval | The stories include optional due times; time-based comparisons need consistent rules. | Team |
| 2026-12-03 | Choose where the saved Student/Lecturer role appears in the signed-in account view. | Pending team approval | The role must be displayed, but the UI location is not specified. | Team |
| 2026-12-03 | Assign an owner and reviewer to each story before implementation. | Pending team action | The university workflow expects one story, branch, and pull request at a time; owners are currently unassigned. | Team |
| 2026-12-03 | Approve the proposed High/Medium priorities and story-point estimates. | Pending team approval | Current labels and estimates are provisional, not team commitments. | Team |

## Deferred until requirements change

| Date | Decision | Status | Reason | Owner |
|---|---|---|---|---|
| 2026-12-03 | Do not choose a production database or hosting platform for the local course MVP. Revisit PostgreSQL or another deployment setup if public hosting or higher write concurrency becomes a requirement. | Deferred | No non-local deployment target or numeric load requirement is approved. | Team |

Implementation has not started. The architecture proposal is in [architecture.md](./architecture.md), the ranked scope is in [backlog.md](./backlog.md), and the detailed stories are in [stories.md](./stories.md).
