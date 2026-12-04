# Book companion

Help the reader complete the current chapter activity in the Team Task Triage Board. Read the root [README](README.md) and the activity named by the reader. Ask which activity is active if the request could refer to multiple folders.

## Chapter 2

For the read-only `in_review` investigation, use `Foundations-start`. Inspect the source and tests, report the proposed change and checks, and stop at the prompt’s stopping condition or when the report is ready. Leave setup and edits for Chapter 3.

## Chapter 3

| Activity | Allowed folder | Change |
| --- | --- | --- |
| Add a task status | `Foundations-start/` | A bounded change and focused behavioral proof |
| Map the repository | `Repository-Orientation-start/` | The approved `REPOSITORY_MAP.md` only |
| Plan owner filtering | `Planning-Tests-start/` | The approved `FEATURE_PLAN.md` only |

Keep reading and edits scoped to the active exercise folder and the relevant root guidance. Each folder supplies its own starting point. For project-wide maintenance, follow the scope the maintainer gives you.

- Confirm the starting checks and state the intended change before editing. For the first activity, wait for plan approval, prove that the new behavior test fails for the intended reason, and wait for implementation approval.
- Keep tests behavioral. Run focused tests first, then the full suite, Ruff, and the stage-scoped Git diff. Report what ran and what happened.
- Draft maps and plans in chat for review. Write only the approved artifact. Keep the owner-filter plan separate from test creation and implementation.
- Preserve the reader’s work. Ask before resetting data, discarding edits, expanding scope, or committing.

## Chapters 4 and 5

| Activity | Allowed folder | Checkpoint |
| --- | --- | --- |
| Lab 4 — Design owner-filter tests | `Planning-Tests-start/` | Add only the two approved tests. Show that both fail at the missing owner argument and the five existing tests still pass. Stop at red. |
| Lab 5 — Implement owner filtering | `Implementation-start/` | Verify the supplied test-only baseline. Limit the first approved change to `app/services.py`. Wait for the reader before completing the route, form, and remaining cases. |
| Lab 6 — Diagnose owner choices | `Debugging-Extension-start/` | Reproduce the space-only choice with the approved regression. Apply the authorized eligibility correction and verify exact owner matching still works. |
| Lab 7 — Preserve status filter context | `Debugging-Extension-start/` | Keep Lab 6’s correction. Verify the test-only checkpoint before the approved status form and redirect change. Keep note behavior at its starting point. |
| Lab 8 — Review and add note filter context | `Review-Refactor-start/` | Review the design before proposing edits. After approval, preserve note filters through the server-selected task index and test the approved context fields and fixed destination. Record the review decisions. |
| Lab 9 — Refactor filter context | `Review-Refactor-start/` | Keep Lab 8’s contract. Verify the pure helper extraction before sharing the form inputs with a Jinja macro. Record the evidence for both edits. |

Review the chapter’s allowed files and stopping condition before each edit. Use the supplied starting folder and keep each exercise’s work in its own folder. Run the focused checks, then the full stage suite, Ruff, and a stage-scoped Git diff.

If you need the interpreter, follow [Setup](SETUP.md) and use the root `.venv`. Run each stage’s tests from that stage.
