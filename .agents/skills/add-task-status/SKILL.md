---
name: add-task-status
description: Guide the Chapter 3 Foundations-start exercise through a plan, an intentional test failure, and a bounded task-status change.
---

# Add a task status

Work in `Foundations-start` under the root `AGENTS.md`. Use the root environment and check the starting tests, Ruff, and Git status. If a starting check fails unexpectedly, report it and pause.

1. Inspect validation, rendering, and the existing tests. State the smallest proposed change to accept and retain `in_review`, with no schema, route, dependency, or design changes. Present the planned tests and pause for approval.
2. After approval, add a focused behavior test that checks whether a task can be saved as `in_review` and read back with that status. Run the test and show that it fails because the application rejects that status. Pause for separate implementation approval. If it fails for another reason, investigate and report the evidence before proceeding.
3. After implementation approval, make the smallest production change. Rerun the same test and the existing unknown-status test, then run the full suite, Ruff, and the exercise Git diff. Report the results and ask the reader to save `in_review` on the running board and reload the page to verify it persisted.
