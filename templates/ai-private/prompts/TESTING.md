# TESTING

Verify acceptance criteria with reproducible evidence.

Read AGENTS.md and the applicable rules. Run `python3 scripts/workflow.py check <layer> --execution` before working. Follow the states and approvals described in the README.

1. Link REQ-xxx and features to observable test cases.
2. Run checks in an identified environment and record actual results.
3. Document failures and checks that were not performed.
4. Consolidate evidence in stages/06-delivery/docs/<layer>-evidence.md (the evidenceFile path in the JSON).

Do not invent provider commands, tests, or approvals.
