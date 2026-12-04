---
name: implement-focused-slice
description: Implement an approved checkpoint from its existing behavioral tests in the book companion, with focused-to-full verification.
---

# Implement a focused slice

1. Read the named behavior and permitted files. Run the existing and focused tests in the active stage. Proceed once the expected starting state is established and the reader has authorized the implementation.
2. Make the smallest change at the boundary named by the chapter. The first Chapter 4 checkpoint is service-only. Wait for the reader before extending it to the route and template. In Chapter 5, keep the internal route fixed and preserve only the approved filter context.
3. Run the focused tests before the full suite and Ruff. Check ambiguous failures against the original behavior. Inspect the scoped Git diff and report changed files, observed results, and any deferrals. Stop at the named checkpoint.
