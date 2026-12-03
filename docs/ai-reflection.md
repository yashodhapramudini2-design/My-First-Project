# Notes & Todos — AI Reflection

## 1. How we used GitHub Copilot Agent and BMAD

The project setup owner configured BMAD for GitHub Copilot and for planning documents in `docs/`. During planning, requests were made through GitHub Copilot Agent, and BMAD roles and workflows helped organize the work: requirements and backlog planning, architecture recommendations, and user-story refinement. AI assistance was also used to draft the testing plan, decision log, and planning-stage retrospective.

This reflection describes the AI-assisted planning recorded in this project. It does not assume that every team member used Copilot personally or reviewed every document.

## 2. How AI helped with requirements and the backlog

The project user supplied the needs and clarified the intended scope. Copilot helped organize that input into user groups, MVP features, exclusions, and acceptance outcomes. The resulting backlog contains six ranked stories with priorities, acceptance criteria, and proposed estimates.

The backlog was confirmed in planning, but its story-point estimates remain proposals for the team to review. AI suggestions did not replace the team's responsibility for scope or estimation.

## 3. How AI helped with architecture, stories, and testing

- **Architecture:** Copilot helped draft a modular-monolith proposal using Django, SQLite, and server-rendered pages, with component and folder-structure diagrams. The proposal is recorded in [architecture.md](./architecture.md); the stack choices are still pending team approval in [decisions.md](./decisions.md).
- **User stories:** Copilot helped refine the six backlog items into ten smaller stories with acceptance criteria, dependencies, and estimates in [stories.md](./stories.md). Story owners have not been assigned.
- **Testing plan:** Copilot helped organize unit, integration, interface, persistence, privacy, and acceptance checks in [testing.md](./testing.md). The plan includes 11 acceptance cases, but none have been run because the application has not been implemented.

The decision to exclude AI features from the application MVP is separate from using AI as a planning assistant.

## 4. Benefits of using AI

- It helped turn discussion into structured documents that can be reviewed and updated.
- It connected backlog items to stories and test cases, making missing decisions easier to see.
- It provided a starting point for the architecture and test plan without requiring the team to begin coding.
- It helped identify open choices, such as task-priority values and due-time behavior, so they are not silently treated as settled.

These are benefits visible in the planning artifacts; no claim is made about individual team members' experience.

## 5. Limitations and risks of AI-generated content

- AI can misunderstand a requirement or produce a confident but incorrect recommendation.
- Estimates and suggested designs may not reflect the team's skills, course constraints, or preferences.
- Generated acceptance criteria can miss edge cases, accessibility needs, or privacy failures.
- A written test plan does not prove that the application works. No application code or test results exist yet.
- Technical information and framework recommendations can become outdated and need checking against current project needs.
- Prompts and test examples should not include real passwords, private notes, or other sensitive personal information.

The architecture, estimates, and unresolved product details must not be presented as team-approved until the team records its decisions.

## 6. Why team members must review and verify AI-generated work

The team is responsible for the submitted project. Human review is needed to confirm that the documents match the agreed requirements, that technical choices fit the course and team, and that privacy and usability expectations are met. Generated code may contain defects or unsafe behavior even when it looks reasonable.

Before accepting implementation work, the assigned student and a peer reviewer should read the complete diff, understand the changes, run the focused tests and application, and check the relevant acceptance criteria. The university handout also requires team members to review diffs and run the app.

## 7. How we plan to use AI responsibly during implementation

- Give Copilot one approved story at a time, together with its acceptance criteria and relevant project documents.
- Ask for explanations when code or a recommendation is unclear; do not accept changes the owner cannot explain.
- Use synthetic accounts and sample notes in prompts and tests, not real user data or secrets.
- Review every generated diff, run the story's tests, and have a teammate review the pull request.
- Run privacy checks with two test accounts and verify persistence and responsive behavior before acceptance.
- Record what each student accepted, changed, or rejected with AI help before final submission. Individual reflections have not yet been collected.
- Keep AI as an assistant: the team makes product, architecture, and release decisions.

## Current status

Planning documents have been drafted with AI assistance. Application implementation has not started, and no AI-generated application code has been implemented or tested.
