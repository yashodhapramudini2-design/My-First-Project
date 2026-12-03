# Notes & Todos — Planning-Stage Retrospective

**Stage:** Planning only. Application implementation has not started.

**Evidence:** This reflection is based on the project documents and repository state. No team feedback or build experience was provided, so it does not attribute opinions to team members.

## 1. What we completed during planning

| Work | Current result |
|---|---|
| Requirements and scope | The confirmed student and lecturer needs are reflected in the MVP backlog. AI features, external reminders, and lecturer-specific workflows are out of scope. |
| Product backlog | [backlog.md](./backlog.md) contains six ranked stories, priorities, acceptance criteria, and a proposed estimate of 26 points. |
| Architecture | [architecture.md](./architecture.md) records a modular-monolith proposal, component flow, folder layout, and deferred decisions. The framework, database, and frontend choices still need to be recorded as team decisions. |
| Detailed user stories | [stories.md](./stories.md) breaks the backlog into ten small stories with acceptance criteria, dependencies, priorities, and estimates. Owners are not assigned. |
| Testing plan | [testing.md](./testing.md) covers unit, integration, UI, persistence, privacy, and acceptance testing. Its 11 acceptance cases have not been run; the priority case awaits the team's priority choices. |
| BMAD setup | The project is configured for planning documents in `docs/`; setup choices are recorded in [decisions.md](./decisions.md). |

The repository's `src/` and `tests/` folders contain only placeholders. No application code or test results exist yet.

## 2. What went well

These are observations about the planning artifacts, not claims about team members' experience:

- The MVP scope is bounded: the core student and lecturer workflows are shared, while AI, outside notifications, and lecturer-specific features are deferred.
- The backlog, detailed stories, architecture, and test plan refer to the same core capabilities and privacy requirement.
- The stories are divided into small slices, mostly estimated at two or three points, with their dependencies and ownership gaps visible.
- The testing plan includes account-isolation and restart-persistence checks instead of treating them as implementation details.
- Open architecture and product choices are written down rather than silently decided in the stories.

## 3. Challenges and unresolved decisions

- **Architecture adoption:** team approval is pending for the framework, database, and frontend recommendations in [architecture.md](./architecture.md).
- **Account roles:** team approval is pending on how to represent Student and Lecturer roles before the first database migration, if Django is chosen.
- **Task priority:** team approval is pending on the available priority choices. The corresponding story and acceptance test cannot be completed until they are chosen.
- **Notes and due times:** team approval is pending on tag representation, optional due-time/time-zone behavior, and same-day ordering.
- **Work ownership:** assigning story owners and reviewers is a pending team action; none are assigned yet.
- **Evidence:** implementation, automated tests, browser checks, acceptance results, and known-bug status are not available. The testing plan correctly marks these checks as not run.

## 4. What to improve during development

- Assign one owner and a peer reviewer to each story before work starts. Keep the course rule of one story per branch and pull request.
- Record architecture and product decisions in [decisions.md](./decisions.md) before the related story depends on them.
- Add focused tests with each story. Run those tests before opening a pull request, then run the full suite and the acceptance checklist before the final demonstration.
- Keep account ownership checks in every task and note list, search, update, and delete path. Use two accounts in privacy tests.
- Update story status and the result column in [testing.md](./testing.md) as work is completed; report actual results and known bugs rather than planned outcomes.
- Follow the handout: teammates should read each diff and run the application locally before accepting changes.

## 5. Next steps before implementation

1. Review the architecture proposal as a team and record the selected framework, database, and frontend in `decisions.md`.
2. Settle the role representation before the first migration; choose task-priority values before the priority story; and settle tag and due-time behavior before implementing their filters or comparisons.
3. Assign owners and reviewers to the ten stories, confirm the proposed estimates, and agree on the dependency order.
4. Review the acceptance cases in `testing.md`, especially the privacy and persistence checks. Keep the priority case blocked until its values are agreed.
5. Confirm the local development and test commands after the application structure is created, and add them to the README.
6. Only after these planning decisions are recorded, begin the first implementation story on its own branch.
