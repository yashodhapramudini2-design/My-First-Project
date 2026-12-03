# Notes & Todos — Planning-Stage Retrospective

**Stage:** Planning only. Application implementation has not started.

**Evidence:** This reflection is based on the project documents and repository state. Implementation experience has not been provided, so it records planning observations only and does not invent the developer's feedback.

## 1. What we completed during planning

| Work | Current result |
|---|---|
| Requirements and scope | The confirmed student and lecturer needs are reflected in the MVP backlog. AI features, external reminders, and lecturer-specific workflows are out of scope. |
| Product backlog | [backlog.md](./backlog.md) contains six ranked stories, priorities, acceptance criteria, and a proposed estimate of 26 points. |
| Architecture | [architecture.md](./architecture.md) records a modular-monolith proposal, component flow, folder layout, and deferred decisions. The framework, database, and frontend choices still need project-owner approval. |
| Detailed user stories | [stories.md](./stories.md) breaks the backlog into ten small stories with acceptance criteria, dependencies, provisional priorities, and estimates. The individual developer owns each story. |
| Testing plan | [testing.md](./testing.md) covers unit, integration, UI, persistence, privacy, and acceptance testing. Its 11 acceptance cases have not been run; the priority case awaits project-owner approval of task-priority values. |
| BMAD setup | The project is configured for planning documents in `docs/`; setup choices are recorded in [decisions.md](./decisions.md). |

The repository's `src/` and `tests/` folders contain only placeholders. No application code or test results exist yet.

## 2. What went well

These are observations about the planning artifacts, not claims about the individual developer's experience:

- The MVP scope is bounded: the core student and lecturer workflows are shared, while AI, outside notifications, and lecturer-specific features are deferred.
- The backlog, detailed stories, architecture, and test plan refer to the same core capabilities and privacy requirement.
- The stories are divided into small slices, mostly estimated at two or three points, with the individual developer listed as owner.
- The testing plan includes account-isolation and restart-persistence checks instead of treating them as implementation details.
- Open architecture and product choices are written down rather than silently decided in the stories.

## 3. Challenges and unresolved decisions

- **Architecture adoption:** project-owner approval is pending for the framework, database, and frontend recommendations in [architecture.md](./architecture.md).
- **Account roles:** project-owner approval is pending on how to represent Student and Lecturer roles before the first database migration, if Django is chosen.
- **Task priority:** project-owner approval is pending on the available priority choices. The corresponding story and acceptance test cannot be completed until they are chosen.
- **Notes and due times:** project-owner approval is pending on tag representation, optional due-time/time-zone behavior, and same-day ordering.
- **Review process:** project-owner approval is pending on whether self-review alone meets course expectations or independent review is required.
- **Evidence:** implementation, automated tests, browser checks, acceptance results, and known-bug status are not available. The testing plan correctly marks these checks as not run.

## 4. What to improve during development

- Keep the course rule of one story per branch and pull request. Confirm whether self-review is sufficient or an instructor/external review is required before implementation.
- Record architecture and product decisions in [decisions.md](./decisions.md) before the related story depends on them.
- Add focused tests with each story. Run those tests before opening a pull request, then run the full suite and acceptance checklist before submission.
- Keep account ownership checks in every task and note list, search, update, and delete path. Use two accounts in privacy tests.
- Update story status and the result column in [testing.md](./testing.md) as work is completed; report actual results and known bugs rather than planned outcomes.
- The individual developer should read every diff and run the application locally. Whether another person must review changes remains pending project-owner approval.

## 5. Next steps before implementation

1. Review the architecture proposal and record the selected framework, database, and frontend in `decisions.md`; project-owner approval is still pending.
2. Settle the role representation before the first migration; choose task-priority values before the priority story; and settle tag and due-time behavior before implementing their filters or comparisons.
3. Keep the individual developer assigned as owner of each story; approve or revise the proposed estimates and confirm the dependency order.
4. Review the acceptance cases in `testing.md`, especially the privacy and persistence checks. Keep the priority case blocked until its values are agreed.
5. Confirm the local development and test commands after the application structure is created, and add them to the README.
6. Only after these planning decisions are recorded, begin the first implementation story on its own branch.
