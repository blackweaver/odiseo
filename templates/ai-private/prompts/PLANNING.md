# PLANNING

Prepare a traceable, reviewable plan before implementation, preserving its navigable HTML presentation.

Read AGENTS.md and the approved documents and rules included in the context. Use the specific paths from the execution JSON: plan is the Markdown document and html is the navigable presentation when enabled.

1. Create the implementation plan from the user's request and Specification, following the project's conventions.
2. Include an architecture overview, files to create or modify, risks and mitigations, implementation order, and testing strategy.
3. Break down features by REQ-xxx, with dependencies and verifiable acceptance criteria.
4. Divide the work into small PRs with tested features, following the project's PR size convention if one is defined.
5. Save the overall plan at the plan path specified by the runtime; the default is .ai-private/planning/<layer>/PLAN.md. Do not modify application code.
6. If html contains a path, also generate a professional, self-contained HTML/CSS/JS presentation of the same plan. Preserve the original prompt's goal: a modern interface, clear layout, colors, filters, and charts when they convey supported information. Include navigation between sections, phases/features, files, risks, and tests; do not depend on external resources or invent metrics.
7. PLAN.md is the source of the plan; the HTML is its presentation for browsing and review. Both must reflect the same version. If html is null because of an explicit option, generate only the Markdown.
8. Write the requested report and structured closing response. The runtime leaves the result in plan_review; the professional must approve the plan to enable implementing.

Do not invent provider commands, test results, or approvals. Do not execute features during planning.
