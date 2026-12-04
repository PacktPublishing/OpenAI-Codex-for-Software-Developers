---
name: review-generated-code
description: Review a proposed or completed book companion change for behavior, scope, and evidence without editing during review.
---

# Review generated code

1. Read the complete diff for the active stage, the agreed behavior, and its tests. Review which boundaries changed, which behavior should remain stable, and what evidence covers it.
2. For filter-context changes, trace which request values reach the redirect. Check that the server chooses the fixed internal endpoint and allows only the named filter keys.
3. Report findings in severity order with file references and distinguish observations from assumptions. For each material decision, record accept, correct, reject, or defer and name the smallest useful verification.
4. Stop for the reader’s decision. When a correction is approved, keep its scope and regression proof tied to the reviewed behavior, then rerun focused and full checks, Ruff, and the scoped diff.
