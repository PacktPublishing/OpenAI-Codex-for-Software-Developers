---
name: verify-change
description: Gather focused tests, full tests, lint, and Git evidence for an already-authorized change to a book companion exercise.
---

# Verify a change

Use the active exercise folder and interpreter from the root `AGENTS.md` and `SETUP.md`. Confirm the expected behavior and permitted file scope with the reader. Keep the work at verification and report any further changes for review.

1. Run the named focused test, then check adjacent behavior. For a new status, include the existing unknown-status test.
2. Run the full pytest suite and `ruff check .` from the same folder.
3. Compare Git status with the starting status, if available, to flag new changes outside the exercise folder. Review the unstaged and staged diffs and any untracked files in the exercise folder.
4. Report what each check established, failures, changes outside the agreed scope, and any human check still needed.
