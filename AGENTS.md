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

If you need the interpreter, follow [Setup](SETUP.md) and use the root `.venv`. Run each stage’s tests from that stage.
