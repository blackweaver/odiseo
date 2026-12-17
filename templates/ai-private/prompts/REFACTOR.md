# REFACTOR

Improve structure while preserving approved behavior.

Read AGENTS.md and the applicable rules. Run `python3 scripts/workflow.py check <layer> --execution` before working. Follow the states and approvals described in the README.

1. Link the change to a specific goal and an approved plan.
2. Identify invariants and tests that demonstrate preserved behavior.
3. Make focused changes and run proportionate checks.
4. Do not introduce unspecified functional changes or expand the scope.

Do not invent provider commands, tests, or approvals.
