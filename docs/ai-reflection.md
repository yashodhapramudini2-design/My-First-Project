# Notes & Todos — AI Reflection

## 1. How we used GitHub Copilot Agent and BMAD

The project owner configured BMAD for GitHub Copilot and for planning documents in `docs/`. During planning, requests were made through GitHub Copilot Agent, and BMAD roles and workflows helped organize the work: requirements and backlog planning, architecture recommendations, and user-story refinement. AI assistance was also used to draft the testing plan, decision log, and planning-stage retrospective.

This reflection describes the AI-assisted planning recorded for this individual project. It does not claim that another person independently reviewed the documents.

## 2. How AI helped with requirements and the backlog

The project owner supplied the needs and clarified the intended scope. Copilot helped organize that input into user groups, MVP features, exclusions, and acceptance outcomes. The resulting backlog contains six ranked stories with priorities, acceptance criteria, and proposed estimates.

The backlog scope was confirmed in planning, but its priorities and story-point estimates remain provisional pending project-owner approval. AI suggestions did not replace the project owner's responsibility for scope or estimation.

## 3. How AI helped with architecture, stories, and testing

- **Architecture:** Copilot helped draft a modular-monolith proposal using Django, SQLite, and server-rendered pages, with component and folder-structure diagrams. The proposal is recorded in [architecture.md](./architecture.md); the stack choices are still pending project-owner approval in [decisions.md](./decisions.md).
- **User stories:** Copilot helped refine the six backlog items into ten smaller stories with acceptance criteria, dependencies, and estimates in [stories.md](./stories.md). The individual developer is listed as owner of each story.
- **Testing plan:** Copilot helped organize unit, integration, interface, persistence, privacy, and acceptance checks in [testing.md](./testing.md). The plan includes 11 acceptance cases, but none have been run because the application has not been implemented.

The decision to exclude AI features from the application MVP is separate from using AI as a planning assistant.

## 4. Benefits of using AI

- It helped turn discussion into structured documents that can be reviewed and updated.
- It connected backlog items to stories and test cases, making missing decisions easier to see.
- It provided a starting point for the architecture and test plan without requiring implementation to begin.
- It helped identify open choices, such as task-priority values and due-time behavior, so they are not silently treated as settled.

These are benefits visible in the planning artifacts; no claim is made about personal experience beyond the recorded work.

## 5. Limitations and risks of AI-generated content

- AI can misunderstand a requirement or produce a confident but incorrect recommendation.
- Estimates and suggested designs may not reflect the individual developer's skills, course constraints, or preferences.
- Generated acceptance criteria can miss edge cases, accessibility needs, or privacy failures.
- A written test plan does not prove that the application works. No application code or test results exist yet.
- Technical information and framework recommendations can become outdated and need checking against current project needs.
- Prompts and test examples should not include real passwords, private notes, or other sensitive personal information.

The architecture, estimates, and unresolved product details must remain pending until the project owner explicitly approves them.

## 6. Why the individual developer must review and verify AI-generated work

The individual developer is responsible for the submitted project. Review is needed to confirm that the documents match the approved requirements, that technical choices fit the course and project, and that privacy and usability expectations are met. Generated code may contain defects or unsafe behavior even when it looks reasonable.

Before accepting implementation work, the developer should read the complete diff, understand the changes, run the focused tests and application, and check the relevant acceptance criteria. The course guidance does not specify how its review expectation applies to an individual project; whether another person must review the work remains pending project-owner approval.

## 7. How we plan to use AI responsibly during implementation

- Give Copilot one story at a time after the project owner approves its scope, together with its acceptance criteria and relevant project documents.
- Ask for explanations when code or a recommendation is unclear; do not accept changes the owner cannot explain.
- Use synthetic accounts and sample notes in prompts and tests, not real user data or secrets.
- Review every generated diff and run the story's tests. Whether another person must independently review the work remains pending project-owner approval.
- Run privacy checks with two test accounts and verify persistence and responsive behavior before acceptance.
- Record what the individual developer accepted, changed, or rejected with AI help before final submission; this reflection still needs the developer's own examples.
- Keep AI as an assistant: the project owner makes product, architecture, and release decisions.

## Current status

Planning documents have been drafted with AI assistance. Application implementation has not started, and no AI-generated application code has been implemented or tested.
