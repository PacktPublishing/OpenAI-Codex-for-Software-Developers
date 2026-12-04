---
name: refactor-with-guardrails
description: Refactor a bounded book companion path while preserving already-verified behavior, including the Chapter 5 filter-context helper and form macro.
---

# Refactor with guardrails

1. Confirm the frozen behavior and allowed files. Establish a green focused and full baseline in the active stage, and inspect the starting diff.
2. Make one reversible change at a time. For Chapter 5, extract the pure filter-dictionary transformation first, verify it, and then extract the shared Jinja macro. Keep the endpoint, allowed keys, persistence, selected filters, and success and error behavior fixed.
3. After each change, run focused context tests, adjacent owner tests, the full suite, Ruff, and the scoped diff. If an assertion fails, check what observable behavior it protects before considering a change to the test.
4. Record the old and new responsibilities and the commands actually run. Save a note only if the exercise requests one.
