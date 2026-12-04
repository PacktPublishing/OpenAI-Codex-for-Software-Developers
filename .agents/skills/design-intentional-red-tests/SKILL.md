---
name: design-intentional-red-tests
description: Write test-only checkpoints for an approved behavior in the book companion, including Chapter 4 owner filtering and Chapter 5 status-filter context.
---

# Design intentional red tests

1. Identify the active stage and run the existing tests there with the root `.venv`. If the baseline fails unexpectedly, report the blocker before making changes.
2. Map each requested case to the approved behavior, existing fixtures, an action, an observable result, and the predicted reason it may fail. Follow the chapter prompt for permitted files and approval checkpoints.
3. Add only the requested tests. Use the real service or Flask test client. Distinguish the expected capability failure from import, setup, or assertion mistakes. Preserve existing tests and production code.
4. Run the new file, the existing tests as requested, Ruff, and the scoped diff. Explain each observed pass or failure. If a test already passes, explain what it establishes. Stop before implementation.
