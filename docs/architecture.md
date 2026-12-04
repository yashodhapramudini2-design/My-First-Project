---
title: "Notes & Todos — Proposed System Architecture"
template: arch-spine
version: 1.0.0
status: proposed
created: "2026-12-03"
updated: "2026-12-03"
sources:
  - "../README.md"
  - "backlog.md"
  - "decisions.md"
  - "https://www.djangoproject.com/download/"
  - "https://docs.djangoproject.com/en/5.2/faq/install/#what-python-version-can-i-use-with-django"
  - "https://docs.djangoproject.com/en/5.2/topics/auth/default/"
  - "https://docs.djangoproject.com/en/5.2/topics/templates/"
  - "https://docs.djangoproject.com/en/5.2/howto/static-files/"
  - "https://docs.djangoproject.com/en/5.2/ref/databases/"
  - "https://www.sqlite.org/whentouse.html"
---

# Notes & Todos — Proposed System Architecture

## Table of Contents

- [Context and inherited invariants](#context-and-inherited-invariants)
- [Design paradigm and boundaries](#design-paradigm-and-boundaries)
- [Invariants and decisions](#invariants-and-decisions)
- [Consistency conventions](#consistency-conventions)
- [Stack](#stack)
- [Structural seed and operations](#structural-seed-and-operations)
- [Capability map](#capability-map)
- [Pending and deferred decisions](#pending-and-deferred-decisions)
- [Open questions](#open-questions)

## Context and inherited invariants

This is a greenfield, local web application. The repository currently has no application source in `src/` or tests in `tests/`; the folders contain only placeholders. The confirmed MVP is in [backlog.md](backlog.md), and the course constraints are in [README.md](../README.md).

| Invariant | Architecture implication |
|---|---|
| Students and lecturers are the primary users and use the same basic workflows. | Keep one shared product experience; store the selected role without separate role-specific applications. |
| Records are private to each account. | Every task and note belongs to its owner; reads and writes enforce ownership. |
| The app runs locally and restores saved entries after restart. | Use a local persistent database; do not rely on browser-only storage or an external service. |
| The interface is English and responsive on desktop, tablet, and mobile. | Use semantic HTML and responsive CSS; test all three device-size ranges. |
| AI and external reminders are out of MVP. | No model, notification service, queue, or external API is required. |

No numeric performance, availability, or concurrent-user targets are defined. The choices below are recommendations for the local course MVP, not yet approved by the project owner. Record the selected stack in [decisions.md](decisions.md) before implementation.

## Design paradigm and boundaries

Use a **modular monolith**: one Django project, one local database, and small Django apps that own the account, task, and note capabilities. Render pages on the server and use normal HTTP form submissions. This keeps the application understandable for an individual developer and avoids a separate API, SPA, or service deployment.

```mermaid
flowchart LR
    Browser["Browser<br/>Responsive HTML, CSS, small JS"] -->|"GET / POST"| Router["Django URL router"]
    Router --> Auth["Django authentication<br/>session + current user"]
    Router --> TaskViews["Tasks views + forms"]
    Router --> NoteViews["Notes views + forms"]
    Router --> AccountViews["Accounts views + forms"]
    Auth --> TaskViews
    Auth --> NoteViews
    Auth --> AccountViews
    TaskViews --> ORM["Django ORM"]
    NoteViews --> ORM
    AccountViews --> ORM
    ORM -->|"read / write"| DB[("SQLite file")]
    TaskViews --> Templates["Django templates"]
    NoteViews --> Templates
    AccountViews --> Templates
    Templates --> Browser
```

**Request flow:** the browser submits a page request or form; Django routes it to the relevant view; authentication identifies the current user; the form validates input; the view reads or writes through the ORM with the owner constraint; Django renders a template and returns HTML. Successful mutations redirect back to the relevant list or detail view.

| Boundary | Owns |
|---|---|
| `accounts` | Registration, sign-in, session identity, and the Student/Lecturer role. |
| `tasks` | The unified assignment and daily-task list, completion, search, and ordering. |
| `notes` | Notes, course/tag organization, and note search. |
| Shared templates and static assets | Navigation, responsive layout, and common form styling; no domain or persistence logic. |

Tasks and notes are scoped to the authenticated user. Role selection does not grant different permissions or lecturer-specific workflows in this MVP. There is no public API or external service boundary.

## Invariants and decisions

No numeric OKR thresholds exist in the backlog. These recommendations are checked against the confirmed local-run, persistence, simplicity, and account-privacy requirements.

### AD-1 — Django modular monolith

- **Binds:** All MVP stories, NT-01 through NT-06.
- **Prevents:** Different stories introducing incompatible frameworks or separate server processes.
- **Rule:** Use one Django project with `accounts`, `tasks`, and `notes` apps. Keep request handling, validation, and persistence in Django; do not add a separate API service.
- **Why:** Django supplies authentication, forms, ORM, migrations, and templates in one supported framework, reducing integration work.
- **Status:** Recommended; project-owner approval pending.

### AD-2 — SQLite for local persistence

- **Binds:** NT-01 through NT-06.
- **Prevents:** Requiring a separately installed database server for the local MVP.
- **Rule:** Use Django's SQLite backend and a local `db.sqlite3` file for development and course demonstration. Keep the database file out of Git.
- **Why:** It is included with Python, requires little setup, and satisfies persistent local storage. Reassess for a future deployment if sustained concurrent writes or multiple application servers are required; public access alone is not a reason to replace it.
- **Status:** Recommended; project-owner approval pending.

### AD-3 — Server-rendered responsive interface

- **Binds:** NT-02 through NT-06.
- **Prevents:** A separate frontend application, duplicated validation, and unnecessary API contracts.
- **Rule:** Use Django templates, semantic HTML, responsive CSS, and only small amounts of vanilla JavaScript where needed. Submit mutations with POST forms protected by Django's CSRF middleware.
- **Why:** The confirmed workflows are forms and lists; they do not require a client-side application.
- **Status:** Recommended; project-owner approval pending.

### AD-4 — Enforce account ownership on every record [ADOPTED]

- **Binds:** NT-01 through NT-06.
- **Prevents:** One account reading, changing, or deleting another account's records.
- **Rule:** Associate each task and note with its owner. Every list, search, detail, update, and delete operation must be restricted to the authenticated owner; test this with two accounts.
- **Why:** This directly implements the confirmed privacy requirement.

## Consistency conventions

| Concern | Convention |
|---|---|
| Python modules | Use the app names `accounts`, `tasks`, and `notes`; keep each capability's URLs, forms, views, and models in its app. |
| Authentication | Use Django's built-in session authentication and password handling; do not write custom password storage. |
| Ownership | Apply the authenticated-user constraint to reads and mutations, not only to page navigation. |
| Validation | Validate submitted data with Django forms and model constraints; templates display errors but do not own business rules. |
| Schema changes | Use Django migrations; do not edit the SQLite file manually. |
| Static assets | Keep shared CSS/JS under `src/static/`; support desktop, tablet, and mobile layouts without adding a frontend build system unless the UI later needs one. |
| Due times | Keep the distinction between date-only and optional time explicit. Confirm time-zone/display behavior before implementing time-based comparisons. |

## Stack

| Component | Recommendation | Reason / trade-off |
|---|---|---|
| Python | Python 3.11–3.14. | Python 3.11 meets the handout minimum; this range is compatible with Django 5.2. Re-check compatibility when choosing a newer Python release. |
| Web framework | Django 5.2 LTS; current patch verified as 5.2.20 on 2026-12-03. | LTS support is a better fit for the course than chasing the newest feature release. Django includes auth, ORM, forms, migrations, and server-side templates. Flask is lighter, but the developer would need to select and integrate those pieces separately. |
| Database | SQLite, using Django's built-in backend. | No database server to install; good for local coursework. Reassess if a future deployment requires sustained concurrent writes or multiple application servers; public access alone does not rule it out. |
| Frontend | Django templates + HTML + responsive CSS + small vanilla JavaScript. | One application and validation path; no SPA or Node build pipeline is needed for the confirmed flows. |
| Authentication | Django's built-in authentication and sessions, with the required Student/Lecturer role represented by the accounts boundary. | Avoids custom password and session handling. Decide the exact role-model implementation before the first migration. |

Verified references: [Django releases and support](https://www.djangoproject.com/download/), [Django/Python compatibility](https://docs.djangoproject.com/en/5.2/faq/install/#what-python-version-can-i-use-with-django), [authentication](https://docs.djangoproject.com/en/5.2/topics/auth/default/), [templates](https://docs.djangoproject.com/en/5.2/topics/templates/), [static files](https://docs.djangoproject.com/en/5.2/howto/static-files/), [Django database notes](https://docs.djangoproject.com/en/5.2/ref/databases/), and [SQLite use cases](https://www.sqlite.org/whentouse.html).

## Structural seed and operations

Keep the application under the handout's `src/` folder and keep tests and project documents at the repository root:

```text
requirements.txt
src/
  manage.py
  config/                 # settings, root URLs, WSGI/ASGI
  accounts/               # registration, sign-in, role
    templates/accounts/
  tasks/                  # task forms, views, models, URLs
    templates/tasks/
  notes/                  # note forms, views, models, URLs
    templates/notes/
  templates/
    base.html
  static/
    css/app.css
    js/app.js
  db.sqlite3              # generated local data; gitignored
tests/
  test_accounts.py
  test_tasks.py
  test_notes.py
docs/
  architecture.md
  backlog.md
```

During development, the individual developer can run Django locally after installing `requirements.txt` and applying migrations. The local database survives server restarts and must not be committed. Use Django's development server only for local coursework, not for a public production deployment.

Conceptual data ownership:

```mermaid
erDiagram
    USER ||--o{ TASK : owns
    USER ||--o{ NOTE : owns
    USER ||--o{ TAG : owns
    NOTE }o--o{ TAG : uses
```

NT-05a adopts reusable, owner-scoped tags. Tags have an owner foreign key and an owner-name uniqueness constraint; notes use a many-to-many relation and each tag record belongs only to the account that created it. Django's built-in static-file handling is sufficient during local development.

## Capability map

| Backlog story | Owning app / boundary |
|---|---|
| NT-01 — Accounts and privacy | `accounts`; ownership invariant applies to all data apps. |
| NT-02 — Assignment and daily-task management | `tasks`. |
| NT-03 — Completion and completed work | `tasks`. |
| NT-04 — Task search and prioritization | `tasks`. |
| NT-05 — Study-note management | `notes`. |
| NT-06 — Note search | `notes`. |

## Pending and deferred decisions

| Deferred choice | Status | Related story | Revisit when |
|---|---|---|---|
| Available task-priority values; any search/filter expansion beyond title, course, and completion status. | Priority values pending project-owner approval; further fields deferred unless scope changes. | NT-04 | Before implementing priority or changing scope. |
| Custom Django user model versus a separate role profile. If using a custom user model, configure it before the first migration. | Pending project-owner approval if Django is adopted. | NT-01 | Before the first database migration. |
| Tag representation (per-note labels versus reusable tags). | Pending project-owner approval. | NT-05 / NT-06 | Before implementing tag filtering. |
| Time-zone and overdue behavior for optional due times. | Pending project-owner approval. | NT-02 / NT-04 | Before implementing due-time comparisons. |
| Whether to defer PostgreSQL and public deployment for the local course MVP. | Pending project-owner approval to defer; revisit if deployment or concurrency requirements change. | — | If the app must be hosted for concurrent users beyond the local course demo. |

## Open questions

- **Pending project-owner approval:** accept or revise the recommended Django, SQLite, and server-rendered frontend choices; record the final decision in [decisions.md](decisions.md).
- No non-local deployment target or numeric load/availability target is in the approved requirements. Revisit database and deployment choices only if those requirements change.
