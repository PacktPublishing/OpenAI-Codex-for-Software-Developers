# Chapter 5 — Hardening the feature through review and refactoring

Complete the [repository setup](../SETUP.md#install-the-book-dependencies). These two checkpoints start at different points in the application workflow and build on the [Chapter 4 owner-filter contract](../Implementation-start/FEATURE_PLAN.md). Use each from its own folder with the root `.venv` active. On Windows without activation, replace `python` with `..\.venv\Scripts\python.exe` when working in a starter.

| Lab | Active stage | Starting point or outcome |
| --- | --- | --- |
| 6 — Diagnose the owner choices | [Debugging-Extension-start](../Debugging-Extension-start/) | Eleven tests pass. Reproduce the extra choice using an owner of three spaces, then correct eligibility for the owner list. |
| 7 — Preserve status filter context | Continue in `Debugging-Extension-start` | Retain Lab 6 and add tests for the status form, success and error redirects, and approved return fields. |
| 8 — Review and add note filter context | [Review-Refactor-start](../Review-Refactor-start/) | Sixteen tests pass. Inspect the note-context design, then add the approved return context while keeping the destination controlled by the application. |
| 9 — Refactor filter context | Continue in `Review-Refactor-start` | Keep the accepted behavior, extract the pure helper, and then share the form markup. |

## Labs 6 and 7

Run `python -m pytest -q` and `python -m ruff check .` from `Debugging-Extension-start`. In Lab 6, run the new `tests/test_debug_owner_choices.py` separately to show that the space-only value reaches the owner-choice list. Use [$debug-from-evidence](../.agents/skills/debug-from-evidence/SKILL.md) to justify and verify the eligibility change. Keep stored names and exact matching intact.

In Lab 7, use [$design-intentional-red-tests](../.agents/skills/design-intentional-red-tests/SKILL.md) with `tests/test_filter_context.py`. After approval, use [$implement-focused-slice](../.agents/skills/implement-focused-slice/SKILL.md) to preserve status, priority, and owner after status changes. Check both accepted and rejected updates and verify that other form fields have no effect on the destination. The [next checkpoint](../Review-Refactor-start/) contains the result from Lab 7, including both new test files.

## Labs 8 and 9

Switch to `Review-Refactor-start` and verify its sixteen-test baseline. Use [$review-generated-code](../.agents/skills/review-generated-code/SKILL.md) to review the note-context design. The [security_reviewer role](../.codex/agents/security_reviewer.toml) provides an independent review when available in your client. Ask it to trace the approved fields and the fixed destination without editing. The design should preserve filter context for accepted and rejected notes through the internal task index. Check the independent report against the application and tests before approving changes.

Freeze the approved Lab 8 behavior before using [$refactor-with-guardrails](../.agents/skills/refactor-with-guardrails/SKILL.md). After extracting the helper, run the checks before you extract the shared form markup. Repeat the checks after the macro change.

```text
python -m pytest -q tests/test_note_filter_context.py tests/test_filter_context.py
python -m pytest -q tests/test_owner_filter.py
python -m pytest -q
python -m ruff check .
git diff --check -- .
git diff -- .
```

## Completed example

Compare your work afterward with the [completed review and refactor](../solutions/chapter-05/review-refactor/), its [review decisions](../solutions/chapter-05/review-refactor/REVIEW_NOTES.md), and its [refactor evidence](../solutions/chapter-05/review-refactor/REFACTOR_NOTES.md). Run the same commands from `solutions/chapter-05/review-refactor` using the activated environment. On Windows without activation, use `..\..\..\.venv\Scripts\python.exe`. Expect eight focused context tests, six owner-filter tests, and twenty tests in the full suite.
