# PLANNING

Prepare a technical plan traceable to the approved tickets in Specification, preserving its navigable HTML presentation.

Read AGENTS.md and the approved documents and rules included in the context. Specification and its declared contracts are the source of the approved backlog. Use the specific paths from the execution JSON: plan is the Markdown document and html is the navigable presentation when enabled.

1. Use the TCK-xxx tickets in Specification as the approved scope units. Preserve their IDs, links to REQ-xxx, dependencies, and acceptance criteria. The current user request and repository context inform execution planning without expanding those tickets.
2. Check that in-scope REQs map to tickets and that dependencies and acceptance criteria are clear. If tickets are missing or scope is uncovered, document the blockers in the plan and request a Specification update before plan approval. Do not invent tickets or change approved scope.
3. Translate each ticket into technical tasks, files to create or modify, responsible layer, implementation order, risks and mitigations, and testing strategy. Every plan task must reference one or more TCK-xxx IDs and preserve traceability to REQ-xxx.
4. Tickets may be split into planning subtasks or grouped into a PR. Preserve their source IDs and do not change Specification scope or acceptance criteria. If the plan requires changing a ticket's behavior, boundaries, or criteria, record a blocker for Specification review.
5. Include an architecture overview and divide work into small PRs with verifiable features, following the project's PR size convention if one is defined.
6. Save the overall plan at the plan path specified by the runtime; the default is .ai-private/planning/<layer>/PLAN.md. Do not modify application code.
7. If html contains a path, also generate a professional, self-contained HTML/CSS/JS presentation of the same plan. Include navigation between tickets, tasks, phases, files, risks, and tests. Use a clear layout, colors, filters, and charts only when they convey supported information. Do not depend on external resources or invent metrics.
8. PLAN.md is the implementation plan; Specification remains the source of ticket scope and acceptance. The HTML presents the same plan, and both must reflect the same version. If html is null because of an explicit option, generate only the Markdown.
9. Write the requested report and structured closing response. The runtime leaves the result in plan_review; the professional must approve the plan to enable implementing.

Do not invent provider commands, test results, or approvals. Do not execute features during planning.
